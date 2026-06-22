from __future__ import annotations

from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
import re
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

from geography.models import AdministrativeUnit
from immunizations.models import ImmunizationEvent, PatientVaccinationSchedule
from patients.models import Patient
from prediction.ml_client import MLRiskAPIError, MLRiskClient, load_local_combined_alerts
from prediction.models import OutbreakRiskScore, PredictionRun
from surveillance.models import OutbreakAlert, SurveillanceReport
from vaccines.models import VaccineDefinition


def _configured_diseases():
    raw = getattr(settings, 'PREDICTION_DISEASES', 'measles')
    return [item.strip() for item in raw.split(',') if item.strip()]


def _unit_queryset():
    return (
        AdministrativeUnit.objects
        .filter(is_active=True)
        .filter(level__in=[
            AdministrativeUnit.Level.REGION,
            AdministrativeUnit.Level.ZONE,
            AdministrativeUnit.Level.WOREDA,
            AdministrativeUnit.Level.KEBELE,
        ])
        .order_by('name')
    )


def compute_outbreak_risk_scores(diseases=None, run=None):
    """
    Computes durable risk-score rows using the current NVOMS data.

    The scoring surface is deliberately isolated so a trained model can replace the
    heuristic without changing the API contract expected by the frontend.
    """
    diseases = diseases or _configured_diseases()
    now = timezone.now()
    since = now - timedelta(days=30)
    written = []

    for unit in _unit_queryset():
        patient_qs = Patient.objects.filter(
            residence_unit=unit,
            status=Patient.Status.REGISTERED,
        )
        patient_count = patient_qs.count()
        defaulter_count = (
            PatientVaccinationSchedule.objects
            .filter(
                patient__residence_unit=unit,
                status__in=[
                    PatientVaccinationSchedule.SlotStatus.OVERDUE,
                    PatientVaccinationSchedule.SlotStatus.DEFAULTER,
                ],
            )
            .values('patient_id')
            .distinct()
            .count()
        )
        report_counts = dict(
            SurveillanceReport.objects
            .filter(
                patient__residence_unit=unit,
                created_at__gte=since,
            )
            .values('disease_suspected')
            .annotate(total=Count('id'))
            .values_list('disease_suspected', 'total')
        )

        for disease in diseases:
            recent_reports = report_counts.get(disease, 0) or 0
            defaulter_rate = defaulter_count / patient_count if patient_count else 0
            score = min(
                0.99,
                0.05 + (defaulter_rate * 0.65) + min(recent_reports, 5) * 0.06,
            )
            score_decimal = Decimal(str(round(score, 4)))
            obj, _ = OutbreakRiskScore.objects.update_or_create(
                unit=unit,
                disease=disease,
                defaults={
                    'risk_score': score_decimal,
                    'computed_at': now,
                    'model_version': 'heuristic-v1',
                    'factors': {
                        'run_id': str(run.id) if run else None,
                        'patient_count': patient_count,
                        'defaulter_count': defaulter_count,
                        'recent_surveillance_reports': recent_reports,
                    },
                    'prediction_run': run,
                },
            )
            written.append(obj)

    return written


def _next_month_start(today: date | None = None) -> date:
    today = today or timezone.localdate()
    if today.month == 12:
        return date(today.year + 1, 1, 1)
    return date(today.year, today.month + 1, 1)


def _source_for_run(source, mode='ml'):
    if mode == 'heuristic':
        return PredictionRun.Source.HEURISTIC
    if source == 'files':
        return PredictionRun.Source.LOCAL_FILES
    if source == 'service':
        return PredictionRun.Source.ML_API
    return PredictionRun.Source.LIVE_ML


def create_prediction_run(*, requested_by=None, source='live', mode='ml'):
    return PredictionRun.objects.create(
        requested_by=requested_by if getattr(requested_by, 'is_authenticated', False) else None,
        source=_source_for_run(source, mode),
        status=PredictionRun.Status.QUEUED,
    )


def _admin_names(unit):
    path = {}
    current = unit
    while current is not None:
        path[current.level] = current.name
        current = current.parent
    return {
        'region': path.get(AdministrativeUnit.Level.REGION),
        'zone': path.get(AdministrativeUnit.Level.ZONE),
        'woreda': path.get(AdministrativeUnit.Level.WOREDA),
    }


def _location_payload(unit):
    names = _admin_names(unit)
    if unit.level == AdministrativeUnit.Level.REGION:
        names['region'] = unit.name
    elif unit.level == AdministrativeUnit.Level.ZONE:
        names['zone'] = unit.name
    elif unit.level == AdministrativeUnit.Level.WOREDA:
        names['woreda'] = unit.name
    return {
        'unit_id': str(unit.id),
        'unit_code': unit.code,
        'level': unit.level,
        'region': names['region'],
        'zone': names['zone'],
        'woreda': names['woreda'],
        'latitude': float(unit.latitude) if unit.latitude is not None else None,
        'longitude': float(unit.longitude) if unit.longitude is not None else None,
    }


def _patient_counts(unit_ids):
    return dict(
        Patient.objects
        .filter(status=Patient.Status.REGISTERED, residence_unit_id__in=unit_ids)
        .values('residence_unit_id')
        .annotate(total=Count('id'))
        .values_list('residence_unit_id', 'total')
    )


def _surveillance_counts(unit_ids, since):
    rows = (
        SurveillanceReport.objects
        .filter(patient__residence_unit_id__in=unit_ids, created_at__gte=since)
        .values('patient__residence_unit_id', 'disease_suspected')
        .annotate(
            reports=Count('id'),
            confirmed=Count(
                'id',
                filter=Q(lab_result_status=SurveillanceReport.LabResultStatus.POSITIVE),
            ),
        )
    )
    counts = {}
    for row in rows:
        unit_id = row['patient__residence_unit_id']
        disease = row['disease_suspected'] or 'unknown'
        reports = row['reports'] or 0
        confirmed = row['confirmed'] or 0
        counts[(unit_id, disease)] = {
            'reports_last_30_days': reports,
            'confirmed_cases_last_30_days': confirmed,
            'suspected_cases_last_30_days': max(0, reports - confirmed),
        }
    return counts


def _immunization_rows(unit_ids, patient_counts):
    administered = defaultdict(lambda: {'doses': 0, 'patients': 0})
    for row in (
        ImmunizationEvent.objects
        .filter(
            patient__residence_unit_id__in=unit_ids,
            event_status=ImmunizationEvent.EventStatus.ADMINISTERED,
        )
        .values('patient__residence_unit_id', 'vaccine__vaccine_code')
        .annotate(doses=Count('id'), patients=Count('patient_id', distinct=True))
    ):
        administered[
            (row['patient__residence_unit_id'], row['vaccine__vaccine_code'] or 'unknown')
        ] = {'doses': row['doses'] or 0, 'patients': row['patients'] or 0}

    defaulters = defaultdict(int)
    for row in (
        PatientVaccinationSchedule.objects
        .filter(
            patient__residence_unit_id__in=unit_ids,
            status__in=[
                PatientVaccinationSchedule.SlotStatus.OVERDUE,
                PatientVaccinationSchedule.SlotStatus.DEFAULTER,
            ],
        )
        .values('patient__residence_unit_id', 'vaccine__vaccine_code')
        .annotate(total=Count('patient_id', distinct=True))
    ):
        defaulters[
            (row['patient__residence_unit_id'], row['vaccine__vaccine_code'] or 'unknown')
        ] = row['total'] or 0

    rows = []
    vaccine_codes = set(VaccineDefinition.objects.filter(is_active=True).values_list('vaccine_code', flat=True))
    for unit_id in unit_ids:
        patient_count = patient_counts.get(unit_id, 0) or 0
        unit_vaccines = set(vaccine_codes)
        unit_vaccines.update(vaccine for uid, vaccine in administered.keys() if uid == unit_id)
        unit_vaccines.update(vaccine for uid, vaccine in defaulters.keys() if uid == unit_id)
        total_administered_patients = 0
        total_doses = 0
        total_defaulters = 0
        for vaccine in sorted(unit_vaccines):
            metrics = administered[(unit_id, vaccine)]
            missed = defaulters[(unit_id, vaccine)]
            total_administered_patients += metrics['patients']
            total_doses += metrics['doses']
            total_defaulters += missed
            coverage = (metrics['patients'] / patient_count * 100) if patient_count else 0.0
            rows.append(
                {
                    'unit_id': str(unit_id),
                    'vaccine': vaccine,
                    'patient_count': patient_count,
                    'doses_given': metrics['doses'],
                    'coverage_percent': round(min(100.0, coverage), 2),
                    'defaulter_count': missed,
                }
            )
        overall_coverage = (
            min(patient_count, total_administered_patients) / patient_count * 100
            if patient_count
            else 0.0
        )
        rows.append(
            {
                'unit_id': str(unit_id),
                'vaccine': 'overall',
                'patient_count': patient_count,
                'doses_given': total_doses,
                'coverage_percent': round(min(100.0, overall_coverage), 2),
                'defaulter_count': total_defaulters,
            }
        )
    return rows


def build_live_prediction_snapshot(run):
    now = timezone.now()
    since = now - timedelta(days=30)
    units = list(
        AdministrativeUnit.objects
        .filter(is_active=True)
        .filter(level__in=[
            AdministrativeUnit.Level.REGION,
            AdministrativeUnit.Level.ZONE,
            AdministrativeUnit.Level.WOREDA,
            AdministrativeUnit.Level.KEBELE,
        ])
        .select_related('parent', 'parent__parent', 'parent__parent__parent')
        .order_by('name')
    )
    unit_ids = [unit.id for unit in units]
    patient_counts = _patient_counts(unit_ids)
    surveillance_counts = _surveillance_counts(unit_ids, since)
    diseases = _configured_diseases()

    surveillance_summary = []
    for unit_id in unit_ids:
        for disease in diseases:
            counts = surveillance_counts.get(
                (unit_id, disease),
                {
                    'reports_last_30_days': 0,
                    'confirmed_cases_last_30_days': 0,
                    'suspected_cases_last_30_days': 0,
                },
            )
            surveillance_summary.append(
                {
                    'unit_id': str(unit_id),
                    'disease': disease,
                    **counts,
                }
            )

    return {
        'run_id': str(run.id),
        'requested_at': run.requested_at.isoformat(),
        'prediction_period_start': _next_month_start(now.date()).isoformat(),
        'locations': [_location_payload(unit) for unit in units],
        'surveillance_summary': surveillance_summary,
        'immunization_summary': _immunization_rows(unit_ids, patient_counts),
    }


def _configured_ml_alert_levels():
    raw = getattr(settings, 'ML_RISK_ALERT_LEVELS', 'critical,high,watch,monitor')
    return {item.strip().casefold() for item in raw.split(',') if item.strip()}


def _normalize_admin_text(value):
    if value is None:
        return ''
    return re.sub(r'[^a-z0-9]+', '', str(value).casefold())


def _code_candidates(location_id):
    if not location_id:
        return []
    text = str(location_id).strip()
    candidates = [text]
    if ':' in text:
        candidates.append(text.split(':')[-1])
    return list(dict.fromkeys(candidates))


def _unit_matches_parent_names(unit, zone, region):
    zone_key = _normalize_admin_text(zone)
    region_key = _normalize_admin_text(region)
    if zone_key:
        parent_name = _normalize_admin_text(getattr(unit.parent, 'name', None))
        parent_alt = _normalize_admin_text(getattr(unit.parent, 'name_alt', None))
        if zone_key not in {parent_name, parent_alt} and zone_key not in parent_name:
            return False
    if region_key:
        grandparent = getattr(getattr(unit, 'parent', None), 'parent', None)
        region_name = _normalize_admin_text(getattr(grandparent, 'name', None))
        region_alt = _normalize_admin_text(getattr(grandparent, 'name_alt', None))
        if region_key not in {region_name, region_alt} and region_key not in region_name:
            return False
    return True


def _build_administrative_unit_index():
    units = list(
        AdministrativeUnit.objects
        .filter(is_active=True)
        .filter(level__in=[
            AdministrativeUnit.Level.REGION,
            AdministrativeUnit.Level.ZONE,
            AdministrativeUnit.Level.WOREDA,
            AdministrativeUnit.Level.KEBELE,
        ])
        .select_related('parent', 'parent__parent')
    )
    by_code = {unit.code.casefold(): unit for unit in units if unit.code}
    by_name = {}
    for unit in units:
        for value in (unit.name, unit.name_alt):
            key = _normalize_admin_text(value)
            if key:
                by_name.setdefault(key, []).append(unit)
    return {'by_code': by_code, 'by_name': by_name}


def find_administrative_unit_for_ml_alert(alert, unit_index=None):
    unit_index = unit_index or _build_administrative_unit_index()
    for code in _code_candidates(alert.get('location_id')):
        unit = unit_index['by_code'].get(code.casefold())
        if unit:
            return unit

    woreda = alert.get('woreda')
    if not woreda:
        return None

    woreda_key = _normalize_admin_text(woreda)
    exact = unit_index['by_name'].get(woreda_key, [])
    parent_matched = [
        unit
        for unit in exact
        if _unit_matches_parent_names(unit, alert.get('zone'), alert.get('region'))
    ]
    if parent_matched:
        return parent_matched[0]
    if len(exact) == 1:
        return exact[0]
    return None


def _risk_probability(alert):
    value = alert.get('risk_probability')
    if value is not None:
        try:
            return float(value)
        except (TypeError, ValueError):
            pass
    probabilities = alert.get('probabilities') or {}
    if isinstance(probabilities, dict):
        high_surveillance = probabilities.get('high_surveillance_risk')
        if high_surveillance is not None:
            try:
                return float(high_surveillance)
            except (TypeError, ValueError):
                pass
        values = []
        for probability in probabilities.values():
            try:
                values.append(float(probability))
            except (TypeError, ValueError):
                continue
        if values:
            return max(values)
    return 0.0


def _risk_decimal(value):
    bounded = min(0.9999, max(0.0, float(value or 0.0)))
    return Decimal(str(round(bounded, 4)))


def _ml_model_version(alert):
    if alert.get('model_version'):
        return str(alert['model_version'])[:80]
    disease = str(alert.get('disease') or '').casefold()
    if disease == 'measles':
        return 'ml-xgboost-measles-v1'
    if disease == 'polio_afp':
        return 'ml-polio-afp-v1'
    return 'ml-risk-v1'


def _alert_factors(alert, source, run=None):
    return {
        'source': source,
        'run_id': str(run.id) if run else alert.get('run_id'),
        'model_version': _ml_model_version(alert),
        'unit_id': alert.get('unit_id'),
        'location_id': alert.get('location_id'),
        'prediction_period_start': alert.get('prediction_period_start'),
        'region': alert.get('region'),
        'zone': alert.get('zone'),
        'woreda': alert.get('woreda'),
        'alert_level': alert.get('alert_level'),
        'alert_role': alert.get('alert_role'),
        'risk_bucket': alert.get('risk_bucket'),
        'probabilities': alert.get('probabilities') or {},
        'explanation_summary': alert.get('explanation_summary'),
        'alert_reasons': alert.get('alert_reasons') or [],
        'top_model_factors': alert.get('top_model_factors') or [],
        'recommended_action': alert.get('recommended_action') or [],
        'data_quality_note': alert.get('data_quality_note') or [],
    }


def _alert_notes(alert, factors):
    parts = []
    summary = factors.get('explanation_summary')
    if summary:
        parts.append(str(summary))
    if factors.get('recommended_action'):
        parts.append('Recommended action: ' + '; '.join(factors['recommended_action']))
    if factors.get('data_quality_note'):
        parts.append('Data quality note: ' + '; '.join(factors['data_quality_note']))
    if factors.get('prediction_period_start'):
        parts.append(f"Prediction period: {factors['prediction_period_start']}")
    return '\n'.join(parts)


def _fetch_ml_alerts(source, limit, region=None, zone=None):
    if source == 'files':
        return {
            'source': 'local-files',
            'alerts': load_local_combined_alerts(limit=limit, region=region, zone=zone),
        }

    try:
        alerts = MLRiskClient().get_combined_alerts(limit=limit, region=region, zone=zone)
        return {'source': 'ml-api', 'alerts': alerts}
    except MLRiskAPIError as exc:
        if not getattr(settings, 'ML_RISK_IMPORT_FALLBACK_TO_FILES', True):
            raise
        alerts = load_local_combined_alerts(limit=limit, region=region, zone=zone)
        return {
            'source': 'local-files',
            'alerts': alerts,
            'fallback_reason': str(exc),
        }


def import_ml_predictions(
    *,
    source='service',
    limit=None,
    region=None,
    zone=None,
    create_alerts=True,
    run=None,
):
    """Import ML model-output alerts into durable NVOMS risk-score and alert rows."""
    limit = int(limit or getattr(settings, 'ML_RISK_ALERT_LIMIT', 500))
    normalized_source = 'files' if source == 'files' else 'service'
    payload = _fetch_ml_alerts(normalized_source, limit=limit, region=region, zone=zone)
    alert_levels = _configured_ml_alert_levels()
    now = timezone.now()
    result = {
        'source': payload['source'],
        'fallback_reason': payload.get('fallback_reason'),
        'fetched_alerts': len(payload['alerts']),
        'imported_risk_scores': 0,
        'created_alerts': 0,
        'updated_alerts': 0,
        'skipped_alerts': 0,
        'unmatched_locations': 0,
        'unmatched': [],
    }

    unit_index = _build_administrative_unit_index()

    with transaction.atomic():
        for alert in payload['alerts']:
            unit = find_administrative_unit_for_ml_alert(alert, unit_index=unit_index)
            if unit is None:
                result['unmatched_locations'] += 1
                if len(result['unmatched']) < 20:
                    result['unmatched'].append(
                        {
                            'location_id': alert.get('location_id'),
                            'region': alert.get('region'),
                            'zone': alert.get('zone'),
                            'woreda': alert.get('woreda'),
                        }
                    )
                continue

            disease = str(alert.get('disease') or 'unknown')[:80]
            probability = _risk_probability(alert)
            factors = _alert_factors(alert, payload['source'], run=run)
            OutbreakRiskScore.objects.update_or_create(
                unit=unit,
                disease=disease,
                defaults={
                    'risk_score': _risk_decimal(probability),
                    'computed_at': now,
                    'model_version': _ml_model_version(alert),
                    'factors': factors,
                    'prediction_run': run,
                },
            )
            result['imported_risk_scores'] += 1

            alert_level = str(alert.get('alert_level') or '').casefold()
            if not create_alerts or alert_level not in alert_levels:
                result['skipped_alerts'] += 1
                continue

            existing = (
                OutbreakAlert.objects
                .filter(
                    unit=unit,
                    disease_code=disease[:40],
                    alert_source=OutbreakAlert.AlertSource.PREDICTION,
                    status__in=[
                        OutbreakAlert.Status.POTENTIAL,
                        OutbreakAlert.Status.UNDER_REVIEW,
                    ],
                )
                .order_by('-triggered_at')
                .first()
            )
            defaults = {
                'risk_probability': _risk_decimal(probability),
                'triggered_at': now,
                'notes': _alert_notes(alert, factors),
            }
            if existing:
                for field, value in defaults.items():
                    setattr(existing, field, value)
                existing.save(update_fields=[*defaults.keys()])
                result['updated_alerts'] += 1
            else:
                OutbreakAlert.objects.create(
                    unit=unit,
                    disease_code=disease[:40],
                    alert_source=OutbreakAlert.AlertSource.PREDICTION,
                    status=OutbreakAlert.Status.POTENTIAL,
                    **defaults,
                )
                result['created_alerts'] += 1

    return result


def import_live_ml_predictions(*, run, create_alerts=True):
    """Send a fresh backend snapshot to the ML API and persist returned predictions."""
    snapshot = build_live_prediction_snapshot(run)
    run.input_snapshot_at = timezone.now()
    run.save(update_fields=['input_snapshot_at'])

    response = MLRiskClient().predict_outbreak_risk(snapshot)
    if str(response.get('run_id')) != str(run.id):
        raise MLRiskAPIError('ML risk API returned a mismatched run_id.')

    predictions = response.get('predictions') or []
    model_version = str(response.get('model_version') or 'ml-live-risk-v1')[:80]
    alert_levels = _configured_ml_alert_levels()
    now = timezone.now()
    unit_ids = [prediction.get('unit_id') for prediction in predictions if prediction.get('unit_id')]
    units = {
        str(unit.id): unit
        for unit in AdministrativeUnit.objects.filter(id__in=unit_ids)
    }
    result = {
        'source': 'live_ml',
        'fetched_alerts': len(predictions),
        'imported_risk_scores': 0,
        'created_alerts': 0,
        'updated_alerts': 0,
        'skipped_alerts': 0,
        'unmatched_locations': 0,
        'unmatched': [],
        'model_version': model_version,
    }

    with transaction.atomic():
        for prediction in predictions:
            unit = units.get(str(prediction.get('unit_id')))
            if unit is None:
                result['unmatched_locations'] += 1
                if len(result['unmatched']) < 20:
                    result['unmatched'].append(
                        {
                            'unit_id': prediction.get('unit_id'),
                            'unit_code': prediction.get('unit_code'),
                            'disease': prediction.get('disease'),
                        }
                    )
                continue

            alert = {
                **prediction,
                'model_version': model_version,
                'run_id': str(run.id),
            }
            disease = str(alert.get('disease') or 'unknown')[:80]
            probability = _risk_probability(alert)
            factors = _alert_factors(alert, 'live_ml', run=run)
            OutbreakRiskScore.objects.update_or_create(
                unit=unit,
                disease=disease,
                defaults={
                    'risk_score': _risk_decimal(probability),
                    'computed_at': now,
                    'model_version': model_version,
                    'factors': factors,
                    'prediction_run': run,
                },
            )
            result['imported_risk_scores'] += 1

            alert_level = str(alert.get('alert_level') or '').casefold()
            if not create_alerts or alert_level not in alert_levels:
                result['skipped_alerts'] += 1
                continue

            existing = (
                OutbreakAlert.objects
                .filter(
                    unit=unit,
                    disease_code=disease[:40],
                    alert_source=OutbreakAlert.AlertSource.PREDICTION,
                    status__in=[
                        OutbreakAlert.Status.POTENTIAL,
                        OutbreakAlert.Status.UNDER_REVIEW,
                    ],
                )
                .order_by('-triggered_at')
                .first()
            )
            defaults = {
                'risk_probability': _risk_decimal(probability),
                'triggered_at': now,
                'notes': _alert_notes(alert, factors),
            }
            if existing:
                for field, value in defaults.items():
                    setattr(existing, field, value)
                existing.save(update_fields=[*defaults.keys()])
                result['updated_alerts'] += 1
            else:
                OutbreakAlert.objects.create(
                    unit=unit,
                    disease_code=disease[:40],
                    alert_source=OutbreakAlert.AlertSource.PREDICTION,
                    status=OutbreakAlert.Status.POTENTIAL,
                    **defaults,
                )
                result['created_alerts'] += 1

    return result


def fetch_latest_ml_alerts(source='service', limit=None, region=None, zone=None):
    """Fetch normalized ML alerts without writing them to the NVOMS database."""
    limit = int(limit or getattr(settings, 'ML_RISK_ALERT_LIMIT', 500))
    normalized_source = 'files' if source == 'files' else 'service'
    payload = _fetch_ml_alerts(normalized_source, limit=limit, region=region, zone=zone)
    return {
        'source': payload['source'],
        'fallback_reason': payload.get('fallback_reason'),
        'count': len(payload['alerts']),
        'alerts': payload['alerts'],
    }


def run_prediction_pipeline(mode='ml', source='live', prediction_run_id=None):
    mode = (mode or 'ml').casefold()
    if mode not in {'heuristic', 'ml', 'combined'}:
        raise ValueError('mode must be one of: heuristic, ml, combined')
    source = (source or 'live').casefold()
    if source not in {'live', 'service', 'files'}:
        raise ValueError('source must be one of: live, service, files')

    run = None
    if prediction_run_id:
        run = PredictionRun.objects.get(id=prediction_run_id)
    else:
        run = create_prediction_run(source=source, mode=mode)

    run.status = PredictionRun.Status.RUNNING
    run.error_message = None
    run.save(update_fields=['status', 'error_message'])

    response: dict[str, Any] = {
        'run_id': str(run.id),
        'mode': mode,
        'status': PredictionRun.Status.COMPLETED,
        'task_id': None,
        'source': run.source,
        'computed': 0,
        'requested_at': run.requested_at.isoformat(),
        'completed_at': None,
        'model_version': None,
        'error_message': None,
    }

    try:
        if mode in {'heuristic', 'combined'}:
            heuristic_scores = compute_outbreak_risk_scores(run=run)
            response['heuristic'] = {'computed': len(heuristic_scores)}
            response['computed'] += len(heuristic_scores)

        if mode in {'ml', 'combined'}:
            if source == 'live':
                ml_result = import_live_ml_predictions(run=run)
            else:
                ml_result = import_ml_predictions(source=source, run=run)
            response['ml'] = ml_result
            response['computed'] += ml_result['imported_risk_scores']
            response['model_version'] = ml_result.get('model_version')

        run.status = PredictionRun.Status.COMPLETED
        run.completed_at = timezone.now()
        run.model_version = response.get('model_version') or (
            'heuristic-v1' if mode == 'heuristic' else run.model_version
        )
        run.save(update_fields=['status', 'completed_at', 'model_version'])
    except MLRiskAPIError as exc:
        run.status = PredictionRun.Status.FAILED
        run.completed_at = timezone.now()
        run.error_message = str(exc)
        run.save(update_fields=['status', 'completed_at', 'error_message'])
        response['status'] = PredictionRun.Status.FAILED
        response['error_message'] = str(exc)
        response['ml'] = {'status': 'unavailable', 'error': str(exc)}
        return response

    response['status'] = run.status
    response['completed_at'] = run.completed_at.isoformat() if run.completed_at else None
    response['model_version'] = run.model_version

    return response

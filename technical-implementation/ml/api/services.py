"""CSV-backed services for API inputs and model-output alerts."""

from __future__ import annotations

import csv
import math
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from api.schemas import (
    ImmunizationSummaryIn,
    OutbreakRiskPredictionOut,
    OutbreakRiskPredictionRequest,
    OutbreakRiskPredictionResponse,
    PredictionLocationIn,
    SurveillanceSummaryIn,
)


ROOT = Path(__file__).resolve().parents[1]
API_INPUT_DIR = ROOT / "data" / "api_inputs"
MEASLES_ALERTS = ROOT / "model_outputs_xgboost" / "next_month_alert_woredas.csv"
MEASLES_TOP_RISK = ROOT / "model_outputs_xgboost" / "top_risk_woredas_latest.csv"
POLIO_ALERTS = ROOT / "model_outputs_polio_afp" / "polio_afp_next_month_surveillance_alerts.csv"
POLIO_RECOMMENDATIONS = ROOT / "model_outputs_polio_afp" / "polio_afp_preparedness_recommendations.csv"
LIVE_MODEL_VERSION = "ml-live-risk-v1"


def clean_value(value: Any) -> Any:
    if pd.isna(value):
        return None
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.date().isoformat()
    return value


def records_from_csv(path: Path, limit: int = 100, filters: dict[str, str] | None = None) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    df = pd.read_csv(path)
    filters = filters or {}
    for column, value in filters.items():
        if value and column in df.columns:
            df = df[df[column].astype(str).str.casefold().eq(value.casefold())]
    if "alert_level" in df.columns:
        order = {"critical": 0, "high": 1, "watch": 2, "monitor": 3, "none": 4}
        df["_alert_order"] = df["alert_level"].map(order).fillna(9)
        sort_columns = ["_alert_order"]
        ascending = [True]
        if "risk_probability" in df.columns:
            sort_columns.append("risk_probability")
            ascending.append(False)
        if "high_surveillance_risk_probability" in df.columns:
            sort_columns.append("high_surveillance_risk_probability")
            ascending.append(False)
        df = df.sort_values(sort_columns, ascending=ascending)
        df = df.drop(columns=["_alert_order"])
    return [
        {str(key): clean_value(value) for key, value in row.items()}
        for row in df.head(limit).to_dict(orient="records")
    ]


def split_text_field(value: Any) -> list[str]:
    if value is None or pd.isna(value):
        return []
    return [part.strip() for part in str(value).split(";") if part.strip()]


def first_text(*values: Any) -> str | None:
    for value in values:
        if value is not None and not pd.isna(value) and str(value).strip():
            return str(value)
    return None


def normalize_measles_alert(row: dict[str, Any]) -> dict[str, Any]:
    reason_source = first_text(row.get("alert_reasons"), row.get("alert_reason"))
    action_source = first_text(row.get("recommended_action"), "prioritize measles vaccination outreach and monitoring")
    return {
        "disease": "measles",
        "location_id": row.get("location_id"),
        "prediction_period_start": row.get("prediction_period_start"),
        "region": row.get("admin1_region"),
        "zone": row.get("admin2_zone"),
        "woreda": row.get("admin3_woreda"),
        "alert_level": row.get("alert_level"),
        "alert_role": row.get("alert_role"),
        "risk_probability": row.get("risk_probability"),
        "risk_bucket": row.get("risk_bucket"),
        "explanation_summary": row.get("explanation_summary") or row.get("alert_reason"),
        "alert_reasons": split_text_field(reason_source),
        "top_model_factors": split_text_field(row.get("top_model_factors")),
        "recommended_action": split_text_field(action_source),
        "data_quality_note": split_text_field(row.get("data_quality_note")),
    }


def normalize_polio_alert(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "disease": "polio_afp",
        "location_id": row.get("location_id"),
        "prediction_period_start": row.get("prediction_period_start"),
        "region": row.get("admin1_region"),
        "zone": row.get("admin2_zone"),
        "woreda": row.get("admin3_woreda"),
        "alert_level": row.get("alert_level"),
        "alert_role": row.get("alert_role"),
        "probabilities": {
            "high_surveillance_risk": row.get("high_surveillance_risk_probability"),
            "poor_stool_adequacy": row.get("poor_stool_adequacy_probability"),
            "delayed_reporting": row.get("delayed_reporting_probability"),
            "under_vaccinated_afp": row.get("under_vaccinated_afp_probability"),
            "suspected_poliovirus": row.get("suspected_poliovirus_probability"),
        },
        "explanation_summary": row.get("explanation_summary"),
        "alert_reasons": split_text_field(row.get("alert_reasons")),
        "top_model_factors": split_text_field(row.get("top_model_factors")),
        "recommended_action": split_text_field(row.get("recommended_action")),
        "data_quality_note": split_text_field(row.get("data_quality_note")),
    }


def latest_measles_alerts(limit: int = 100, region: str | None = None, zone: str | None = None) -> list[dict[str, Any]]:
    rows = records_from_csv(MEASLES_ALERTS, limit=limit, filters={"admin1_region": region or "", "admin2_zone": zone or ""})
    return [normalize_measles_alert(row) for row in rows]


def latest_polio_alerts(limit: int = 100, region: str | None = None, zone: str | None = None) -> list[dict[str, Any]]:
    rows = records_from_csv(POLIO_ALERTS, limit=limit, filters={"admin1_region": region or "", "admin2_zone": zone or ""})
    return [normalize_polio_alert(row) for row in rows]


def combined_alerts(limit: int = 100, region: str | None = None, zone: str | None = None) -> list[dict[str, Any]]:
    records = latest_measles_alerts(limit=limit, region=region, zone=zone) + latest_polio_alerts(limit=limit, region=region, zone=zone)
    order = {"critical": 0, "high": 1, "watch": 2, "monitor": 3, None: 9}
    records.sort(key=lambda item: (order.get(item.get("alert_level"), 9), item.get("disease", ""), item.get("woreda") or ""))
    return records[:limit]


def woreda_risk_summary(woreda: str) -> dict[str, Any]:
    key = woreda.casefold()
    measles_rows = [
        row
        for row in latest_measles_alerts(limit=5000)
        if str(row.get("woreda", "")).casefold() == key
    ]
    polio_rows = [
        row
        for row in latest_polio_alerts(limit=5000)
        if str(row.get("woreda", "")).casefold() == key
    ]
    return {
        "woreda": woreda,
        "measles_alerts": measles_rows,
        "polio_afp_alerts": polio_rows,
        "has_any_alert": bool(measles_rows or polio_rows),
    }


def append_input_record(kind: str, payload: dict[str, Any]) -> tuple[str, Path]:
    API_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    record_id = uuid.uuid4().hex
    record = {
        "id": record_id,
        "received_at": datetime.now(timezone.utc).isoformat(),
        **{key: clean_value(value) for key, value in payload.items()},
    }
    path = API_INPUT_DIR / f"{kind}.csv"
    write_header = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(record.keys()))
        if write_header:
            writer.writeheader()
        writer.writerow(record)
    return record_id, path


def _risk_bucket(probability: float) -> str:
    if probability >= 0.75:
        return "very_high"
    if probability >= 0.5:
        return "high"
    if probability >= 0.25:
        return "moderate"
    return "low"


def _normalize_key(value: Any) -> str:
    if value is None:
        return ""
    return "".join(ch for ch in str(value).casefold() if ch.isalnum())


def _historical_probability_by_location() -> dict[tuple[str, str], float]:
    """Read prior model outputs as optional historical signal for live scoring."""
    priors: dict[tuple[str, str], float] = {}

    for row in latest_measles_alerts(limit=5000):
        probability = row.get("risk_probability")
        try:
            score = float(probability)
        except (TypeError, ValueError):
            continue
        keys = [
            str(row.get("location_id") or "").casefold(),
            str(row.get("location_id") or "").split(":")[-1].casefold(),
            "|".join(
                [
                    _normalize_key(row.get("region")),
                    _normalize_key(row.get("zone")),
                    _normalize_key(row.get("woreda")),
                ]
            ),
        ]
        for key in keys:
            if key:
                priors[("measles", key)] = score

    for row in latest_polio_alerts(limit=5000):
        probabilities = row.get("probabilities") or {}
        probability = probabilities.get("high_surveillance_risk")
        try:
            score = float(probability)
        except (TypeError, ValueError):
            continue
        keys = [
            str(row.get("location_id") or "").casefold(),
            str(row.get("location_id") or "").split(":")[-1].casefold(),
            "|".join(
                [
                    _normalize_key(row.get("region")),
                    _normalize_key(row.get("zone")),
                    _normalize_key(row.get("woreda")),
                ]
            ),
        ]
        for key in keys:
            if key:
                priors[("polio_afp", key)] = score

    return priors


def _historical_probability(
    *,
    location: PredictionLocationIn,
    disease: str,
    priors: dict[tuple[str, str], float],
) -> float | None:
    candidates = [
        str(location.unit_code or "").casefold(),
        f"eth:{location.unit_code}".casefold() if location.unit_code else "",
        "|".join(
            [
                _normalize_key(location.region),
                _normalize_key(location.zone),
                _normalize_key(location.woreda),
            ]
        ),
    ]
    for candidate in candidates:
        if not candidate:
            continue
        value = priors.get((disease, candidate))
        if value is not None:
            return max(0.0, min(1.0, value))
    return None


def _alert_level(probability: float) -> str:
    if probability >= 0.75:
        return "critical"
    if probability >= 0.5:
        return "high"
    if probability >= 0.25:
        return "monitor"
    return "none"


def _alert_role(alert_level: str) -> str:
    if alert_level in {"critical", "high"}:
        return "high_risk_source"
    if alert_level == "monitor":
        return "monitor"
    return "baseline"


def _primary_immunization_summary(
    rows: list[ImmunizationSummaryIn],
) -> ImmunizationSummaryIn | None:
    if not rows:
        return None
    return min(rows, key=lambda item: item.coverage_percent)


def _recommended_actions(alert_level: str) -> list[str]:
    if alert_level == "critical":
        return [
            "prepare rapid vaccination outreach",
            "review vaccine stock and field team readiness",
        ]
    if alert_level == "high":
        return [
            "prioritize vaccination outreach",
            "increase case follow-up and active surveillance",
        ]
    if alert_level == "monitor":
        return ["monitor reporting and defaulter follow-up"]
    return ["continue routine vaccination and surveillance"]


def _score_prediction(
    *,
    location: PredictionLocationIn,
    surveillance: SurveillanceSummaryIn,
    immunization: ImmunizationSummaryIn | None,
    historical_probability: float | None,
    prediction_period_start,
) -> OutbreakRiskPredictionOut:
    coverage_percent = immunization.coverage_percent if immunization else 0.0
    patient_count = immunization.patient_count if immunization else 0
    defaulter_count = immunization.defaulter_count if immunization else 0
    coverage_gap = max(0.0, 100.0 - coverage_percent) / 100.0
    defaulter_rate = defaulter_count / patient_count if patient_count else 0.0
    recent_reports = surveillance.reports_last_30_days
    confirmed_cases = surveillance.confirmed_cases_last_30_days
    suspected_cases = surveillance.suspected_cases_last_30_days

    current_probability = (
        0.05
        + coverage_gap * 0.35
        + min(defaulter_rate, 1.0) * 0.30
        + min(confirmed_cases, 5) * 0.08
        + min(suspected_cases, 10) * 0.025
        + min(recent_reports, 10) * 0.015
    )
    if historical_probability is None:
        probability = current_probability
    else:
        current_weight = 0.72 if (recent_reports or confirmed_cases or suspected_cases or immunization) else 0.45
        probability = (current_probability * current_weight) + (
            historical_probability * (1.0 - current_weight)
        )
    probability = round(min(0.9999, max(0.0, probability)), 4)
    bucket = _risk_bucket(probability)
    alert_level = _alert_level(probability)

    factors: list[str] = []
    if confirmed_cases:
        factors.append("recent confirmed cases")
    if suspected_cases:
        factors.append("recent suspected cases")
    if immunization and coverage_percent < 80:
        factors.append("low vaccination coverage")
    if defaulter_count:
        factors.append("defaulter burden")
    if historical_probability is not None:
        factors.append("historical model risk signal")
    if recent_reports and not factors:
        factors.append("recent surveillance reports")
    if not factors:
        factors.append("baseline routine surveillance")

    data_quality_note: list[str] = []
    if not immunization:
        data_quality_note.append("no immunization summary was provided for this unit")
    if not location.unit_code:
        data_quality_note.append("location code was not provided")
    if historical_probability is None:
        data_quality_note.append("no historical model signal matched this unit")

    if alert_level == "none":
        summary = "Current backend data indicates low next-period outbreak risk."
    else:
        summary = (
            f"{bucket.replace('_', ' ').title()} {surveillance.disease} risk based on "
            f"{recent_reports} recent report(s), {confirmed_cases} confirmed case(s), "
            f"{coverage_percent:.1f}% coverage, and historical risk context."
        )

    return OutbreakRiskPredictionOut(
        unit_id=location.unit_id,
        unit_code=location.unit_code,
        disease=surveillance.disease,
        prediction_period_start=prediction_period_start,
        risk_probability=probability,
        risk_bucket=bucket,
        alert_level=alert_level,
        alert_role=_alert_role(alert_level),
        explanation_summary=summary,
        top_model_factors=factors,
        recommended_action=_recommended_actions(alert_level),
        data_quality_note=data_quality_note,
    )


def predict_live_outbreak_risk(
    payload: OutbreakRiskPredictionRequest,
) -> OutbreakRiskPredictionResponse:
    """Score fresh backend snapshots while preserving backend unit identifiers."""
    locations = {item.unit_id: item for item in payload.locations}
    priors = _historical_probability_by_location()
    immunizations_by_unit: dict[str, list[ImmunizationSummaryIn]] = {}
    for row in payload.immunization_summary:
        immunizations_by_unit.setdefault(row.unit_id, []).append(row)

    predictions: list[OutbreakRiskPredictionOut] = []
    for surveillance in payload.surveillance_summary:
        location = locations.get(surveillance.unit_id)
        if location is None:
            continue
        immunization = _primary_immunization_summary(
            immunizations_by_unit.get(surveillance.unit_id, [])
        )
        predictions.append(
            _score_prediction(
                location=location,
                surveillance=surveillance,
                immunization=immunization,
                historical_probability=_historical_probability(
                    location=location,
                    disease=surveillance.disease,
                    priors=priors,
                ),
                prediction_period_start=payload.prediction_period_start,
            )
        )

    return OutbreakRiskPredictionResponse(
        run_id=payload.run_id,
        generated_at=datetime.now(timezone.utc),
        model_version=LIVE_MODEL_VERSION,
        predictions=predictions,
    )

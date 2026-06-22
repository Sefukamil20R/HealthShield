from datetime import date
from unittest.mock import patch

from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from authentication.serializers import issue_tokens_for_user
from geography.models import AdministrativeUnit
from immunizations.models import PatientVaccinationSchedule
from patients.models import Caregiver, Patient
from prediction.ml_client import MLRiskAPIError
from prediction.models import OutbreakRiskScore, PredictionRun
from surveillance.models import OutbreakAlert, SurveillanceReport
from users.models import Role, User
from vaccines.models import Antigen, EpiScheduleRule, EpiScheduleVersion, VaccineDefinition


class PredictionEndpointTests(TestCase):
    def setUp(self):
        self.pho_role = Role.objects.create(
            role_code='PUBLIC_HEALTH_OFFICIAL',
            role_name='Public Health Official',
        )
        self.user = User.objects.create_user(
            email='pho-risk@example.com',
            password='password123',
            full_name='PHO User',
            role=self.pho_role,
            status=User.Status.ACTIVE,
        )
        self.unit = AdministrativeUnit.objects.create(
            code='WOR-RISK',
            name='Risk Woreda',
            level=AdministrativeUnit.Level.WOREDA,
        )
        caregiver = Caregiver.objects.create(
            full_name='Care Giver',
            phone_number='+251911111111',
            relationship_to_patient='mother',
        )
        self.patient = Patient.objects.create(
            first_name='Kid',
            sex=Patient.Sex.FEMALE,
            date_of_birth=date(2024, 1, 1),
            primary_caregiver=caregiver,
            residence_unit=self.unit,
        )
        antigen = Antigen.objects.create(code='measles', name='Measles')
        vaccine = VaccineDefinition.objects.create(
            vaccine_code='MCV1',
            vaccine_name='Measles 1',
            antigen=antigen,
        )
        version = EpiScheduleVersion.objects.create(
            version_name='2026',
            effective_from=date(2026, 1, 1),
        )
        rule = EpiScheduleRule.objects.create(
            schedule_version=version,
            vaccine=vaccine,
            dose_label='Dose 1',
            recommended_age_days=270,
        )
        PatientVaccinationSchedule.objects.create(
            patient=self.patient,
            schedule_rule=rule,
            vaccine=vaccine,
            due_date=date(2024, 9, 1),
            status=PatientVaccinationSchedule.SlotStatus.OVERDUE,
        )
        self.client = APIClient()
        self.authenticate(self.user)

    def authenticate(self, user):
        refresh = issue_tokens_for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

    def test_risk_scores_endpoint_returns_existing_scores(self):
        OutbreakRiskScore.objects.create(
            unit=self.unit,
            disease='measles',
            risk_score='0.8700',
            computed_at=timezone.now(),
        )

        response = self.client.get('/api/v1/prediction/risk-scores/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]['unit_id'], str(self.unit.id))
        self.assertEqual(response.data[0]['unit_name'], self.unit.name)
        self.assertEqual(response.data[0]['disease'], 'measles')
        self.assertEqual(response.data[0]['risk_score'], 0.87)

    @override_settings(CELERY_TASK_ALWAYS_EAGER=True, PREDICTION_DISEASES='measles')
    def test_run_endpoint_computes_scores(self):
        response = self.client.post('/api/v1/prediction/run/', {'mode': 'heuristic'})

        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.data['status'], 'completed')
        self.assertEqual(response.data['computed'], 1)
        score = OutbreakRiskScore.objects.get(unit=self.unit, disease='measles')
        self.assertGreater(float(score.risk_score), 0.5)
        self.assertIsNotNone(score.prediction_run)

    @override_settings(
        CELERY_TASK_ALWAYS_EAGER=True,
        PREDICTION_DISEASES='measles',
        ML_RISK_ALERT_LEVELS='critical,high,monitor',
    )
    @patch('prediction.ml_client.MLRiskClient.predict_outbreak_risk')
    def test_run_endpoint_sends_fresh_backend_snapshot_to_live_ml(self, mock_predict):
        SurveillanceReport.objects.create(
            patient=self.patient,
            surveillance_category=SurveillanceReport.Category.SYMPTOM,
            condition_type='rash and fever',
            disease_suspected='measles',
            onset_date=date(2026, 1, 1),
            lab_result_status=SurveillanceReport.LabResultStatus.POSITIVE,
        )

        def live_response(snapshot):
            self.assertEqual(snapshot['locations'][0]['unit_id'], str(self.unit.id))
            self.assertEqual(snapshot['surveillance_summary'][0]['unit_id'], str(self.unit.id))
            return {
                'run_id': snapshot['run_id'],
                'generated_at': timezone.now().isoformat(),
                'model_version': 'ml-live-risk-v1',
                'predictions': [
                    {
                        'unit_id': str(self.unit.id),
                        'unit_code': self.unit.code,
                        'disease': 'measles',
                        'prediction_period_start': snapshot['prediction_period_start'],
                        'risk_probability': 0.8123,
                        'risk_bucket': 'very_high',
                        'alert_level': 'critical',
                        'alert_role': 'high_risk_source',
                        'explanation_summary': 'Fresh backend data indicates high risk.',
                        'top_model_factors': ['recent confirmed cases', 'historical model risk signal'],
                        'recommended_action': ['prepare rapid vaccination outreach'],
                        'data_quality_note': [],
                    }
                ],
            }

        mock_predict.side_effect = live_response

        response = self.client.post('/api/v1/prediction/run/')

        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.data['status'], 'completed')
        run = PredictionRun.objects.get(id=response.data['run_id'])
        self.assertEqual(run.status, PredictionRun.Status.COMPLETED)
        self.assertEqual(run.source, PredictionRun.Source.LIVE_ML)
        score = OutbreakRiskScore.objects.get(unit=self.unit, disease='measles')
        self.assertEqual(score.prediction_run, run)
        self.assertEqual(score.model_version, 'ml-live-risk-v1')
        self.assertAlmostEqual(float(score.risk_score), 0.8123, places=4)
        self.assertEqual(score.factors['run_id'], str(run.id))

        filtered = self.client.get(f'/api/v1/prediction/risk-scores/?run_id={run.id}')
        self.assertEqual(filtered.status_code, 200)
        self.assertEqual(len(filtered.data), 1)
        self.assertEqual(filtered.data[0]['prediction_run_id'], str(run.id))

    @override_settings(CELERY_TASK_ALWAYS_EAGER=True, PREDICTION_DISEASES='measles')
    @patch('prediction.ml_client.MLRiskClient.predict_outbreak_risk')
    def test_live_ml_failure_marks_run_failed_without_overwriting_scores(self, mock_predict):
        previous_run = PredictionRun.objects.create(
            status=PredictionRun.Status.COMPLETED,
            source=PredictionRun.Source.LIVE_ML,
            model_version='previous-live',
        )
        OutbreakRiskScore.objects.create(
            unit=self.unit,
            disease='measles',
            risk_score='0.4200',
            model_version='previous-live',
            prediction_run=previous_run,
            factors={'run_id': str(previous_run.id)},
        )
        mock_predict.side_effect = MLRiskAPIError('ML service unavailable')

        response = self.client.post('/api/v1/prediction/run/')

        self.assertEqual(response.status_code, 502)
        failed_run = PredictionRun.objects.get(id=response.data['run_id'])
        self.assertEqual(failed_run.status, PredictionRun.Status.FAILED)
        score = OutbreakRiskScore.objects.get(unit=self.unit, disease='measles')
        self.assertEqual(score.prediction_run, previous_run)
        self.assertAlmostEqual(float(score.risk_score), 0.42, places=4)

    @override_settings(
        CELERY_TASK_ALWAYS_EAGER=True,
        ML_RISK_IMPORT_FALLBACK_TO_FILES=False,
        ML_RISK_ALERT_LEVELS='critical,high,watch,monitor',
    )
    @patch('prediction.ml_client.MLRiskClient.get_combined_alerts')
    def test_run_endpoint_imports_ml_scores_and_prediction_alerts(self, mock_alerts):
        self.unit.code = 'ET041116'
        self.unit.name = 'Goro (Bale)'
        self.unit.save(update_fields=['code', 'name'])
        mock_alerts.return_value = [
            {
                'source': 'ml-api',
                'disease': 'measles',
                'location_id': 'ETH:ET041116',
                'prediction_period_start': '2026-01-01',
                'region': 'Oromia',
                'zone': 'Bale',
                'woreda': 'Goro (Bale)',
                'alert_level': 'critical',
                'alert_role': 'high_risk_source',
                'risk_probability': 0.9841,
                'risk_bucket': 'very_high',
                'explanation_summary': 'Very high next-month measles risk.',
                'alert_reasons': ['model risk score'],
                'top_model_factors': ['vaccination coverage gap'],
                'recommended_action': ['prepare rapid vaccination outreach'],
                'data_quality_note': ['latest prediction is forward-looking'],
            }
        ]

        response = self.client.post('/api/v1/prediction/run/', {'mode': 'ml', 'source': 'service'})

        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.data['status'], 'completed')
        self.assertEqual(response.data['ml']['imported_risk_scores'], 1)
        score = OutbreakRiskScore.objects.get(unit=self.unit, disease='measles')
        self.assertEqual(score.model_version, 'ml-xgboost-measles-v1')
        self.assertAlmostEqual(float(score.risk_score), 0.9841, places=4)
        self.assertEqual(score.factors['prediction_period_start'], '2026-01-01')
        alert = OutbreakAlert.objects.get(unit=self.unit, disease_code='measles')
        self.assertEqual(alert.alert_source, OutbreakAlert.AlertSource.PREDICTION)
        self.assertEqual(alert.status, OutbreakAlert.Status.POTENTIAL)
        self.assertIn('rapid vaccination outreach', alert.notes)

    @override_settings(ML_RISK_IMPORT_FALLBACK_TO_FILES=False)
    @patch('prediction.ml_client.MLRiskClient.get_combined_alerts')
    def test_latest_ml_alert_endpoint_returns_service_payload(self, mock_alerts):
        mock_alerts.return_value = [
            {
                'source': 'ml-api',
                'disease': 'polio_afp',
                'location_id': 'ETH:ET040617',
                'region': 'Oromia',
                'zone': 'North Shewa (OR)',
                'woreda': 'Aleltu',
                'alert_level': 'critical',
                'risk_probability': 0.0798,
                'probabilities': {'high_surveillance_risk': 0.0798},
            }
        ]

        response = self.client.get('/api/v1/prediction/alerts/combined/?limit=5')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['source'], 'ml-api')
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['alerts'][0]['disease'], 'polio_afp')

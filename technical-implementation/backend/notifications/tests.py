from datetime import date

from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from authentication.serializers import issue_tokens_for_user
from geography.models import AdministrativeUnit
from immunizations.models import PatientVaccinationSchedule
from notifications.models import SmsNotification
from patients.models import Caregiver, Patient
from users.models import Role, User
from vaccines.models import Antigen, EpiScheduleRule, EpiScheduleVersion, VaccineDefinition


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', CELERY_TASK_ALWAYS_EAGER=True)
class NotificationWorkflowTests(TestCase):
    def setUp(self):
        self.admin_role = Role.objects.create(role_code='ADMIN', role_name='Admin')
        self.worker_role = Role.objects.create(role_code='HEALTH_WORKER', role_name='Health Worker')
        self.pho_role = Role.objects.create(
            role_code='PUBLIC_HEALTH_OFFICIAL',
            role_name='Public Health Official',
        )
        self.patient_role = Role.objects.create(role_code='PATIENT', role_name='Patient')
        self.admin = User.objects.create_user(
            email='admin@example.com',
            password='password123',
            full_name='Admin User',
            role=self.admin_role,
            status=User.Status.ACTIVE,
        )
        self.worker = User.objects.create_user(
            email='worker@example.com',
            password='password123',
            full_name='Worker User',
            role=self.worker_role,
            status=User.Status.ACTIVE,
        )
        self.pho = User.objects.create_user(
            email='pho@example.com',
            phone_number='+251911000002',
            password='password123',
            full_name='PHO User',
            role=self.pho_role,
            status=User.Status.ACTIVE,
        )
        self.client = APIClient()
        self.unit = AdministrativeUnit.objects.create(
            code='WOR-1',
            name='Woreda 1',
            level=AdministrativeUnit.Level.WOREDA,
        )
        self.caregiver = Caregiver.objects.create(
            full_name='Care Giver',
            phone_number='+251911000005',
            relationship_to_patient='mother',
        )
        self.patient = Patient.objects.create(
            first_name='Kid',
            sex=Patient.Sex.FEMALE,
            date_of_birth=date(2024, 1, 1),
            primary_caregiver=self.caregiver,
            residence_unit=self.unit,
        )

    def authenticate(self, user):
        refresh = issue_tokens_for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

    def test_notification_list_detail_and_status_update(self):
        notification = SmsNotification.objects.create(
            caregiver=self.caregiver,
            patient=self.patient,
            notification_type=SmsNotification.NotificationType.MANUAL,
            phone_number=self.caregiver.phone_number,
            message_body='Follow-up message',
        )
        self.authenticate(self.admin)

        listing = self.client.get('/api/v1/notifications/')
        detail = self.client.get(f'/api/v1/notifications/{notification.id}/')
        status_update = self.client.put(
            f'/api/v1/notifications/{notification.id}/status/',
            {'status': SmsNotification.DeliveryStatus.SENT, 'gateway_message_id': 'gw-1'},
            format='json',
        )

        self.assertEqual(listing.status_code, 200)
        self.assertEqual(len(listing.data), 1)
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.data['id'], str(notification.id))
        self.assertEqual(status_update.status_code, 200)
        self.assertEqual(status_update.data['status'], SmsNotification.DeliveryStatus.SENT)
        self.assertEqual(status_update.data['gateway_message_id'], 'gw-1')

    def test_admin_can_read_sms_logs(self):
        SmsNotification.objects.create(
            caregiver=self.caregiver,
            patient=self.patient,
            notification_type=SmsNotification.NotificationType.MANUAL,
            phone_number='+251911000003',
            message_body='Test',
            status=SmsNotification.DeliveryStatus.SENT,
        )
        self.authenticate(self.admin)

        response = self.client.get('/api/v1/sms-logs/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_health_worker_can_create_manual_sms_notification(self):
        self.authenticate(self.worker)

        response = self.client.post(
            '/api/v1/notifications/',
            {
                'caregiver_id': str(self.caregiver.id),
                'patient_id': str(self.patient.id),
                'notification_type': SmsNotification.NotificationType.MANUAL,
                'message_body': 'Please visit the facility for follow-up.',
                'priority': 2,
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['phone_number'], self.caregiver.phone_number)
        self.assertEqual(response.data['status'], SmsNotification.DeliveryStatus.QUEUED)

    def test_overdue_schedule_status_sends_sms_reminder(self):
        antigen = Antigen.objects.create(code='bcg', name='BCG')
        vaccine = VaccineDefinition.objects.create(
            vaccine_code='BCG',
            vaccine_name='BCG',
            antigen=antigen,
        )
        version = EpiScheduleVersion.objects.create(
            version_name='2024',
            effective_from=date(2024, 1, 1),
        )
        rule = EpiScheduleRule.objects.create(
            schedule_version=version,
            vaccine=vaccine,
            dose_label='Birth',
            recommended_age_days=0,
        )
        slot = PatientVaccinationSchedule.objects.create(
            patient=self.patient,
            schedule_rule=rule,
            vaccine=vaccine,
            due_date=timezone.now().date(),
            status=PatientVaccinationSchedule.SlotStatus.SCHEDULED,
        )
        self.authenticate(self.worker)

        response = self.client.put(
            f'/api/v1/patients/{self.patient.id}/schedule/{slot.id}',
            {'status': PatientVaccinationSchedule.SlotStatus.OVERDUE},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            SmsNotification.objects.filter(
                phone_number=self.caregiver.phone_number,
                notification_type=SmsNotification.NotificationType.MISSED_APPOINTMENT,
                status=SmsNotification.DeliveryStatus.QUEUED,
            ).exists()
        )

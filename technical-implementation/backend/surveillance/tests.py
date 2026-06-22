from django.test import TestCase
from rest_framework.test import APIClient

from authentication.serializers import issue_tokens_for_user
from users.models import Role, User


class SurveillanceAccessTests(TestCase):
    def test_patient_cannot_list_outbreak_reports(self):
        patient_role = Role.objects.create(role_code='PATIENT', role_name='Patient')
        patient_user = User.objects.create_user(
            email='patient@example.com',
            password='password123',
            full_name='Patient User',
            role=patient_role,
            status=User.Status.ACTIVE,
        )
        token = issue_tokens_for_user(patient_user).access_token
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

        response = client.get('/api/v1/outbreaks/')

        self.assertEqual(response.status_code, 403)

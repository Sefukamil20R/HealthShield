import unittest

from fastapi.testclient import TestClient

from api.main import app


class LivePredictionApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_live_prediction_preserves_run_and_unit_ids(self):
        response = self.client.post(
            "/api/predict/outbreak-risk",
            json={
                "run_id": "run-123",
                "requested_at": "2026-05-29T12:00:00Z",
                "prediction_period_start": "2026-06-01",
                "locations": [
                    {
                        "unit_id": "unit-1",
                        "unit_code": "ET041116",
                        "level": "woreda",
                        "region": "Oromia",
                        "zone": "Bale",
                        "woreda": "Goro (Bale)",
                    }
                ],
                "surveillance_summary": [
                    {
                        "unit_id": "unit-1",
                        "disease": "measles",
                        "reports_last_30_days": 3,
                        "confirmed_cases_last_30_days": 1,
                        "suspected_cases_last_30_days": 2,
                    }
                ],
                "immunization_summary": [
                    {
                        "unit_id": "unit-1",
                        "vaccine": "MCV1",
                        "patient_count": 100,
                        "doses_given": 70,
                        "coverage_percent": 70,
                        "defaulter_count": 12,
                    }
                ],
            },
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["run_id"], "run-123")
        self.assertEqual(payload["model_version"], "ml-live-risk-v1")
        self.assertEqual(payload["predictions"][0]["unit_id"], "unit-1")
        self.assertGreaterEqual(payload["predictions"][0]["risk_probability"], 0)
        self.assertLessEqual(payload["predictions"][0]["risk_probability"], 1)

    def test_live_prediction_accepts_empty_inputs(self):
        response = self.client.post(
            "/api/predict/outbreak-risk",
            json={
                "run_id": "run-empty",
                "requested_at": "2026-05-29T12:00:00Z",
                "prediction_period_start": "2026-06-01",
                "locations": [],
                "surveillance_summary": [],
                "immunization_summary": [],
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["predictions"], [])


if __name__ == "__main__":
    unittest.main()

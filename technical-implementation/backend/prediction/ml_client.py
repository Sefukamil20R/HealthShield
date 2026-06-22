"""Client and local-output reader for the external ML risk service."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings


class MLRiskAPIError(RuntimeError):
    """Raised when the ML risk API cannot be reached or returns invalid data."""


ALERT_ORDER = {
    "critical": 0,
    "high": 1,
    "watch": 2,
    "monitor": 3,
    "none": 4,
}


def _split_text_field(value: Any) -> list[str]:
    if value is None:
        return []
    text = str(value).strip()
    if not text or text.lower() == "nan":
        return []
    return [part.strip() for part in text.split(";") if part.strip()]


def _float_or_none(value: Any) -> float | None:
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number):
        return None
    return number


def _text_or_none(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text or text.lower() == "nan":
        return None
    return text


def _default_ml_workspace_dir() -> Path:
    configured = getattr(settings, "ML_WORKSPACE_DIR", None)
    if configured:
        return Path(configured)
    return Path(settings.BASE_DIR).parent / "ml"


class MLRiskClient:
    """Thin HTTP client for the FastAPI ML service under technical-implementation/ml."""

    def __init__(self, base_url: str | None = None, timeout_seconds: float | None = None):
        self.base_url = (base_url or getattr(settings, "ML_RISK_API_BASE_URL", "")).rstrip("/")
        self.timeout_seconds = timeout_seconds or float(
            getattr(settings, "ML_RISK_API_TIMEOUT_SECONDS", 5)
        )

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        if not self.base_url:
            raise MLRiskAPIError("ML_RISK_API_BASE_URL is not configured.")
        query = urlencode({key: value for key, value in (params or {}).items() if value is not None})
        url = f"{self.base_url}{path}"
        if query:
            url = f"{url}?{query}"
        try:
            request = Request(url, headers={"Accept": "application/json"})
            with urlopen(request, timeout=self.timeout_seconds) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise MLRiskAPIError(
                f"ML risk API request failed for {path}: HTTP {exc.code}"
            ) from exc
        except URLError as exc:
            raise MLRiskAPIError(f"ML risk API request failed for {path}: {exc}") from exc
        except OSError as exc:
            raise MLRiskAPIError(f"ML risk API request failed for {path}: {exc}") from exc
        except ValueError as exc:
            raise MLRiskAPIError(f"ML risk API returned invalid JSON for {path}.") from exc

    def _post(self, path: str, payload: dict[str, Any]) -> Any:
        if not self.base_url:
            raise MLRiskAPIError("ML_RISK_API_BASE_URL is not configured.")
        url = f"{self.base_url}{path}"
        try:
            data = json.dumps(payload).encode("utf-8")
            request = Request(
                url,
                data=data,
                headers={"Accept": "application/json", "Content-Type": "application/json"},
                method="POST",
            )
            with urlopen(request, timeout=self.timeout_seconds) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise MLRiskAPIError(
                f"ML risk API request failed for {path}: HTTP {exc.code}"
            ) from exc
        except URLError as exc:
            raise MLRiskAPIError(f"ML risk API request failed for {path}: {exc}") from exc
        except OSError as exc:
            raise MLRiskAPIError(f"ML risk API request failed for {path}: {exc}") from exc
        except ValueError as exc:
            raise MLRiskAPIError(f"ML risk API returned invalid JSON for {path}.") from exc

    def health(self) -> dict[str, Any]:
        payload = self._get("/api/health")
        if not isinstance(payload, dict):
            raise MLRiskAPIError("ML risk API health response was not an object.")
        return payload

    def get_combined_alerts(
        self,
        *,
        limit: int,
        region: str | None = None,
        zone: str | None = None,
    ) -> list[dict[str, Any]]:
        payload = self._get(
            "/api/alerts/combined/latest",
            params={"limit": limit, "region": region, "zone": zone},
        )
        if not isinstance(payload, list):
            raise MLRiskAPIError("ML risk API combined alerts response was not a list.")
        return [dict(item, source="ml-api") for item in payload if isinstance(item, dict)]

    def get_woreda_summary(self, woreda: str) -> dict[str, Any]:
        payload = self._get(f"/api/woredas/{woreda}/risk-summary")
        if not isinstance(payload, dict):
            raise MLRiskAPIError("ML risk API woreda summary response was not an object.")
        return payload

    def predict_outbreak_risk(self, snapshot: dict[str, Any]) -> dict[str, Any]:
        payload = self._post("/api/predict/outbreak-risk", snapshot)
        if not isinstance(payload, dict):
            raise MLRiskAPIError("ML risk API prediction response was not an object.")
        if not isinstance(payload.get("predictions"), list):
            raise MLRiskAPIError("ML risk API prediction response did not include predictions.")
        return payload


def _read_csv(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _matches_filters(row: dict[str, Any], region: str | None, zone: str | None) -> bool:
    if region and str(row.get("admin1_region", "")).casefold() != region.casefold():
        return False
    if zone and str(row.get("admin2_zone", "")).casefold() != zone.casefold():
        return False
    return True


def _normalize_measles_row(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "source": "local-files",
        "disease": "measles",
        "location_id": _text_or_none(row.get("location_id")),
        "prediction_period_start": _text_or_none(row.get("prediction_period_start")),
        "region": _text_or_none(row.get("admin1_region")),
        "zone": _text_or_none(row.get("admin2_zone")),
        "woreda": _text_or_none(row.get("admin3_woreda")),
        "alert_level": _text_or_none(row.get("alert_level")),
        "alert_role": _text_or_none(row.get("alert_role")),
        "risk_probability": _float_or_none(row.get("risk_probability")),
        "risk_bucket": _text_or_none(row.get("risk_bucket")),
        "explanation_summary": _text_or_none(
            row.get("explanation_summary") or row.get("alert_reason")
        ),
        "alert_reasons": _split_text_field(row.get("alert_reasons") or row.get("alert_reason")),
        "top_model_factors": _split_text_field(row.get("top_model_factors")),
        "recommended_action": _split_text_field(row.get("recommended_action")),
        "data_quality_note": _split_text_field(row.get("data_quality_note")),
    }


def _normalize_polio_row(row: dict[str, Any]) -> dict[str, Any]:
    probabilities = {
        "high_surveillance_risk": _float_or_none(row.get("high_surveillance_risk_probability")),
        "poor_stool_adequacy": _float_or_none(row.get("poor_stool_adequacy_probability")),
        "delayed_reporting": _float_or_none(row.get("delayed_reporting_probability")),
        "under_vaccinated_afp": _float_or_none(row.get("under_vaccinated_afp_probability")),
        "suspected_poliovirus": _float_or_none(row.get("suspected_poliovirus_probability")),
    }
    return {
        "source": "local-files",
        "disease": "polio_afp",
        "location_id": _text_or_none(row.get("location_id")),
        "prediction_period_start": _text_or_none(row.get("prediction_period_start")),
        "region": _text_or_none(row.get("admin1_region")),
        "zone": _text_or_none(row.get("admin2_zone")),
        "woreda": _text_or_none(row.get("admin3_woreda")),
        "alert_level": _text_or_none(row.get("alert_level")),
        "alert_role": _text_or_none(row.get("alert_role")),
        "risk_probability": probabilities["high_surveillance_risk"],
        "probabilities": probabilities,
        "explanation_summary": _text_or_none(row.get("explanation_summary")),
        "alert_reasons": _split_text_field(row.get("alert_reasons")),
        "top_model_factors": _split_text_field(row.get("top_model_factors")),
        "recommended_action": _split_text_field(row.get("recommended_action")),
        "data_quality_note": _split_text_field(row.get("data_quality_note")),
    }


def load_local_combined_alerts(
    *,
    limit: int,
    region: str | None = None,
    zone: str | None = None,
    ml_workspace_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Read the checked-in ML output CSVs and return API-shaped alert rows."""
    root = ml_workspace_dir or _default_ml_workspace_dir()
    measles_rows = _read_csv(root / "model_outputs_xgboost" / "next_month_alert_woredas.csv")
    polio_rows = _read_csv(
        root / "model_outputs_polio_afp" / "polio_afp_next_month_surveillance_alerts.csv"
    )
    alerts = [
        _normalize_measles_row(row)
        for row in measles_rows
        if _matches_filters(row, region=region, zone=zone)
    ]
    alerts.extend(
        _normalize_polio_row(row)
        for row in polio_rows
        if _matches_filters(row, region=region, zone=zone)
    )
    alerts.sort(
        key=lambda item: (
            ALERT_ORDER.get(item.get("alert_level"), 9),
            item.get("disease") or "",
            item.get("woreda") or "",
        )
    )
    return alerts[:limit]

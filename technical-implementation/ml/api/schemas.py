"""Request and response schemas for the VMOPS API."""

from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field


class CaseReportIn(BaseModel):
    disease: Literal["measles", "polio_afp", "other"]
    region: str
    zone: str
    woreda: str
    onset_date: date | None = None
    notification_date: date | None = None
    age_years: float | None = Field(default=None, ge=0)
    sex: Literal["M", "F", "unknown"] = "unknown"
    vaccination_status: str | None = None
    lab_result: str | None = None
    final_classification: str | None = None
    outcome: str | None = None


class AfpReportIn(BaseModel):
    region: str
    zone: str
    woreda: str
    onset_date: date | None = None
    notification_date: date | None = None
    investigation_date: date | None = None
    age_years: float | None = Field(default=None, ge=0)
    sex: Literal["M", "F", "unknown"] = "unknown"
    vx_status_investigation: int | None = None
    vx_status_validation: int | None = None
    date_first_collected: date | None = None
    date_second_collected: date | None = None
    date_received_at_lab: date | None = None
    date_result_received_from_lab: date | None = None
    lab_result: str | None = None
    final_classification: str | None = None


class VaccineStockIn(BaseModel):
    region: str
    zone: str
    woreda: str
    facility: str | None = None
    vaccine: str
    stock_on_hand: int = Field(ge=0)
    doses_issued: int | None = Field(default=None, ge=0)
    doses_used: int | None = Field(default=None, ge=0)
    wastage: int | None = Field(default=None, ge=0)
    reporting_date: date


class StoredRecordOut(BaseModel):
    status: Literal["stored"]
    id: str
    path: str


class PredictionLocationIn(BaseModel):
    unit_id: str
    unit_code: str | None = None
    level: str
    region: str | None = None
    zone: str | None = None
    woreda: str | None = None
    latitude: float | None = None
    longitude: float | None = None


class SurveillanceSummaryIn(BaseModel):
    unit_id: str
    disease: str
    reports_last_30_days: int = Field(default=0, ge=0)
    confirmed_cases_last_30_days: int = Field(default=0, ge=0)
    suspected_cases_last_30_days: int = Field(default=0, ge=0)


class ImmunizationSummaryIn(BaseModel):
    unit_id: str
    vaccine: str
    patient_count: int = Field(default=0, ge=0)
    doses_given: int = Field(default=0, ge=0)
    coverage_percent: float = Field(default=0.0, ge=0.0, le=100.0)
    defaulter_count: int = Field(default=0, ge=0)


class OutbreakRiskPredictionRequest(BaseModel):
    run_id: str
    requested_at: datetime
    prediction_period_start: date
    locations: list[PredictionLocationIn] = Field(default_factory=list)
    surveillance_summary: list[SurveillanceSummaryIn] = Field(default_factory=list)
    immunization_summary: list[ImmunizationSummaryIn] = Field(default_factory=list)


class OutbreakRiskPredictionOut(BaseModel):
    unit_id: str
    unit_code: str | None = None
    disease: str
    prediction_period_start: date
    risk_probability: float = Field(ge=0.0, le=1.0)
    risk_bucket: Literal["low", "moderate", "high", "very_high"]
    alert_level: Literal["none", "monitor", "high", "critical"]
    alert_role: Literal["baseline", "monitor", "high_risk_source"]
    explanation_summary: str
    top_model_factors: list[str] = Field(default_factory=list)
    recommended_action: list[str] = Field(default_factory=list)
    data_quality_note: list[str] = Field(default_factory=list)


class OutbreakRiskPredictionResponse(BaseModel):
    run_id: str
    generated_at: datetime
    model_version: str
    predictions: list[OutbreakRiskPredictionOut] = Field(default_factory=list)

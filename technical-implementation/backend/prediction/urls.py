from django.urls import path

from prediction.views import (
    LatestMLAlertListView,
    MLModelStatusView,
    OutbreakRiskScoreListView,
    PredictionRunDetailView,
    PredictionRunView,
)

urlpatterns = [
    path('risk-scores/', OutbreakRiskScoreListView.as_view(), name='prediction-risk-scores'),
    path('alerts/combined/', LatestMLAlertListView.as_view(), name='prediction-ml-alerts'),
    path('model-status/', MLModelStatusView.as_view(), name='prediction-model-status'),
    path('run/', PredictionRunView.as_view(), name='prediction-run'),
    path('runs/<uuid:run_id>/', PredictionRunDetailView.as_view(), name='prediction-run-detail'),
]

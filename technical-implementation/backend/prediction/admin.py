from django.contrib import admin

from prediction.models import OutbreakRiskScore, PredictionRun


@admin.register(PredictionRun)
class PredictionRunAdmin(admin.ModelAdmin):
    list_display = ('id', 'status', 'source', 'requested_by', 'requested_at', 'completed_at', 'model_version')
    list_filter = ('status', 'source', 'model_version')
    search_fields = ('id', 'requested_by__email', 'error_message')


@admin.register(OutbreakRiskScore)
class OutbreakRiskScoreAdmin(admin.ModelAdmin):
    list_display = ('unit', 'disease', 'risk_score', 'computed_at', 'model_version', 'prediction_run')
    list_filter = ('disease', 'model_version')
    search_fields = ('unit__name', 'disease')

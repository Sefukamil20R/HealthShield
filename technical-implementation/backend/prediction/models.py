import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone


class PredictionRun(models.Model):
    class Status(models.TextChoices):
        QUEUED = 'queued', 'Queued'
        RUNNING = 'running', 'Running'
        COMPLETED = 'completed', 'Completed'
        FAILED = 'failed', 'Failed'

    class Source(models.TextChoices):
        LIVE_ML = 'live_ml', 'Live ML'
        ML_API = 'ml_api', 'ML API'
        LOCAL_FILES = 'local_files', 'Local Files'
        HEURISTIC = 'heuristic', 'Heuristic'

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        db_column='prediction_run_id',
    )
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.QUEUED)
    source = models.CharField(max_length=24, choices=Source.choices, default=Source.LIVE_ML)
    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='prediction_runs',
        db_column='requested_by_user_id',
    )
    requested_at = models.DateTimeField(default=timezone.now)
    input_snapshot_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    model_version = models.CharField(max_length=80, null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'prediction_runs'
        ordering = ['-requested_at']

    def __str__(self):
        return f'{self.id} {self.status}'


class OutbreakRiskScore(models.Model):
    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False, db_column='risk_score_id'
    )
    unit = models.ForeignKey(
        'geography.AdministrativeUnit',
        on_delete=models.CASCADE,
        related_name='outbreak_risk_scores',
        db_column='unit_id',
    )
    disease = models.CharField(max_length=80)
    risk_score = models.DecimalField(max_digits=5, decimal_places=4)
    computed_at = models.DateTimeField(default=timezone.now)
    model_version = models.CharField(max_length=80, default='heuristic-v1')
    factors = models.JSONField(default=dict, blank=True)
    prediction_run = models.ForeignKey(
        PredictionRun,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='risk_scores',
        db_column='prediction_run_id',
    )

    class Meta:
        db_table = 'outbreak_risk_scores'
        unique_together = [('unit', 'disease')]
        ordering = ['-risk_score', 'unit__name', 'disease']

    def __str__(self):
        return f'{self.unit_id} {self.disease} {self.risk_score}'

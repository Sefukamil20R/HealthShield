from rest_framework import serializers

from prediction.models import OutbreakRiskScore, PredictionRun


class PredictionRunSerializer(serializers.ModelSerializer):
    run_id = serializers.UUIDField(source='id', read_only=True)
    requested_by_email = serializers.EmailField(source='requested_by.email', read_only=True)

    class Meta:
        model = PredictionRun
        fields = [
            'run_id',
            'status',
            'source',
            'requested_by_email',
            'requested_at',
            'input_snapshot_at',
            'completed_at',
            'model_version',
            'error_message',
        ]


class OutbreakRiskScoreSerializer(serializers.ModelSerializer):
    unit_id = serializers.UUIDField(source='unit.id', read_only=True)
    unit_name = serializers.CharField(source='unit.name', read_only=True)
    unit_code = serializers.CharField(source='unit.code', read_only=True)
    unit_level = serializers.CharField(source='unit.level', read_only=True)
    risk_score = serializers.FloatField()
    prediction_run_id = serializers.UUIDField(source='prediction_run.id', read_only=True)

    class Meta:
        model = OutbreakRiskScore
        fields = [
            'id',
            'prediction_run_id',
            'unit_id',
            'unit_code',
            'unit_name',
            'unit_level',
            'risk_score',
            'disease',
            'computed_at',
            'model_version',
            'factors',
        ]

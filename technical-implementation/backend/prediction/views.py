import logging

from django.conf import settings
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from prediction.models import OutbreakRiskScore, PredictionRun
from prediction.serializers import OutbreakRiskScoreSerializer, PredictionRunSerializer
from prediction.ml_client import MLRiskAPIError, MLRiskClient
from prediction.services import create_prediction_run, fetch_latest_ml_alerts, run_prediction_pipeline
from prediction.tasks import compute_outbreak_risk_scores_task
from users.permissions import IsPublicHealthOfficial

logger = logging.getLogger(__name__)


class OutbreakRiskScoreListView(APIView):
    permission_classes = [IsPublicHealthOfficial]

    def get(self, request):
        qs = OutbreakRiskScore.objects.select_related('unit').order_by('-computed_at', '-risk_score')
        unit_id = request.query_params.get('unit_id')
        disease = request.query_params.get('disease')
        run_id = request.query_params.get('run_id')
        if unit_id:
            qs = qs.filter(unit_id=unit_id)
        if disease:
            qs = qs.filter(disease__iexact=disease)
        if run_id:
            qs = qs.filter(prediction_run_id=run_id)
        return Response(OutbreakRiskScoreSerializer(qs, many=True).data)


class PredictionRunView(APIView):
    permission_classes = [IsPublicHealthOfficial]

    def post(self, request):
        mode = str(request.data.get('mode') or request.query_params.get('mode') or 'ml').casefold()
        source = str(request.data.get('source') or request.query_params.get('source') or 'live').casefold()
        if mode not in {'heuristic', 'ml', 'combined'}:
            return Response(
                {'error': 'mode must be one of: heuristic, ml, combined'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if source not in {'live', 'service', 'files'}:
            return Response(
                {'error': 'source must be one of: live, service, files'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        run = create_prediction_run(requested_by=request.user, source=source, mode=mode)
        if settings.CELERY_TASK_ALWAYS_EAGER:
            result = compute_outbreak_risk_scores_task(
                mode=mode,
                source=source,
                prediction_run_id=str(run.id),
            )
            response_status = (
                status.HTTP_502_BAD_GATEWAY
                if result.get('status') == 'failed'
                else status.HTTP_202_ACCEPTED
            )
            return Response(
                result,
                status=response_status,
            )

        try:
            async_result = compute_outbreak_risk_scores_task.delay(
                mode=mode,
                source=source,
                prediction_run_id=str(run.id),
            )
            return Response(
                {
                    'run_id': str(run.id),
                    'status': run.status,
                    'task_id': async_result.id,
                    'mode': mode,
                    'source': run.source,
                    'requested_at': run.requested_at.isoformat(),
                    'completed_at': None,
                    'model_version': None,
                    'error_message': None,
                },
                status=status.HTTP_202_ACCEPTED,
            )
        except Exception as exc:
            logger.warning('Prediction task dispatch failed, running synchronously: %s', exc)
            result = run_prediction_pipeline(
                mode=mode,
                source=source,
                prediction_run_id=str(run.id),
            )
            response_status = (
                status.HTTP_502_BAD_GATEWAY
                if result.get('status') == 'failed'
                else status.HTTP_202_ACCEPTED
            )
            return Response(
                result,
                status=response_status,
            )


class PredictionRunDetailView(APIView):
    permission_classes = [IsPublicHealthOfficial]

    def get(self, request, run_id):
        try:
            run = PredictionRun.objects.get(id=run_id)
        except PredictionRun.DoesNotExist:
            return Response({'error': 'Prediction run not found'}, status=status.HTTP_404_NOT_FOUND)
        return Response(PredictionRunSerializer(run).data)


class LatestMLAlertListView(APIView):
    permission_classes = [IsPublicHealthOfficial]

    def get(self, request):
        try:
            limit = int(request.query_params.get('limit') or settings.ML_RISK_ALERT_LIMIT)
        except ValueError:
            return Response({'error': 'limit must be an integer'}, status=status.HTTP_400_BAD_REQUEST)
        source = str(request.query_params.get('source') or 'service').casefold()
        if source not in {'service', 'files'}:
            return Response(
                {'error': 'source must be one of: service, files'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            payload = fetch_latest_ml_alerts(
                source=source,
                limit=limit,
                region=request.query_params.get('region'),
                zone=request.query_params.get('zone'),
            )
        except MLRiskAPIError as exc:
            return Response({'error': str(exc)}, status=status.HTTP_502_BAD_GATEWAY)
        return Response(payload)


class MLModelStatusView(APIView):
    permission_classes = [IsPublicHealthOfficial]

    def get(self, request):
        client = MLRiskClient()
        try:
            health = client.health()
            return Response(
                {
                    'status': 'available',
                    'base_url': client.base_url,
                    'health': health,
                    'fallback_to_files': settings.ML_RISK_IMPORT_FALLBACK_TO_FILES,
                }
            )
        except MLRiskAPIError as exc:
            return Response(
                {
                    'status': 'unavailable',
                    'base_url': client.base_url,
                    'error': str(exc),
                    'fallback_to_files': settings.ML_RISK_IMPORT_FALLBACK_TO_FILES,
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

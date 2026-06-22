from celery import shared_task

from prediction.services import run_prediction_pipeline


@shared_task
def compute_outbreak_risk_scores_task(mode='ml', source='live', prediction_run_id=None):
    return run_prediction_pipeline(
        mode=mode,
        source=source,
        prediction_run_id=prediction_run_id,
    )

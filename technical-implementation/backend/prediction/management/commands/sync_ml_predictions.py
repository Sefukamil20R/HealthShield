from django.core.management.base import BaseCommand, CommandError

from prediction.ml_client import MLRiskAPIError
from prediction.services import import_ml_predictions


class Command(BaseCommand):
    help = 'Import ML risk outputs into NVOMS prediction and outbreak-alert tables.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--source',
            choices=['service', 'files'],
            default='service',
            help='Read from the ML FastAPI service or the local ML output CSV files.',
        )
        parser.add_argument('--limit', type=int, help='Maximum number of ML alert rows to read.')
        parser.add_argument('--region', help='Optional ML region filter.')
        parser.add_argument('--zone', help='Optional ML zone filter.')
        parser.add_argument(
            '--skip-alerts',
            action='store_true',
            help='Only import outbreak risk scores; do not create or update alert rows.',
        )

    def handle(self, *args, **options):
        try:
            result = import_ml_predictions(
                source=options['source'],
                limit=options.get('limit'),
                region=options.get('region'),
                zone=options.get('zone'),
                create_alerts=not options['skip_alerts'],
            )
        except MLRiskAPIError as exc:
            raise CommandError(str(exc)) from exc

        self.stdout.write(
            self.style.SUCCESS(
                'Imported {scores} risk score(s), created {created} alert(s), '
                'updated {updated} alert(s), unmatched {unmatched} location(s) '
                'from {source}.'.format(
                    scores=result['imported_risk_scores'],
                    created=result['created_alerts'],
                    updated=result['updated_alerts'],
                    unmatched=result['unmatched_locations'],
                    source=result['source'],
                )
            )
        )
        if result.get('fallback_reason'):
            self.stdout.write(self.style.WARNING(f"Fallback reason: {result['fallback_reason']}"))

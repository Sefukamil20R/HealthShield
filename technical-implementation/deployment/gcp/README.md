# Google Cloud Demo Deployment

This folder contains a lightweight Google Cloud pipeline for testing and demo.
It deploys:

- `nvoms-api-demo`: Django API on Cloud Run
- `nvoms-web-demo`: Next.js frontend on Cloud Run
- `nvoms-migrate-demo`: one-shot Cloud Run Job for migrations
- `nvoms-seed-demo`: one-shot Cloud Run Job for geography, demo accounts, vaccines, and demo JSON

The demo pipeline intentionally runs Celery tasks eagerly (`CELERY_TASK_ALWAYS_EAGER=True`) so a Redis worker stack is not required for demos.

## Required GCP Resources

Create these once:

```bash
PROJECT_ID="your-project-id"
REGION="us-central1"
AR_REPOSITORY="nvoms-demo"

gcloud config set project "$PROJECT_ID"
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com

gcloud artifacts repositories create "$AR_REPOSITORY" \
  --repository-format=docker \
  --location="$REGION" \
  --description="NVOMS demo images"
```

Create a demo PostgreSQL database and put its connection URL in Secret Manager.
For Cloud SQL, prefer the Cloud Run connector socket URL instead of opening the
database to the public internet:

```bash
printf 'your-django-secret-key' | gcloud secrets create nvoms-django-secret-key --data-file=-
printf 'postgres://USER:PASSWORD@/DBNAME?host=/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME' | \
  gcloud secrets create nvoms-database-url --data-file=-
```

For the current demo instance, that URL shape is:

```text
postgres://postgres:YOUR_PASSWORD@/nvoms?host=/cloudsql/project-993231db-ecaa-4210-981:us-central1:nvoms-demo-db
```

If you already created the secret with the public IP, update it:

```bash
printf 'postgres://postgres:YOUR_PASSWORD@/nvoms?host=/cloudsql/project-993231db-ecaa-4210-981:us-central1:nvoms-demo-db' | \
  gcloud secrets versions add nvoms-database-url --data-file=-
```

Grant Cloud Build access to deploy Cloud Run and read secrets. In many projects the Cloud Build service account looks like:

```text
PROJECT_NUMBER@cloudbuild.gserviceaccount.com
```

It needs these roles for the demo pipeline:

- Cloud Run Admin
- Artifact Registry Writer
- Secret Manager Secret Accessor
- Cloud SQL Client
- Service Account User, if you pass `_RUNTIME_SERVICE_ACCOUNT`

## Run From Local Machine

From `technical-implementation/`:

```bash
gcloud builds submit \
  --config deployment/gcp/cloudbuild.demo.yaml \
  --substitutions _REGION=us-central1,_AR_REPOSITORY=nvoms-demo,_CLOUDSQL_INSTANCE=PROJECT_ID:REGION:INSTANCE_NAME,_LOAD_DEMO_DATA=true,_DEMO_RESET=true
```

## GitHub Trigger

Create a Cloud Build trigger connected to the GitHub repo and point it at:

```text
technical-implementation/deployment/gcp/cloudbuild.demo.yaml
```

Use these substitution defaults:

```text
_REGION=us-central1
_AR_REPOSITORY=nvoms-demo
_BACKEND_SERVICE=nvoms-api-demo
_FRONTEND_SERVICE=nvoms-web-demo
_MIGRATE_JOB=nvoms-migrate-demo
_SEED_JOB=nvoms-seed-demo
_LOAD_DEMO_DATA=true
_DEMO_RESET=true
_DEMO_NAMESPACE=quality-demo
_BACKEND_MIN_INSTANCES=1
_FRONTEND_MIN_INSTANCES=1
_DJANGO_SECRET_KEY_SECRET=nvoms-django-secret-key
_DATABASE_URL_SECRET=nvoms-database-url
_CLOUDSQL_INSTANCE=project-993231db-ecaa-4210-981:us-central1:nvoms-demo-db
```

## Notes

- `_DEMO_RESET=true` reloads the demo data on each pipeline run. Set it to `false` if you want to preserve demo edits between deployments.
- The frontend image is built after the backend service URL exists, so `NEXT_PUBLIC_API_BASE_URL` is baked as `https://api-service-url/api/v1`.
- The demo services default to one warm Cloud Run instance each to reduce cold-start delays. Set `_BACKEND_MIN_INSTANCES=0,_FRONTEND_MIN_INSTANCES=0` for lower cost when the demo is idle.
- The final pipeline step updates backend CORS to allow both Cloud Run URL formats for the deployed frontend.
- This is demo-oriented. For production, split migrations/seeding, disable public unauthenticated APIs where appropriate, add Cloud Armor/IAP, and run Celery workers with a real broker.

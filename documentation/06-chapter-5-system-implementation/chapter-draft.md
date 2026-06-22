# Chapter Five: System Implementation

This chapter describes the implemented National Vaccination and Outbreak Monitoring System (NVOMS) as it exists in the repository. The implementation is organized around a Django REST Framework backend, a Next.js frontend, shared demo/reference data, and a reserved machine-learning workspace. The current outbreak prediction capability is implemented as backend heuristic risk scoring rather than a trained standalone ML model.

## 5.1 Implementation Approach

The implemented system follows a modular monolith pattern. The backend is separated into Django apps for authentication, users, patients, vaccines, immunizations, surveillance, analytics, prediction, notifications, reporting, interoperability, geography, environmental observations, and offline synchronization. This keeps domain logic close to the database models and API views while still allowing each functional area to be tested independently.

The main implementation workspaces are:

- `technical-implementation/backend/`: Django project, Django apps, migrations, tests, management commands, API docs, and deployment files.
- `technical-implementation/frontend/web/`: Next.js 16, React 19, TypeScript, Tailwind CSS, service-layer API clients, protected workspaces, and Playwright demo scripts.
- `technical-implementation/data/`: HDX geography files and demo data used for local setup and presentation.
- `technical-implementation/ml/`: reserved folders for future training, inference, evaluation, feature engineering, and model artifacts.
- `technical-implementation/deployment/gcp/`: Cloud Run and Cloud Build deployment support for demo environments.

## 5.2 Backend Implementation

The backend is implemented with Django 4.2 LTS and Django REST Framework. Authentication uses JSON Web Tokens through `djangorestframework-simplejwt`, while custom middleware enforces role-based access rules for protected API prefixes. The backend stores development data in SQLite and supports PostgreSQL through `DATABASE_URL` for production-style deployments.

Major backend modules include:

- Authentication and sessions: login, refresh, logout, password reset, password change, and current-user profile endpoints.
- User and facility administration: role-aware user management, role assignment, account unlock, health facility management, and geography master data.
- Patient registry: caregiver and patient records, patient self-service, caregiver self-service, duplicate-sensitive registration workflows, and summary views.
- Vaccination workflow: vaccine and antigen catalogues, EPI schedule versions and rules, patient schedules, dose recording, disease schedule status, and schedule regeneration.
- Surveillance and outbreak monitoring: case reports, follow-up actions, public-health alerts, alert status transitions, and audit logging.
- Notifications: SMS message templates, queued SMS notifications, delivery attempts, manual notification creation, password-reset email delivery, and overdue vaccination alerts.
- Analytics and prediction: coverage summaries, defaulter clusters, reporting gaps, outbreak risk scores, and a risk-scoring run endpoint.
- Offline and interoperability support: device registration, sync batches, conflict resolution, DHIS2/FHIR-oriented endpoints, and integration logs.

## 5.3 Frontend Implementation

The frontend is implemented in Next.js with TypeScript. It uses a service layer under `src/services/` to call the Django API through `NEXT_PUBLIC_API_BASE_URL`, with a local default of `http://127.0.0.1:8000/api/v1`. Protected pages use stored JWT sessions, role-aware navigation, and `/auth/me` validation.

Implemented user-facing workspaces include:

- Login, password reset, and forced password-change flows.
- Patient registry, registration, patient detail, caregiver editing, and patient self-service views.
- Immunization schedule and dose-recording workspaces.
- Outbreak report list, outbreak creation, outbreak detail, public-health alerts, and public-health hub.
- Analytics dashboards for administrators, health workers, and public health officials.
- Notification delivery activity.
- Offline queue and interoperability/settings surfaces.

The frontend build, lint, and type-check commands are:

```bash
npm run lint
npm run typecheck
npm run build
```

## 5.4 API Contract

The checked OpenAPI contract is located at:

```text
technical-implementation/backend/api/openapi/openapi.yaml
```

It uses OpenAPI `3.0.3`, is titled `NVOMS API`, and is versioned as `1.0.0`. The current checked contract documents 64 path entries across 18 tagged areas. Redocly linting is configured in `technical-implementation/backend/api/redocly.yaml`; Django-style trailing slashes are allowed so the lint rules match the implemented API style.

Representative implemented API routes include:

- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `GET /api/v1/auth/me`
- `POST /api/v1/auth/change-password`
- `GET /api/v1/users/`
- `PUT /api/v1/users/{id}/roles`
- `GET /api/v1/facilities/`
- `GET /api/v1/geography/`
- `GET /api/v1/patients/`
- `POST /api/v1/patients/`
- `GET /api/v1/patients/{id}/schedule`
- `POST /api/v1/patients/{id}/doses`
- `GET /api/v1/outbreaks/`
- `POST /api/v1/outbreaks/`
- `GET /api/v1/alerts/`
- `POST /api/v1/alerts/{id}/status`
- `GET /api/v1/analytics/coverage/`
- `GET /api/v1/prediction/risk-scores/`
- `POST /api/v1/prediction/run/`
- `GET /api/v1/notifications/`
- `POST /api/v1/offline/sync/batches`

## 5.5 Prediction and ML Status

The implemented prediction feature is currently a heuristic risk-scoring service inside the Django backend. The `/api/v1/prediction/run/` endpoint computes outbreak risk scores from vaccination defaulter rates and recent surveillance reports, then stores results in `outbreak_risk_scores` with model version `heuristic-v1`.

The separate `technical-implementation/ml/` directory is prepared for future trained-model work, but it does not currently contain training scripts, inference code, notebooks, evaluation outputs, or serialized model artifacts. For this implementation stage, the documentation should describe the prediction component as heuristic decision support, not as a completed XGBoost/KNN machine-learning pipeline.

## 5.6 Demo Setup and Data

The one-command local demo setup is:

```bash
cd technical-implementation
./setup_demo_environment.sh
```

The setup script installs backend and frontend dependencies, applies Django migrations, creates demo accounts, imports HDX geography data, and loads demo data. The main demo accounts are:

- `admin@nvoms.local / password123`
- `hw@nvoms.local / password123`
- `pho@nvoms.local / password123`
- `patient@nvoms.local / password123`
- `caregiver@nvoms.local / password123`

## 5.7 Implementation Notes

The implementation is functional across backend tests and frontend static checks, but some areas remain future work. The OpenAPI contract is valid but still has metadata warnings. The ML workspace is a placeholder for future trained-model artifacts. Some demo data is date-sensitive and should be refreshed before final presentation if due-date behavior is part of the demonstration.

# API Contract Status

This note summarizes the current state of the API contract work for Chapter Five after synchronizing the repository with the finalized API documentation.

## Current Source of Truth

The active contract file is:

- `technical-implementation/backend/api/openapi/openapi.yaml`

This file reflects the resolved OpenAPI contract titled `NVOMS API`, version `1.0.0`, using OpenAPI `3.0.3`.

## Coverage Snapshot

The finalized contract currently documents:

- 18 tagged functional areas
- 64 path entries
- public, administrative, analytics, prediction, offline, notification, and reporting workflows in one resolved specification

Documented API areas:

- Authentication
- User Management
- Roles & Permissions
- Geography & Facilities
- Caregivers
- Patient Registry
- Vaccine Reference Data
- Immunization Workflow
- Surveillance & Follow-Up
- Outbreak Alerts
- Notifications
- Offline Synchronization
- Analytics & Risk Map
- Environmental Data
- Prediction & ML
- Reporting
- FHIR/interoperability routes implemented in Django but not yet fully represented in the checked contract
- Audit routes implemented in Django but not yet fully represented in the checked contract

Representative endpoints now include:

- `POST /api/v1/auth/login`
- `GET /api/v1/users/`
- `GET /api/v1/roles/`
- `GET /api/v1/geography/`
- `GET /api/v1/facilities/`
- `POST /api/v1/caregivers/`
- `POST /api/v1/patients/`
- `GET /api/v1/vaccines/`
- `POST /api/v1/patients/{id}/doses`
- `GET /api/v1/outbreaks/`
- `POST /api/v1/outbreaks/`
- `POST /api/v1/alerts/{id}/status`
- `POST /api/v1/offline/sync/batches`
- `GET /api/v1/analytics/coverage/`
- `POST /api/v1/prediction/run/`
- `GET /api/v1/prediction/risk-scores/`
- `GET /api/v1/notifications/`
- `PUT /api/v1/notifications/{id}/status/`

## Current Commands

Run the following from `technical-implementation/backend/api/`:

```bash
npm run openapi:lint
```

## Note on Removed Draft Files

The earlier split `paths/` and `components/` files, together with the bundled copy, have been removed from the repository. For current review and reporting, `openapi.yaml` should be treated as the authoritative API documentation.

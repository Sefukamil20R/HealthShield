# Chapter Six: System Evaluation

This chapter summarizes the current technical evaluation of the implemented NVOMS prototype. The evaluation focuses on build correctness, backend API behavior, frontend type safety, API contract validity, and integration risks discovered during the repository audit.

## 6.1 Evaluation Scope

The evaluated implementation includes:

- Django backend system checks, migrations, API tests, notification workflows, role-based access control, and prediction endpoints.
- Next.js frontend linting, TypeScript validation, and production build generation.
- OpenAPI contract linting with Redocly.
- Local demo setup assumptions, including migrations, geography import, demo accounts, and demo data.
- Documentation consistency between the report and implemented system.

## 6.2 Backend Evaluation

The backend passed Django's system check and the full backend test suite after correcting stale notification tests, password-reset delivery, overdue SMS reminder creation, and outbreak-route RBAC.

Validated backend commands:

```bash
cd technical-implementation/backend
source nvoms_env/bin/activate
python manage.py check
python manage.py test
```

Observed result:

- Django system check: passed with no issues.
- Backend tests: 42 tests passed.
- Local database migration state: updated by applying the pending `vaccines.0003_vaccinebatch_qty_on_hand` migration.

Important backend fixes verified by tests:

- `/api/v1/outbreaks/` is now protected for administrator, health worker, and public health official roles only.
- Password reset now sends email through Django's configured email backend.
- Manual SMS notification creation no longer fails when `scheduled_for` is omitted.
- Changing a vaccination schedule slot to overdue now queues a missed-appointment SMS notification.

## 6.3 Frontend Evaluation

The frontend passed static validation and production build checks.

Validated frontend commands:

```bash
cd technical-implementation/frontend/web
npm run lint
npm run typecheck
npm run build
```

Observed result:

- ESLint: passed.
- TypeScript: passed.
- Next.js production build: passed.

The password-change session flow was corrected so that, after a successful forced password update, the stored user session no longer keeps `mustChangePassword` set to true.

## 6.4 API Contract Evaluation

The checked OpenAPI contract is stored at:

```text
technical-implementation/backend/api/openapi/openapi.yaml
```

Validated command:

```bash
cd technical-implementation/backend/api
npm run openapi:lint
```

Observed result:

- Redocly validation: passed.
- Remaining issues: warnings remain for richer contract metadata, such as operation IDs, license metadata, and explicit 4XX response coverage.

The contract was updated to match implemented Django routes for users, facilities, outbreak reports, prediction risk scores, and prediction runs.

## 6.5 Integration Risks

The audit identified several remaining risks:

- The `ml/` directory is a placeholder. Prediction is currently heuristic backend risk scoring rather than a trained ML pipeline.
- Some demo data uses date-sensitive vaccination and alert values, so demo behavior should be refreshed before presentation.
- The OpenAPI contract is valid, but some implemented Django endpoints are still not fully represented.
- Frontend Playwright demos require a seeded backend and mutate data, so they are best treated as presentation/demo scripts rather than isolated CI tests.
- Local `.env` secrets should be replaced with strong values before any deployment.

## 6.6 Evaluation Summary

The current prototype is technically healthier after the stabilization pass. Backend tests, frontend lint/typecheck/build, Django system checks, and OpenAPI linting all pass. The main remaining evaluation gap is not basic correctness, but deeper end-to-end demo validation with seeded data and browser-driven flows.

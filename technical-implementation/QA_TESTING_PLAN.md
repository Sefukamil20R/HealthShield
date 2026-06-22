# NVOMS Browser QA Testing Plan

Date updated: 2026-05-29  
Status: Iterative browser QA plan, ready for execution  
Scope: Full NVOMS application QA across frontend, backend, ML integration, role access, data quality, and UX

## 1. Purpose

This document defines a detailed QA plan for the National Vaccination and Outbreak Monitoring System (NVOMS). It is designed for iterative execution: complete one QA part, log defects, fix them, rerun that part until clean, then move to the next part.

The plan covers:

- Full browser QA of the Next.js frontend.
- Backend/API integration behavior that the frontend depends on.
- Role-based access for Administrator, Health Worker, Public Health Official, Patient, and Caregiver.
- The new live ML prediction integration:
  - Frontend triggers Django.
  - Django creates a tracked `PredictionRun`.
  - Django builds a fresh backend data snapshot.
  - Django sends the snapshot to the ML FastAPI endpoint.
  - ML combines current backend data with historical model-output signal when available.
  - Django stores run-linked risk scores and prediction alerts.
  - Frontend displays only completed fresh-run results and labels previous results when a run fails.
- Non-functional QA: usability, responsiveness, accessibility, reliability, privacy, performance, and demo readiness.

## 2. Current Implementation Facts To Use During QA

### 2.1 Application Layout

- Backend: `technical-implementation/backend/`
- Frontend: `technical-implementation/frontend/web/`
- ML service: `technical-implementation/ml/`
- QA plan: `technical-implementation/QA_TESTING_PLAN.md`

### 2.2 Core Local URLs

| Service | URL |
|---|---|
| Frontend app | `http://127.0.0.1:3000` |
| Backend API | `http://127.0.0.1:8000/api/v1/` |
| Backend Swagger | `http://127.0.0.1:8000/api/docs/` |
| Backend ReDoc | `http://127.0.0.1:8000/api/redoc/` |
| ML FastAPI health | `http://127.0.0.1:8001/api/health` |

### 2.3 Demo Accounts

| Role | Email | Password | Main QA areas |
|---|---|---|---|
| Administrator | `admin@nvoms.local` | `password123` | Admin, users, roles, facilities, settings, reports, public health |
| Health Worker | `hw@nvoms.local` | `password123` | Patient registry, registration, immunization, surveillance, offline queue |
| Public Health Official | `pho@nvoms.local` | `password123` | Public Health Hub, prediction, surveillance review, reports |
| Patient | `patient@nvoms.local` | `password123` | Self-service card, QR, timeline, alerts |
| Caregiver | `caregiver@nvoms.local` | `password123` | Dependent self-service, QR, timeline, alerts |

### 2.4 New Prediction/ML Contract

The default prediction path must be live and non-stale:

```text
Frontend -> POST /api/v1/prediction/run/
Backend -> creates PredictionRun
Backend -> builds current DB snapshot
Backend -> POST /api/predict/outbreak-risk to ML service
ML -> returns predictions keyed by backend unit_id
Backend -> stores OutbreakRiskScore rows linked to prediction_run_id
Frontend -> polls run status and fetches scores by run_id
```

Important endpoints:

| Endpoint | Owner | Purpose |
|---|---|---|
| `POST /api/predict/outbreak-risk` | ML FastAPI | Live outbreak-risk prediction from backend snapshot |
| `POST /api/v1/prediction/run/` | Django | Start live prediction run |
| `GET /api/v1/prediction/runs/{run_id}/` | Django | Check prediction run status |
| `GET /api/v1/prediction/risk-scores/?run_id={run_id}` | Django | Fetch scores from one completed run |
| `GET /api/v1/prediction/model-status/` | Django | Check ML service availability |

QA must verify:

- `unit_id` is preserved from backend snapshot to ML response to stored score.
- Fresh live ML is the default source.
- CSV/file outputs are explicit demo/debug paths only.
- Failed ML runs do not overwrite the previous successful scores.
- Frontend does not present stale data as fresh.
- UI shows prediction status, generated time, model version, and previous-result warning when relevant.

### 2.5 Last Known Pre-QA Check Results

These checks were run after the fresh ML integration work and passed:

```bash
cd technical-implementation/frontend/web
npm run typecheck
npm run lint
npm run build

cd ../../backend
source nvoms_env/bin/activate
python manage.py test prediction
python manage.py makemigrations --check --dry-run prediction

cd ../ml
source .venv/bin/activate
python -m unittest discover -s tests
```

These passing checks are not a substitute for browser QA. They are the starting quality gate.

## 3. QA Environment Setup

### 3.1 One-Time Demo Setup

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation"
./setup_demo_environment.sh
```

### 3.2 Start ML Service

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/ml"
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --reload --host 127.0.0.1 --port 8001
```

Health check:

```bash
curl http://127.0.0.1:8001/api/health
```

Expected:

```json
{"status":"ok"}
```

### 3.3 Start Backend

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/backend"
source nvoms_env/bin/activate
python manage.py migrate
export CELERY_TASK_ALWAYS_EAGER=True
export ML_RISK_API_BASE_URL=http://127.0.0.1:8001
python manage.py runserver 127.0.0.1:8000
```

### 3.4 Start Frontend

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/frontend/web"
npm run dev -- --hostname 127.0.0.1 --port 3000
```

### 3.5 Static Quality Gate

Run before browser QA and after any major fix:

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/frontend/web"
npm run typecheck
npm run lint
npm run build
```

Backend and ML focused checks:

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/backend"
source nvoms_env/bin/activate
python manage.py test prediction
python manage.py test

cd "../ml"
source .venv/bin/activate
python -m unittest discover -s tests
```

## 4. Iterative QA Workflow

Each part below should be executed as its own mini-cycle:

1. Reset or confirm the test environment.
2. Run the part's automated checks if available.
3. Perform the browser checklist manually or with Playwright.
4. Record all defects with evidence.
5. Fix only defects from that part unless a blocker affects multiple parts.
6. Rerun the same part.
7. Mark the part accepted only when blocker/critical/high defects are resolved or explicitly accepted.

### Defect Record Template

```text
Defect ID:
QA Part:
Severity: Blocker | Critical | High | Medium | Low
Role/account:
Viewport:
URL:
Steps:
Expected:
Actual:
Evidence:
Likely area:
Retest result:
```

### Evidence To Capture

- Screenshot or video for every UI defect.
- Browser console errors.
- Network request URL/status/payload for API-linked defects.
- Backend server log excerpt for 4xx/5xx failures.
- Database object ID or API response ID when relevant.
- Playwright trace/video path for automated failures.

## 5. Severity Definitions

| Severity | Meaning | Examples |
|---|---|---|
| Blocker | Prevents QA or core app use | App cannot start, login impossible, backend migrations fail |
| Critical | Safety/security/data integrity risk | Wrong patient dose saved, PHI leaked to wrong role, stale ML score labeled fresh |
| High | Major workflow broken but workaround exists | Public Health Hub cannot run prediction, reports cannot generate |
| Medium | Important but not core-blocking | Filter incorrect, empty state missing, unclear error message |
| Low | Minor polish/documentation issue | Typo, spacing, non-blocking label mismatch |

## 6. Ten-Part Browser QA Campaign

## Part 1 - Environment, Build, And Smoke Readiness

Goal: prove the stack is healthy before deep browser QA.

### Automated Checks

| ID | Test | Expected |
|---|---|---|
| P1-001 | `npm run typecheck` | Pass |
| P1-002 | `npm run lint` | Pass |
| P1-003 | `npm run build` | Pass |
| P1-004 | `python manage.py check` | Pass |
| P1-005 | `python manage.py test prediction` | Pass |
| P1-006 | `python -m unittest discover -s tests` in ML workspace | Pass |
| P1-007 | `curl /api/health` on ML | `{"status":"ok"}` |
| P1-008 | Open frontend `/login` | Login page renders |
| P1-009 | Open backend `/api/docs/` | Swagger renders |

### Browser Checks

- Login page loads without console errors.
- Static assets load without 404s.
- Refresh on `/login` is clean.
- Direct open of `/` while logged out redirects to `/login`.
- Mobile viewport still shows usable login form.

### Acceptance

Part 1 passes when the app can start, render, and accept login attempts in a clean environment.

## Part 2 - Authentication, Session, And RBAC

Goal: prove users can access only what their role allows.

### Test Matrix

| ID | Role | Action | Expected |
|---|---|---|---|
| P2-001 | Admin | Login | Lands on dashboard with admin role |
| P2-002 | Health Worker | Login | Lands on dashboard with health worker role |
| P2-003 | Public Health Official | Login | Lands on dashboard with PHO role |
| P2-004 | Patient | Login | Lands on self-service-safe experience |
| P2-005 | Caregiver | Login | Lands on caregiver-safe experience |
| P2-006 | Any | Wrong password | Neutral invalid credentials error |
| P2-007 | Any | Logout | Session clears and `/login` loads |
| P2-008 | Any | Refresh after login | Session remains valid |
| P2-009 | Any | Expired/invalid token | Redirects safely to login |
| P2-010 | Logged out | Direct `/patients` | Redirects to login |
| P2-011 | Health Worker | Direct `/admin` | Blocked or redirected |
| P2-012 | Public Health Official | Direct `/patients/new` | Blocked or redirected |
| P2-013 | Patient | Direct `/reports` | Blocked or redirected |
| P2-014 | Caregiver | Direct unrelated patient page | Blocked, not leaked |
| P2-015 | Non-admin | Admin API direct call | 403 |

### UX Checks

- Error messages are understandable and do not reveal whether an email exists.
- Login button disables or prevents duplicate submit.
- Focus order works with keyboard.
- Password visibility toggle works if present.
- Header/sidebar reflect current role after login.

### Acceptance

Part 2 passes when every role has correct navigation and direct URL/API access is controlled.

## Part 3 - Admin, Settings, And Interoperability

Goal: verify administrator-only management and integration readiness screens.

### Admin Console

| ID | Test | Expected |
|---|---|---|
| P3-001 | Load `/admin` as admin | Users, roles, facilities/geography sections load |
| P3-002 | Search users | Matching results appear |
| P3-003 | Create valid user | User appears, validation clean |
| P3-004 | Create duplicate user | Error shown |
| P3-005 | Change user status | Status persists |
| P3-006 | Assign role | Role persists and affects next login |
| P3-007 | Create role | Role appears |
| P3-008 | Delete role in use | Blocked or warning shown |
| P3-009 | Create facility | Facility persists |
| P3-010 | Invalid facility form | Inline validation shown |

### Settings And Interoperability

| ID | Test | Expected |
|---|---|---|
| P3-011 | Load `/settings` as admin | System settings render |
| P3-012 | Load `/settings/interoperability` as admin | Integration page renders |
| P3-013 | DHIS2 dry-run action | Accepted or clear unavailable state |
| P3-014 | FHIR resource views | Valid read-only resource or clear unsupported state |
| P3-015 | Non-admin settings access | Blocked |
| P3-016 | Secrets display | No secret values exposed |

### Acceptance

Part 3 passes when admin workflows work and non-admin roles cannot reach admin-only surfaces.

## Part 4 - Patient Registry, Registration, And Caregiver Data

Goal: verify the patient identity and caregiver workflows.

### Registry

| ID | Test | Expected |
|---|---|---|
| P4-001 | Load `/patients` as health worker | Registry visible |
| P4-002 | Search by UID | Correct patient appears |
| P4-003 | Search by name | Correct patients appear |
| P4-004 | Search by caregiver phone | Correct patients appear |
| P4-005 | Empty search | Clear empty state |
| P4-006 | Filter by status/geography | Results update |
| P4-007 | Pagination | Stable and usable |
| P4-008 | Patient detail route | Identity, caregiver, facility, residence render |
| P4-009 | QR/UID display | Stable UID visible |
| P4-010 | Edit caregiver contact | Change persists |

### Registration

| ID | Test | Expected |
|---|---|---|
| P4-011 | Open `/patients/new` | Wizard loads |
| P4-012 | Submit empty step | Required errors shown |
| P4-013 | Future DOB | Blocked |
| P4-014 | Invalid phone | Blocked |
| P4-015 | Missing facility/geography | Blocked |
| P4-016 | Complete valid registration | Patient created with UID |
| P4-017 | Duplicate review step | Visible before final submit |
| P4-018 | Backend failure during submit | Data preserved and error shown |
| P4-019 | Public health official tries registration | Blocked |

### Acceptance

Part 4 passes when patient and caregiver data can be created, found, edited where allowed, and protected by role.

## Part 5 - Immunization, Schedule, And Clinical Safety

Goal: verify dose recording cannot create unsafe or inconsistent clinical data.

### Schedule And Dose Recording

| ID | Test | Expected |
|---|---|---|
| P5-001 | Load `/immunizations` as health worker | Work queue visible |
| P5-002 | Select patient | Schedule and patient context visible |
| P5-003 | Submit dose without required fields | Validation shown |
| P5-004 | Select due schedule slot | Dose form enables |
| P5-005 | Select valid batch/date/route/site | Confirmation available |
| P5-006 | Confirm dose | Dose saved and schedule updates |
| P5-007 | Double-click confirm | Only one dose created |
| P5-008 | Expired batch | Blocked |
| P5-009 | Future date | Blocked unless explicitly supported |
| P5-010 | Invalid/missing batch | Blocked |
| P5-011 | Patient detail after dose | History and next due state update |
| P5-012 | Public health official creates dose via API | 403 |

### Clinical Safety Charters

- Try to record a dose for the wrong patient after navigating back/forward.
- Try to submit stale form after schedule changed.
- Try to record a dose while offline.
- Try to reuse a local/offline record ID.
- Verify status labels are not misleading: due soon, overdue, defaulter, zero-dose.

### Acceptance

Part 5 passes when dose recording is safe, idempotent, and accurately reflected in patient history.

## Part 6 - Surveillance, Outbreak Reports, Alerts, And Notifications

Goal: verify case reporting, outbreak review, and notification workflows.

### Surveillance And Outbreaks

| ID | Test | Expected |
|---|---|---|
| P6-001 | Load `/outbreaks` as health worker | Queue visible |
| P6-002 | Load `/outbreaks` as PHO | Review view visible, forbidden mutations hidden |
| P6-003 | Create symptom/VPD report | Report saved |
| P6-004 | Create AEFI report | Report saved |
| P6-005 | Missing patient/onset date | Validation shown |
| P6-006 | Future onset date | Blocked if unsupported |
| P6-007 | Open report detail | Symptoms/status/follow-ups visible |
| P6-008 | Add follow-up as allowed role | Timeline updates |
| P6-009 | Forbidden role mutation | UI hidden and API 403 |

### Notifications

| ID | Test | Expected |
|---|---|---|
| P6-010 | Load `/notifications` | Feed visible |
| P6-011 | Empty feed | Clean empty state |
| P6-012 | Filter notifications | Feed updates |
| P6-013 | Click notification action | Navigates to related workflow |
| P6-014 | Mark read/status update | Persists |
| P6-015 | Trigger reminder/missed appointment task | SMS log/notification appears |
| P6-016 | Gateway failure simulation | Failed or retry state visible |

### Acceptance

Part 6 passes when surveillance reports and notifications are usable, permissioned, and auditable.

## Part 7 - Public Health Hub And Live ML Prediction Freshness

Goal: verify the public-health decision workflow and the new non-stale live ML integration.

### Public Health Dashboard

| ID | Test | Expected |
|---|---|---|
| P7-001 | Load `/public-health` as PHO | Outbreak Risk layer visible |
| P7-002 | Load `/public-health` as admin | Visible |
| P7-003 | Load `/public-health` as health worker | Blocked or redirected |
| P7-004 | Risk metrics load | High-risk, silent districts, alerts, scope visible |
| P7-005 | Filter by disease | Results update |
| P7-006 | Filter by geography | Results update |
| P7-007 | Reset filters | National/default view restored |
| P7-008 | Risk board cards | Score, disease, unit, date visible |
| P7-009 | Silent districts | Framed as reporting gap/unknown, not safe |
| P7-010 | Missed Doses layer | Cluster worklist visible |

### Live ML Prediction

| ID | Test | Expected |
|---|---|---|
| P7-011 | Click `Run prediction` with ML online | Button changes to running state |
| P7-012 | Prediction run starts | `Prediction freshness` shows queued/running/completed status |
| P7-013 | Completed run | Generated time and model version shown |
| P7-014 | Risk scores refresh | Frontend fetches scores for completed `run_id` |
| P7-015 | Unit ID preservation | Stored score has `prediction_run_id` and same backend unit |
| P7-016 | Historical + current signal | Factors/data-quality notes mention historical signal when matched |
| P7-017 | ML service stopped | Run fails clearly |
| P7-018 | Failed ML run | Previous scores remain visible and are labeled as previous |
| P7-019 | Repeated run | New run metadata replaces old; stale score not labeled fresh |
| P7-020 | Direct `source=files` run only by explicit request/API | Demo file path is not default browser behavior |

### Backend/API Checks For This Part

```bash
curl http://127.0.0.1:8001/api/health
```

Run authenticated checks as PHO:

```text
POST /api/v1/prediction/run/
GET  /api/v1/prediction/runs/{run_id}/
GET  /api/v1/prediction/risk-scores/?run_id={run_id}
GET  /api/v1/prediction/model-status/
```

### Acceptance

Part 7 passes only when the frontend cannot confuse old/stale scores with a completed fresh live ML run.

## Part 8 - Reports, Offline Queue, And Sync Reliability

Goal: verify long-running/reporting and low-connectivity workflows.

### Reports

| ID | Test | Expected |
|---|---|---|
| P8-001 | Load `/reports` as admin | Report page visible |
| P8-002 | Load `/reports` as PHO | Report page visible |
| P8-003 | Health worker/patient/caregiver access | Blocked unless intentionally allowed |
| P8-004 | Generate coverage report | Job accepted |
| P8-005 | Generate defaulter report | Job accepted |
| P8-006 | Generate AEFI/VPD report | Job accepted |
| P8-007 | Invalid filters | Validation shown |
| P8-008 | Completed download | File or signed URI available |
| P8-009 | Failed job | Error visible |
| P8-010 | Refresh page | Job state remains understandable |

### Offline Queue

| ID | Test | Expected |
|---|---|---|
| P8-011 | Load `/offline-queue` as health worker | Device/sync panels visible |
| P8-012 | Register browser device | Device appears |
| P8-013 | Disable device | Status updates |
| P8-014 | Browser offline event | UI shows offline state |
| P8-015 | Restore online | Sync actions return |
| P8-016 | Valid sync batch | Accepted |
| P8-017 | Duplicate local record ID | Conflict/idempotent behavior |
| P8-018 | Invalid sync item | Failed item with reason |
| P8-019 | Resolve conflict | Status changes |
| P8-020 | Non-health-worker access | Blocked where required |

### Acceptance

Part 8 passes when report and offline flows are resilient, transparent, and role-safe.

## Part 9 - Self-Service, Responsive UX, And Accessibility

Goal: verify patient/caregiver-facing UX and device usability.

### Self-Service

| ID | Test | Expected |
|---|---|---|
| P9-001 | Patient opens `/self-service` | Vaccination card visible |
| P9-002 | Patient opens `/self-service/qr` | QR/UID visible |
| P9-003 | Patient opens `/self-service/timeline` | Timeline visible |
| P9-004 | Patient opens `/self-service/alerts` | Alerts visible |
| P9-005 | Caregiver opens self-service | Dependent context visible |
| P9-006 | Caregiver switches dependent | Timeline/alerts update |
| P9-007 | Caregiver tries unrelated patient | Blocked |
| P9-008 | Staff tries patient-only path | Blocked unless intentionally supported |

### Responsive Viewports

Test these viewports:

| Viewport | Size |
|---|---|
| Desktop | 1600x900 |
| Laptop | 1366x768 |
| Tablet | 768x1024 |
| Mobile | 390x844 |

For each:

- Login form fits.
- Sidebar/header remains usable.
- Tables do not overflow incoherently.
- Buttons do not clip text.
- Modals fit and scroll.
- Public Health Hub cards and filters remain readable.
- Patient/caregiver pages are simple and legible.

### Accessibility Smoke Checks

- Keyboard-only login.
- Keyboard navigation through sidebar and major forms.
- Visible focus states.
- Inputs have labels.
- Buttons have clear accessible names.
- Error messages are associated with fields where possible.
- Color-only risk/status indication is avoided.
- Modal/dialog focus behavior is sane.

### Acceptance

Part 9 passes when the app is usable for patient/caregiver scenarios and does not break on common viewport sizes.

## Part 10 - End-To-End Regression, Evidence, And Demo Readiness

Goal: run the full browser suite and produce a clean evidence package.

### Existing Playwright Demo Commands

```bash
cd "/Users/tikursew/Documents/Final Year/technical-implementation/frontend/web"
npm run demo:auth
npm run demo:patients
npm run demo:patient-detail
npm run demo:registration
npm run demo:immunizations
npm run demo:case-reports
npm run demo:public-health
npm run demo:self-service
npm run demo:caregiver
```

Full suite:

```bash
npm run demo
```

Publish videos:

```bash
npm run demo:publish-videos
```

### Evidence Locations

| Evidence | Path |
|---|---|
| Raw videos | `technical-implementation/frontend/web/test-results/` |
| HTML report | `technical-implementation/frontend/web/playwright-report/` |
| Published demo videos | `technical-implementation/frontend/web/demo-videos/` |
| Failure traces | Per-test folders under `test-results/` |

### Demo Readiness Guardrails

- Do not claim prediction is fresh unless `Prediction freshness` shows completed run metadata.
- Do not claim polio output is confirmed polio outbreak prediction; it is AFP surveillance/preparedness risk.
- Do not show PHI in final demo screenshots unless intentionally allowed.
- Reset seeded data if repeated test runs mutate the demo state.
- Confirm all role credentials still work before recording final videos.

### Acceptance

Part 10 passes when all previous accepted parts remain accepted, Playwright demos run or documented blockers exist, and the evidence package is ready for review.

## 7. Detailed Step-By-Step QA Execution Packets

Each QA part below should be treated as a complete test packet. Do not mark a part complete just because the page opens. A part is complete only when setup, positive paths, negative paths, role checks, error states, responsive checks, and evidence capture are done.

### Part 1 Detailed Test Packet - Environment, Build, And Smoke Readiness

Objective: prove that the application stack is bootable, buildable, and ready for browser QA.

Preconditions:

- Current branch is known.
- Local changes are preserved.
- Backend virtual environment exists or can be created.
- Frontend dependencies are installed.
- ML virtual environment exists or can be created.

Step-by-step procedure:

1. Record the current git branch and commit.
2. Run `git status --short` and note unrelated dirty files before QA starts.
3. From `technical-implementation/backend`, activate `nvoms_env`.
4. Run `python manage.py check`.
5. Run `python manage.py migrate`.
6. Run `python setup_test_accounts.py`.
7. Run `python manage.py test prediction`.
8. If time allows, run `python manage.py test`.
9. From `technical-implementation/ml`, activate `.venv`.
10. Run `pip install -r requirements.txt`.
11. Run `python -m unittest discover -s tests`.
12. Start ML service on `127.0.0.1:8001`.
13. Verify `GET /api/health` returns `{"status":"ok"}`.
14. Start backend on `127.0.0.1:8000`.
15. Open `http://127.0.0.1:8000/api/docs/`.
16. Verify Swagger renders without server errors.
17. From `technical-implementation/frontend/web`, run `npm run typecheck`.
18. Run `npm run lint`.
19. Run `npm run build`.
20. Start frontend on `127.0.0.1:3000`.
21. Open `/login` in browser.
22. Refresh `/login`.
23. Open `/` while logged out and verify redirect to `/login`.
24. Open browser console and confirm no blocking runtime errors appear.
25. Switch to mobile viewport and confirm login form remains usable.

Expected result:

- All static checks pass.
- Backend, ML, and frontend all run at the expected ports.
- `/login` renders.
- Logged-out protected access redirects safely.
- No blocking console errors appear.

Evidence:

- Terminal output for all commands.
- Screenshot of `/login`.
- Screenshot of Swagger or ReDoc.
- Screenshot or text output of ML health response.
- Defect entries for every failed command or startup issue.

Stop/fix criteria:

- Stop if migrations fail, login page cannot render, or ML/backend cannot start.
- Fix blocker startup issues before any later QA part.

### Part 2 Detailed Test Packet - Authentication, Session, And RBAC

Objective: prove that authentication works and roles cannot access unauthorized frontend routes or backend APIs.

Preconditions:

- Part 1 passed.
- Demo accounts exist.
- Backend and frontend are running.

Step-by-step procedure:

1. Open a clean browser session.
2. Visit `/patients` while logged out.
3. Confirm redirect to `/login`.
4. Login as admin.
5. Verify dashboard loads and the role indicator says `ADMIN`.
6. Verify admin-only navigation is visible.
7. Logout.
8. Login as health worker.
9. Verify dashboard loads and the role indicator says `HEALTH_WORKER`.
10. Verify patient/immunization/outbreak work areas are visible.
11. Try direct URL `/admin`.
12. Confirm access is blocked or redirected without rendering admin data.
13. Logout.
14. Login as public health official.
15. Verify public health/reporting navigation is visible.
16. Try direct URL `/patients/new`.
17. Confirm access is blocked.
18. Logout.
19. Login as patient.
20. Verify self-service experience is visible.
21. Try `/reports`, `/admin`, and `/public-health`.
22. Confirm staff pages are blocked.
23. Logout.
24. Login as caregiver.
25. Verify caregiver self-service context appears.
26. Try an unrelated patient detail URL if a known ID is available.
27. Confirm no unrelated patient data is shown.
28. Test invalid password for a real demo account.
29. Confirm the error message is neutral and does not leak account state.
30. Refresh the page after successful login.
31. Confirm session rehydrates and user stays logged in.
32. Clear local storage/session storage.
33. Refresh a protected route.
34. Confirm safe redirect to `/login`.
35. Use backend API client or browser network panel to call an admin endpoint with a non-admin token.
36. Confirm backend returns 403.

Expected result:

- Every role can log in and out.
- Role-specific navigation is correct.
- Direct URL access does not bypass route guards.
- Backend permissions match frontend route guards.
- Invalid login and expired/cleared session states are safe.

Evidence:

- Screenshot after login for each role.
- Screenshot for at least one blocked route per non-admin role.
- Network evidence for one 403 API response.
- Console evidence if any route crashes.

Stop/fix criteria:

- Stop if any non-admin can view admin data.
- Stop if patient/caregiver can view unrelated patient or staff data.
- Stop if all users cannot log in.

### Part 3 Detailed Test Packet - Admin, Settings, And Interoperability

Objective: verify administrator management workflows and settings/interoperability screens without exposing secrets.

Preconditions:

- Admin login works.
- Demo data loaded.
- Backend APIs are available.

Step-by-step procedure:

1. Login as admin.
2. Open `/admin`.
3. Confirm user, role, facility, geography, and audit sections render.
4. Search users by email.
5. Search users by role.
6. Search users by a string that should return no results.
7. Confirm empty state is clear.
8. Create a new test user with valid fields.
9. Confirm success toast/message appears.
10. Refresh and confirm the user persists.
11. Attempt to create a duplicate user using the same email.
12. Confirm validation error appears and no duplicate row is created.
13. Change the test user's status.
14. Confirm status persists after refresh.
15. Change the test user's role.
16. Confirm the role persists and is visible.
17. Create a new role if UI supports it.
18. Attempt to delete a role assigned to users.
19. Confirm deletion is blocked or clearly warned.
20. Create a valid facility with required geography.
21. Confirm facility appears after refresh.
22. Submit invalid facility form with missing required fields.
23. Confirm inline validation appears.
24. Open `/settings`.
25. Confirm system/API status cards render.
26. Open `/settings/interoperability`.
27. Confirm DHIS2/FHIR status sections render.
28. Trigger a DHIS2 dry-run if the UI exposes it.
29. Confirm success or clear unavailable/error state.
30. Inspect the page for exposed secrets, tokens, raw passwords, or full credentials.
31. Login as health worker and attempt `/admin`, `/settings`, and `/settings/interoperability`.
32. Confirm access is blocked.

Expected result:

- Admin can manage users/facilities according to implemented UI.
- Invalid input is blocked.
- Non-admin users cannot access admin pages.
- Integration settings never reveal secrets.

Evidence:

- Screenshots of admin dashboard, validation error, settings, and interoperability page.
- Network evidence for create/update calls.
- Defect log for missing or misleading admin capabilities.

Stop/fix criteria:

- Stop if secrets are visible.
- Stop if non-admin roles can access admin data.
- Stop if user creation creates inconsistent role/status data.

### Part 4 Detailed Test Packet - Patient Registry, Registration, And Caregiver Data

Objective: verify patient identity, caregiver linkage, patient creation, and protected access.

Preconditions:

- Health worker login works.
- Patient demo data exists.
- Geography/facility data exists.

Step-by-step procedure:

1. Login as health worker.
2. Open `/patients`.
3. Confirm registry table/list renders.
4. Search by a known patient UID.
5. Confirm one or more matching records appear.
6. Search by patient name.
7. Confirm expected records appear.
8. Search by caregiver phone if available.
9. Confirm matching records appear.
10. Search a nonsense string.
11. Confirm empty state is clear and not a broken table.
12. Apply status filter if available.
13. Confirm results update and selected filter remains visible.
14. Apply geography/facility filter if available.
15. Confirm results update.
16. Test pagination next/previous.
17. Confirm row ordering remains stable.
18. Open a patient detail page.
19. Confirm UID, name, DOB, sex, caregiver, facility, residence, and status sections render.
20. Confirm QR/UID area renders.
21. Confirm schedule/history sections render or show clean empty states.
22. Edit caregiver contact if supported.
23. Refresh and confirm the edited value persists.
24. Open `/patients/new`.
25. Submit the first step empty.
26. Confirm required field errors.
27. Enter future DOB.
28. Confirm validation blocks progression.
29. Enter invalid caregiver phone.
30. Confirm validation blocks progression.
31. Omit required geography/facility.
32. Confirm validation blocks progression.
33. Complete valid patient and caregiver fields.
34. Confirm duplicate-review step appears before final submit.
35. Submit valid registration.
36. Confirm patient UID is created.
37. Confirm newly created patient is searchable in registry.
38. Confirm patient detail opens.
39. Login as public health official and try `/patients/new`.
40. Confirm blocked.

Expected result:

- Registry search/filter/detail works.
- Registration validates required identity/caregiver/geography data.
- New patients get stable UIDs.
- Caregiver data persists.
- Public health and self-service roles cannot mutate registry data.

Evidence:

- Screenshot of registry loaded with data.
- Screenshot of empty state.
- Screenshot of validation errors.
- Screenshot of created patient success state.
- API response or network status for create/edit calls.

Stop/fix criteria:

- Stop if created patients lack UID.
- Stop if registry exposes patient data to unauthorized roles.
- Stop if registration allows impossible DOB or required data omissions.

### Part 5 Detailed Test Packet - Immunization, Schedule, And Clinical Safety

Objective: prove vaccine dose workflows protect patient safety and maintain consistent schedules.

Preconditions:

- Health worker login works.
- At least one patient has due/overdue schedule slots.
- Vaccine definitions and batches exist.

Step-by-step procedure:

1. Login as health worker.
2. Open `/immunizations`.
3. Confirm work queue renders with due/overdue patients or a clear empty state.
4. Select a patient from the queue.
5. Confirm patient context displays UID/name/status.
6. Confirm schedule slots display vaccine, due date, and status.
7. Try to submit a dose without selecting a schedule/vaccine.
8. Confirm validation error.
9. Select a due schedule slot.
10. Confirm form fields become enabled.
11. Submit without batch.
12. Confirm batch validation error.
13. Submit without route/site/date if required.
14. Confirm validation errors.
15. Select a valid batch.
16. Enter/select valid administration date.
17. Select route and site.
18. Submit and confirm a confirmation modal or final confirmation action appears.
19. Double-click the final submit/confirm action.
20. Confirm only one dose is created.
21. Refresh patient detail/history.
22. Confirm dose appears once.
23. Confirm schedule slot status changed appropriately.
24. Try to use an expired or invalid batch if seeded data supports it.
25. Confirm submission is blocked.
26. Try a future administration date.
27. Confirm blocked unless explicitly allowed by backend requirements.
28. Navigate away and back to ensure stale patient context is not reused incorrectly.
29. Attempt dose creation as public health official through UI and direct API.
30. Confirm blocked.
31. Toggle browser offline or stop backend during submission.
32. Confirm UI either queues safely or blocks with clear messaging.

Expected result:

- Dose creation requires correct patient, slot, batch, route/site/date, and confirmation.
- Duplicate submissions are prevented.
- Patient history and schedule update after a successful dose.
- Unsafe batches/dates are blocked.
- Unauthorized roles cannot create doses.

Evidence:

- Screenshot before dose.
- Screenshot of validation errors.
- Screenshot after dose history update.
- Network evidence showing only one successful dose creation.
- Defect evidence for any unsafe clinical behavior.

Stop/fix criteria:

- Stop immediately if wrong patient context can be used.
- Stop if expired batch or duplicate dose is accepted.
- Stop if unauthorized roles can mutate immunization records.

### Part 6 Detailed Test Packet - Surveillance, Outbreak Reports, Alerts, And Notifications

Objective: verify surveillance reporting, outbreak review, follow-up, and notification behavior.

Preconditions:

- Health worker and PHO logins work.
- Patient data exists.
- Notification and surveillance APIs are available.

Step-by-step procedure:

1. Login as health worker.
2. Open `/outbreaks`.
3. Confirm case report queue loads.
4. Open `/outbreaks/new`.
5. Attempt submit with missing patient.
6. Confirm validation error.
7. Attempt submit with missing onset date.
8. Confirm validation error.
9. Attempt future onset date.
10. Confirm blocked if unsupported.
11. Create a valid symptom/VPD-like report.
12. Confirm success message and report appears in queue.
13. Create a valid AEFI report if UI supports it.
14. Confirm saved report includes vaccine/dose context where applicable.
15. Open report detail.
16. Confirm patient, symptoms, severity, status, and notes render.
17. Add follow-up action if allowed.
18. Confirm timeline or follow-up list updates.
19. Logout and login as PHO.
20. Open `/outbreaks`.
21. Confirm read/review view loads.
22. Confirm forbidden health-worker-only mutation controls are hidden.
23. Attempt a forbidden mutation by direct API if practical.
24. Confirm 403.
25. Open `/notifications`.
26. Confirm notification feed renders.
27. Test empty state or filters.
28. Click a notification action.
29. Confirm navigation target is relevant.
30. Mark notification read/status if supported.
31. Confirm state persists after refresh.
32. Trigger or inspect due/missed appointment notification state if seeded.
33. Confirm failure/retry states are visible when present.

Expected result:

- Surveillance report creation validates required clinical fields.
- Reports are reviewable by authorized roles.
- Follow-up actions persist.
- Notifications are navigable and status-aware.
- Unauthorized roles cannot mutate restricted reports.

Evidence:

- Screenshot of report form errors.
- Screenshot of created report/detail.
- Screenshot of PHO read-only/review view.
- Screenshot of notification feed.
- Network evidence for create/update/403 calls.

Stop/fix criteria:

- Stop if surveillance report creation stores incomplete required data.
- Stop if PHO or patient/caregiver can perform unauthorized mutations.
- Stop if notification links expose unrelated patient data.

### Part 7 Detailed Test Packet - Public Health Hub And Live ML Prediction Freshness

Objective: prove public-health analytics and live ML prediction work without stale-data confusion.

Preconditions:

- ML service is running on `127.0.0.1:8001`.
- Backend has `ML_RISK_API_BASE_URL=http://127.0.0.1:8001`.
- Public health official login works.
- At least some geography/patient/surveillance data exists.

Step-by-step procedure:

1. Login as PHO.
2. Open `/public-health`.
3. Confirm `Outbreak Risk` heading renders.
4. Confirm high-risk, silent district, confirmed alert, and monitoring scope cards render.
5. Confirm `Prediction freshness` section renders.
6. Confirm default message does not claim a fresh run unless a completed run exists.
7. Apply disease filter `measles`.
8. Confirm risk board updates or clean empty state appears.
9. Reset filters.
10. Apply geography filter if options exist.
11. Confirm selected geography appears in monitoring scope.
12. Switch to Missed Doses layer.
13. Confirm cluster worklist renders.
14. Return to Outbreak Risk layer.
15. Click `Run prediction`.
16. Confirm button changes to `Running live ML...` or equivalent running state.
17. Confirm refresh button is disabled during active run.
18. Confirm `Prediction freshness` changes to queued/running/completed.
19. Wait for run completion.
20. Confirm generated timestamp appears.
21. Confirm model version appears.
22. Confirm risk board reloads after completion.
23. Confirm risk board text says results are filtered to latest completed live run.
24. Inspect network request for `POST /api/v1/prediction/run/`.
25. Confirm response includes `run_id`.
26. Inspect network request for `GET /api/v1/prediction/runs/{run_id}/`.
27. Confirm completed status.
28. Inspect network request for `GET /api/v1/prediction/risk-scores/?run_id={run_id}`.
29. Confirm scores are fetched for the completed run.
30. Use backend API or admin/database if needed to confirm stored `prediction_run_id`.
31. Stop ML service.
32. Click `Run prediction` again.
33. Confirm run fails clearly.
34. Confirm previous results remain visible.
35. Confirm UI labels previous results as previous or not fresh.
36. Restart ML service.
37. Run prediction again.
38. Confirm new run metadata replaces failed run state after completion.
39. Verify direct `source=files` is not used by browser default behavior.
40. Login as health worker and attempt `/public-health`.
41. Confirm blocked or redirected.

Expected result:

- Public Health Hub displays analytics cleanly.
- Live ML run is the default prediction path.
- Completed run has status, generated time, model version, and fresh score fetch by `run_id`.
- Failed ML run does not overwrite previous scores.
- UI never labels stale/previous scores as fresh.
- Unauthorized users cannot access PHO workflow.

Evidence:

- Screenshot before prediction.
- Screenshot while running.
- Screenshot after completed prediction with generated time/model version.
- Screenshot after ML failure showing previous-result warning.
- Network evidence for run start, run status, and score fetch by `run_id`.
- Backend log/API evidence for failed run.

Stop/fix criteria:

- Stop if stale scores are labeled fresh.
- Stop if failed ML run clears or overwrites prior successful results.
- Stop if frontend does not poll run status or does not fetch by `run_id`.
- Stop if `unit_id` linkage is broken.

### Part 8 Detailed Test Packet - Reports, Offline Queue, And Sync Reliability

Objective: verify reporting and offline/sync workflows under normal and failure conditions.

Preconditions:

- Admin, PHO, and health worker logins work.
- Report APIs and offline APIs are available.
- Demo data includes reportable records.

Step-by-step procedure:

1. Login as admin.
2. Open `/reports`.
3. Confirm report page renders.
4. Generate coverage report with valid filters.
5. Confirm queued/processing/completed state appears.
6. Refresh reports page.
7. Confirm job state is still understandable.
8. Generate defaulter report.
9. Confirm filters are applied.
10. Generate AEFI/VPD report if UI supports it.
11. Submit invalid report filters.
12. Confirm inline validation.
13. Test completed report download.
14. Confirm file, URI, or clear metadata response is shown.
15. Login as PHO.
16. Confirm allowed report actions still work.
17. Login as health worker.
18. Confirm report access is blocked unless intentionally allowed.
19. Login as health worker and open `/offline-queue`.
20. Confirm device/sync panels render.
21. Register the browser/device.
22. Confirm device appears.
23. Disable device.
24. Confirm status updates.
25. Simulate browser offline.
26. Confirm offline indicator and disabled network actions.
27. Restore online.
28. Confirm sync actions become available.
29. Submit or inspect valid sync batch behavior.
30. Test duplicate local record ID if possible.
31. Confirm conflict or idempotent behavior.
32. Submit invalid sync item if API-level test is easier.
33. Confirm failed item reason is clear.
34. Attempt offline queue as patient/caregiver.
35. Confirm blocked.

Expected result:

- Report jobs are transparent and recoverable after refresh.
- Invalid report filters are blocked.
- Downloads or file metadata are clear and not misleading.
- Offline device/sync states are understandable.
- Sync conflicts/errors are visible and actionable.
- Unauthorized roles are blocked.

Evidence:

- Screenshot of report job lifecycle.
- Screenshot of report validation error.
- Screenshot of offline queue online/offline states.
- Network evidence for report and sync calls.

Stop/fix criteria:

- Stop if reports silently fail or show completed without retrievable output.
- Stop if offline sync accepts invalid data without marking failure.
- Stop if unauthorized roles can access sync/report data.

### Part 9 Detailed Test Packet - Self-Service, Responsive UX, And Accessibility

Objective: verify patient/caregiver experience and cross-device usability.

Preconditions:

- Patient and caregiver accounts have linked data.
- Frontend and backend are running.

Step-by-step procedure:

1. Login as patient on desktop viewport.
2. Open `/self-service`.
3. Confirm vaccination card renders.
4. Open `/self-service/qr`.
5. Confirm QR or UID fallback renders.
6. Open `/self-service/timeline`.
7. Confirm timeline renders with clean empty states where needed.
8. Open `/self-service/alerts`.
9. Confirm alerts render.
10. Try staff route `/patients`.
11. Confirm blocked.
12. Logout.
13. Login as caregiver.
14. Open `/self-service`.
15. Confirm dependent context appears.
16. Switch dependent if multiple exist.
17. Confirm timeline/alerts update to selected dependent.
18. Try unrelated patient/staff route.
19. Confirm blocked.
20. Set viewport to 1600x900.
21. Check login, dashboard, registry, public health, self-service.
22. Set viewport to 1366x768.
23. Repeat key page scan.
24. Set viewport to 768x1024.
25. Repeat key page scan.
26. Set viewport to 390x844.
27. Repeat key page scan.
28. For each viewport, inspect for clipped text, overlapping buttons, unusable tables, hidden form actions, and broken modals.
29. Navigate login and one form using keyboard only.
30. Confirm visible focus states.
31. Confirm inputs have labels.
32. Confirm buttons have understandable accessible names.
33. Confirm status/risk meaning is not communicated only by color.
34. Confirm error messages are visible and readable.

Expected result:

- Patient/caregiver self-service is clear and restricted.
- No unrelated data is exposed.
- Common viewport sizes are usable.
- Keyboard and accessibility smoke checks pass.

Evidence:

- Screenshots at each viewport for key pages.
- Screenshot of self-service patient/caregiver page.
- Accessibility defect notes with selector/page.

Stop/fix criteria:

- Stop if patient/caregiver can access staff data.
- Stop if mobile viewport blocks core self-service actions.
- Stop if keyboard users cannot log in or navigate core forms.

### Part 10 Detailed Test Packet - End-To-End Regression, Evidence, And Demo Readiness

Objective: run final regression and collect evidence for review/demo.

Preconditions:

- Parts 1-9 have passed or have accepted residual risks.
- Database is reset or known-good after mutating tests.
- Services are running.

Step-by-step procedure:

1. Record current commit/branch and known residual defects.
2. Reset/reseed demo data if previous parts mutated it heavily.
3. Run `npm run typecheck`.
4. Run `npm run lint`.
5. Run `npm run build`.
6. Run backend focused tests.
7. Run ML tests.
8. Run `npm run demo:auth`.
9. Run `npm run demo:patients`.
10. Run `npm run demo:patient-detail`.
11. Run `npm run demo:registration`.
12. Run `npm run demo:immunizations`.
13. Run `npm run demo:case-reports`.
14. Run `npm run demo:public-health`.
15. Run `npm run demo:self-service`.
16. Run `npm run demo:caregiver`.
17. Run full `npm run demo` if individual suites are clean.
18. Run `npm run demo:publish-videos`.
19. Open Playwright HTML report.
20. Record pass/fail status.
21. Review videos for misleading claims, stale ML labels, PHI exposure, visual overlap, and broken loading states.
22. Create final defect summary.
23. Create final accepted-risk summary.
24. Create final demo-readiness recommendation.

Expected result:

- All key demos pass or have documented blockers.
- Evidence is easy to review.
- Final demo does not overclaim ML behavior.
- Fresh prediction flow is visible and accurate.

Evidence:

- Playwright report path.
- Published video paths.
- Static-check terminal output.
- Backend/ML test output.
- Final defect summary.

Stop/fix criteria:

- Stop final demo readiness if auth, patient registration, dose recording, public health ML freshness, or self-service is broken.
- Stop if videos show PHI leakage or misleading stale prediction claims.

## 8. Recommended Efficient QA Strategy

Use a **risk-first, part-by-part loop**:

1. Run Part 1 once to prove the stack is healthy.
2. Run Parts 2, 5, and 7 early because they protect the highest-risk areas:
   - access control,
   - clinical dose safety,
   - fresh ML prediction/no stale data.
3. Fix all blocker/critical/high defects found in a part before moving on.
4. Keep medium/low polish defects in the defect log unless they block later QA.
5. After Parts 1-9 are clean, run Part 10 as the final regression and evidence pass.

The most efficient order is:

```text
Part 1 -> Part 2 -> Part 7 -> Part 5 -> Part 4 -> Part 6 -> Part 8 -> Part 3 -> Part 9 -> Part 10
```

This order finds the dangerous bugs first: app startup, auth/RBAC, stale ML results, dose safety, and patient identity.

## 9. Final QA Deliverables

After execution, produce:

- QA execution summary by part.
- Defect log with severity and evidence.
- Pass/fail/blocked table for all ten parts.
- Screenshots and videos for critical flows.
- Playwright report/video index.
- Backend/API command summary.
- Frontend static-check summary.
- ML/prediction freshness verification summary.
- Residual risk list.
- Recommended fix priority list.

## 10. Final Readiness Checklist

Before starting browser QA:

- [ ] Backend server is running on `127.0.0.1:8000`.
- [ ] ML service is running on `127.0.0.1:8001`.
- [ ] Frontend is running on `127.0.0.1:3000`.
- [ ] `python manage.py migrate` has been run.
- [ ] Demo accounts can log in.
- [ ] Demo data is loaded.
- [ ] `npm run typecheck` passes.
- [ ] `npm run lint` passes.
- [ ] `npm run build` passes.
- [ ] `python manage.py test prediction` passes.
- [ ] ML API tests pass.
- [ ] QA evidence folders can be written.
- [ ] Defect log location is agreed.
- [ ] Work will proceed one QA part at a time.

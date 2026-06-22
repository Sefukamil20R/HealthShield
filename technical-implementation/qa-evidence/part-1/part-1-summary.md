# Part 1 QA Result - Environment, Build, And Smoke Readiness

Date: 2026-05-29
Branch: main
Commit: b1f77d78
Initial dirty-file count: 167

## Result

Status: Accepted

Part 1 passed. The backend, ML service, and frontend all booted successfully; automated checks passed; browser smoke checks passed; and no blocking browser console errors were observed.

## Automated Checks

| Check | Result | Notes |
|---|---|---|
| `python manage.py check` | Pass | No Django system check issues. |
| `python manage.py migrate` | Pass | Applied `prediction.0002_predictionrun_outbreakriskscore_prediction_run`. |
| `python setup_test_accounts.py` | Pass | Test accounts already existed. |
| `python manage.py test prediction` | Pass | 6 tests passed. |
| `python manage.py test` | Pass | 46 tests passed. |
| `pip install -r requirements.txt` in ML workspace | Pass | Requirements already satisfied. |
| `python -m unittest discover -s tests` in ML workspace | Pass | 2 tests passed. |
| ML `GET /api/health` | Pass | Returned HTTP 200 with `{"status":"ok"}`. |
| Backend `GET /api/docs/` | Pass | Returned HTTP 200 and rendered Swagger UI. |
| `npm run typecheck` | Pass | TypeScript completed successfully. |
| `npm run lint` | Pass | ESLint completed successfully. |
| `npm run build` | Pass | Next.js production build completed successfully. |

## Browser Smoke Checks

| Check | Result | Evidence |
|---|---|---|
| Swagger renders | Pass | `backend-docs.png` |
| `/login` renders on desktop | Pass | `frontend-login-desktop.png` |
| Refreshing `/login` stays clean | Pass | `part-1-browser-smoke.json` |
| Opening `/` while logged out redirects to `/login` | Pass | `part-1-browser-smoke.json` |
| `/login` is usable at mobile viewport | Pass | `frontend-login-mobile.png` |
| Invalid login attempt returns controlled error | Pass | `frontend-login-invalid-attempt.png`, `part-1-invalid-login.json` |

## Evidence Files

- `backend-docs.png`
- `frontend-login-desktop.png`
- `frontend-login-mobile.png`
- `frontend-login-invalid-attempt.png`
- `part-1-browser-smoke.json`
- `part-1-invalid-login.json`

## Notes

- The Django test run emitted JWT `InsecureKeyLengthWarning` warnings because the local test secret is short. This did not block Part 1, but it is worth tightening before production-style security review.
- One initial browser navigation wait timed out, but the page had loaded correctly. The smoke checks were rerun with targeted readiness checks and passed.

## Defects

No blocker, critical, high, medium, or low defects were found during Part 1.

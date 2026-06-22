# Part 2 QA Result - Authentication, Session, And RBAC

Date: 2026-05-29
Branch: main
Commit: b1f77d78
Status: Accepted

## Result

Part 2 passed. Authentication, session handling, role-specific navigation, frontend route guards, and backend RBAC checks behaved as expected across all five demo roles.

Automated backend checks passed first:

| Check | Result |
|---|---|
| `python manage.py test authentication users core patients surveillance` | Pass - 9 tests |

Browser QA was then executed with Playwright against the running frontend and backend:

| Check Group | Result |
|---|---|
| Logged-out protected route redirect | Pass |
| Login UX checks | Pass |
| Invalid credential handling | Pass |
| Admin login, refresh, logout | Pass |
| Health worker login, navigation, `/admin` block, logout | Pass |
| Public health official login, navigation, `/patients/new` block, logout | Pass |
| Patient login, self-service, staff route blocks, logout | Pass |
| Caregiver login, self-service, unrelated patient route block, logout | Pass |
| Non-admin backend admin API call | Pass - HTTP 403 |
| Invalid backend token | Pass - HTTP 401 |

Final browser run:

```text
Status: accepted
Passed: 28
Failed: 0
Defects: none
```

## Evidence Files

- `part-2-browser-rbac.json`
- `run-part2-browser-qa.mjs`
- `p2-010-logged-out-patients-redirect.png`
- `p2-006-invalid-existing-account.png`
- `p2-006-invalid-unknown-account.png`
- `p2-login-admin.png`
- `p2-008-admin-refresh-session.png`
- `p2-007-admin-logout.png`
- `p2-login-hw.png`
- `p2-011-health-worker-admin-blocked.png`
- `p2-login-pho.png`
- `p2-012-pho-patient-new-blocked.png`
- `p2-login-patient.png`
- `p2-004-patient-self-service.png`
- `p2-013-patient-reports-blocked.png`
- `p2-013-patient-admin-blocked.png`
- `p2-013-patient-public-health-check.png`
- `p2-login-caregiver.png`
- `p2-005-caregiver-self-service.png`
- `p2-014-caregiver-unrelated-patient-blocked.png`
- `p2-009-cleared-session-redirect.png`

## Notes

- The two browser console errors are expected `401 Unauthorized` network messages from the intentional invalid-login tests. They are not defects.
- The in-app browser screenshot API timed out during this run, so final browser evidence was collected through a dedicated Playwright QA runner in the same local application environment.
- Direct browser storage mutation was not used in the in-app browser because that tool blocks localStorage access. The accepted session-clearing check uses the app's sign-out flow, then verifies a protected route redirects to `/login`. The backend invalid-token case is separately covered with an HTTP 401 check.

## Defects

No blocker, critical, high, medium, or low defects were found during Part 2.

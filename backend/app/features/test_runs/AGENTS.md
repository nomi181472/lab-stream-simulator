# Test Runs Module — AGENTS.md

## Module Identity
- **Purpose**: Orchestrates execution of the 6-language interoperability client suites (`clients/*`) from the backend API and stores run results.
- **Belongs here**: Test run orchestration, subprocess execution of client runners, run history persistence.
- **Does not belong here**: Individual language client implementations (see `clients/AGENTS.md`).

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `backend/app/features/test_runs/router.py` | `/api/v1/test-runs/*` endpoints | Triggering or querying test runs |
| `backend/app/features/test_runs/orchestrator.py` | Executes client runners & parses results | Runner invocation or timeout/parsing bugs |
| `backend/app/features/test_runs/models.py` | Test run DB model | Run history schema |
| `backend/app/features/test_runs/schemas.py` | Test run Pydantic schemas | API request/response contracts |

## Execution Flow

```text
REST Request (router.py) → orchestrator.py → Subprocess (clients/{lang}/runner) → integration-tests/reports/ → DB
```

## Dependencies & Integration
- **Internal**: `shared/database`, `clients/` runners, `integration-tests/reports/`.
- **Depended on by**: `frontend/app/test-runner/page.tsx` and `frontend/app/test-reports/page.tsx`.

## Constraints & Testing
- Tests: `backend/tests/run_orchestrator_check.py`, `make test-backend`.

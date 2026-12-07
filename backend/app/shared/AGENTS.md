# Shared Infrastructure — AGENTS.md

## Module Identity
- **Purpose**: Cross-cutting backend infrastructure (configuration, async database, structured logging, MediaMTX/FFmpeg subprocess supervision, network detection, Windows AsyncIO patch, frontend proxy).
- **Belongs here**: Global settings, DB session/engine setup, `process_manager`, shared utilities.
- **Does not belong here**: Feature-specific business logic, REST routers, or Pydantic domain schemas.

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `backend/app/shared/configuration/config.py` | `settings` (ports, paths, DB URL, host IP) | Env vars, port/path changes |
| `backend/app/shared/database/database.py` | `async_session_maker`, `init_db()`, SQLAlchemy base | DB connection or session issues |
| `backend/app/shared/subprocesses/manager.py` | `process_manager` (MediaMTX & FFmpeg lifecycle) | Stream process crashes, MediaMTX startup |
| `backend/app/shared/logging/logger.py` | `get_logger()` structured logging | Log formatting or filtering |
| `backend/app/shared/network.py` | Host/LAN IP detection | Stream URI resolution issues |
| `backend/app/shared/patch_windows.py` | `patch_windows_asyncio()` | Windows ProactorEventLoop/subprocess issues |
| `backend/app/shared/proxy.py` | `frontend_proxy` | Proxying Next.js UI through FastAPI |

## Execution Flow

```text
main.py startup
  → patch_windows_asyncio()
  → init_db()
  → process_manager.start_mediamtx()
  → features/* acquire async_session_maker & process_manager
```

## Dependencies & Integration
- **Depended on by**: All `backend/app/features/*` modules and `backend/app/main.py`.
- **External**: SQLAlchemy AsyncIO, `aiosqlite`/`asyncpg`, MediaMTX binary, FFmpeg/FFprobe.

## Constraints & Testing
- Preserve `patch_windows_asyncio()` at the top of `backend/app/main.py`.
- Tests: `make test-backend` (`backend/tests/test_backend_core.py`, `backend/tests/test_network_detection.py`).

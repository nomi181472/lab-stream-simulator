# Cameras Module — AGENTS.md

## Module Identity
- **Purpose**: Virtual IP camera lifecycle management (CRUD, start, stop, restart) and persistent FFmpeg stream publishing to MediaMTX.
- **Belongs here**: Camera ORM model, Pydantic schemas, `camera_service`, REST endpoints.
- **Does not belong here**: ONVIF XML/SOAP formatting, raw video file ingestion, or MediaMTX binary supervision.

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `backend/app/features/cameras/router.py` | `/api/v1/cameras/*` REST endpoints | Adding/modifying camera API routes |
| `backend/app/features/cameras/service.py` | `camera_service` (lifecycle, FFmpeg command building) | Stream start/stop, overlay, looping logic |
| `backend/app/features/cameras/models.py` | `CameraModel` SQLAlchemy table | DB schema or runtime state fields |
| `backend/app/features/cameras/schemas.py` | `CameraCreate`, update/response Pydantic schemas | Request/response validation |

## Execution Flow

```text
REST Request (router.py)
  → camera_service (service.py)
  → CameraModel (SQLite/PostgreSQL)
  → process_manager (FFmpeg subprocess with persistent loop + wall-clock overlay)
  → MediaMTX (:8554 / :1935) + WebSocket broadcast (connection_manager)
```

## Dependencies & Integration
- **Internal**: `shared/database`, `shared/subprocesses/manager.py`, `video_sources/service.py`, `websocket/connection_manager.py`.
- **Depended on by**: `onvif` (stream/encoder profiles), `rtsp`, `rtmp`, `snapshots`.

## Extension Points & Constraints
- Add new camera capabilities in `schemas.py` → `models.py` → `service.py` → `router.py`.
- **Zero Mock Tolerance**: Streams must launch real FFmpeg processes; looping must not drop MediaMTX sessions.
- Tests: `make test-backend` (`backend/tests/test_backend_core.py`, `backend/tests/test_media_pipeline.py`).

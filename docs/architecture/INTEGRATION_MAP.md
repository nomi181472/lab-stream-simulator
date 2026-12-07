# Integration Map

## Module-to-Module Dependencies

```text
frontend (Next.js) ──REST / WS──► backend/app/main.py
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
   cameras/service.py           onvif/soap_handlers.py        test_runs/orchestrator.py
        │                             │                             │
        ├──► video_sources/service.py ├──► cameras/service.py       └──► clients/* (6 languages)
        ├──► shared/subprocesses      └──► authentication/service.py
        └──► websocket/connection_manager.py
```

## Communication & Contracts

- **REST API (`/api/v1/*`)**: FastAPI routers in `backend/app/features/*/router.py` consumed by `frontend/lib/api.ts` and `clients/`.
- **WebSocket (`/ws/cameras`, `/ws/cameras/{id}/stream`)**: `websocket/connection_manager.py` broadcasts JSON lifecycle/loop events and binary JPEG frames.
- **ONVIF SOAP 1.2 (`/onvif/device_service`, `/onvif/media_service`)**: `onvif/soap_handlers.py` resolves stream URIs to MediaMTX RTSP endpoints (`rtsp://<HOST_IP>:8554/cameras/{id}/main`).
- **WS-Discovery (UDP `239.255.255.250:3702`)**: `onvif/ws_discovery.py` responds to `Probe` messages with `ProbeMatches` pointing to `/onvif/device_service`.
- **MediaMTX & FFmpeg**: `shared/subprocesses/manager.py` (`process_manager`) supervises MediaMTX (`config/mediamtx/mediamtx.yml`) and per-camera FFmpeg processes.

## Cross-Module Impact Analysis

| If you change... | Potentially affected modules |
|---|---|
| `backend/app/shared/database/database.py` | All DB-backed features (`cameras`, `video_sources`, `test_runs`, `authentication`) |
| `backend/app/shared/subprocesses/manager.py` | `cameras`, `observability`, `main.py` lifespan |
| `backend/app/shared/configuration/config.py` | All backend features, `main.py`, `ws_discovery.py` |
| `backend/app/features/cameras/schemas.py` or `models.py` | `onvif`, `rtsp`, `rtmp`, `snapshots`, `websocket`, `frontend/lib/api.ts` |
| `backend/app/features/websocket/connection_manager.py` | `cameras`, `frontend/` live telemetry & stream views |
| `config/mediamtx/mediamtx.yml` | `cameras`, `rtsp`, `rtmp`, `onvif` (`GetStreamUri`), `clients/*` |

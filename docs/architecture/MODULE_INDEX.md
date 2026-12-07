# Module Index & Task Routing

## Task-to-Module Routing

| Task | Relevant Domain | Starting Point |
|---|---|---|
| Camera CRUD, start/stop/restart, FFmpeg streaming | Cameras | `backend/app/features/cameras/AGENTS.md` |
| ONVIF SOAP 1.2, WS-Security, WS-Discovery | ONVIF | `backend/app/features/onvif/AGENTS.md` |
| Video upload/URL ingest, FFprobe metadata, looping | Video Sources | `backend/app/features/video_sources/AGENTS.md` |
| 6-language test orchestration & reports | Test Runs | `backend/app/features/test_runs/AGENTS.md` |
| Config, DB, logging, MediaMTX/FFmpeg process manager | Shared Infra | `backend/app/shared/AGENTS.md` |
| RTSP / RTMP / Snapshot / MJPEG endpoints | Media Protocols | `backend/app/features/rtsp/router.py`, `rtmp/router.py`, `snapshots/router.py` |
| WebSocket telemetry or binary frame streaming | WebSocket | `backend/app/features/websocket/router.py` |
| Auth / Health / System metrics | Auth & Observability | `backend/app/features/authentication/router.py`, `observability/router.py` |
| Web UI pages, API client, network context | Frontend | `frontend/AGENTS.md` |
| Multi-language verification client suites | Clients | `clients/AGENTS.md` |

## Module Directory

| Module | Responsibility | Entry Point | Dependencies | Documentation |
|---|---|---|---|---|
| `cameras` | Virtual camera lifecycle & FFmpeg stream control | `backend/app/features/cameras/router.py` | `shared/database`, `shared/subprocesses`, `video_sources`, `websocket` | [cameras/AGENTS.md](../../backend/app/features/cameras/AGENTS.md) |
| `onvif` | ONVIF Profile S SOAP 1.2 & WS-Discovery (UDP 3702) | `backend/app/features/onvif/router.py` | `cameras`, `authentication`, `shared/network.py` | [onvif/AGENTS.md](../../backend/app/features/onvif/AGENTS.md) |
| `video_sources` | Media ingest, disk scan, FFprobe inspection | `backend/app/features/video_sources/router.py` | `shared/database`, FFprobe | [video_sources/AGENTS.md](../../backend/app/features/video_sources/AGENTS.md) |
| `test_runs` | Multi-language client test execution & reporting | `backend/app/features/test_runs/router.py` | `clients/`, `shared/subprocesses` | [test_runs/AGENTS.md](../../backend/app/features/test_runs/AGENTS.md) |
| `shared` | Config, DB, logging, MediaMTX/FFmpeg supervisor | `backend/app/shared/configuration/config.py` | SQLAlchemy, MediaMTX, FFmpeg | [shared/AGENTS.md](../../backend/app/shared/AGENTS.md) |
| `rtsp` / `rtmp` | RTSP/RTMP stream URL & ingest/egress helpers | `backend/app/features/rtsp/router.py`, `rtmp/router.py` | `cameras`, MediaMTX | — |
| `snapshots` | JPEG snapshot capture & MJPEG streaming | `backend/app/features/snapshots/router.py` | `cameras`, FFmpeg | — |
| `websocket` | Live JSON telemetry & binary JPEG frame pipe | `backend/app/features/websocket/router.py` | `cameras` | — |
| `authentication` | User/ONVIF WS-Security auth | `backend/app/features/authentication/router.py` | `shared/database` | — |
| `observability` | Health checks & system metrics | `backend/app/features/observability/router.py` | `shared/subprocesses` | — |
| `frontend` | Next.js App Router dashboard & controls | `frontend/app/page.tsx` | Backend REST & WS | [frontend/AGENTS.md](../../frontend/AGENTS.md) |
| `clients` | 6-language interoperability test suites | `clients/*/runner.*` | Backend, MediaMTX, WS-Discovery | [clients/AGENTS.md](../../clients/AGENTS.md) |

# System Architecture

## Architecture Style & Layers

StreamLab follows a **vertical-slice feature architecture** in the backend, paired with a **Next.js App Router** frontend and **external media/protocol engines** (MediaMTX, FFmpeg).

```text
Clients (6 Languages / VLC / OBS) ──► MediaMTX (:8554 RTSP, :1935 RTMP, :8888 HLS, :8889 WebRTC)
        │                                       ▲
        ▼ (REST / WS / ONVIF SOAP / UDP 3702)   │ (FFmpeg ingest)
FastAPI Backend (backend/app/main.py :8000) ────┘
        │
        ├── features/   (cameras, onvif, video_sources, test_runs, rtsp, rtmp, snapshots, websocket, authentication, observability)
        └── shared/     (configuration, database, logging, subprocesses, network, proxy)
```

## Application Startup & Execution Flow

1. **Entrypoint**: `backend/app/main.py` patches Windows AsyncIO (`patch_windows_asyncio()`), then runs FastAPI `lifespan`:
   - `init_db()` initializes SQLAlchemy AsyncIO tables (`SQLite` by default, `PostgreSQL` supported).
   - `process_manager.start_mediamtx()` launches MediaMTX using `config/mediamtx/mediamtx.yml`.
   - `video_source_service.scan_directory(db)` ingests media fixtures from `videos/`.
   - Default cameras (`101`, `cam-001`) are provisioned if none exist.
   - `ws_discovery_server` starts on UDP `239.255.255.250:3702`.
2. **Media Streaming**: `camera_service` spawns `FFmpeg` subprocesses via `process_manager` to push persistent looping streams (with optional real-time wall-clock overlay) into MediaMTX.
3. **Control & Telemetry**: REST (`/api/v1/*`) and WebSocket (`/ws/cameras`, `/ws/cameras/{id}/stream`) handle lifecycle, MJPEG/WS video frames, and JSON events.

## Infrastructure Dependencies

- **MediaMTX** (`bin/` or system): Core RTSP/RTMP/HLS/WebRTC media router. Configured via `config/mediamtx/mediamtx.yml`.
- **FFmpeg / FFprobe**: Video transcoding, wall-clock overlay, persistent looping, and media metadata inspection.
- **Database**: SQLAlchemy AsyncIO (`backend/app/shared/database/database.py`), Alembic (`alembic.ini`) for migrations.
- **Frontend Proxy**: `backend/app/shared/proxy.py` can proxy or serve the Next.js UI.

## Key Architectural Decisions & Constraints

- **Zero Mock Tolerance**: Every stream, probe, and ONVIF response must be backed by real FFmpeg/MediaMTX/FFprobe execution.
- **Session Continuity**: FFmpeg loops at EOF without disconnecting MediaMTX publishers, keeping downstream RTSP/RTMP clients connected.
- **Cross-Cutting Concerns**: Configuration (`shared/configuration/config.py`), structured logging (`shared/logging/logger.py`), DB sessions (`shared/database/database.py`), and subprocess supervision (`shared/subprocesses/manager.py`) are centralized in `backend/app/shared/`.

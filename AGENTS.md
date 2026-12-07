# StreamLab — AGENTS.md (Global Entry Point)

StreamLab is a multi-protocol virtual IP camera simulator, streaming testbed, and ONVIF/RTSP/RTMP interoperability lab.

## High-Level Architecture

- **Backend (`backend/app/`)**: FastAPI (Python 3.12, AsyncIO) using vertical-slice feature modules (`backend/app/features/`) and shared infrastructure (`backend/app/shared/`).
- **Media Plane**: `MediaMTX` (`:8554` RTSP, `:1935` RTMP, `:8888` HLS, `:8889` WebRTC) + `FFmpeg`/`FFprobe` subprocesses managed by `process_manager`.
- **Discovery & Control**: ONVIF SOAP 1.2 (`/onvif/*`), WS-Discovery UDP multicast (`239.255.255.250:3702`), REST API (`/api/v1/*`), and WebSocket telemetry/video (`/ws/*`).
- **Frontend (`frontend/`)**: Next.js App Router (TypeScript, Tailwind CSS) UI on `:3000` (proxied or standalone).
- **Verification Clients (`clients/`)**: Independent test runners in Python, Node.js, Go, Dart, C#/.NET, and Kotlin outputting to `integration-tests/reports/`.

## Critical Constraints

- **Zero Mock Tolerance**: Never return fake protocol responses, hardcoded metrics, or simulated video streams. All streams must use real FFmpeg + MediaMTX + FFprobe.
- **Windows AsyncIO**: `backend/app/main.py` applies `patch_windows_asyncio()` at startup; preserve this import order.
- **Persistent Looping**: FFmpeg loops video sources into existing MediaMTX sessions without tearing down RTSP/RTMP client connections.

## Essential Commands

```bash
# Development
make dev-backend       # FastAPI (:8000) + MediaMTX + WS-Discovery
make dev-frontend      # Next.js UI (:3000) via WSL
make docker-up         # Full containerized stack

# Testing
make test-backend      # pytest backend/tests -v
make test-python       # Python client suite
make test-all          # All 6 language client suites
```

## Navigation: Level 2 Architecture Docs

Read only what your task requires:
- [SYSTEM.md](docs/architecture/SYSTEM.md) — System layers, startup lifecycle, media plane, cross-cutting concerns.
- [MODULE_INDEX.md](docs/architecture/MODULE_INDEX.md) — **Start here** for task-to-module routing and exact entry points.
- [INTEGRATION_MAP.md](docs/architecture/INTEGRATION_MAP.md) — Cross-module dependencies, contracts, and impact analysis.

## Token-Efficient Retrieval Workflow

1. Read this file (`AGENTS.md`).
2. Route your task via [MODULE_INDEX.md](docs/architecture/MODULE_INDEX.md).
3. Read the relevant Level 3 `AGENTS.md` (if one exists for that module).
4. Check [INTEGRATION_MAP.md](docs/architecture/INTEGRATION_MAP.md) if cross-module impact is possible.
5. Inspect only the referenced source files and their direct dependencies.
6. **Do not** scan the entire repository or read unrelated `AGENTS.md` files.

## Documentation Maintenance Rules

- **Local change**: Update the module's `AGENTS.md` only if its responsibilities, paths, flows, or constraints change.
- **Cross-module change**: Update affected module `AGENTS.md`, `INTEGRATION_MAP.md`, and `MODULE_INDEX.md` (if routing changes).
- **Global architecture change**: Update `SYSTEM.md` and this file only if global navigation or constraints change.
- **File move/rename**: Update all affected references and validate paths.

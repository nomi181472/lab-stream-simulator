# Frontend — AGENTS.md

## Module Identity
- **Purpose**: Next.js App Router (TypeScript, Tailwind CSS) web UI for managing virtual cameras, video sources, ONVIF/RTSP/RTMP/WebSocket streams, and 6-language test runs.
- **Belongs here**: App Router pages, UI components, API client, React context/hooks.
- **Does not belong here**: Backend Python logic or static marketing site (`landing/`).

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `frontend/app/page.tsx` | Mission Control / main dashboard | Home dashboard UI |
| `frontend/app/cameras/page.tsx` | Camera management & live preview | Camera UI changes |
| `frontend/app/video-sources/page.tsx` | Video source upload/scan UI | Video source UI |
| `frontend/app/onvif/page.tsx`, `rtsp/page.tsx`, `rtmp/page.tsx`, `websocket/page.tsx` | Protocol-specific inspection & controls | Protocol UI pages |
| `frontend/app/test-runner/page.tsx`, `test-reports/page.tsx` | 6-language test execution & reports | Test runner UI |
| `frontend/lib/api.ts` | Centralized backend REST/WS client | API endpoint or payload changes |
| `frontend/context/NetworkContext.tsx` | Host/network state provider | URL/host resolution in UI |

## Execution Flow

```text
Browser → Next.js App Router (app/*/page.tsx) → lib/api.ts → FastAPI (:8000) / MediaMTX (:8888 HLS, :8889 WebRTC)
```

## Commands
- `make dev-frontend` (runs `npm run dev` in `frontend/` via WSL on `:3000`).

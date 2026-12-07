# ONVIF Module — AGENTS.md

## Module Identity
- **Purpose**: ONVIF Profile S SOAP 1.2 compliance (`/onvif/device_service`, `/onvif/media_service`) with WS-Security and UDP multicast WS-Discovery (`239.255.255.250:3702`).
- **Belongs here**: SOAP XML parsing/generation, WS-Security UsernameToken validation, WS-Discovery responder.
- **Does not belong here**: Camera FFmpeg process management or MediaMTX configuration.

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `backend/app/features/onvif/router.py` | `/onvif/device_service` & `/onvif/media_service` POST routes | HTTP/SOAP routing or headers |
| `backend/app/features/onvif/soap_handlers.py` | SOAP 1.2 action dispatch & XML response builders | Adding/fixing ONVIF operations |
| `backend/app/features/onvif/ws_discovery.py` | `ws_discovery_server` (UDP 3702 Probe/ProbeMatches) | Discovery multicast issues |

## Execution Flow

```text
Client UDP Probe (239.255.255.250:3702) → ws_discovery.py → ProbeMatches (device_service URL)
Client SOAP POST (/onvif/*) → router.py → soap_handlers.py → camera_service / authentication → XML Response
```

## Dependencies & Integration
- **Internal**: `cameras/service.py` (camera list, stream URIs, encoder configs), `authentication/service.py` (WS-Security), `shared/network.py`.
- **External**: MediaMTX RTSP port (`8554`) for `GetStreamUri`.

## Constraints & Testing
- Maintain WSDL-compliant SOAP 1.2 envelopes and WS-Security nonce/timestamp drift checks.
- Tests: `make test-backend` and 6-language client suites (`make test-all`).

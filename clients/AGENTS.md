# Verification Clients — AGENTS.md

## Module Identity
- **Purpose**: Independent, zero-mock interoperability test suites in 6 languages (Python, Node.js, Go, Dart, C#/.NET, Kotlin) verifying WS-Discovery, ONVIF SOAP, RTSP, RTMP, MJPEG, and WebSocket against a live StreamLab instance.
- **Belongs here**: Language-specific client runners and protocol assertions.
- **Does not belong here**: Backend server code or unit tests (`backend/tests/`).

## File Discovery Map

| Path | Language | Run Command |
|---|---|---|
| `clients/python/runner.py` | Python | `make test-python` |
| `clients/node/dist/runner.js` | Node.js / TS | `make test-node` |
| `clients/golang/main.go` | Go | `make test-golang` |
| `clients/dart/bin/runner.dart` | Dart | `make test-dart` |
| `clients/dotnet/` | C# / .NET | `make test-dotnet` |
| `clients/kotlin/` | Kotlin JVM | `make test-kotlin` |

## Execution Flow

```text
Runner (clients/{lang}) → WS-Discovery (UDP 3702) → ONVIF SOAP (:8000) → RTSP/RTMP (:8554/:1935) → integration-tests/reports/
```

## Constraints
- **Zero Mock Tolerance**: Must connect to a running StreamLab backend + MediaMTX instance.
- Run all suites sequentially with `make test-all`.

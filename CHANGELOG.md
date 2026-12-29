# Changelog

All notable changes to the StreamLab project are documented in this file.

## [1.0.16] - 2026-12-29
- fix(release): remove untracked `research` router import from `backend/app/main.py` that caused `ModuleNotFoundError` in packaged `StreamLab.exe`
- chore(release): bump version metadata from 1.0.13 to 1.0.16 (includes prior `v1.0.14` CI fix and `v1.0.15` SQLite NullPool/logging changes)

## [1.0.13] - 2026-12-08
- chore(release): trigger release build for cross-platform binary lookup and README updates

## [1.0.12] - 2026-12-08
- fix(subprocesses): cross-platform binary lookup and specific exception handling in `SubprocessManager`
- docs(readme): refine project description and architecture design principle

## [1.0.11] - 2026-11-30
- feat(network): runtime host LAN IP auto-detection (Wi-Fi/Ethernet) with one-click refresh button in UI

## [1.0.10] - 2026-11-10
- fix(asyncio): prevent WinError 64 (ERROR_NETNAME_DELETED) on client reconnects/reloads from closing server listening socket and causing connection refused

## [1.0.9] - 2026-11-09
- fix(subprocesses): resolve Windows asyncio closed pipe exception and improve subprocess transport teardown

## [1.0.8] - 2026-11-09
- feat(video-sources): add option in UI and API to delete unwanted videos from library and disk

## [1.0.7] - 2026-11-08
- feat(cameras): human-readable and unforgettable camera IDs for RTSP, RTMP, and WebSocket streams, with custom slug provisioning, live URL preview, and edit/rename capability

## [1.0.6] - 2026-11-08
- feat(osd): increase stream timestamp and camera overlay font size for enhanced legibility

## [1.0.5] - 2026-11-06
- feat: add cross-platform Linux standalone executable, Debian (.deb) package, and dual CI/CD pipeline

## [1.0.4] - 2026-11-06
- feat(ui): custom scan directory input and websocket live streaming display

## [1.0.3] - 2026-11-06
- feat(ui): display direct websocket video stream urls on camera cards and websocket console

## [1.0.2] - 2026-11-06
- Fix static frontend mounting in installer and add readiness polling for auto browser launch

## [1.0.1] - 2026-11-05
- Fixed camera streaming loop and updated UI

## [1.0.0] - 2026-11-05
- Initial enterprise virtual IP camera simulator release.
- Multi-protocol streaming: RTSP, RTMP, HLS, WebRTC, Direct MJPEG, and WebSocket.
- Profile S ONVIF Device & Media SOAP services with WS-Discovery multicast responder.
- FFmpeg persistent stream looping with dynamic real-time timestamp overlay.
- Standalone Windows installer packaging with background system tray controller.

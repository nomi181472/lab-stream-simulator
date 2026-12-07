# Video Sources Module — AGENTS.md

## Module Identity
- **Purpose**: Ingesting video files (disk scan, upload, HTTP/HTTPS URL), extracting media metadata via FFprobe, and managing source records.
- **Belongs here**: Video source ORM model, FFprobe inspection, disk/URL ingestion.
- **Does not belong here**: FFmpeg live streaming or camera lifecycle.

## File Discovery Map

| File | Responsibility | When to inspect |
|---|---|---|
| `backend/app/features/video_sources/router.py` | `/api/v1/video-sources/*` endpoints | Upload, URL ingest, or listing routes |
| `backend/app/features/video_sources/service.py` | `video_source_service` (`scan_directory`, FFprobe) | Metadata extraction or file validation |
| `backend/app/features/video_sources/models.py` | Video source SQLAlchemy model | DB schema changes |
| `backend/app/features/video_sources/schemas.py` | Pydantic schemas for video sources | API payload validation |

## Execution Flow

```text
Upload / URL / Startup scan_directory(db)
  → service.py validates format (MP4/MKV/MOV/AVI)
  → FFprobe extracts duration, resolution, FPS, codecs
  → Saved to DB → Referenced by cameras/service.py
```

## Dependencies & Integration
- **Internal**: `shared/database`, `shared/configuration/config.py` (`videos/` directory).
- **Depended on by**: `cameras/service.py`, `main.py` lifespan startup.

## Constraints & Testing
- **Zero Mock Tolerance**: Metadata must come from real `ffprobe` execution.
- Tests: `make test-backend`.

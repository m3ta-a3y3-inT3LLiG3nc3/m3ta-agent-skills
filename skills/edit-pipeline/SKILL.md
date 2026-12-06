---
name: edit-pipeline
description: Run recorded footage through the M3ta-OS production engine — Descript import, transcription, rough cut, social clips, exports, captions, thumbnails, then queue for distribution. Use when asked to edit, cut, clip, caption, or produce a video.
---

# Edit pipeline

Engines: **Descript** (primary edit), Handler (TikTok creator videos), Canva/Figma (thumbnails, overlays), Runway (generative b-roll, if set up), Postiz/Handler (scheduling).

## Steps
1. **Ingest**: Descript `import_media` (or `import_drive_media`) into project `<brand>/<slug>`; `wait_for_job`.
2. **Transcribe**: `transcribe_audio_video`; save transcript to vault `raw/`.
3. **Rough cut** via `prompt_project_agent`: remove filler words and dead air, tighten to the tutorial script's chapters, add chapter markers. Show the user the edit summary before continuing.
4. **Clips**: `create_social_clips` — 5 clips, 9:16, burned captions, hook in first 2s (use content-cascade hooks).
5. **Graphics**: thumbnail options via Canva (`canva-thumbnail-maker`), lower-thirds via brand kit.
6. **Export**: `export_timeline` (long-form 16:9) + clips; `export_transcript` for description/chapters.
7. **QA checklist**: audio levels, captions accurate, brand colors, CTA present, sponsor/affiliate disclosure, no client-private info on screen.
8. **Queue**: draft (not publish) in Postiz / Handler `schedule_post`; YouTube description with chapters + links. Publishing needs explicit approval.
9. Receipt to `ops/receipts/` with project links.

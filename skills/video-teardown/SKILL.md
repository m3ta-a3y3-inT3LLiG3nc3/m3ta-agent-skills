---
name: video-teardown
description: Break down a YouTube or other video into transcript, key frames, architecture, UI/UX, setup steps, methods and sales strategy, then map it onto M3ta-OS and turn it into content and tutorials. Use when asked to audit, scrape, analyze, break down or "read" a video.
---

# Video teardown

Turn any video (usually a YouTube tutorial or product demo) into a saved research note, an integration plan for M3ta-OS, and reusable content.

## Inputs
- Video URL (or the open browser tab).
- Optional focus: "UI only", "sales strategy", "setup steps", a specific brand (for example personal, services, affiliate).

## Step 1 — Capture
1. **Metadata:** title, channel, subs, publish date, views, description, links, chapters, pinned comment and top comments (note objections and trust signals).
2. **Transcript:**
   - In Chrome: click "Show transcript", then collect segments with JS:
     `[...document.querySelectorAll('ytd-transcript-segment-renderer, transcript-segment-view-model')].map(s=>s.innerText.replace(/\s+/g,' ').trim()).join('\n')`
     Store it on `window.__tx`; read it back in ~1,000-character slices (tool output truncates long strings; replace newlines with ` | `).
   - Or with a connector: Descript `import_media` + `transcribe_audio_video` + `export_transcript`.
3. **Frames:** seek with the player API and screenshot each chapter plus any on-screen diagram, dashboard, code or prompt:
   `const p=document.getElementById('movie_player'); p.seekTo(t,true); p.playVideo(); /*wait ~1s*/ p.pauseVideo();`
   Switch to theater mode first; unload captions (`p.unloadModule('captions')`) so text isn't covered. Zoom into panels to read small UI text. Always grab on-screen prompts verbatim — they are the most reusable asset.

## Step 2 — Analyze (write each as a section)
1. TL;DR in 3–5 lines + the creator's thesis line.
2. **Architecture**: redraw any diagram as an ASCII/Mermaid flow; list design moves.
3. **UI/UX audit**: layout regions, components, states, typography, color, motion, microcopy, interaction patterns, and "principles worth stealing".
4. **Setup / install / configuration**: numbered steps per layer, prerequisites, costs, gotchas.
5. **Methods & prompts**: verbatim on-screen prompts in fenced blocks + adapted M3ta-OS versions.
6. **Sales / business strategy**: hook, CTA placement, funnel, offer ladder, positioning, social proof, risks from comments; then a version of the offer for our brands.
7. **Gap map**: table of component → what M3ta-OS has → action. Read your own setup notes first so the map reflects the tools you actually run: vault, editors, schedulers, CRM…).
8. **Roadmap**: week-by-week build plan.
9. **Timestamped notes**.

## Step 3 — Save
- Write the teardown to the vault: `the vault/<Area>/research/video-teardowns/YYYY-MM-DD-<slug>.md` (or `raw/` if using raw/wiki/outputs), with frontmatter: `source, channel, date, tags, brands`.
- Save frames to `.../assets/<slug>/mm-ss.png` and the full transcript to `.../raw/<slug>-transcript.md`.
- Update the folder's `index.md`.
- Write a receipt to `ops/receipts/`.

## Step 4 — Content & tutorials (hand off)
Offer, or run if asked:
- `content-cascade` → shorts hooks, carousel, thread, newsletter from the teardown.
- `tutorial-builder` → "How I built X for M3ta-OS" tutorial script + checklist.
- `edit-pipeline` → if we record our own version, push footage through Descript.

## Rules
- Paraphrase the creator; quote only short lines; never republish their full transcript publicly (keep it in the private vault).
- Credit the source in any content derived from it.
- Don't download or reuse their face/thumbnail in our content.

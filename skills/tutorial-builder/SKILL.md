---
name: tutorial-builder
description: Build a recordable tutorial (script, shot list, on-screen prompts, checklist, lead magnet) from a teardown, a build we did in M3ta-OS, or a workflow. Use when asked to make a tutorial, walkthrough, course module, or "how I built it" video.
---

# Tutorial builder

## Steps
1. **Outcome first**: one sentence — "By the end, viewers have ___ running."
2. **Prerequisites & costs** list (tools, accounts, $/month).
3. **Structure** (mirrors what performs):
   - 0:00 cold-open demo of the finished thing (record this last).
   - "How it works" — one diagram (Excalidraw/Figma `generate_diagram`).
   - One chapter per layer/step: goal → do it live → common error → checkpoint.
   - Packaging/next steps → CTA (community, template, done-for-you install).
4. **Script** with `[SCREEN]`, `[VO]`, `[B-ROLL]`, `[ON-SCREEN TEXT]` tags; ≤ 150 words per minute.
5. **Shot list** table: timestamp, what's on screen, capture method (screen rec, face cam, diagram).
6. **On-screen prompt cards**: every prompt shown as a pausable card ("// pause here · your prompt").
7. **Assets**: checklist PDF / lead magnet outline, chapter list for the description, thumbnail text options (≤4 words).
8. **Save** to `the vault/<Area>/content/tutorials/<slug>/` and receipt.
9. After recording, hand footage to `edit-pipeline`.

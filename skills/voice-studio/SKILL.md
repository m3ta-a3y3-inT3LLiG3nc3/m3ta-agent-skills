---
name: voice-studio
description: "M3ta-OS voice studio — the user's own voice clone and audio brand (a local voice tool): recording protocol, scripts, consent record, model training notes, voice use rules, and voiceovers for Th3 M3ta Way, M3ta-OS and Coach Meta content. Use for voice clone setup, recording sessions, or making a voiceover."
---

# Voice Studio

**Tier (cost/effort):** 3 for setup, 2 for voiceovers

## Steps
1. **Meta Way gate** — local-first: prefer a local voice model (on your own hardware); voice data is private enclave material.
2. **Consent record** — only voices of people who gave written consent for this exact use. The user's own voice: a note in `00-System/voice/consent.md`. Anyone else: signed consent stating the uses, platforms and how to revoke.
3. **Recording protocol** — room, mic, levels, file format, session length, takes; scripts covering varied sentences, energy levels and brand phrases. Track sessions and file names.
4. **Training notes** — which tool/model, settings, version, test outputs and a quality score; keep raw recordings in the enclave, never in a synced folder.
5. **Use rules** — where the clone may be used (voiceovers, tutorials, the Jarvis assistant) and where not (calls or messages that make someone think the user is live, anything in another person's name). AI-voiced content is labeled where platforms require it.
6. **Voiceovers** — script from content-cascade/tutorial-builder → generate → user listens and approves before publishing.

## Guardrails
- No cloning of anyone's voice without their written consent; no impersonation.
- Voice files and models never leave the enclave without approval.
- Receipt to `ops/receipts/YYYY-MM-DD/`.

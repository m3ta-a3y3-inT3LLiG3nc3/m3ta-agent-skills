---
name: rea-intake
description: Start a clean-room reverse-engineering (REA) study of an app the right way — public evidence only, a DNA card, an evidence index, then a spec in your own words before any code. Use when asked to study or "clone" an app.
---

# REA intake

Use when asked to study or "clone" an app. Copy what an app does, never its code.

1. **Scope**: public pages, public CSS/JS as served, docs and normal use. No logins you were not given, no bot-check bypass, no decompiling licensed binaries.
2. **Session folder** `sessions/YYYY-MM-DD/` with:
   - `LAUNCH.md`: target, scope, out-of-scope.
   - `evidence-index/<target>.json`: URL, what it shows, date fetched.
   - `cards/<target>-dna.md`: features, layout, tokens, flows. Every value cites its evidence entry.
3. **Clean-room spec**: features and behaviour in your own words, before any code. Code goes in a new repo or a `reconstructions/` folder, written from the spec only.
4. Record what you could not find and what you did not test.
5. Work on a branch, open a draft PR, and merge nothing without the owner's approval.

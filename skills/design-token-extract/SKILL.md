---
name: design-token-extract
description: Pull a design system's tokens (colors, fonts, sizes, radii, shadows, CSS variables) from a live site's public CSS or a saved stylesheet into a draft brand kit, with each value tied to where it was found. Use to start a brand kit from an existing site, audit a site against its kit, or study a reference site.
---

# Design token extract

## Scope
Public CSS as served, computed styles from normal browsing, and screenshots. No logins you were not given. For someone else's site, the output is a study (what they use), not a kit to copy: your kit gets its own values.

## Steps
1. **Collect CSS.** In a browser: save the stylesheets the page loads, or run in the console `[...document.styleSheets].map(s=>s.href).filter(Boolean)` and download each. Also save one full-page screenshot per key page.
2. **Extract.** `python3 scripts/extract_tokens.py site.css [more.css ...] --top 24 --json > tokens.json`. It counts colors (hex/rgb/hsl, normalized to hex), font families, font sizes, border radii, box shadows, and CSS custom properties (`--name: value`).
3. **Read computed styles** for the roles that matter (body text, headings h1–h3, primary button, link, card, background) with the browser's inspector; frequency alone can mislead.
4. **Map to roles**: background, surface, line, text, muted, primary, accent, danger; heading font, body font; type scale; radius scale; shadow levels. Note the evidence (file + selector or the screenshot) for each.
5. **Check** text/background pairs with `python3 ../visual-qa/scripts/contrast_check.py`.
6. **Write the draft kit** `brand-kits/<brand>.md` (or tokens.json for code): roles → values, evidence, contrast results, open questions. Mark it DRAFT until the brand owner locks it.

## Rules
- Don't invent values to fill gaps — mark them missing.
- Fonts: record the family and whether it is licensed for your use before adopting it.

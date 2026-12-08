---
name: visual-qa
description: Check a page, landing page or app screen the way a picky designer would — screenshots at phone, tablet and desktop widths, color contrast, type, spacing, alignment, broken images, console errors and brand-kit tokens — and return a ranked defect list. Use before launching or handing off any page, or after a redesign.
---

# Visual QA

## Steps
1. **Capture** with a browser tool: full-page screenshots at 390, 768 and 1440 px wide, in light and dark mode if the site has both. Also capture the console errors and failed network requests.
2. **Contrast.** For each text/background pair you see (body, muted text, buttons, links, text on images), run `python3 scripts/contrast_check.py "#fg" "#bg" [...]`. Normal text needs 4.5:1, large text (≥24 px, or ≥18.66 px bold) and UI parts need 3:1.
3. **Look for** (in this order):
   - broken: images that don't load, overflow/horizontal scroll on phone, overlapping elements, cut-off text, console errors
   - usability: tap targets under 44 px on phone, a primary action not visible on first screen, form fields without labels
   - consistency: colors, fonts, radii and spacing not from the brand kit; more than one primary button style; misaligned edges
   - polish: widows in headings, uneven spacing between sections, low-quality images, stretched logos
4. **Rank** each defect: P1 broken/blocks a user · P2 hurts trust or conversion · P3 polish. Give the page, width, element, what's wrong, the fix, and a screenshot crop.
5. **Re-check** after fixes at the same widths; close each item with an after-screenshot.

## Output
`qa/<page>-YYYY-MM-DD.md`: summary line (P1/P2/P3 counts), the table, contrast results. Receipt.

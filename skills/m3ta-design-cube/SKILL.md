---
name: m3ta-design-cube
description: >-
  use this for any M3ta-OS layout, design-system, or look-and-feel decision
  (grid, tokens, components, Liquid Glass surface, motion) on any surface;
  enforces brand-kit tokens; excludes captions, voice, and exports
---
# M3ta Design Cube (Visual Design Cube v1)

## Scope
Layout, tokens, components, surface/material, motion, brand composition. NOT captions/SRT, lower thirds, burned-in text styling, exports, or voice. Hand those to your video/finishing step with tokens applied. If a pass starts specifying those, stop.

## Token discipline
Brand kits on disk are the single source of truth for tokens (for example `brand-kits/00-INDEX.md` plus one kit file per brand). Consume, never invent. Not in the kit = not available → fail closed and ask the owner.

House set (TMW Cosmic Lightbody, as used by Th3 M3ta Way): onyx `#0E0A12`, raised `#1B1422`, line `#3A2C48`, cosmic red `#D4585C`, deep red `#A01628` (fill only), violet glow `#9272C5`, deep violet `#5B2C9E` (fill only), lightbody `#D6CDBF`, pearl `#C8BED0`, muted `#A99FB4`. Red-to-violet nebula gradient for hero/glow only. Red on violet banned. Every text pair ≥4.5:1. Font = Inter (OFL). No extra palettes from chat history unless a kit adopts them. Swap in your own kit to use the cube for another brand.

## Brand locks
Use the public brand mark only. Write product names with their exact numerals and casing (M3ta, M3ta-OS). Retired marks and old chrome are defects.

## The cube (every decision sits at one cell)
- **Axis A Structure**: macro (one idea + one primary CTA per surface; scroll as timeline) · meso (whitespace, layering, one job per section) · micro (grid-aligned; radius/spacing/elevation from tokens).
- **Axis B System**: foundation tokens · assemblies (tiles, cards, buttons, badges, avatars, dividers — Liquid Glass family) · patterns (hero, pricing, gallery, index, form, legal/footer).
- **Axis C Surface**: material (translucent stacked planes, soft colored shadow) · tone (color serves meaning, no default blue/pink) · motion (earned only).

## Layout and motion
12-col desktop / 4-col mobile, tokenized gutters, fixed spacing scale, mobile parity mandatory, light and dark contrast verified, quiet density. Motion = entrance → focus → resolution; respect reduced-motion; duration/easing are tokens.

## Gates
The brand owner locks new tokens. Cloning an asset or brand needs consent. Publishing needs human approval (never auto-post). Never auto-spend. Claims are confirmed-only; medical/claim copy fails closed. A human eyeballs it before client or production use.

## Done when
Tokens trace to the kit; mobile + desktop hold; light/dark passes; motion earned; mark and numerals exact; a human eyeballed it. Evidence = a completion record (deliverables, tokens used, checks run, approvals).

## Palette extensions (Th3 M3ta Way kit)
- **Kente Heritage v2.1:** kente-gold #CC9E22, kente-green #3FBF3A, kente-red #DC5042 (+ gold-deep #614400, green-deep #125A22, indigo #2F5670; glows #5CFF4A/#DDB23C). ≤15% on general surfaces, ≤~40% in heritage/speaker content; never inside the nebula gradient, no gold text on light, no green/red text adjacency, no lightbody text on bright green. Display <120px = solid gold + glow.
- **Cosmic Lightbody v1.1:** cosmic-red #D4585C, violet-glow #9272C5, kente-red #DC5042. Text on red buttons = onyx only.
- **Cosmic Lightbody v1.2:** lightbody #D6CDBF, pearl #C8BED0, muted #A99FB4, kente-gold #CC9E22, glow-gold #DDB23C, gold-deep #614400, green-deep #125A22, indigo #2F5670; reds/violets as v1.1. Space Metal hint #2A2C32/#5F646E/#8E949E + sheen gradient: strokes/edges only, ≤10% of a surface, never behind text. Masters at 4K; 3D depth + reduced-motion-safe motion.
- **v1.3:** metal gunmetal #2A2C32, titanium #5F646E, highlight #8E949E — solid 2-3px strokes, not hairlines; display type + logo get dark-metal outline/extrude/bevel/drop-shadow (`--type-depth`); body text flat.

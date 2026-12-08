---
name: publish-pipeline
description: Take a piece of content from draft to live and measured — checks (facts, brand, disclosure, accessibility), approval, scheduling, a read-back that it is actually live and correct, then 24-hour and 7-day results. Use for any post, video, article, newsletter or page going public.
---

# Publish pipeline

Each item moves through these states in order and never skips one: **Draft → Checked → Approved → Scheduled → Live-verified → Measured**. Track them in `content/pipeline.md` (one row per item: title, brand, platform, state, owner, date, link).

## Draft → Checked
- **Facts**: claim-evidence-check on every number, name, credential, date, partner term.
- **Brand**: voice and visual against the brand kit / persona card.
- **Disclosure**: affiliate/sponsored/AI-generated labels where required (affiliate-disclosure).
- **Rights**: music, footage, images, fonts — you can use them on this platform.
- **Accessibility**: captions on video, alt text on images, readable contrast on text graphics.
- **Platform fit**: length, aspect ratio, caption limits — checked against the platform's current specs.
- **Links**: every link opens the right page; UTM tags if you track them.

## Checked → Approved
publish-gate-decision. Approval names this exact item (title + platform + date). An edit after approval needs a new approval.

## Approved → Scheduled
Schedule in the tool (Postiz, Buffer, native scheduler, Kit). Off-peak minute. Record the scheduled time and tool.

## Scheduled → Live-verified
At the scheduled time + a few minutes: open the live post as a logged-out viewer. Check text (character for character on the first line and links), media plays, captions on, link works, correct account. If anything is wrong: fix now or take it down and tell the owner.

## Live-verified → Measured
At 24 h and 7 days: views/reach, first-seconds hold or CTR, saves/shares, clicks, conversions — compared with the account's median. Log in the row; winners go to hook-lab / outlier logs.

## Rules
The agent never posts at L1 (the default); it prepares everything up to Approved and the human posts or approves the scheduled item. Receipt per item.

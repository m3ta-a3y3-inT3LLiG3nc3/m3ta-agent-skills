---
name: analytics-engine
description: M3ta-OS analytics engine — pulls metrics from social, content, ads, CRM, affiliate and Claude usage into the vault, explains winners and losers, and sets next week's directives. Use for weekly reviews, KPI pulls, dashboards, or "how are we doing".
---
# Analytics engine
1. **Pull** (scheduled): YouTube, TikTok/Instagram (Handler get_analytics / get_performance), Kit growth, Klaviyo, ads, CRM pipeline, affiliate ledger, receipts (skill success rates, Claude usage).
2. **Store** `ops/metrics/YYYY-MM-DD.json` + human note; feed the HUD.
3. **Weekly review** per brand: what moved, top/under-performer with reasons (hook, topic, timing), funnel leaks, vs targets.
4. **Directives**: 3 actions for next week → `daily-notes` Monday top 3.
5. Build a Dashboard artifact when a visual view is asked for.

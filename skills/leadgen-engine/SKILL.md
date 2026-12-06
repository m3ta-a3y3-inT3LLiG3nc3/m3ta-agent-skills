---
name: leadgen-engine
description: M3ta-OS lead generation engine for service businesses — campaign build, landing pages, ads, lead intake, speed-to-lead, appointment setting, and CPL-to-close tracking. Use for contractor lead campaigns, funnels, pipeline, or lead follow-up.
---
# Lead generation engine
1. **Campaign brief** in `05_Campaigns/<campaign>/brief.md`: market, service, offer, target (number of leads), budget, CPL target, appointment and close-rate targets, consent/TCPA notes.
2. **Assets**: landing page (website-design / Lovable / Vercel), ad angles + creatives (content-cascade + Canva), lead form with consent language (06_Legal privacy/consent docs).
3. **Intake**: leads → CRM (Supabase / your CRM); dedupe; enrich.
4. **Speed-to-lead**: instant SMS/email draft + call task; the agent's instructions in 01_Brand define voice and qualification questions.
5. **Appointment setting**: calendar links, reminders, no-show recovery sequence.
6. **Tracking** to `09_Analytics/`: leads, CPL, contact rate, appointments, show rate, close rate, revenue, attribution by ad/angle. Daily pulse vs target.
7. **Optimize** weekly with analytics-engine: kill bottom angles, scale winners, fix the leakiest funnel step first.
Guardrails: no outbound sends without approval; respect consent and do-not-contact lists.

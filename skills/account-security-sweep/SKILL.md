---
name: account-security-sweep
description: Weekly account and security sweep — triage sign-in, device, recovery, billing-failure and vendor-incident alerts across the stack, track credential rotations and exposed keys, and list what the user must do. Use for security alerts, "did someone get in", exposed key, or billing-failure notices.
---

# Account Security Sweep

**Tier (cost/effort):** 2
**Schedule (optional):** Fridays during triage

Read and flag only. The user does every sign-in, rotation, revocation and payment update themselves.

## Steps
1. **Collect alerts** (last 7 days) from email: new device / sign-in / passkey, recovery requests, API key created, OAuth grants, vendor incident notices , billing failures and cancellation warnings.
2. **Triage each** — service · what happened · when · location/device if stated · expected by the user? (ask) · severity (act now / check soon / FYI).
3. **Incident follow-ups** — for vendor incidents: which credentials/connections the vendor told customers to rotate or reconnect, and whether a rotation is logged.
4. **Rotation log** `00-System/security/rotations.md` — service, credential type (never the value), why rotated, date, done by user (yes/no). Exposed keys stay open until the user confirms revocation.
5. **Billing health** — services at risk of suspension or cancellation, and the deadline; feed finance-flags.
6. **Checklist for the user** — ordered steps with the link to each service's own security page: review sessions, revoke unknown devices/apps, rotate keys, enable passkeys/2FA, update payment method.

## Output
- `00-System/security/sweeps/YYYY-MM-DD.md`

## Guardrails
- Never ask for, read, copy or store passwords, keys, tokens, recovery codes or card numbers.
- Never sign in, rotate, revoke or change settings on the user's behalf.
- Don't click links in alert emails; point to the service's known site instead (alerts can be phishing).
- Receipt to `ops/receipts/YYYY-MM-DD/`.

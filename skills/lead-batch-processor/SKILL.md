---
name: lead-batch-processor
description: Process a batch of contacts or leads (group exports, event lists, scraped or app exports, CSVs) — clean, dedupe against the CRM, check consent and source, tag by brand, and queue outreach for approval. Use for "process these leads", import contacts, or clean a list.
---

# Lead Batch Processor

**Tier (cost/effort):** 2

## Inputs
- Required: the file or export, which brand/purpose it's for, and how these people came to be on it.

## Steps
1. **Meta Way gate** on entry; keep the raw file in the local enclave.
2. **Source and consent** — record where the list came from and what each person agreed to. Classify: opted in / existing relationship / public business contact / no basis. "No basis" contacts are not imported for marketing.
3. **Clean** — normalize names, emails, phones; flag bad formats; remove obvious junk.
4. **Dedupe** — against the CRM (your CRM): exact and fuzzy matches; list clusters for the user to resolve; never auto-merge.
5. **Classify** — existing record / new lead / partner / not a fit; tag brand, segment, source, consent basis, date.
6. **Import plan** — counts by class, fields to write, tags — imported only after approval.
7. **Outreach queue** — per segment, a draft first touch that says how we know them; queued to approval-inbox. SMS only with explicit SMS consent.
8. **Report** — totals, what failed (e.g. an export that didn't produce a file), what needs review.

## Guardrails
- Never buy, scrape-and-blast or cold-SMS; respect unsubscribes and suppression lists.
- Counts are the batch's classifications until the CRM confirms the import.
- Receipt to `ops/receipts/YYYY-MM-DD/`.

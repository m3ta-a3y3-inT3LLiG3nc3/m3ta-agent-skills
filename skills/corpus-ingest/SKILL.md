---
name: corpus-ingest
description: M3ta-OS ingestion pipeline — move PDFs, links, videos, emails and notes through ingest, assimilate and vectorize into the local corpus and vault, with provenance and dedupe. Use for "ingest this", "add to my brain", batch imports, or fixing the corpus.
---

# Corpus Ingest

**Tier (cost/effort):** 2 (batch work can be 3)
**Schedule (optional):** with the daily daily digest routine

Follows the fleet rule: external PDFs, links and videos go through ingestion → assimilation → vectorization into the local corpus. Pairs with source-intel (which turns a source into a brief) — this skill makes it permanent and searchable.

## Steps
1. **Meta Way gate** — local-first; private items stay in the local enclave.
2. **Ingest** — capture the raw item to `raw/YYYY/MM/` with a sidecar: source URL/path, date captured, author, how obtained, rights note (own / licensed / public / third-party copyrighted — personal reference only).
3. **Dedupe** — hash and title match against the corpus; duplicates link to the canonical copy and the extra goes to Archive.
4. **Assimilate** — write a wiki note in the right area: summary in our own words, key facts with provenance, entities (people, brands, tools) linked with [[links]], decisions/actions found, and which brands it matters to. Never paste long copyrighted text into notes.
5. **Vectorize** — chunk the note (and the raw text when rights allow) into the local vector store (your configured vector store) with metadata: source, area, brand, date, privacy level. Local embedding model first.
6. **Index** — update the area's `index.md` (vault-index) and add follow-ups to ops.
7. **Report** — items ingested, duplicates, failures (with reason), and anything that needs the user (paywalled, private, unclear rights).

## Guardrails
- Secrets found in sources are masked before saving and flagged to account-security-sweep.
- Private/enclave items never go to a cloud embedding model.
- Receipt to `ops/receipts/YYYY-MM-DD/`.

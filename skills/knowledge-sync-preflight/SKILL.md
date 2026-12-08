---
name: knowledge-sync-preflight
description: Fail-closed checks before pushing skills or knowledge into a shared agent brain (Orbit, a team knowledge base, a RAG index) that every agent reads — validate, check for drift, scan for secrets and private folders, push only what changed, and record the manifest. Use before any sync of skills or knowledge to a shared system.
---

# Knowledge sync preflight

A bad push to a shared brain is read by every agent on every run. Any failed check stops the push.

## Steps
1. **Validate** the source (schema/frontmatter for every file; skill-lint for skills). Any error → stop.
2. **Manifest**: build the list of files with hashes; if it differs from the committed manifest, rebuild and commit it.
3. **Deny filter + secrets scan** on changed files: private folders (`_private/`, `50-Private/` or yours), credentials files, endpoint URLs, tokens, keys, phone numbers, private IPs, people who haven't consented to be shared (private_scan + gitleaks). Any hit → stop.
4. **Diff** against the last pushed manifest; push only changed entries.
5. **Push**: skills via the platform's skill-save call; knowledge files with a stable reference (their path) so they version in place.
6. **Record** the pushed manifest hash and a receipt. Exit non-zero on any failure.

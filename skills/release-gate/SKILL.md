---
name: release-gate
description: The checks a change passes before it ships — tests, a secrets scan, a cold-context review, and a human yes for anything outward-facing. Use before merging, deploying or publishing.
---

# Release gate

1. **Build and test**: run the repo's own commands (`pnpm test` / `swift test` / `python3 -m unittest`). Record pass/fail counts, not "looks fine".
2. **Secrets**: `gitleaks detect --no-git -s .` (better still, run it in a pre-push hook).
3. **Cold review**: a reviewer with no prior context (a fresh agent session works) reads only the spec and the diff and lists findings. The author resolves each one: fix it, or say why not.
4. **Human gate**: anything that sends, publishes, deploys, merges, changes DNS, moves money or deletes data waits for the owner's explicit approval, naming the action and the target.
5. Post the gate record (commit, test counts, findings, approval) where your team tracks work, and link it on the issue.

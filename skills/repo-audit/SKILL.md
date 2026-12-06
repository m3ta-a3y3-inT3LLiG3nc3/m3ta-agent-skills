---
name: repo-audit
description: Find uncommitted work, local-only branches, detached HEADs and broken git worktrees across the working copies on a machine. Read-only. Use weekly, before a cleanup, or when asked "what is in flight?"
---

# Repo audit

Use weekly, and before any cleanup, consolidation or "what is in flight?" question.

1. Run `python3 scripts/repo_audit.py ~/repos ~/Projects --depth 3` (any number of roots; add `--json` for machine output). It never writes, fetches or pushes.
2. Sort the findings:
   - **broken worktree**: the folder's `.git` points at a path that no longer exists. Work in it cannot be committed until it is repaired (`git worktree repair` from the main repo) or re-cloned. Ask before touching it.
   - **uncommitted work**: list the files (`git -C PATH status --short`) and name who owns the branch (a naming scheme like `agent/<who>/<task>` makes this easy).
   - **no upstream / detached HEAD**: work that exists only on this disk.
3. Open one issue per repo with real risk (as a draft) and post a short summary to wherever your team or agents log results.
4. Never commit, stash, reset, push or delete on someone else's branch.

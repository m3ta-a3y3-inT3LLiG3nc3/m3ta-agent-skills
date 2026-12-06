#!/usr/bin/env python3
"""Read-only audit of git working copies under one or more roots.

For each git repo found (depth-limited), reports: branch, last commit,
uncommitted changes, untracked files, broken worktree links, and whether
the branch has an upstream. Never writes, fetches, or pushes.

Usage: repo_audit.py ROOT [ROOT ...] [--depth N] [--json]
"""
import argparse
import json
import os
import subprocess
import sys

SKIP = {"node_modules", ".venv", "venv", "dist", "build", ".next", ".turbo", "target"}


def git(path, *args):
    try:
        out = subprocess.run(["git", "-C", path, *args], capture_output=True,
                             text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 1, str(exc)
    return out.returncode, (out.stdout if out.returncode == 0 else out.stderr).strip()


def find_repos(root, depth):
    root = os.path.abspath(root)
    base = root.rstrip(os.sep).count(os.sep)
    for cur, dirs, files in os.walk(root):
        if ".git" in dirs or ".git" in files:
            yield cur
            dirs[:] = []
            continue
        if cur.count(os.sep) - base >= depth:
            dirs[:] = []
            continue
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]


def broken_gitfile(path):
    """A worktree's .git is a file 'gitdir: X'. Report X if it does not exist."""
    gitfile = os.path.join(path, ".git")
    if not os.path.isfile(gitfile):
        return None
    with open(gitfile, encoding="utf-8", errors="replace") as fh:
        line = fh.read().strip()
    if line.startswith("gitdir:"):
        target = line.split(":", 1)[1].strip()
        if not os.path.isabs(target):
            target = os.path.normpath(os.path.join(path, target))
        if not os.path.exists(target):
            return target
    return None


def audit(path):
    rec = {"path": path, "issues": []}
    dangling = broken_gitfile(path)
    if dangling:
        rec["issues"].append("broken worktree: .git points to missing " + dangling)
        return rec
    rc, branch = git(path, "rev-parse", "--abbrev-ref", "HEAD")
    if rc:
        rec["issues"].append("not a working git repo: " + branch.splitlines()[0] if branch else "git error")
        return rec
    rec["branch"] = branch
    rc, last = git(path, "log", "-1", "--format=%h %cs %s")
    rec["last_commit"] = last if rc == 0 else None
    rc, status = git(path, "status", "--porcelain")
    lines = status.splitlines() if rc == 0 else []
    rec["modified"] = sum(1 for l in lines if not l.startswith("??"))
    rec["untracked"] = sum(1 for l in lines if l.startswith("??"))
    if rec["modified"] or rec["untracked"]:
        rec["issues"].append(f"uncommitted work: {rec['modified']} modified, {rec['untracked']} untracked")
    rc, upstream = git(path, "rev-parse", "--abbrev-ref", "@{u}")
    rec["upstream"] = upstream if rc == 0 else None
    if rc and branch != "HEAD":
        rec["issues"].append("branch has no upstream (work is local only)")
    if branch == "HEAD":
        rec["issues"].append("detached HEAD")
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--depth", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    results = []
    for root in args.roots:
        if os.path.isdir(root):
            results.extend(audit(p) for p in find_repos(root, args.depth))
    if args.json:
        json.dump(results, sys.stdout, indent=2)
        print()
    else:
        for r in results:
            mark = "!!" if r["issues"] else "ok"
            print(f"[{mark}] {r['path']}  {r.get('branch', '')}  {r.get('last_commit') or ''}")
            for issue in r["issues"]:
                print("      - " + issue)
        print(f"\n{len(results)} repos, {sum(1 for r in results if r['issues'])} with issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())

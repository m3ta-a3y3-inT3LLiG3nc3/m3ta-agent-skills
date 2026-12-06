#!/usr/bin/env python3
"""Read-only drift check for an Obsidian-style markdown vault.

Finds:
  1. [[wikilinks]] whose target note does not exist anywhere in the vault.
  2. Ports claimed by more than one service across the scanned notes
     (table rows or lines that mention a port next to a service name).
  3. Notes that mention a component listed as retired in --retired.

Usage: docs_drift.py VAULT [--folders A B ...] [--retired Plane OpenClaw ...] [--json]
Writes nothing.
"""
import argparse
import json
import os
import re
import sys

WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
PORT_ROW = re.compile(r"(?:127\.0\.0\.1:|localhost:|`|:)(\d{4,5})\b")
SKIP_DIRS = {".obsidian", ".git", ".smart-env", "node_modules", ".trash", "90-Quarantine", "99-Archive"}


def iter_notes(vault, folders):
    roots = [os.path.join(vault, f) for f in folders] if folders else [vault]
    for root in roots:
        for cur, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                if name.endswith(".md"):
                    yield os.path.join(cur, name)


def note_index(vault):
    """All note names (with and without folder) that a wikilink can resolve to."""
    names = set()
    for cur, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            stem, ext = os.path.splitext(name)
            rel = os.path.relpath(os.path.join(cur, stem), vault)
            names.add(stem.lower())
            names.add(rel.lower())
            if ext != ".md":
                names.add(name.lower())
                names.add(os.path.relpath(os.path.join(cur, name), vault).lower())
    return names


def check(vault, folders=None, retired=None):
    index = note_index(vault)
    missing, ports, retired_hits = [], {}, []
    retired = [r for r in (retired or []) if r]
    for path in iter_notes(vault, folders):
        rel = os.path.relpath(path, vault)
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        for target in WIKILINK.findall(text):
            t = target.strip().lower()
            if t.endswith(".md"):
                t = t[:-3]
            if t and t not in index and os.path.basename(t) not in index:
                missing.append({"note": rel, "link": target.strip()})
        for line in text.splitlines():
            if "|" not in line and "http" not in line:
                continue
            for port in set(PORT_ROW.findall(line)):
                label = re.sub(r"[*`|]", " ", line)
                label = re.sub(r"\s+", " ", label).strip()[:90]
                ports.setdefault(port, set()).add((rel, label))
        for word in retired:
            if re.search(r"\b" + re.escape(word) + r"\b", text, re.I):
                retired_hits.append({"note": rel, "component": word})
    conflicts = {p: sorted(v) for p, v in ports.items() if len({l for _, l in v}) > 1}
    return {"missing_links": missing, "port_conflicts": conflicts, "retired_mentions": retired_hits}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("vault")
    ap.add_argument("--folders", nargs="*", default=None)
    ap.add_argument("--retired", nargs="*", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    res = check(a.vault, a.folders, a.retired)
    if a.json:
        json.dump(res, sys.stdout, indent=2)
        print()
        return 0
    print(f"Missing wikilink targets: {len(res['missing_links'])}")
    for m in res["missing_links"][:50]:
        print(f"  {m['note']} -> [[{m['link']}]]")
    print(f"\nPorts described more than one way: {len(res['port_conflicts'])}")
    for port, rows in sorted(res["port_conflicts"].items()):
        print(f"  :{port}")
        for note, label in rows[:4]:
            print(f"     {note}: {label}")
    print(f"\nMentions of retired components: {len(res['retired_mentions'])}")
    for r in res["retired_mentions"][:30]:
        print(f"  {r['note']}: {r['component']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

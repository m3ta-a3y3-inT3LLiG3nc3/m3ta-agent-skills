#!/usr/bin/env python3
"""Lint a folder of agent skills (each skills/<name>/SKILL.md) and an optional skills.sh.json.

usage: skill_lint.py PATH [--json]
PATH may be a repo root (with skills/ and skills.sh.json) or a folder of skill folders.
"""
import argparse, glob, json, os, re, sys

try:
    import yaml  # type: ignore
except Exception:  # PyYAML is optional
    yaml = None

SECRET_RE = re.compile(r"(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}"
                       r"|xox[abpr]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{30,})")
TRIGGER_RE = re.compile(r"\buse (it |this )?(when|for|to|before|after|on|as|at|whenever|any time|anytime|if|during|weekly|daily|monthly)\b|\bwhen (asked|you|the|a)\b", re.I)
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"(?<![\w/.])((?:scripts|references|assets|templates)/[\w./-]+\.\w+)")


def parse_frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, "missing frontmatter (--- ... ---) at top of file"
    raw = m.group(1)
    if yaml:
        try:
            data = yaml.safe_load(raw)
            if not isinstance(data, dict):
                return None, "frontmatter is not a mapping"
            return data, None
        except Exception as e:
            return None, "YAML error: " + str(e).splitlines()[0]
    data, key = {}, None
    for line in raw.splitlines():
        km = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if km:
            key, val = km.group(1), km.group(2)
            if val and val[0] not in "\"'>|" and ": " in val:
                return None, f"unquoted ': ' in value of '{key}' (quote it or use >-)"
            data[key] = val.strip("\"'") if val not in (">-", ">", "|", "|-") else ""
        elif key and line.startswith((" ", "\t")):
            data[key] = (data[key] + " " + line.strip()).strip()
    return data, None


def lint(path):
    root = path
    skills_dir = os.path.join(path, "skills") if os.path.isdir(os.path.join(path, "skills")) else path
    findings, names = [], {}

    def add(level, where, msg):
        findings.append({"level": level, "where": where, "message": msg})

    files = sorted(glob.glob(os.path.join(skills_dir, "*", "SKILL.md")))
    if not files:
        add("error", skills_dir, "no */SKILL.md found")
    for f in files:
        folder = os.path.basename(os.path.dirname(f))
        rel = os.path.relpath(f, root)
        text = open(f, encoding="utf-8", errors="replace").read()
        data, err = parse_frontmatter(text)
        if err:
            add("error", rel, err)
            continue
        name = str(data.get("name", "")).strip()
        desc = " ".join(str(data.get("description", "")).split())
        if not name:
            add("error", rel, "name missing")
        elif name != folder:
            add("error", rel, f"name '{name}' does not match folder '{folder}'")
        elif not NAME_RE.match(name):
            add("error", rel, f"name '{name}' should be lowercase words joined by hyphens")
        if name:
            if name in names:
                add("error", rel, f"duplicate name, also in {names[name]}")
            names[name] = rel
        if not desc:
            add("error", rel, "description missing")
        else:
            if len(desc) > 1024:
                add("warn", rel, f"description is {len(desc)} chars (keep under 1024)")
            if len(desc) < 60:
                add("warn", rel, "description is very short; say what it does and when to use it")
            if not TRIGGER_RE.search(desc):
                add("warn", rel, "description has no 'use when/for/to...' trigger")
        base = os.path.dirname(f)
        for p in sorted(set(PATH_RE.findall(text))):
            if not os.path.exists(os.path.join(base, p)) and not os.path.exists(os.path.join(root, p)):
                add("error", rel, f"mentions '{p}' but it does not exist")
        for dirpath, _, fnames in os.walk(base):
            for fn in fnames:
                fp = os.path.join(dirpath, fn)
                try:
                    if SECRET_RE.search(open(fp, encoding="utf-8", errors="ignore").read()):
                        add("error", os.path.relpath(fp, root), "looks like it contains a secret or key")
                except OSError:
                    pass
    cfg = os.path.join(root, "skills.sh.json")
    if os.path.exists(cfg):
        try:
            c = json.load(open(cfg))
        except Exception as e:
            add("error", "skills.sh.json", f"invalid JSON: {e}")
            c = None
        if c is not None:
            groups = c.get("groupings")
            if not isinstance(groups, list) or not groups:
                add("error", "skills.sh.json", "groupings must be a non-empty list")
                groups = []
            seen = {}
            norm = lambda s: re.sub(r"[\s_]+", "-", s.strip().lower())
            for i, g in enumerate(groups):
                t = (g or {}).get("title")
                sk = (g or {}).get("skills") or []
                if not t or not sk:
                    add("error", "skills.sh.json", f"group {i + 1} needs a title and at least one skill")
                for s in sk:
                    n = norm(s)
                    if n not in names:
                        add("warn", "skills.sh.json", f"group '{t}' lists '{s}', which is not a skill here")
                    if n in seen:
                        add("warn", "skills.sh.json", f"'{s}' is in '{seen[n]}' and '{t}' (first group wins)")
                    seen.setdefault(n, t)
            if len(groups) > 50:
                add("warn", "skills.sh.json", "only the first 50 groups are used")
            loose = sorted(set(names) - set(seen))
            if loose:
                add("info", "skills.sh.json", "not in any group (shown under Other skills): " + ", ".join(loose))
    return files, findings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    files, findings = lint(a.path)
    errors = sum(1 for x in findings if x["level"] == "error")
    if a.json:
        print(json.dumps({"skills": len(files), "findings": findings}, indent=2))
    else:
        for x in findings:
            print(f"{x['level'].upper():5} {x['where']}: {x['message']}")
        warns = sum(1 for x in findings if x["level"] == "warn")
        print(f"\n{len(files)} skills checked: {errors} errors, {warns} warnings"
              + ("" if yaml else " (PyYAML not installed: using the built-in strict check)"))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

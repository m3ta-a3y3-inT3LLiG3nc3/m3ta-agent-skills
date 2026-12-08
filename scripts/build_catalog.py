#!/usr/bin/env python3
"""Build catalog.json and llms.txt from skills/*/SKILL.md and skills.sh.json.
Run from the repo root after adding or editing skills:  python3 scripts/build_catalog.py
"""
import json, os, re, glob

REPO = "m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    raw = m.group(1) if m else ""
    try:
        import yaml
        return yaml.safe_load(raw) or {}
    except Exception:
        out, key = {}, None
        for line in raw.splitlines():
            km = re.match(r"^([\w-]+):\s*(.*)$", line)
            if km:
                key = km.group(1); out[key] = km.group(2).strip().strip('"')
            elif key:
                out[key] = (out[key] + " " + line.strip()).strip()
        return out


groups = {}
cfg = json.load(open("skills.sh.json"))
for g in cfg["groupings"]:
    for s in g["skills"]:
        groups.setdefault(s, g["title"])

skills = []
for f in sorted(glob.glob("skills/*/SKILL.md")):
    d = front(open(f, encoding="utf-8").read())
    name = os.path.basename(os.path.dirname(f))
    folder = os.path.dirname(f)
    extras = sorted(os.path.relpath(p, folder) for p in glob.glob(folder + "/**/*", recursive=True)
                    if os.path.isfile(p) and not p.endswith("SKILL.md") and "__pycache__" not in p)
    skills.append({"name": name, "group": groups.get(name, "Other"),
                   "description": " ".join(str(d.get("description", "")).split()),
                   "path": f, "url": f"{RAW}/{f}", "files": extras})

catalog = {"repo": f"https://github.com/{REPO}", "count": len(skills),
           "install_everywhere": f"npx skills add {REPO} --skill '*' -g -a '*' -y",
           "update_everywhere": "npx skills update -g -y",
           "groups": [g["title"] for g in cfg["groupings"]], "skills": skills}
open("catalog.json", "w").write(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")

lines = [f"# M3ta agent skills ({len(skills)} skills)", "",
         "> The M3ta-OS global skills brain. Each skill is a SKILL.md with instructions an AI agent follows. "
         "Read a skill's URL to load it; follow its steps and guardrails.", "",
         f"Install for every agent on a machine: `{catalog['install_everywhere']}`", "",
         f"Machine-readable catalog: {RAW}/catalog.json", ""]
for title in catalog["groups"] + ["Other"]:
    items = [s for s in skills if s["group"] == title]
    if not items:
        continue
    lines.append(f"## {title}")
    for s in items:
        lines.append(f"- [{s['name']}]({s['url']}): {s['description']}")
    lines.append("")
open("llms.txt", "w").write("\n".join(lines))
print(f"catalog.json and llms.txt written: {len(skills)} skills")

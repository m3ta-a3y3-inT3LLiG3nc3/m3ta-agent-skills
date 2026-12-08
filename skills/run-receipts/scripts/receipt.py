#!/usr/bin/env python3
"""Create run receipts and summarise a receipts folder. Standard library only.

  receipt.py new --root ops/receipts --skill NAME --status ok|partial|failed|blocked
                 [--failure-class auth] [--corrections 0] [--minutes 5] [--summary "text"]
  receipt.py summary --root ops/receipts [--days 7] [--json]
"""
import argparse, datetime as dt, json, os, re, sys
from collections import Counter, defaultdict

STATUSES = {"ok", "partial", "failed", "blocked"}


def parse_front(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.split("#", 1)[0].strip()
    return out


def cmd_new(a):
    if a.status not in STATUSES:
        sys.exit(f"status must be one of {sorted(STATUSES)}")
    now = dt.datetime.now().astimezone()
    folder = os.path.join(a.root, now.strftime("%Y-%m-%d"))
    os.makedirs(folder, exist_ok=True)
    slug = re.sub(r"[^a-z0-9-]+", "-", a.skill.lower()).strip("-")
    path = os.path.join(folder, f"{now.strftime('%H%M')}-{slug}.md")
    n = 2
    while os.path.exists(path):
        path = os.path.join(folder, f"{now.strftime('%H%M')}-{slug}-{n}.md"); n += 1
    body = f"""---
skill: {a.skill}
status: {a.status}
started: {now.isoformat(timespec='seconds')}
minutes: {a.minutes}
failure_class: {a.failure_class or ''}
corrections: {a.corrections}
---
## Did
- {a.summary or ''}
## Outputs
-
## Failed / skipped
-
## Lesson
-
"""
    with open(path, "w") as f:
        f.write(body)
    print(path)


def cmd_summary(a):
    cutoff = dt.date.today() - dt.timedelta(days=a.days)
    per = defaultdict(lambda: {"runs": 0, "ok": 0, "partial": 0, "failed": 0, "blocked": 0,
                               "corrections": 0, "classes": Counter()})
    if not os.path.isdir(a.root):
        sys.exit(f"no such folder: {a.root}")
    for day in sorted(os.listdir(a.root)):
        try:
            d = dt.date.fromisoformat(day)
        except ValueError:
            continue
        if d < cutoff:
            continue
        for name in os.listdir(os.path.join(a.root, day)):
            if not name.endswith(".md"):
                continue
            fm = parse_front(open(os.path.join(a.root, day, name), encoding="utf-8", errors="replace").read())
            s = per[fm.get("skill") or "unknown"]
            s["runs"] += 1
            st = fm.get("status", "")
            if st in STATUSES:
                s[st] += 1
            try:
                s["corrections"] += int(fm.get("corrections") or 0)
            except ValueError:
                pass
            if fm.get("failure_class"):
                s["classes"][fm["failure_class"]] += 1
    rows = []
    for skill, s in per.items():
        bad = s["failed"] + s["partial"]
        rows.append({"skill": skill, "runs": s["runs"], "ok": s["ok"], "partial": s["partial"],
                     "failed": s["failed"], "blocked": s["blocked"], "corrections": s["corrections"],
                     "problem_rate": round(bad / s["runs"], 2) if s["runs"] else 0,
                     "top_failure": s["classes"].most_common(1)[0][0] if s["classes"] else ""})
    rows.sort(key=lambda r: (-r["problem_rate"], -r["corrections"], -r["runs"]))
    if a.json:
        print(json.dumps(rows, indent=2)); return
    print(f"Receipts in the last {a.days} days: {sum(r['runs'] for r in rows)} runs, {len(rows)} skills")
    print(f"{'skill':28} runs  ok part fail blkd corr  rate  top failure")
    for r in rows:
        print(f"{r['skill'][:28]:28} {r['runs']:4} {r['ok']:3} {r['partial']:4} {r['failed']:4} "
              f"{r['blocked']:4} {r['corrections']:4}  {r['problem_rate']:.2f}  {r['top_failure']}")
    flagged = [r["skill"] for r in rows if r["problem_rate"] >= 0.25 or r["corrections"] >= 2]
    if flagged:
        print("\nAnneal candidates (problem rate >= 25% or 2+ corrections): " + ", ".join(flagged))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("--root", default="ops/receipts")
    n.add_argument("--skill", required=True)
    n.add_argument("--status", required=True)
    n.add_argument("--failure-class", default="")
    n.add_argument("--corrections", type=int, default=0)
    n.add_argument("--minutes", type=int, default=0)
    n.add_argument("--summary", default="")
    s = sub.add_parser("summary")
    s.add_argument("--root", default="ops/receipts")
    s.add_argument("--days", type=int, default=7)
    s.add_argument("--json", action="store_true")
    a = p.parse_args()
    cmd_new(a) if a.cmd == "new" else cmd_summary(a)


if __name__ == "__main__":
    main()

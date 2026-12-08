#!/usr/bin/env python3
"""Scan a folder for details that should not go public: your own private terms
(names, brands, project codes) plus emails, phone numbers, private IPs, home paths,
UUID-like IDs and key-like strings. Prints file:line: hit. Exit 1 if anything found.

usage: private_scan.py PATH [--terms FILE] [--ignore TERM ...]
"""
import argparse, os, re, sys

PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)"),
    "private_ip": re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"),
    "home_path": re.compile(r"(?:/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+|C:\\\\Users\\\\[^\\\\\s]+)"),
    "uuid_like": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I),
    "key_like": re.compile(r"(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[abpr]-[A-Za-z0-9-]{10,}"
                           r"|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".js", ".ts", ".sh", ".toml", ".html", ".css", ".csv"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--terms", help="file with one private term per line (# comments allowed)")
    ap.add_argument("--ignore", nargs="*", default=["noreply@anthropic.com", "users.noreply.github.com"],
                    help="exact strings to ignore (default ignores commit-bot emails)")
    a = ap.parse_args()
    terms = []
    if a.terms:
        for line in open(a.terms, encoding="utf-8"):
            line = line.split("#", 1)[0].strip()
            if line:
                terms.append(line)
    def wrap(t):  # whole-word match when the term starts/ends with a word character
        return (r"\b" if t[:1].isalnum() else "") + re.escape(t) + (r"\b" if t[-1:].isalnum() else "")
    term_re = re.compile("|".join(wrap(t) for t in terms), re.I) if terms else None
    hits = 0
    for dirpath, dirs, files in os.walk(a.path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT and fn not in ("LICENSE", "README"):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                lines = open(fp, encoding="utf-8", errors="ignore").read().splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines, 1):
                found = []
                if term_re:
                    found += [("term", m.group(0)) for m in term_re.finditer(line)]
                for kind, rx in PATTERNS.items():
                    found += [(kind, m.group(0)) for m in rx.finditer(line)]
                for kind, val in found:
                    if any(ig.lower() in val.lower() or ig.lower() in line.lower() for ig in a.ignore):
                        continue
                    hits += 1
                    print(f"{os.path.relpath(fp, a.path)}:{i}: {kind}: {val}")
    print(f"\n{hits} possible private detail(s) found" if hits else "No private details found.")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()

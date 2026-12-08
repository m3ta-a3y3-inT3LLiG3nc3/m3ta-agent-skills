#!/usr/bin/env python3
"""Count design tokens in CSS files: colors, font families, font sizes, radii, shadows, custom properties.

usage: extract_tokens.py FILE.css [FILE.css ...] [--top 20] [--json]
"""
import argparse, colorsys, json, re, sys
from collections import Counter

HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
RGB = re.compile(r"rgba?\(\s*([\d.]+%?)[\s,]+([\d.]+%?)[\s,]+([\d.]+%?)(?:[\s,/]+([\d.]+%?))?\s*\)")
HSL = re.compile(r"hsla?\(\s*([\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%(?:[\s,/]+([\d.]+%?))?\s*\)")
DECL = lambda prop: re.compile(prop + r"\s*:\s*([^;}{]+)", re.I)
VAR = re.compile(r"(--[\w-]+)\s*:\s*([^;}{]+)")


def to_hex(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, round(v))) for v in (r, g, b)))


def chan(v):
    return float(v[:-1]) * 2.55 if v.endswith("%") else float(v)


def colors(css):
    out = Counter()
    for m in HEX.finditer(css):
        h = m.group(0)[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h[:3])
        out["#" + h[:6].lower()] += 1
    for m in RGB.finditer(css):
        out[to_hex(chan(m.group(1)), chan(m.group(2)), chan(m.group(3)))] += 1
    for m in HSL.finditer(css):
        r, g, b = colorsys.hls_to_rgb(float(m.group(1)) / 360, float(m.group(3)) / 100, float(m.group(2)) / 100)
        out[to_hex(r * 255, g * 255, b * 255)] += 1
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    css = ""
    for f in a.files:
        css += open(f, encoding="utf-8", errors="ignore").read() + "\n"
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    clean = lambda s: " ".join(s.replace("!important", "").split())
    fams = Counter(clean(v).split(",")[0].strip("'\" ") for v in DECL(r"font-family").findall(css))
    for v in DECL(r"(?<![-\w])font").findall(css):
        if "," in v or re.search(r"\b(serif|sans-serif|monospace)\b", v):
            parts = re.split(r"\s(?=['\"A-Za-z][^,]*,)", clean(v))
            fams[parts[-1].split(",")[0].strip("'\" ")] += 1
    result = {
        "files": a.files,
        "colors": colors(css).most_common(a.top),
        "font_families": [x for x in fams.most_common(a.top) if x[0] and not x[0].startswith("var(")],
        "font_sizes": Counter(clean(v) for v in DECL(r"font-size").findall(css)).most_common(a.top),
        "radii": Counter(clean(v) for v in DECL(r"border-radius").findall(css)).most_common(a.top),
        "shadows": Counter(clean(v) for v in DECL(r"box-shadow").findall(css) if clean(v) != "none").most_common(a.top),
        "custom_properties": sorted({k: clean(v) for k, v in VAR.findall(css)}.items())[: a.top * 5],
    }
    if a.json:
        print(json.dumps(result, indent=2)); return
    for key in ("colors", "font_families", "font_sizes", "radii", "shadows"):
        print(f"\n## {key.replace('_', ' ')}")
        for val, n in result[key]:
            print(f"  {n:5}  {val}")
    print("\n## custom properties")
    for k, v in result["custom_properties"]:
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()

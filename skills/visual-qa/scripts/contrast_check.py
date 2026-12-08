#!/usr/bin/env python3
"""WCAG 2.x contrast ratio for foreground/background color pairs.

usage: contrast_check.py FG BG [FG BG ...]      colors as #rgb, #rrggbb or r,g,b
       contrast_check.py --palette "#0E0A12" "#D6CDBF" "#D4585C" ...   (every pair)
"""
import argparse, itertools, sys


def parse(c):
    c = c.strip()
    if "," in c:
        r, g, b = (int(x) for x in c.split(",")[:3])
        return r, g, b
    c = c.lstrip("#")
    if len(c) in (3, 4):
        c = "".join(ch * 2 for ch in c[:3])
    if len(c) < 6:
        raise ValueError(f"bad color: {c}")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    a, b = sorted((lum(parse(fg)), lum(parse(bg))), reverse=True)
    return (a + 0.05) / (b + 0.05)


def verdict(r):
    if r >= 7:
        return "AAA text"
    if r >= 4.5:
        return "AA text"
    if r >= 3:
        return "large text / UI only"
    return "FAIL"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colors", nargs="*")
    ap.add_argument("--palette", nargs="+")
    a = ap.parse_args()
    if a.palette:
        pairs = list(itertools.combinations(a.palette, 2))
    else:
        if len(a.colors) < 2 or len(a.colors) % 2:
            ap.error("give colors in FG BG pairs")
        pairs = list(zip(a.colors[0::2], a.colors[1::2]))
    fails = 0
    for fg, bg in pairs:
        r = ratio(fg, bg)
        v = verdict(r)
        fails += v == "FAIL"
        print(f"{fg:>9} on {bg:<9} {r:5.2f}:1  {v}")
    sys.exit(1 if fails and not a.palette else 0)


if __name__ == "__main__":
    main()

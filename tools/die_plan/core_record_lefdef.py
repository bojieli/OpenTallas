#!/usr/bin/env python3
"""core_record_lefdef.py BOUND.lef RECORD.def : signal pins and outline of the bound view vs the routed database of record
(the DEF's UNITS, DIEAREA and PINS sections suffice).  Exit 1 on any difference."""
import json
import re
import sys
from pathlib import Path


def lefpins(t):
    L = {}
    for m in re.finditer(r"^\s*PIN (\S+)\s*\n(.*?)^\s*END \1\s*$", t, re.M | re.S):
        if re.search(r"USE (POWER|GROUND)", m[2]) or re.match(r"(VDD|VSS)$", m[1]): continue
        sh, layer = [], None
        for tok in re.finditer(r"LAYER (\S+) ;|RECT\s+(?:MASK \d+\s+)?([\d.-]+) ([\d.-]+) ([\d.-]+) ([\d.-]+)", m[2]):
            if tok[1]: layer = tok[1]
            else: sh.append((layer, *map(float, tok.groups()[1:])))
        L[m[1].replace("\\", "")] = sh
    return L
def defpins(t):
    u = int(re.search(r"UNITS DISTANCE MICRONS (\d+)", t)[1]); D = {}
    for stmt in re.split(r"\n\s+- ", t)[1:]:
        n = stmt.split()[0].replace("\\", "")
        if re.search(r"USE (POWER|GROUND)", stmt) or n in ("VDD", "VSS"): continue
        sh = []
        for port in re.split(r"\+ PORT", stmt):
            pl = re.search(r"(?:PLACED|FIXED) \( (-?\d+) (-?\d+) \) (\w+)", port)
            for l, x0, y0, x1, y1 in re.findall(r"LAYER (\S+)(?: [+ A-Z]+\d+)? \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)", port):
                if pl:
                    o = pl[3]; a, b, c, d = map(int, (x0, y0, x1, y1))
                    pts = [(a, b), (c, d)]
                    if o == "S": pts = [(-x, -y) for x, y in pts]
                    elif o == "FN": pts = [(-x, y) for x, y in pts]
                    elif o == "FS": pts = [(x, -y) for x, y in pts]
                    xs = sorted(int(pl[1]) + x for x, _ in pts); ys = sorted(int(pl[2]) + y for _, y in pts)
                    sh.append((l, xs[0] / u, ys[0] / u, xs[1] / u, ys[1] / u))
        D[n] = sh
    area = re.search(r"DIEAREA ((?:\( -?\d+ -?\d+ \) )+)", t)[1]
    xy = [(int(a) / u, int(b) / u) for a, b in re.findall(r"\( (-?\d+) (-?\d+) \)", area)]
    return D, (max(x for x, _ in xy), max(y for _, y in xy))
def hit(a, b):
    return any(x[0] == y[0] and x[1] <= y[3] + 1e-4 and y[1] <= x[3] + 1e-4 and x[2] <= y[4] + 1e-4 and y[2] <= x[4] + 1e-4 for x in a for y in b)


def compare(lef_text, def_text):
    L, (D, area) = lefpins(lef_text), defpins(def_text)
    size = tuple(map(float, re.search(r"SIZE ([\d.]+) BY ([\d.]+)", lef_text).groups()))
    moved = sorted(n for n in set(L) & set(D) if L[n] and D[n] and not hit(L[n], D[n]))
    r = dict(size=size, area=area, lef_only=sorted(set(L) - set(D)), def_only=sorted(set(D) - set(L)), moved=moved)
    same = not (r["lef_only"] or r["def_only"] or moved) and all(abs(a - b) <= .001 for a, b in zip(size, area))
    r["status"] = "MATCH" if same else "DIFF"
    return r


if __name__ == "__main__":
    out = compare(Path(sys.argv[1]).read_text(), Path(sys.argv[2]).read_text())
    for k in ("lef_only", "def_only", "moved"):
        out["n_" + k], out[k] = len(out[k]), out[k][:8]
    print(json.dumps(out))
    sys.exit(out["status"] != "MATCH")

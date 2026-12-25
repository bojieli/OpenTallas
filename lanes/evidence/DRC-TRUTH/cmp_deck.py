#!/usr/bin/env python3
"""cmp_deck.py SCAN.json WIN_DIR LAYER : my merged-shape S.5 sites against the deck's own parent_only markers (per window), and
against the gating markers (new_markers.jsonl one level above WIN_DIR)"""
import json, re, glob, sys, os, collections
scan = json.load(open(sys.argv[1])); wd = sys.argv[2]; L = sys.argv[3]; cat = L + ".S.5"; H = L == "M4"
wins = {w["i"]: [round(v * 1000) for v in w["bbox"]] for w in json.load(open(os.path.join(wd, "parent_only_windows.json")))}
mine = collections.defaultdict(list)
for o0, o1, g0, g1, a, b in scan["sites"]: mine[(o0, o1)].append((g0, g1, a, b))
def edges(kind):
    out = set()
    for f in glob.glob(os.path.join(wd, kind + "_*.lyrdb")):
        for it in re.finditer(r"<item>(.*?)</item>", open(f).read(), re.S):
            s = it.group(1)
            if "'" + cat + "'" not in s: continue
            n = [round(float(x) * 1000) for x in re.findall(r"-?\d+\.?\d*", re.search(r"<value>([^<]*)</value>", s).group(1))]
            if len(n) >= 4:
                lo, hi, c = (min(n[0], n[2]), max(n[0], n[2]), n[1]) if H else (min(n[1], n[3]), max(n[1], n[3]), n[0])
                out.add((lo, hi, c))
    return out
dk = edges("parent_only")
hit = sum(1 for lo, hi, c in dk if any(c in (g0, g1) for g0, g1, a, b in mine.get((lo, hi), [])))
print(cat, "deck parent_only edges", len(dk), "explained by a scan site", hit, "not explained", len(dk) - hit)
miss = [e for e in dk if not any(e[2] in (g0, g1) for g0, g1, a, b in mine.get((e[0], e[1]), []))][:8]
print("  first unexplained deck edges", miss)
def inwin(o0, o1, g0, g1):
    for x0, y0, x1, y1 in wins.values():
        if H and x0 <= o0 and o1 <= x1 and y0 <= g0 and g1 <= y1: return True
        if not H and y0 <= o0 and o1 <= y1 and x0 <= g0 and g1 <= x1: return True
    return False
tot = inw = found = 0
for (o0, o1), v in mine.items():
    for g0, g1, a, b in v:
        tot += 1
        if inwin(o0, o1, g0, g1):
            inw += 1; found += ((o0, o1, g0) in dk) or ((o0, o1, g1) in dk)
print("  scan sites", tot, "inside deck windows", inw, "of those in the deck parent_only list", found)
nm = os.path.join(os.path.dirname(wd.rstrip("/")), "new_markers.jsonl")
if os.path.exists(nm):
    g = [json.loads(l) for l in open(nm)]; g = [r for r in g if r["category"] == cat]
    k = 0
    for r in g:
        b = [round(v * 1000) for v in r["bbox"]]; lo, hi, c = (b[0], b[2], b[1]) if H else (b[1], b[3], b[0])
        k += any(c in (g0, g1) for g0, g1, a, bb in mine.get((lo, hi), []))
    print("  deck GATING", cat, len(g), "of which also a parent-only scan site", k)

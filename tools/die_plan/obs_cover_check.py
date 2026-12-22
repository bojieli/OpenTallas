#!/usr/bin/env python3
"""obs_cover_check.py -- is every M8+ wire / via box of a counted block covered by OBS in the die-kit abstract?

Cause (KV c11, 12-22): 15 of 78 kit abstracts had no M8/M9 OBS although the counted databases route there, so the die
global router saw M8/M9 over those blocks as free.  The check reads, per type, the M8-M13 wire and via boxes of the
counted database (wires/<type>/wires.tsv from wires.tcl: `kind layer x0 y0 x1 y1 ...`, nm, type frame, header `#DBU n`) and
the OBS rectangles of KIT/abstracts/<type>_part.lef (or <type>.lef; --kit-json maps type -> module).  A box is covered when
the WHOLE box lies inside the union of the OBS (and same-layer pin) rects.

  obs_cover_check.py --kit KITDIR --wires WIRESDIR [--types A,B] [--layers M8,M9,..] [--sample N] [--json OUT]

Default tests EVERY box; --sample N is a screening (RESULT line and JSON say SAMPLED).  Exit 0 only when
every checked type and layer is 100% covered; a type without LEF or wire dump, an empty or malformed dump, or no type at all is a failure, not a skip."""
import argparse
import collections
import json
import os
import random
import re
import sys

LAYERS = ("M8", "M9", "M10", "M11", "M12", "M13")
CELL = 20.0


def lef_layer_rects(path, layers):
    """({layer: [rect um]} of OBS and PIN ports, SIZE (w, h) um) of the first macro of a LEF file"""
    obs = collections.defaultdict(list)
    size = None
    seen = False
    layer = None
    with open(path) as f:
        for line in f:
            s = line.split()
            if not s:
                continue
            if s[0] == "MACRO":
                if seen:
                    break
                seen = True
            elif s[0] == "SIZE" and size is None:
                size = (float(s[1]), float(s[3]))
            elif s[0] == "LAYER" and len(s) > 1:
                layer = s[1]
            elif s[0] in ("OBS", "PORT"):
                layer = None
            elif s[0] == "RECT" and layer in layers:
                v = [float(x) for x in s[1:5]] if s[1] != "MASK" else [float(x) for x in s[3:7]]
                obs[layer].append(tuple(v))
    return obs, size


class Grid:
    def __init__(self, rects):
        self.g = collections.defaultdict(list)
        for r in rects:
            for i in range(int(r[0] // CELL), int(r[2] // CELL) + 1):
                for j in range(int(r[1] // CELL), int(r[3] // CELL) + 1):
                    self.g[(i, j)].append(r)

    def covers(self, box):
        """True when the WHOLE box (x0, y0, x1, y1 um) lies inside the union of the OBS rects"""
        eps = 1e-6
        near = []
        for i in range(int(box[0] // CELL), int(box[2] // CELL) + 1):
            for j in range(int(box[1] // CELL), int(box[3] // CELL) + 1):
                near.extend(self.g.get((i, j), ()))
        left = [box]
        for r in set(near):
            nxt = []
            for x0, y0, x1, y1 in left:
                if r[0] >= x1 - eps or r[2] <= x0 + eps or r[1] >= y1 - eps or r[3] <= y0 + eps:
                    nxt.append((x0, y0, x1, y1))
                    continue
                if x0 < r[0] - eps:
                    nxt.append((x0, y0, r[0], y1))
                if x1 > r[2] + eps:
                    nxt.append((r[2], y0, x1, y1))
                lo, hi = max(x0, r[0]), min(x1, r[2])
                if y0 < r[1] - eps:
                    nxt.append((lo, y0, hi, r[1]))
                if y1 > r[3] + eps:
                    nxt.append((lo, r[3], hi, y1))
            left = nxt
            if not left:
                return True
        return not left


def read_wires(path, layers):
    """({layer: [(x0, y0, x1, y1)] um}, rows) of the dump; an empty dump, a missing #DBU header or a malformed row is a
    ValueError (never silently skipped)"""
    dbu = None
    rows = 0
    out = collections.defaultdict(list)
    with open(path) as f:
        for n, line in enumerate(f, 1):
            if line.startswith("#"):
                if line.startswith("#DBU"):
                    dbu = int(line.split()[1])
                continue
            if not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            try:
                if len(p) < 6 or p[0] not in ("S", "P", "V") or dbu is None:
                    raise ValueError
                x0, y0, x1, y1 = (int(v) / dbu for v in p[2:6])
                if x1 < x0 or y1 < y0 or not p[1].startswith("M"):
                    raise ValueError
            except ValueError:
                raise ValueError("%s line %d: malformed wire row (or no #DBU header before it): %r" % (path, n, line[:80]))
            rows += 1
            if p[1] in layers:
                out[p[1]].append((x0, y0, x1, y1))
    if rows == 0:
        raise ValueError("%s: empty wire dump (no M8+ rows): nothing to prove" % path)
    return out, rows


def find_lef(kit, t, modules):
    names = [modules.get(t, t) + ".lef", t + "_part.lef", t + ".lef"]
    for n in names:
        p = os.path.join(kit, "abstracts", n)
        if os.path.isfile(p):
            return p
    return None


def check(kit, wires, types=None, layers=LAYERS, sample=None, seed=1):
    """-> {type: {layer: {boxes, tested, obs_rects, uncovered}} or str problem}.  sample None = EVERY box (the gate);
    a number tests that many random boxes per type and layer (a screening, not a proof)"""
    modules = {}
    kj = os.path.join(kit, "kit.json")
    if os.path.isfile(kj):
        try:
            for t, v in (json.load(open(kj)).get("modules") or {}).items():
                modules[t] = v if isinstance(v, str) else (v[0] if v else t)
        except (ValueError, AttributeError):
            pass
    names = types or sorted(d for d in os.listdir(wires) if os.path.isfile(os.path.join(wires, d, "wires.tsv")))
    res = {}
    for t in names:
        wf = os.path.join(wires, t, "wires.tsv")
        if not os.path.isfile(wf):
            res[t] = "no wire dump " + wf
            continue
        lef = find_lef(kit, t, modules)
        if lef is None:
            res[t] = "no abstract LEF in " + os.path.join(kit, "abstracts")
            continue
        try:
            w, _rows = read_wires(wf, set(layers))
        except ValueError as e:
            res[t] = str(e)
            continue
        obs, _ = lef_layer_rects(lef, set(layers))
        r = {}
        for ly in layers:
            boxes = w.get(ly, [])
            if not boxes:
                continue
            smp = boxes if (sample is None or len(boxes) <= sample) else random.Random(seed).sample(boxes, sample)
            g = Grid(obs.get(ly, []))
            r[ly] = dict(boxes=len(boxes), tested=len(smp), obs_rects=len(obs.get(ly, [])),
                         uncovered=sum(1 for b in smp if not g.covers(b)))
        res[t] = r
    return res


def report(res, sample):
    mode = "FULL: every box, whole box inside the OBS union" if sample is None else \
        "SAMPLED %d boxes per type and layer (screening only, NOT a proof)" % sample
    bad = []
    for t, r in sorted(res.items()):
        if isinstance(r, str):
            bad.append((t, r))
        else:
            u = {ly: v for ly, v in r.items() if v["uncovered"]}
            if u:
                bad.append((t, u))
    print("obs_cover_check: %d types, %s" % (len(res), mode))
    for t, b in bad:
        print("  FAIL", t, b)
    if not res:
        verdict = "FAIL: no type checked (empty --wires folder or --types)"
    elif bad:
        verdict = "FAIL: %d type(s)" % len(bad)
    else:
        verdict = "PASS"
    print("RESULT %s [%s; %d types]" % (verdict, mode.split(":")[0].split(" ")[0] if sample is None else "SAMPLED %d" % sample, len(res)))
    return verdict == "PASS", dict(verdict=verdict, mode="full" if sample is None else "sampled", sample=sample, types=res)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--wires", required=True)
    ap.add_argument("--types")
    ap.add_argument("--layers", default=",".join(LAYERS))
    ap.add_argument("--sample", type=int, default=None, help="screening only: test N random boxes per type and layer (default: every box)")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    res = check(a.kit, a.wires, a.types.split(",") if a.types else None, tuple(a.layers.split(",")), a.sample)
    ok, rec = report(res, a.sample)
    if a.json:
        json.dump(rec, open(a.json, "w"), indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

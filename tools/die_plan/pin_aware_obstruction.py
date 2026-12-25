#!/usr/bin/env python3
"""pin_aware_obstruction.py -- ABSTRACT-PINRULE: clip abstract-LEF obstruction back from pin metal.

Problem (R49-04, S81 column seam merge): a block abstract LEF (write_abstract_lef) declares OBS
rectangles that exactly match the block's internal metal, including the metal that carries the
pins.  A pin on layer L is therefore often covered by, or abuts, an OBS rect on the same layer L.
The detail router then finds no legal access point (DRT-0073) because every via landing on the pin
violates spacing to that obstruction; which pins fail moves from run to run.

Rule (pure LEF in / LEF out, no OpenROAD, no ODB):
  for every OBS RECT on routing layer L and every PIN RECT on the same layer L, the obstruction
  keeps clear of the pin by the layer's spacing s read from the tech LEF (stack13.lef):
      OBS' = OBS minus expand(PIN, s)
  The remainder is emitted as up to four rectangles; obstruction farther than s from every pin is
  byte-identical.  Nothing is dropped except what lies inside the pin's own spacing halo, so a real
  short from outside routing to the block interior stays protected (compare pinhalo.py, which drops
  every OBS rect within 0.05 um of a pin, whole rect, including the interior metal it extends over).
  The pin itself remains an obstruction for other nets because the router treats pin shapes as
  blockage.  PIN sections, all non-RECT geometry and all layers without a pin are untouched.

Spacing s = max(layer SPACING, first column of SPACINGTABLE PARALLELRUNLENGTH) + --extra-um.
Edges are snapped outward to the LEF database grid so spacing is never reduced by rounding.

Via-landing mode (--via-landing): a pin on Mk is reached by a via from Mk-1 or Mk+1, so obstruction on
Mk-1, Mk+1 and the cut layers V<k-1>, V<k> inside the pin bbox bloated by (spacing + --via-enc) is also
clipped (R49-04: armF2 u_spine/o_cc_out[11], M4 stub under full-height M3/M5 obstruction).  The hole is
only the landing footprint; this removes tile-internal protection there, so short-scan the result.

Usage:
  pin_aware_obstruction.py --in X.lef --out Y.lef [--tech stack13.lef] [--extra-um 0.0] [--via-landing [--via-enc 0.044]] [--report r.json]
"""
import argparse
import json
import math
import os
import re
import sys
from collections import defaultdict

DEFAULT_TECH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                            'physical', 'common_flow', 'stack13', 'stack13.lef')
RECT_RE = re.compile(r'^(\s*)RECT\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*;\s*$')
LAYER_RE = re.compile(r'^\s*LAYER\s+(\S+)\s*;')
DBU = 1000   # LEF coordinates are written to 0.001 um


def read_spacing(tech_path):
    """{layer: spacing um} for ROUTING layers of a tech LEF."""
    sp = {}
    cur = None
    typ = None
    in_table = False
    for ln in open(tech_path):
        s = ln.split()
        if not s:
            continue
        if s[0] == 'LAYER' and len(s) >= 2 and not ln.strip().endswith(';'):
            cur, typ, in_table = s[1], None, False
        elif cur and s[0] == 'TYPE':
            typ = s[1].rstrip(';')
        elif cur and s[0] == 'SPACING' and typ == 'ROUTING' and cur not in sp:
            sp[cur] = float(s[1])
        elif cur and s[0] == 'SPACINGTABLE':
            in_table = True
        elif cur and in_table and s[0] == 'WIDTH' and len(s) > 2:
            if typ == 'ROUTING':
                sp[cur] = max(sp.get(cur, 0.0), float(s[2]))
        elif s[0] == 'END' and len(s) > 1 and s[1] == cur:
            cur = None
        if in_table and ln.strip().endswith(';'):
            in_table = False
    return sp


def _nm(v):
    return int(round(float(v) * DBU))


def _fmt(n):
    t = '%.3f' % (n / DBU)
    return t.rstrip('0').rstrip('.') if '.' in t else t


def subtract(r, h):
    """r minus box h (both (x1,y1,x2,y2) ints): list of up to 4 disjoint rects."""
    x1, y1, x2, y2 = r
    hx1, hy1, hx2, hy2 = h
    if hx1 >= x2 or hx2 <= x1 or hy1 >= y2 or hy2 <= y1:
        return [r]
    out = []
    if hx1 > x1:
        out.append((x1, y1, hx1, y2))
    if hx2 < x2:
        out.append((hx2, y1, x2, y2))
    mx1, mx2 = max(x1, hx1), min(x2, hx2)
    if hy1 > y1:
        out.append((mx1, y1, mx2, hy1))
    if hy2 < y2:
        out.append((mx1, hy2, mx2, y2))
    return out


class Index:
    def __init__(self, cell):
        self.cell = cell
        self.g = defaultdict(list)
        self.items = []

    def add(self, box):
        i = len(self.items)
        self.items.append(box)
        c = self.cell
        for gx in range(box[0] // c, box[2] // c + 1):
            for gy in range(box[1] // c, box[3] // c + 1):
                self.g[(gx, gy)].append(i)

    def query(self, box):
        c = self.cell
        seen = set()
        for gx in range(box[0] // c, box[2] // c + 1):
            for gy in range(box[1] // c, box[3] // c + 1):
                for i in self.g.get((gx, gy), ()):
                    if i not in seen:
                        seen.add(i)
                        b = self.items[i]
                        if b[0] < box[2] and b[2] > box[0] and b[1] < box[3] and b[3] > box[1]:
                            yield b


def adjacent_layers(L):
    """Layers whose obstruction can block a via landing on metal L (M<k>): M<k-1>, M<k+1>, V<k-1>, V<k>."""
    m = re.fullmatch(r'M(\d+)', L)
    if not m:
        return []
    k = int(m.group(1))
    return [x for x in ('M%d' % (k - 1), 'M%d' % (k + 1), 'V%d' % (k - 1), 'V%d' % k) if not x.endswith('0')]


def transform(lines, spacing, extra_um=0.0, via_enc=None):
    """Return (new_lines, stats). stats[layer] = dict(obs, untouched, clipped, dropped, pieces, covered_pin)."""
    # pass 1: pin rects per layer
    pins = defaultdict(list)
    sec = lay = None
    for ln in lines:
        s = ln.split()
        if not s:
            continue
        if s[0] == 'PIN':
            sec = 'PIN'
        elif s[0] == 'OBS':
            sec = 'OBS'
        elif s[0] == 'END' and len(s) == 1:
            sec = None
        elif s[0] == 'LAYER':
            lay = s[1].rstrip(';')
        elif s[0] == 'RECT' and sec == 'PIN':
            m = RECT_RE.match(ln)
            if m:
                pins[lay].append(tuple(_nm(v) for v in m.groups()[1:]))
    # halo entries per target layer: (box already bloated, own-layer pin rect or None)
    ents = defaultdict(list)
    for L, rs in pins.items():
        if L not in spacing:
            continue
        h = _nm(spacing[L] + extra_um)
        for (x1, y1, x2, y2) in rs:
            ents[L].append(((x1 - h, y1 - h, x2 + h, y2 + h), (x1, y1, x2, y2)))
            if via_enc is not None:
                ha = _nm(spacing[L] + extra_um + via_enc)   # via-landing footprint: pin bbox + enclosure + spacing
                for A in adjacent_layers(L):
                    ents[A].append(((x1 - ha, y1 - ha, x2 + ha, y2 + ha), None))
    idx = {}
    for L, es in ents.items():
        ix = Index(max(_nm(0.5), 2000))
        for box, _ in es:
            ix.add(box)
        idx[L] = (ix, [p for _, p in es if p is not None])
    stats = defaultdict(lambda: dict(obs=0, untouched=0, clipped=0, dropped=0, pieces=0, covered_pin=0, area_removed_um2=0.0))
    out = []
    sec = lay = None
    for ln in lines:
        s = ln.split()
        if s:
            if s[0] == 'PIN':
                sec = 'PIN'
            elif s[0] == 'OBS':
                sec = 'OBS'
            elif s[0] == 'END' and len(s) == 1:
                sec = None
            elif s[0] == 'LAYER':
                lay = s[1].rstrip(';')
        if sec == 'OBS' and s and s[0] == 'RECT' and lay in idx:
            m = RECT_RE.match(ln)
            if m:
                ind = m.group(1)
                r = tuple(_nm(v) for v in m.groups()[1:])
                st = stats[lay]
                st['obs'] += 1
                ix, prects = idx[lay]
                pieces = [r]
                hit = False
                for hb in list(ix.query(r)):
                    hit = True
                    nxt = []
                    for p in pieces:
                        nxt.extend(subtract(p, hb))
                    pieces = nxt
                    if not pieces:
                        break
                if not hit:
                    st['untouched'] += 1
                    out.append(ln)
                    continue
                if any(r[0] < q[2] and r[2] > q[0] and r[1] < q[3] and r[3] > q[1] for q in prects):
                    st['covered_pin'] += 1
                a0 = (r[2] - r[0]) * (r[3] - r[1])
                a1 = sum((p[2] - p[0]) * (p[3] - p[1]) for p in pieces)
                st['area_removed_um2'] += (a0 - a1) / (DBU * DBU)
                if pieces:
                    st['clipped'] += 1
                    st['pieces'] += len(pieces)
                else:
                    st['dropped'] += 1
                for p in sorted(pieces):
                    out.append('%sRECT  %s %s %s %s ;' % (ind, _fmt(p[0]), _fmt(p[1]), _fmt(p[2]), _fmt(p[3])))
                continue
        out.append(ln)
    return out, {k: v for k, v in stats.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--in', dest='src', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--tech', default=DEFAULT_TECH)
    ap.add_argument('--extra-um', type=float, default=0.0)
    ap.add_argument('--via-landing', action='store_true',
                    help='also clip obstruction on M<k-1>, M<k+1>, V<k-1>, V<k> inside each M<k> pin\'s via-landing footprint')
    ap.add_argument('--via-enc', type=float, default=0.044,
                    help='via enclosure um added to the spacing for the landing footprint (default 0.044, V4 ENCLOSURE)')
    ap.add_argument('--report')
    a = ap.parse_args(argv)
    spacing = read_spacing(a.tech)
    via_enc = a.via_enc if a.via_landing else None
    lines = open(a.src).read().split('\n')
    new, stats = transform(lines, spacing, a.extra_um, via_enc)
    # idempotence self-check: a second pass must change nothing
    again, _ = transform(new, spacing, a.extra_um, via_enc)
    if again != new:
        raise SystemExit('pin_aware_obstruction: not idempotent (internal error)')
    open(a.out, 'w').write('\n'.join(new))
    tot = {k: sum(v[k] for v in stats.values()) for k in ('obs', 'untouched', 'clipped', 'dropped', 'pieces', 'covered_pin')}
    tot['area_removed_um2'] = round(sum(v['area_removed_um2'] for v in stats.values()), 6)
    rep = {'in': a.src, 'out': a.out, 'spacing_um': {k: spacing[k] for k in stats if k in spacing}, 'extra_um': a.extra_um, 'via_landing': a.via_landing, 'via_enc_um': via_enc,
           'per_layer': stats, 'total': tot}
    if a.report:
        json.dump(rep, open(a.report, 'w'), indent=1, sort_keys=True)
    print('%s: obs_on_pin_layers=%d untouched=%d clipped=%d dropped=%d (covered_pin=%d) pieces=%d area_removed_um2=%.4f' % (
        a.out, tot['obs'], tot['untouched'], tot['clipped'], tot['dropped'], tot['covered_pin'], tot['pieces'], tot['area_removed_um2']))
    return 0


if __name__ == '__main__':
    sys.exit(main())

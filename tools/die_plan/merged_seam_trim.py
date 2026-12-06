#!/usr/bin/env python3
"""seam_tip_trim: post-route repair of the macro-seam M4/M5 line-end projection class (S81-MDRC 12-01).

Merged-layout DRC (merged_gds_drc.py) reports M4.S.5 / M5.S.5 at a hard core where a PARENT router RECT patch (DRT min-area / line-end patch,
DEF `NEW M4 ( x y ) RECT ( a b c d )`) pokes 1..MAX_NM into the macro box next to a core pin on the ADJACENT track: the two tips overlap in projection
by 1 nm at 24 nm spacing (deck: adjacent-track parallel run must be 0 or >= 44 nm).  The tech LEF has no such rule and the macro view has the pin
flush at the macro edge, so the router cannot see it.  Repair: pull the patch tip back to the pin edge (zero projection), nothing else moves.
  python3 -I seam_tip_trim.py --def 6_final.def --markers new_markers.jsonl --out 6_final.trim.def --report trim.json
DEF -> ODB: build the ODB with seam_trim_odb.py (restores block properties, global-connect rules and supply connections the DEF round trip drops, exits 3 when the
supply-connected iterm count differs from the original; ETILE 12-06: 398,182 open std-cell supply terminals without it), never a bare read_def/write_db.
DEF -> ODB: build the ODB with seam_trim_odb.py (restores block properties, global-connect rules and supply connections the DEF round trip drops, exits 3 when
the rule or supply-iterm count differs from the original; ETILE 12-06: 0 of 2 rules survived, 398,182 open std-cell supply terminals at 6_final), never a bare read_def/write_db.
Only markers category M4.S.5 / M5.S.5, zone HARDCORE, extent <= MAX_NM; only RECT patches (a wire segment end is reported UNMAPPED, never edited).
A marker pair (parent edge + child edge) is one violation.  Every edit is reported; the caller re-runs the full merged DRC on --out."""
import argparse, collections, json, re, sys

MAX_NM = 4
RXR = re.compile(r'^(\s*(?:\+ ROUTED|NEW)\s+)(M[45])(\s+\(\s*)(-?\d+)(\s+)(-?\d+)(\s*\)\s+RECT\s+\(\s*)(-?\d+)(\s+)(-?\d+)(\s+)(-?\d+)(\s+)(-?\d+)(\s*\).*)$')


def load(path):
    out = []
    for ln in open(path):
        m = json.loads(ln)
        if m['zone'] != 'HARDCORE' or m['category'] not in ('M4.S.5', 'M5.S.5'):
            continue
        a, b, c, d = (round(v * 1000) for v in m['bbox'])
        if max(c - a, d - b) > MAX_NM:
            continue
        out.append((m['category'][:2], a, b, c, d, m['master']))
    return out


def trim_for(layer, r, mk):
    """-> (axis index of coordinate to move, new value) or None.  r = absolute rect (x1,y1,x2,y2)."""
    for L, a, b, c, d, _m in mk:
        if L != layer:
            continue
        if L == 'M4':          # horizontal wire; marker x-span = overlap of the two tips, y = an edge of the parent patch or the child pin
            if r[1] <= b <= r[3]:
                if r[2] == c and r[0] < a:
                    return 2, a
                if r[0] == a and r[2] > c:
                    return 0, c
        else:                  # vertical
            if r[0] <= a <= r[2]:
                if r[3] == d and r[1] < b:
                    return 3, b
                if r[1] == b and r[3] > d:
                    return 1, d
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--def', dest='deff', required=True)
    ap.add_argument('--markers', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--report', required=True)
    a = ap.parse_args(argv)
    mk = load(a.markers)
    edits = collections.Counter()
    with open(a.deff) as f, open(a.out, 'w') as o:
        for ln in f:
            if 'RECT' in ln and ('M4' in ln or 'M5' in ln):
                m = RXR.match(ln)
                if m:
                    g = m.groups()
                    layer = g[1]
                    x, y = int(g[3]), int(g[5])
                    r = [x + int(g[7]), y + int(g[9]), x + int(g[11]), y + int(g[13])]
                    t = trim_for(layer, r, near(mk, layer, r))
                    if t:
                        i, v = t
                        rel = [int(g[7]), int(g[9]), int(g[11]), int(g[13])]
                        rel[i] += v - r[i]
                        if rel[2] - rel[0] > 0 and rel[3] - rel[1] > 0 and abs(v - r[i]) <= MAX_NM:
                            ln = '%s%s%s%d%s%d%s%d%s%d%s%d%s%d%s\n' % (g[0], g[1], g[2], x, g[4], y, g[6], rel[0], g[8], rel[1], g[10], rel[2], g[12], rel[3], g[14].rstrip('\n'))
                            edits[layer] += 1
            o.write(ln)
    rep = dict(schema='opentallas.seam_tip_trim.v1', markers=len(mk), edited_patch_lines=dict(edits))
    json.dump(rep, open(a.report, 'w'), indent=1)
    print('SEAM_TIP_TRIM', rep)
    return 0


_IDX = {}


def near(mk, layer, r):
    key = id(mk)
    if key not in _IDX:
        d = collections.defaultdict(list)
        for m in mk:
            d[m[0], (m[1] if m[0] == 'M4' else m[2]) // 64].append(m)
            d[m[0], (m[3] if m[0] == 'M4' else m[4]) // 64].append(m)
        _IDX[key] = d
    d = _IDX[key]
    res = []
    for v in (r[0], r[2]) if layer == 'M4' else (r[1], r[3]):
        for k in (-1, 0, 1):
            res += d.get((layer, v // 64 + k), [])
    return res


if __name__ == '__main__':
    sys.exit(main())

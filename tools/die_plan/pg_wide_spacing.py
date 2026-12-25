#!/usr/bin/env python3
"""M6-WIDE-SPACING 12-24 (COORD, QC-DRC-CLASS finding on slw_fe_v2 / slw_fe_v1): the temporary GRT obstruction pg_track_truth.tcl writes beside every PG
stripe was sized with the layer's MIN spacing (M6 32 nm).  A stripe 288 nm wide needs the WIDE-metal spacing of the layer's own SPACINGTABLE
(M6: 72 nm for a width above 33 nm), so the first track the obstruction leaves free sat 48 nm from the stripe on one face (the obstruction
snaps to the track grid: +16 nm on that face, +48 nm on the other) and the router followed its edge into 45 M6 Metal Spacing markers.

This module is the one place that reads the technology file and judges the obstruction:

  needed_spacing(tech, layer, width_um, length_um)    SPACING / SPACINGTABLE PARALLELRUNLENGTH of the LEF, the rule odb's dbTechLayer::getSpacing(w, l) answers
  track_obstruction(lo, hi, grid, hw, sp)             the rect (lo', hi') pg_track_truth.tcl writes beside a stripe [lo, hi] across the layer's preferred
                                                      direction: every track whose wire would be closer than sp to the stripe (python port of the tcl loop)
  free_clearance(lo, hi, grid, hw, sp)                (below, above) edge distance from the stripe to the first wire the router may still lay
  audit(tech, rows)                                   per layer: strap width, needed, written (obstruction offsets), free clearance, verdict

  python3 -I pg_wide_spacing.py audit --tech tech.lef [--tech stack13.lef ...] --dump dump.json    table per layer, exit 1 when a face is short
  python3 -I pg_wide_spacing.py needed --tech tech.lef LAYER WIDTH_UM LENGTH_UM
"""
import argparse
import bisect
import json
import re
import sys

_LAYER = re.compile(r"^\s*LAYER\s+(\S+)\s*$")
_END = re.compile(r"^\s*END\s+(\S+)\s*$")


def read_tech(text):
    """{layer: {"spacing": min spacing um, "prl": [run lengths um], "rows": [(width um, [spacing per run length])]}} of every ROUTING layer.
    Each LAYER block is cut at its END line; a SPACINGTABLE PARALLELRUNLENGTH ... WIDTH w s... ; is read as the LEF defines it."""
    out, cur, name = {}, None, None
    for ln in text.split("\n"):
        m = _LAYER.match(ln)
        if m and cur is None:
            name, cur = m.group(1), []
            continue
        if cur is not None:
            e = _END.match(ln)
            if e and e.group(1) == name:
                out[name] = _layer("\n".join(cur))
                cur = None
            else:
                cur.append(ln)
    return {k: v for k, v in out.items() if v}


def _layer(body):
    if not re.search(r"TYPE\s+ROUTING", body):
        return None
    m = re.search(r"^\s*SPACING\s+([\d.]+)\s*;", body, re.M)
    d = {"spacing": float(m.group(1)) if m else 0.0, "prl": [0.0], "rows": []}
    t = re.search(r"SPACINGTABLE\s+PARALLELRUNLENGTH([^;]*?)((?:\s*WIDTH[^;]*?)+);", body, re.S)
    if t:
        d["prl"] = [float(x) for x in t.group(1).split()]
        for r in re.finditer(r"WIDTH\s+([\d.]+)\s+([\d.\s]+?)(?=WIDTH|$)", t.group(2).strip(), re.S):
            vals = [float(x) for x in r.group(2).split()]
            if vals:
                d["rows"].append((float(r.group(1)), vals))
    return d


def needed_spacing(tech, layer, width_um, length_um=0.0):
    """spacing um two shapes need when the wider one is width_um wide and they run side by side over length_um: the LEF row of the largest WIDTH <= width
    and the column of the largest PARALLELRUNLENGTH <= length (a LEF with no table: the layer SPACING)"""
    t = tech[layer]
    best = t["spacing"]
    rows = [r for r in t["rows"] if r[0] <= width_um + 1e-9]
    if rows:
        row = max(rows, key=lambda r: r[0])
        cols = [i for i, p in enumerate(t["prl"][:len(row[1])]) if p <= length_um + 1e-9]
        best = row[1][max(cols)] if cols else row[1][0]
    return best


def track_obstruction(lo, hi, grid, hw, sp):
    """pg_track_truth.tcl (ot_pgtt_add, one stripe [lo, hi] across the direction): the tracks t with lo - hw - sp < t < hi + hw + sp are illegal; the
    obstruction runs from the first to the last of them, grown by the wire half width.  -> (lo', hi') or None.  grid: sorted unique track centres (dbu)"""
    kmin = bisect.bisect_right(grid, lo - hw - sp)
    kmax = bisect.bisect_right(grid, hi + hw + sp - 1) - 1
    if kmax < kmin or kmax < 0:
        return None
    return grid[kmin] - hw, grid[kmax] + hw


def free_clearance(lo, hi, grid, hw, sp):
    """(below, above): the distance from the stripe edge to the near edge of a wire on the first track the obstruction leaves free"""
    ob = track_obstruction(lo, hi, grid, hw, sp)
    if ob is None:
        return None, None
    below = [t for t in grid if t < ob[0] + hw and t + hw <= ob[0]]
    above = [t for t in grid if t - hw >= ob[1]]
    return (lo - (below[-1] + hw) if below else None), ((above[0] - hw) - hi if above else None)


def audit(tech, rows):
    """rows: [{"layer", "width", "length", "lo", "hi", "grid_offset", "grid_pitch", "hw", "obs_used"(optional [(below, above) written offsets])}] in dbu = nm.
    -> one verdict row per row: needed (nm, from the tech), the offsets the obstruction writes, the clearance a free wire gets, ok"""
    res = []
    for r in rows:
        need = round(needed_spacing(tech, r["layer"], r["width"] / 1000.0, r["length"] / 1000.0) * 1000)
        p0 = r["grid_pitch"]
        k0 = (r["lo"] - r["grid_offset"]) // p0 - 6
        grid = [r["grid_offset"] + p0 * k for k in range(k0, k0 + (r["hi"] - r["lo"]) // p0 + 16)]
        sp = r.get("sp_used", need)
        ob = track_obstruction(r["lo"], r["hi"], grid, r["hw"], sp)
        fb, fa = free_clearance(r["lo"], r["hi"], grid, r["hw"], sp)
        res.append(dict(layer=r["layer"], width=r["width"], needed=need, written=(r["lo"] - ob[0], ob[1] - r["hi"]) if ob else None,
                        clearance=(fb, fa), ok=bool(ob) and fb is not None and fa is not None and fb >= need and fa >= need))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit"); a.add_argument("--tech", action="append", required=True); a.add_argument("--dump", required=True)
    n = sub.add_parser("needed"); n.add_argument("--tech", action="append", required=True)
    n.add_argument("layer"); n.add_argument("width"); n.add_argument("length")
    o = ap.parse_args(argv)
    tech = {}
    for f in o.tech:
        tech.update(read_tech(open(f).read()))
    if o.cmd == "needed":
        print("%g" % needed_spacing(tech, o.layer, float(o.width), float(o.length)))
        return 0
    rows = json.load(open(o.dump))["audit_rows"]
    bad = 0
    print("layer  strap_width_nm  needed_nm  written(below,above)_nm  free_wire_clearance_nm  verdict")
    for r in audit(tech, rows):
        print("%-5s %14d %10d %24s %23s  %s" % (r["layer"], r["width"], r["needed"], r["written"], r["clearance"], "ok" if r["ok"] else "SHORT"))
        bad += not r["ok"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""MDRC-ABSTRACT: close the router-blind gap of a hard-core abstract LEF (die-agnostic).

Cause (measured on the col_h9_r2 pv858fb2ba merged DRC, MDRC-ABSTRACT 12-05): the parent router sees a core only through its
abstract.  Two things in the real core are in no PIN/OBS of the bound view:
  (1) PLANAR GAP: real M4/M5 metal of the signed ODB that the view's OBS+PIN do not cover (dsfd_qbank_S: 12.2 % of its M4 and
      9.0 % of its M5 metal, 1498 + 686 rects, concentrated in the first 8 um of the pin face) -> router M5 lands on core M5 =
      SHORT.M5 / M5.S.2 merged-DRC markers that the router DRC never shows.
  (2) CUT LAYERS: `write_abstract_lef` has no cut layers at all, so a core V4/V3/V5 cut near the macro outline or a pin is invisible;
      the router lands its own V4 24 nm from it (deck V4.S.1-2-3 33 nm, V4.M5.AUX.2) -> V4-HIDDEN markers.
This tool adds exactly the missing geometry and nothing else (PINs, SIZE, FOREIGN, every existing OBS rect stay byte-identical):

  python3 -I abstract_gapfill.py fill --lef view.lef --exact exact_b0.lef --out new.lef [--layers M4,M5] [--grow-um 0.024]
        [--cuts cuts.json --cut-layers V3,V4,V5 --cut-band-um 0.5] [--receipt r.json]
      new OBS = (exact metal not in OBS+PIN) grown by min spacing, clipped to the macro, minus the SIGNAL pin shapes (the router
      must still land on its pins); plus one exact OBS rect per core cut (cut spacing is then enforced by the router's cut DRC)
      inside --cut-band-um of the macro outline or of a signal pin.
  python3 -I abstract_gapfill.py wall --lef view.lef --out wall.lef [--top M5] [--notch-um 0.048] [--cuts cuts.json]
      solid wall on every layer M1..top and cut layer V1..top-1 over the whole macro, minus a notch (pin shape + margin) on every
      layer/cut layer at or above each pin's layer; real cuts inside the notches stay OBS.  `margin` reports the lost over-core tracks.
  python3 -I abstract_gapfill.py check --lef new.lef --exact exact_b0.lef [--layers M4,M5]       rc 0 iff no real metal is uncovered
  python3 -I abstract_gapfill.py cuts-tcl --odb core.odb --out cuts.json                         OpenROAD-python extractor script path
exact_b0.lef = `write_abstract_lef -bloat_factor 0` of the core's ODB (abstract_exact.py tcl).  A view whose exact export is
not available is REFUSED (never guessed).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_detail as A  # noqa: E402
import abstract_exact as AE  # noqa: E402
import kvpc_exact_m45 as K  # noqa: E402

GROW_NM = {"M3": 24, "M4": 24, "M5": 24, "M6": 32, "M7": 32}      # ASAP7 min spacing per routing layer (tech LEF), nm
DEFAULT_LAYERS = ("M4", "M5")
CUT_LAYERS = ("V3", "V4", "V5")
CUT_BAND_NM = 500
_PINHEAD = re.compile(r"^\s*PIN\s+(\S+)")


def _fmt(nm):
    s = ("%.3f" % (nm / 1000.0)).rstrip("0").rstrip(".")
    return s if s not in ("", "-0") else "0"


def signal_pin_rects(lines):
    """{layer: [nm rect]} of every non-PG pin shape of the view"""
    out, pin, use, lay, buf = {}, None, None, None, []
    for ln in lines:
        s = ln.strip()
        m = _PINHEAD.match(ln)
        if m and not ln.startswith("    "):
            pin, use, buf = m.group(1), "SIGNAL", []
            continue
        if pin is None:
            continue
        mu = re.match(r"USE\s+(\S+)\s*;", s)
        if mu:
            use = mu.group(1)
        ml = re.match(r"LAYER\s+(\S+)\s*;", s)
        if ml:
            lay = ml.group(1)
            continue
        mr = AE._RECT.match(ln)
        if mr and lay:
            buf.append((lay, tuple(AE._nm(v) for v in mr.groups())))
        if s == "END %s" % pin:
            if use not in ("POWER", "GROUND"):
                for L, r in buf:
                    out.setdefault(L, []).append(r)
            pin, lay = None, None
        if s == "OBS":
            pin = None
    return out


def _grow(rs, g, W, H):
    return [(max(0, a - g), max(0, b - g), min(W, c + g), min(H, d + g)) for a, b, c, d in rs]


WIDE_SPC_NM = 72                                                   # tech SPACINGTABLE: a shape >= 25 nm wide needs 72 nm (M4..M7)


def planar_fill(lef, exact, layers=DEFAULT_LAYERS, grow=None):
    """-> ({layer: [nm rect] new OBS}, {layer: stats}); the gap = exact metal not in view OBS+PIN, grown, minus signal pins"""
    W, H, bo, bp = AE.layer_rects(lef)
    _, _, xo, xp = AE.layer_rects(exact)
    Wn, Hn = AE._nm(W), AE._nm(H)
    sig = signal_pin_rects(Path(lef).read_text().splitlines())
    new, st = {}, {}
    for L in layers:
        metal = xo.get(L, []) + xp.get(L, [])
        have = bo.get(L, []) + bp.get(L, [])
        miss = K.union_minus(metal, have)
        g = GROW_NM[L] if grow is None else int(round(grow * 1000))
        grown = K.union_minus(_grow(miss, g, Wn, Hn), []) if miss else []
        # within WIDE_SPC_NM of a signal pin only the exact gap is emitted: grown shapes there merge wider than 24 nm and then need 72 nm
        # to the pin (MDRC-PROOF 12-05: 356 permanent M5 Metal Spacing markers on dsfd_qbank_S)
        far = K.union_minus(grown, _grow(sig.get(L, []), WIDE_SPC_NM, Wn, Hn)) if grown else []
        fill = K.union_minus(miss + far, sig.get(L, [])) if miss else []
        # growth never re-opens anything: the result is only ever ADDED to OBS
        new[L] = fill
        st[L] = dict(gap_rects=len(miss), gap_um2=round(K._area(miss), 6), fill_rects=len(fill), fill_um2=round(K._area(fill), 6))
    return new, st


def cut_fill(lef, cuts, cut_layers=CUT_LAYERS, band_nm=CUT_BAND_NM):
    """exact cut rects within band_nm of the macro outline or of a signal pin shape -> {layer: [nm rect]}"""
    W, H, _, _ = AE.layer_rects(lef)
    Wn, Hn = AE._nm(W), AE._nm(H)
    sig = signal_pin_rects(Path(lef).read_text().splitlines())
    allpins = [r for rs in sig.values() for r in rs]
    idx, cell = AE._binned(allpins) if allpins else ({}, 2000)
    out = {}
    for L in cut_layers:
        keep = []
        for r in cuts.get(L, []):
            r = tuple(int(v) for v in r)
            edge = r[0] < band_nm or r[1] < band_nm or r[2] > Wn - band_nm or r[3] > Hn - band_nm
            near = False
            if not edge and allpins:
                for bx in range((r[0] - band_nm) // cell, (r[2] + band_nm) // cell + 1):
                    for by in range((r[1] - band_nm) // cell, (r[3] + band_nm) // cell + 1):
                        for i in idx.get((bx, by), ()):
                            p = allpins[i]
                            if p[0] < r[2] + band_nm and p[2] > r[0] - band_nm and p[1] < r[3] + band_nm and p[3] > r[1] - band_nm:
                                near = True
                                break
                        if near:
                            break
                    if near:
                        break
            if edge or near:
                keep.append(r)
        out[L] = sorted(set(keep))
    return out


def write(lef, out, planar, cuts):
    lines = Path(lef).read_text().splitlines(keepends=True)
    head, body, tail = A._split(lines)
    if body is None:
        raise ValueError("view has no OBS section")
    add = []
    for L in sorted(set(planar) | set(cuts)):
        rs = list(planar.get(L, [])) + list(cuts.get(L, []))
        if not rs:
            continue
        add.append("    LAYER %s ;\n" % L)
        for a, b, c, d in rs:
            add.append("      RECT %s %s %s %s ;\n" % (_fmt(a), _fmt(b), _fmt(c), _fmt(d)))
    Path(out).write_text("".join(head + body + add + tail))
    return len(add)


def gap_rects(lef, exact, layers=DEFAULT_LAYERS):
    _, _, bo, bp = AE.layer_rects(lef)
    _, _, xo, xp = AE.layer_rects(exact)
    return {L: K.union_minus(xo.get(L, []) + xp.get(L, []), bo.get(L, []) + bp.get(L, [])) for L in layers}


def preserved(old, new):
    """everything except OBS is byte-identical, and every old OBS line is still there in order"""
    oh, ob, ot = A._split(Path(old).read_text().splitlines(keepends=True))
    nh, nb, nt = A._split(Path(new).read_text().splitlines(keepends=True))
    return oh == nh and ot == nt and nb[:len(ob)] == ob


def fill_cmd(a):
    layers = tuple(x for x in a.layers.split(",") if x)
    planar, st = planar_fill(a.lef, a.exact, layers, a.grow_um)
    cuts, cut_st = {}, {}
    if a.cuts:
        cuts = cut_fill(a.lef, json.load(open(a.cuts)), tuple(x for x in a.cut_layers.split(",") if x), int(round(a.cut_band_um * 1000)))
        cut_st = {L: len(v) for L, v in cuts.items()}
    write(a.lef, a.out, planar, cuts)
    rem = {L: len(v) for L, v in gap_rects(a.out, a.exact, layers).items()}
    # a gap rect is allowed to remain only where it lies under a signal pin shape (the pin conductor itself)
    rec = dict(schema="opentallas.abstract_gapfill.v1", lef=str(a.lef), exact=str(a.exact), out=str(a.out), layers=list(layers),
               planar=st, cuts=cut_st, preserved=preserved(a.lef, a.out), remaining_gap_rects=rem)
    rec["verdict"] = "OK" if rec["preserved"] and not any(rem.values()) else "CHECK-FAIL"
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1))
    return 0 if rec["verdict"] == "OK" else 2


def check_cmd(a):
    layers = tuple(x for x in a.layers.split(",") if x)
    g = gap_rects(a.lef, a.exact, layers)
    bad = {L: dict(rects=len(v), um2=round(K._area(v), 6)) for L, v in g.items() if v}
    print(json.dumps(dict(verdict="GAP" if bad else "OK", layers=bad), indent=1))
    return 1 if bad else 0


# ---------------------------------------------------------------------------------------------------------------- WALL form
# OWNER 12-05 (any cost): solid-wall OBS on EVERY layer up to the view's top OBS layer, cut layers included, with PIN NOTCHES.
# The core is a closed box to the router except at its pins: a signal/PG pin on layer p opens a notch (pin shape grown by
# --notch-um) on every routing layer >= p and every cut layer >= p up to the wall top; inside a notch the REAL core metal (the
# existing exact OBS) and the REAL core cuts (cuts.json) stay obstructions, so the router lands on the pin and nowhere else.
_NUM = re.compile(r"[A-Za-z]+(\d+)$")


def lnum(name):
    m = _NUM.match(name)
    return int(m.group(1)) if m else None


def all_pin_rects(lines):
    """[(layer, nm rect, is_pg)] of every pin shape (signal and PG)"""
    out, pin, lay, pg = [], None, None, False
    for ln in lines:
        s = ln.strip()
        m = _PINHEAD.match(ln)
        if m and not ln.startswith("    "):
            pin, lay, pg = m.group(1), None, False
            continue
        if pin is None:
            continue
        mu = re.match(r"USE\s+(\S+)\s*;", s)
        if mu:
            pg = mu.group(1) in ("POWER", "GROUND")
        ml = re.match(r"LAYER\s+(\S+)\s*;", s)
        if ml:
            lay = ml.group(1)
            continue
        mr = AE._RECT.match(ln)
        if mr and lay:
            out.append((lay, tuple(AE._nm(v) for v in mr.groups()), pg))
        if s == "END %s" % pin:
            pin = None
        if s == "OBS":
            break
    return out


WALL_CAP = "M5"


def wall_top(lef, default="M5", cap=WALL_CAP):
    """highest routing layer the view has OBS on, capped at M5 (the wall is only built up to there; the layers above stay open for the parent).
    The cap keeps the PG strap layer open: a wall on M6 over a core with M5 PG pins stops the parent PDN landing its straps (PDN-0233 on col3_c)."""
    _, _, bo, _ = AE.layer_rects(lef)
    ls = [lnum(L) for L in bo if L.startswith("M") and lnum(L)]
    top = max(ls) if ls else lnum(default)
    return "M%d" % min(top, lnum(cap)) if cap else "M%d" % top


def wall_fill(lef, top=None, notch_nm=0, cuts=None, pg_notch_nm=500):
    """-> (routing {layer: [nm rect]}, cut {layer: [nm rect]}, stats).  New OBS only; nothing is ever removed."""
    W, H, bo, bp = AE.layer_rects(lef)
    Wn, Hn = AE._nm(W), AE._nm(H)
    box = (0, 0, Wn, Hn)
    top = top or wall_top(lef)
    tn = lnum(top)
    pins = all_pin_rects(Path(lef).read_text().splitlines())
    routing, cutl, st = {}, {}, {}
    for k in range(1, tn + 1):
        L = "M%d" % k
        notch = [_grow([r], pg_notch_nm if pg else notch_nm, Wn, Hn)[0] for (pl, r, pg) in pins if lnum(pl) is not None and lnum(pl) <= k]
        add = K.union_minus([box], notch + bo.get(L, []))
        routing[L] = add
        st[L] = dict(notches=len(notch), wall_rects=len(add), wall_um2=round(K._area(add), 3))
    for k in range(1, tn):
        V = "V%d" % k
        notch = [_grow([r], pg_notch_nm if pg else notch_nm, Wn, Hn)[0] for (pl, r, pg) in pins if lnum(pl) is not None and lnum(pl) <= k]
        add = K.union_minus([box], notch)
        keep = []
        for c in (cuts or {}).get(V, []):
            c = tuple(int(v) for v in c)
            if any(n[0] < c[2] and n[2] > c[0] and n[1] < c[3] and n[3] > c[1] for n in notch):
                keep.append(c)
        cutl[V] = add + sorted(set(keep))
        st[V] = dict(notches=len(notch), wall_rects=len(add), real_cuts_in_notches=len(keep))
    return routing, cutl, st


def margin(lef, top=None, layers=("M4", "M5"), pitch_nm=48):
    """over-core routing margin of a view: per layer % of the macro area free of OBS and the free track length (um, tracks every pitch_nm)"""
    W, H, bo, bp = AE.layer_rects(lef)
    Wn, Hn = AE._nm(W), AE._nm(H)
    out = {}
    for L in layers:
        obs = K.union_minus(bo.get(L, []), [])
        free_a = Wn * Hn - sum((r[2] - r[0]) * (r[3] - r[1]) for r in obs)
        horiz = L in ("M4", "M6")
        # tracks run along x for M4/M6, along y for M5/M7
        n = (Hn if horiz else Wn) // pitch_nm
        span = Wn if horiz else Hn
        free_len = 0
        idx = {}
        for r in obs:
            for t in range(max(0, (r[1] if horiz else r[0]) // pitch_nm), min(n, ((r[3] if horiz else r[2]) // pitch_nm) + 1)):
                idx.setdefault(t, []).append((r[0], r[2]) if horiz else (r[1], r[3]))
        for t in range(n):
            iv = sorted(idx.get(t, []))
            cur, used = 0, 0
            for a, b in iv:
                a = max(a, cur)
                if b > a:
                    used += b - a
                    cur = b
            free_len += span - used
        out[L] = dict(free_area_pct=round(100.0 * free_a / (Wn * Hn), 3), free_track_um=round(free_len / 1000.0, 1),
                      total_track_um=round(n * span / 1000.0, 1))
    return out


def wall_cmd(a):
    cuts = json.load(open(a.cuts)) if a.cuts else None
    top = a.top or wall_top(a.lef)
    routing, cutl, st = wall_fill(a.lef, top, int(round(a.notch_um * 1000)), cuts, int(round(a.pg_notch_um * 1000)))
    write(a.lef, a.out, routing, cutl)
    rec = dict(schema="opentallas.abstract_wall.v1", lef=str(a.lef), out=str(a.out), top=top, notch_um=a.notch_um, pg_notch_um=a.pg_notch_um, layers=st,
               preserved=preserved(a.lef, a.out), margin_before=margin(a.lef, top), margin_after=margin(a.out, top))
    rec["verdict"] = "OK" if rec["preserved"] else "CHECK-FAIL"
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1))
    return 0 if rec["verdict"] == "OK" else 2


CUTS_PY = r'''
# run: openroad -python -no_init -exit this.py   (env CUTS_ODB, CUTS_OUT)  -> {"V4": [[x0,y0,x1,y1] nm, ...]} of every via cut of every net
import json, os, odb
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["CUTS_ODB"]); blk = db.getChip().getBlock()
cut = {}
def add(layer, a, b, c, d):
    cut.setdefault(layer, set()).add((a, b, c, d))
def vias(via, x, y):
    for s in via.getBoxes():
        L = s.getTechLayer()
        if L is not None and L.getType() == "CUT":
            add(L.getName(), x + s.xMin(), y + s.yMin(), x + s.xMax(), y + s.yMax())
D = odb.dbWireDecoder
for n in blk.getNets():
    for sw in n.getSWires():
        for s in sw.getWires():
            if s.isVia():
                v = s.getTechVia() or s.getBlockVia(); x, y = s.getViaXY()
                if v: vias(v, x, y)
    w = n.getWire()
    if w is None: continue
    it, path, sh = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    it.begin(w)
    while it.getNextPath(path):
        while it.getNextShape(sh):
            s = sh.shape
            if s.isVia():
                v = s.getTechVia() or s.getVia(); x, y = s.getViaXY()
                if v: vias(v, x, y)
json.dump({k: sorted(list(r) for r in v) for k, v in cut.items()}, open(os.environ["CUTS_OUT"], "w"))
print("CUTS_DONE", {k: len(v) for k, v in cut.items()})
'''


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fill")
    f.add_argument("--lef", required=True)
    f.add_argument("--exact", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--layers", default=",".join(DEFAULT_LAYERS))
    f.add_argument("--grow-um", type=float)
    f.add_argument("--cuts")
    f.add_argument("--cut-layers", default=",".join(CUT_LAYERS))
    f.add_argument("--cut-band-um", type=float, default=CUT_BAND_NM / 1000.0)
    f.add_argument("--receipt")
    c = sub.add_parser("check")
    c.add_argument("--lef", required=True)
    c.add_argument("--exact", required=True)
    c.add_argument("--layers", default=",".join(DEFAULT_LAYERS))
    w = sub.add_parser("wall", help="solid-wall OBS on every layer up to the view top, cut layers included, with pin notches")
    w.add_argument("--lef", required=True)
    w.add_argument("--out", required=True)
    w.add_argument("--top", help="top wall layer (default: highest routing layer with OBS in the view)")
    w.add_argument("--notch-um", type=float, default=0.0, help="pin notch margin around each pin shape (0 = the pin shape only)")
    w.add_argument("--pg-notch-um", type=float, default=0.5, help="margin around PG pin shapes (the parent PDN stripes must reach them: pdn PDN-0233 with 0 on col3_c)")
    w.add_argument("--cuts", help="cuts.json: real core cuts kept as OBS inside the notches")
    w.add_argument("--receipt")
    mg = sub.add_parser("margin", help="over-core free area / free track length of a view")
    mg.add_argument("--lef", required=True)
    mg.add_argument("--layers", default="M4,M5")
    t = sub.add_parser("cuts-script", help="write the OpenROAD-python cut extractor to --out")
    t.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "fill":
        return fill_cmd(a)
    if a.cmd == "check":
        return check_cmd(a)
    if a.cmd == "wall":
        return wall_cmd(a)
    if a.cmd == "margin":
        print(json.dumps(margin(a.lef, layers=tuple(a.layers.split(","))), indent=1))
        return 0
    Path(a.out).write_text(CUTS_PY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

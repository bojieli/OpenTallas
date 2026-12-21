#!/usr/bin/env python3
"""ABSTRACT-EXACT (11-25, COORD; generalises KV-PC-ABSTRACT kvpc_exact_m45 to every die): routing-layer OBS of a hard-core
view from the REAL metal of its signed routed DB instead of one blanket rect per layer.

Cause (census lanes/ABSTRACT-CENSUS.tsv, 190 of 282 hard-core views on S81/HEAD/QC/KV): ORFS do-generate_abstract
(scripts/generate_abstract.tcl: write_abstract_lef -bloat_occupied_layers) writes ONE OBS rect per occupied layer, so M4/M5
read 94-100 % blocked while the real metal there is 2-40 % (median M4 10-14 %, M5 22 %).  The parent router then has no
M4/M5 over any hard core and detours around it (GRT overflow in the kits that hold them).

Form (COORD guardrails 11-25): only routing layers M4-M6 whose OBS is BLANKET (>= 80 % of the macro) while the real metal
is < 40 % are replaced; M1-M3 stay blanket.  The replacement is the -bloat_factor 0 export of the SAME signed ODB, every
shape GROWN by max(min spacing, merge gap / 2) per side (gaps < 2 x track pitch close, so no unusable slivers) and clipped
to the macro outline, the union merged, and the zone within --pin-clear-um of every signal pin on that layer cut back so
pin access stays open.  PG pins stay PIN; PG strap metal is metal, so it stays OBS (grown).  PINs, SIZE, FOREIGN and every
other layer are byte-identical (abstract_detail check).

CUT OBS (S81-COLMERGE-R2 12-15): write_abstract_lef writes no cut layer at all, in either export mode (a routed M4-VIA45-M5 net
comes out as its M4 and M5 metal only), so neither the base nor the detail view carries the core's V4/V5/V6 cuts.  The parent
router then puts its own via 24 nm from a core via at a pin stack: 447 V4.S.1-2-3 + 2 SHORT.V4 merged-DRC markers in 18 of 18
failing S81 columns, 17 of 17 masters without any V4.  With --cuts (the core's own cuts, `AE_CUTS_ODB=... openroad -python
abstract_exact.py`), every core cut within CUT_NEAR_NM of a non-PG pin shape on either metal of the cut, or of the macro
outline, becomes a cut-layer OBS of the view.  OBS, not PIN: the parent's via must keep the cut spacing to the core's via
whatever its net (DRC does not care that both are on one net), and an OBS cut blocks only cuts, so the pin metal stays
reachable.  Same pin rule as core_cut_keepout.py (the GDS-side repair of an already-published view).

  python3 -I abstract_exact.py form --base signed.lef --detail exact_b0.lef --out new.lef [--receipt r.json] [--layers auto|M4,M5]
        [--cuts cuts.json]
  AE_CUTS_ODB=6_final.odb AE_CUTS_OUT=cuts.json openroad -python -no_init -exit abstract_exact.py    the core cuts (V4-V6, nm)
  python3 -I abstract_exact.py census --lef view.lef [--detail exact_b0.lef]      per-layer OBS % (and metal % with --detail)
  python3 -I abstract_exact.py tcl --odb 6_final.odb --out exact_b0.lef           OpenROAD Tcl of the exact export
PRECHECK: plan_gate_pre ABSTRACT-BLANKET-OBS (report-only WARN) calls findings(plan, tree) for every bound hard-core view.
"""
import argparse
import contextlib
import io
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_detail as A  # noqa: E402
import kvpc_exact_m45 as K  # noqa: E402

ROUTING = ("M4", "M5", "M6")        # layers this form may replace (M1-M3 stay blanket, COORD guardrail 1)
# ASAP7 (asap7_tech_1x_201209.lef): track pitch / min spacing per routing layer, um
PITCH = {"M4": 0.048, "M5": 0.048, "M6": 0.064, "M7": 0.064}
MIN_SPACE = {"M4": 0.024, "M5": 0.024, "M6": 0.032, "M7": 0.032}
BLANKET_OBS_PCT = 80.0
SPARSE_METAL_PCT = 40.0
EXPECTED_PROBLEM = K.EXPECTED_PROBLEM
_RECT = re.compile(r"^\s*RECT\s+(?:MASK\s+\d+\s+)?(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*;")


def _nm(v):
    return int(round(float(v) * 1000))


def layer_rects(path, want_pins=True):
    """-> (W, H, {layer: [obs rect nm]}, {layer: [pin rect nm]} (all pins, PG included)); streams big files"""
    W = H = None
    obs, pins, in_obs, in_pin, lay = {}, {}, False, False, None
    with open(path) as fh:
        for ln in fh:
            s = ln.strip()
            if W is None:
                m = re.match(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", s)
                if m:
                    W, H = float(m.group(1)), float(m.group(2))
            if s == "OBS":
                in_obs, in_pin, lay = True, False, None
                continue
            if s.startswith("PIN "):
                in_pin, lay = True, None
                continue
            if in_obs and s == "END":
                in_obs = False
                continue
            m = re.match(r"LAYER\s+(\S+)", s)
            if m:
                lay = m.group(1)
                continue
            m = _RECT.match(ln)
            if m and lay:
                r = tuple(_nm(v) for v in m.groups())
                if in_obs:
                    obs.setdefault(lay, []).append(r)
                elif in_pin and want_pins:
                    pins.setdefault(lay, []).append(r)
    return W, H, obs, pins


def union_area_um2(rects):
    return K._area(K.union_minus(rects, []))


def coverage(path, layers=ROUTING, with_pins=False):
    """{layer: (pct of macro area, rect count)} of OBS (plus pins when with_pins: the real-metal figure of an exact export)"""
    W, H, obs, pins = layer_rects(path, want_pins=with_pins)
    out = {}
    for L in layers:
        rs = obs.get(L, []) + (pins.get(L, []) if with_pins else [])
        out[L] = (round(100.0 * union_area_um2(rs) / (W * H), 2) if rs else 0.0, len(obs.get(L, [])))
    return out


def blanket_layers(base, detail=None, layers=ROUTING):
    """layers of `base` whose OBS covers >= BLANKET_OBS_PCT of the macro; with an exact `detail`, only those whose real metal
    is < SPARSE_METAL_PCT (the census rule).  -> {layer: {obs_pct, rects, metal_pct}}"""
    cov = coverage(base, layers)
    met = coverage(detail, layers, with_pins=True) if detail else {}
    out = {}
    for L in layers:
        o, n = cov[L]
        if o < BLANKET_OBS_PCT:
            continue
        m = met.get(L, (None,))[0]
        if m is not None and m >= SPARSE_METAL_PCT:
            continue
        out[L] = dict(obs_pct=o, rects=n, metal_pct=m)
    return out


MIN_WIDTH = {"M4": 0.024, "M5": 0.024, "M6": 0.032, "M7": 0.032}

# STALE-OBS 11-25 (hd_host_e merged-GDS DRC): a bound view whose OBS on a NON-blanket layer came from another build of the
# core hides real metal of the signed DB (he_epc: bound M6 OBS 20397 rects from another layout; a 78 um M6 signal wire of
# the signed DB 16 nm from the parent VSS strap was in no OBS -> 232 M6/M7 PG + 61 signal NEW markers).  A layer is STALE
# when real metal of the exact export of the signed ODB lies outside the base OBS+PIN; it is replaced like a blanket layer.
# M7 is included: the parent routes and grids M7 over cores (COORD 05:4x named M5-M7); M1-M3 stay blanket (guardrail 1).
STALE_LAYERS = ROUTING + ("M7",)
STALE_UNCOVERED_PCT = 0.5     # % of exact metal rects that touch no base OBS/PIN rect


def _binned(rects, cell=2000):
    idx = {}
    for i, r in enumerate(rects):
        for bx in range(r[0] // cell, r[2] // cell + 1):
            for by in range(r[1] // cell, r[3] // cell + 1):
                idx.setdefault((bx, by), []).append(i)
    return idx, cell


def uncovered(have, metal):
    """rects of `metal` that touch no rect of `have` (nm tuples)"""
    idx, cell = _binned(have)
    miss = []
    for r in metal:
        cand = set()
        for bx in range(r[0] // cell, r[2] // cell + 1):
            for by in range(r[1] // cell, r[3] // cell + 1):
                cand.update(idx.get((bx, by), ()))
        if not any(have[i][0] < r[2] and have[i][2] > r[0] and have[i][1] < r[3] and have[i][3] > r[1] for i in cand):
            miss.append(r)
    return miss


def stale_layers(base, detail, layers=STALE_LAYERS, pct=STALE_UNCOVERED_PCT):
    """layers where > pct % of the exact metal rects (detail OBS+PIN) touch no base OBS/PIN rect
    -> {layer: {uncovered, metal_rects, uncovered_pct, example_nm}}"""
    _, _, bo, bp = layer_rects(base)
    _, _, do, dp = layer_rects(detail)
    out = {}
    for L in layers:
        metal = do.get(L, []) + dp.get(L, [])
        if not metal:
            continue
        miss = uncovered(bo.get(L, []) + bp.get(L, []), metal)
        up = 100.0 * len(miss) / len(metal)
        if up > pct:
            out[L] = dict(uncovered=len(miss), metal_rects=len(metal), uncovered_pct=round(up, 2), example_nm=list(miss[0]))
    return out


# PIN-EOL 11-25 (COORD, S81 col_h9_r2: 358 constant M5 Lef58EolKeepOut DRT marks = 179 pins of dsfd_qbank_S/N, dsfd_node_NNfd,
# n25): a signal pin sliver whose own wire continues as OBS (or OBS grown up to it) puts an OBS line end inside the EOL
# keep-out of the pin end, which DRT can never clear.  v4: the pin's own same-layer wire is merged into the pin shape
# (abstract_detail.merge_pin_wires, exact metal only), and the grown OBS is cut back EOL_CLEAR from every signal pin shape;
# real foreign metal inside that band stays OBS at min spacing (never exposed).  ASAP7 LEF58_EOLKEEPOUT forward extension
# M4/M5 0.048 (tech LEF), M6/M7 one pitch.
EOL_CLEAR = {"M4": 0.048, "M5": 0.048, "M6": 0.064, "M7": 0.064}


def _grow(rs, g, Wn, Hn):
    return [(max(0, r[0] - g), max(0, r[1] - g), min(Wn, r[2] + g), min(Hn, r[3] + g)) for r in rs]


def pin_eol_findings(path, layers=STALE_LAYERS):
    """signal pin shapes whose own-wire OBS stub ends less than EOL_CLEAR past the pin line end, or with a separate OBS rect
    inside EOL_CLEAR beyond a line end (the DRT Lef58EolKeepOut class; a long own wire past the pin is fine)
    -> {layer: {"pins": n pin names, "shapes": n, "example": [pin, rect nm, obs rect nm]}}"""
    lines, _, obs, _, (W, H) = K._parse(Path(path).read_text())
    big = W * H * 1e6 / 2           # a blanket rect (> half the macro) is the blanket form, not a stub
    obs = {L: [q for q in rs if (q[2] - q[0]) * (q[3] - q[1]) <= big] for L, rs in obs.items()}
    names, cur, sig, lay, shapes = {}, None, False, None, []
    for ln in lines:
        s = ln.strip()
        if s == "OBS":
            break
        m = re.match(r"PIN\s+(\S+)", s)
        if m:
            cur, sig = m.group(1), False
        elif s.startswith("USE "):
            sig = s.rstrip(" ;").split()[1] == "SIGNAL"
        m = re.match(r"LAYER\s+(\w+)", s)
        if m:
            lay = m.group(1)
        m = _RECT.match(ln)
        if m and cur and sig and lay in layers:
            shapes.append((cur, lay, tuple(_nm(v) for v in m.groups())))
    out = {}
    idx = {L: _binned(obs.get(L, [])) for L in layers}
    for pin, L, r in shapes:
        e = _nm(EOL_CLEAR[L])
        horiz = (r[2] - r[0]) >= (r[3] - r[1])
        # touching box, plus the two line-end extension boxes
        zones = [r]
        if horiz:
            zones += [(r[0] - e, r[1], r[0], r[3]), (r[2], r[1], r[2] + e, r[3])]
        else:
            zones += [(r[0], r[1] - e, r[2], r[1]), (r[0], r[3], r[2], r[3] + e)]
        ix, cell = idx[L]
        rs = obs.get(L, [])
        cand = set()
        for z in zones:
            for bx in range(z[0] // cell, z[2] // cell + 1):
                for by in range(z[1] // cell, z[3] // cell + 1):
                    cand.update(ix.get((bx, by), ()))
        a0, a1 = (0, 2) if horiz else (1, 3)          # long axis
        n0, n1 = (1, 3) if horiz else (0, 2)          # narrow axis
        hit, ext = None, {0: 0, 1: 0}
        for i in cand:
            q = rs[i]
            touch = q[0] <= r[2] and q[2] >= r[0] and q[1] <= r[3] and q[3] >= r[1]
            if touch:
                if q[n0] < r[n1] and q[n1] > r[n0]:   # own wire continuing along the pin's track
                    ext[0] = max(ext[0], r[a0] - q[a0])
                    ext[1] = max(ext[1], q[a1] - r[a1])
                continue
            for z in zones[1:]:                       # foreign / separate OBS inside the line-end keep-out
                if q[0] < z[2] and q[2] > z[0] and q[1] < z[3] and q[3] > z[1]:
                    hit = q
        # an own-wire OBS stub that ends less than the keep-out past the pin end (col_h9_r2: pin to 0.084, OBS to 0.131)
        for end in (0, 1):
            if 0 < ext[end] < e and hit is None:
                hit = ["stub", end, ext[end]]
        if hit:
            d = out.setdefault(L, {"pins": set(), "shapes": 0, "example": [pin, list(r), list(hit)]})
            d["pins"].add(pin)
            d["shapes"] += 1
    return {L: dict(pins=len(d["pins"]), shapes=d["shapes"], example=d["example"]) for L, d in out.items()}


def pin_eol_fix(lef_in, lef_out, layers=STALE_LAYERS, drop_duplicates=True):
    """PIN-EOL repair of an existing view (any generator): each own-wire OBS stub that touches a signal pin on its track, has
    the pin's exact width and ends < EOL_CLEAR past the pin end (pin_eol_findings 'stub') is moved from OBS into that pin
    (it IS that pin's metal: same layer, same track, same width, touching).  Nothing else changes; separate-OBS findings are
    reported, not touched.  -> report"""
    lines = Path(lef_in).read_text().split("\n")
    _, obs_start, obs, _, (W, H) = K._parse("\n".join(lines))
    big = W * H * 1e6 / 2
    pins, cur, sig, lay, last = [], None, False, None, {}
    for i, ln in enumerate(lines[:obs_start]):
        s = ln.strip()
        m = re.match(r"PIN\s+(\S+)", s)
        if m:
            cur, sig = m.group(1), False
        elif s.startswith("USE "):
            sig = s.rstrip(" ;").split()[1] == "SIGNAL"
        m = re.match(r"LAYER\s+(\w+)", s)
        if m:
            lay = m.group(1)
        m = _RECT.match(ln)
        if m and cur and sig and lay in layers:
            pins.append((cur, lay, tuple(_nm(v) for v in m.groups()), i))
    move, ins = set(), {}
    # A routed pin stack can publish a conductor already present in OBS.
    # Remove the redundant OBS box only if exactly one signal pin owns it.
    pin_owners = {}
    for pin, L, r, _ in pins:
        pin_owners.setdefault((L, r), set()).add(pin)
    duplicates = {(L, r) for (L, r), owners in pin_owners.items() if len(owners) == 1}
    near = {L: K.RectIndex([q for q in rs if (q[2] - q[0]) * (q[3] - q[1]) <= big]) for L, rs in obs.items()
            if L in layers}
    for pin, L, r, i in pins:
        e = _nm(EOL_CLEAR[L])
        horiz = (r[2] - r[0]) >= (r[3] - r[1])
        a0, a1, n0, n1 = (0, 2, 1, 3) if horiz else (1, 3, 0, 2)
        ix = near.get(L)
        for q in ([ix.rects[k] for k in ix.near(r)] if ix else []):
            if (L, q) in move:
                continue
            if not (q[0] <= r[2] and q[2] >= r[0] and q[1] <= r[3] and q[3] >= r[1]):
                continue
            if (q[n0], q[n1]) != (r[n0], r[n1]):
                continue
            ext = max(r[a0] - q[a0], q[a1] - r[a1])
            if 0 < ext < e:
                move.add((L, q))
                ins.setdefault(i, []).append(q)
    # drop_duplicates=False: only the stubs move.  On a view with a full M3 blanket, removing an OBS that duplicates a pin left TritonRoute without an access
    # point (ot_s81sl_vn_a hq_d[140], vn_b hq_d[124]), so porous_views.eol_fix keeps them.
    redundant = move | duplicates if drop_duplicates else move
    out, lay = [], None
    for j, ln in enumerate(lines):
        if j > obs_start:
            m = re.match(r"\s*LAYER\s+(\w+)", ln)
            if m:
                lay = m.group(1)
            m = _RECT.match(ln)
            if m and (lay, tuple(_nm(v) for v in m.groups())) in redundant:
                continue
        out.append(ln)
        for q in ins.get(j, []):
            out.append("        RECT  %.3f %.3f %.3f %.3f ;" % tuple(v / 1000 for v in q))
    Path(lef_out).write_text("\n".join(out))
    return dict(moved=len(move), pins=len(ins), before=pin_eol_findings(lef_in), after=pin_eol_findings(lef_out))


def regrow(lef_in, lef_out, layers, extra=None, *, wide_obs_clearance=False):
    """v3 (Fable 11-25, = KV-PC-ABSTRACT v3): grow each OBS rect of `layers` by max(min spacing, pitch) (= merge gap 2 x pitch / 2),
    clip to the outline, merge, cut ONLY each signal pin's own shape (foreign metal and its spacing stay OBS), regrow slivers
    below the layer min width in place (never over a pin, never outside the macro) -> lef_out; -> per-layer stats"""
    text = Path(lef_in).read_text()
    lines, obs_start, obs, sig_pins, (W, H) = K._parse(text)
    Wn, Hn = _nm(W), _nm(H)
    keep, lay, end = lines[:obs_start + 1], None, None
    for j in range(obs_start + 1, len(lines)):
        s = lines[j].strip()
        m = re.match(r"LAYER\s+(\w+)", s)
        if m:
            lay = m.group(1)
        if s == "END" and lines[j].startswith("  END"):
            end = j
            break
        if lay in layers:
            continue
        keep.append(lines[j])
    blocks, stats = [], {}
    for L in layers:
        g = _nm(max(MIN_SPACE.get(L, 0.024), PITCH.get(L, 0.048)))
        old = obs.get(L, []) + list((extra or {}).get(L, []))
        grown = [(max(0, r[0] - g), max(0, r[1] - g), min(Wn, r[2] + g), min(Hn, r[3] + g)) for r in old]
        clear = list(sig_pins.get(L, []))
        # PIN-EOL: grown OBS stops EOL_CLEAR short of every signal pin shape; real foreign metal inside that band stays OBS
        # at its exact (signed, DRC-clean) geometry: never exposed, never grown into the pin's line-end keep-out
        # ASAP7 M4/M5 parallel spacing rises to 72 nm at width 25 nm.
        # A 24 nm jog 72 nm from a pin can otherwise become a synthetic
        # 72 nm obstruction 48 nm away. Preserve all exact metal below.
        clearance = 72 if wide_obs_clearance and L in ("M4", "M5") else _nm(EOL_CLEAR.get(L, 0.048))
        zone = _grow(clear, clearance, Wn, Hn)
        # PIN-VIA 11-25 (hd_host_e re-route DRT-0073 in_data[127]): the grown halo of two real M6 wires 98 nm apart merged over
        # an M5 pin and left it no via landing; the halo is also cut over the signal pins of the layers below/above
        # (real metal there stays exact), so a pin keeps every access the real metal allows
        n = int(L[1:]) if L[1:].isdigit() else 0
        adj = [r for M in ("M%d" % (n - 1), "M%d" % (n + 1)) for r in sig_pins.get(M, [])]
        zone += _grow(adj, _nm(EOL_CLEAR.get(L, 0.048)), Wn, Hn)
        real = list(old)
        # slivers regrow only outside the keep-out band; one that cannot grow is dropped, and the exact foreign metal is put
        # back afterwards so a dropped piece never exposes real metal (overlapping OBS rects are fine in a LEF)
        res, sl = K.fix_slivers(K.union_minus(K.union_minus(grown, zone) + real, clear), zone, _nm(MIN_WIDTH.get(L, 0.024)), (0, 0, Wn, Hn))
        pinned = K.RectIndex(clear)
        res = sorted(set(res) | {r for r in real if not pinned.contains(r)})
        if res:
            blocks.append(f"    LAYER {L} ;")
            blocks += [f"     RECT  {a / 1000:.3f} {b / 1000:.3f} {c / 1000:.3f} {d / 1000:.3f} ;" for a, b, c, d in res]
        stats[L] = dict(grow_um=g / 1000, exact_rects=len(old), rects=len(res),
                        exact_area_pct=round(100 * K._area(K.union_minus(old, [])) / (W * H), 2),
                        blocked_pct=round(100 * K._area(K.union_minus(res, [])) / (W * H), 2), **sl)
    Path(lef_out).write_text("\n".join(keep + blocks + lines[end:]))
    return stats


def omit_enclosed_stack_rects(lines, emitted):
    """Drop only strictly contained generated RECTs in one uninterrupted, unmasked LAYER group.

    A via patch can be shorter than its width. Kept separately after its pin wire has merged,
    its short axis makes it appear to have an independent line end. The containing RECT proves
    that removing the patch representation leaves the exact pin metal and access area unchanged.
    """
    generated = {id(s) for s in emitted}  # retain the original strings throughout the wire merge
    drop, group, pin, layer = {}, [], None, None
    for i, line in enumerate(lines):
        s = line.strip()
        if s == "OBS":
            break
        m = _RECT.fullmatch(s) if layer else None
        if m and "MASK" not in s and all(len(v.partition(".")[2]) <= 3 for v in m.groups()):
            r = tuple(_nm(v) for v in m.groups())
            if r[0] < r[2] and r[1] < r[3]:
                group.append((i, r))
                continue
        for j, r in group:
            if id(lines[j]) not in generated:
                continue
            for _, q in group:
                if q != r and q[0] <= r[0] and q[1] <= r[1] and r[2] <= q[2] and r[3] <= q[3]:
                    drop[j] = dict(pin=pin, layer=layer, rect_nm=r, inside_nm=q)
                    break
        group, layer = [], None
        if s.startswith("PIN "):
            pin = s.split()[1]
        elif s.startswith("END "):
            pin = None
        elif pin and re.fullmatch(r"LAYER\s+M[4-7]\s*;", s):
            layer = s.split()[1]
    return [s for i, s in enumerate(lines) if i not in drop], list(drop.values())


def add_pin_stack(lines, stack, layers, emitted=None):
    """PIN-STACK 11-25 (hd_host_e in_data[127]): the core's own routed metal of each signal BTerm net next to its pin
    (pin_stack json from tools/die_plan/pinstack_def.py on the signed core DEF) becomes PIN geometry on `layers`: the router
    may land on it (it is that net's metal) instead of seeing it as OBS over the pin.  lines keepends.  -> (lines, n rects)"""
    out, cur, n = [], None, 0
    for ln in lines:
        m = re.match(r"\s*PIN\s+(\S+)", ln)
        if m:
            cur = m.group(1)
        if cur and ln.strip() == "END" and ln.startswith("    END") and not ln.startswith("     "):
            add = [r for r in (stack.get(cur) or {}).get("stack", []) if r[0] in layers]
            for L in sorted({r[0] for r in add}):
                out.append("      LAYER %s ;\n" % L)
                for r in add:
                    if r[0] == L:
                        out.append("        RECT  %.3f %.3f %.3f %.3f ;\n" % tuple(v / 1000 for v in r[1:]))
                        if emitted is not None:
                            emitted.append(out[-1])
                        n += 1
            cur = None
        out.append(ln)
    return out, n


# CUT OBS (module doc): each cut layer the parent can land on a core pin with, and its two metals; the selection distance.
# Same values as core_cut_keepout.CUT_METALS / NEAR (test_abstract_exact_cuts checks they agree).
CUT_METALS = {"V4": ("M4", "M5"), "V5": ("M5", "M6"), "V6": ("M6", "M7")}
CUT_NEAR_NM = 50
PG_USES = ("POWER", "GROUND")


def non_pg_pin_rects(lines):
    """{layer: [nm rect]} of every pin shape whose USE is not POWER/GROUND (signal and clock pins; no USE = signal)"""
    out = {}
    for shapes in non_pg_pins(lines).values():
        for L, r in shapes:
            out.setdefault(L, []).append(r)
    return out


def pins_under_cut_obs(path):
    """{pin: n cut OBS rects on its shapes}: non-PG pins whose own pin-access via is now a cut OBS.  The parent must then reach
    them with a via >= cut spacing from it (the real core via is there either way); listed so a pin left without a landing
    (a short stub with the via in its middle) is visible in the receipt, never a silent DRT-0073."""
    lines = Path(path).read_text().splitlines()
    idx = {L: K.RectIndex(sorted(rs)) for L, rs in existing_cut_obs(lines).items()}
    out = {}
    for pin, shapes in non_pg_pins(lines).items():
        n = 0
        for cl, metals in CUT_METALS.items():
            if cl not in idx:
                continue
            hit = set()
            for L, r in shapes:
                if L in metals:
                    hit.update(i for i in idx[cl].near(r) if idx[cl].rects[i][0] < r[2] and idx[cl].rects[i][2] > r[0]
                               and idx[cl].rects[i][1] < r[3] and idx[cl].rects[i][3] > r[1])
            n += len(hit)
        if n:
            out[pin] = n
    return out


def non_pg_pins(lines):
    """{pin: [(layer, nm rect)]} of every pin whose USE is not POWER/GROUND"""
    out, pin, use, lay, held = {}, None, "SIGNAL", None, []
    for ln in lines:
        t = ln.split()
        if not t:
            continue
        if t[0] == "OBS":
            break
        if t[0] == "PIN" and len(t) > 1:
            pin, use, lay, held = t[1], "SIGNAL", None, []
        elif pin is None:
            continue
        elif t[0] == "USE" and len(t) > 1:
            use = t[1].rstrip(";")
        elif t[0] == "LAYER" and len(t) > 1:
            lay = t[1]
        elif t[0] == "RECT":
            m = _RECT.match(ln)
            if m and lay:
                held.append((lay, tuple(_nm(v) for v in m.groups())))
        elif t[0] == "END" and len(t) > 1 and t[1] == pin:
            if use not in PG_USES:
                out.setdefault(pin, []).extend(held)
            pin = None
    return out


def select_cuts(cuts, pins, W_nm, H_nm, near=CUT_NEAR_NM):
    """core cuts ({cut layer: [[x0, y0, x1, y1] nm]}) a parent via could come within cut spacing of: those within `near` of a
    non-PG pin shape on either metal of the cut, or of the macro outline -> {cut layer: sorted unique nm rects}"""
    out = {}
    for cl, metals in CUT_METALS.items():
        rs = [tuple(int(v) for v in r) for r in cuts.get(cl, ())]
        if not rs:
            continue
        idx = K.RectIndex([(p[0] - near, p[1] - near, p[2] + near, p[3] + near) for m in metals for p in pins.get(m, ())])
        keep = {r for r in rs if r[0] < near or r[1] < near or r[2] > W_nm - near or r[3] > H_nm - near or idx.overlaps(r)}
        if keep:
            out[cl] = sorted(keep)
    return out


def existing_cut_obs(lines):
    """{cut layer: {nm rect}} already in the OBS section of the FIRST macro.

    First-macro scope, like non_pg_pin_rects and the SIZE / MACRO name add_cut_obs and cut_lint read: a staged LEF can hold
    several MACROs, and a sibling's cut OBS is not the core's (review of #85: a two-MACRO LEF whose core is cut-blind but
    whose sibling declares a V4 OBS passed cut_lint with {})."""
    got, obs, lay, seen = {}, False, None, False
    for ln in lines:
        t = ln.split()
        if t[:1] == ["MACRO"]:
            if seen:
                break
            seen = True
        if t == ["OBS"]:
            obs, lay = True, None
        elif t == ["END"]:
            obs = False
        elif obs and t[:1] == ["LAYER"]:
            lay = t[1]
        elif obs and lay in CUT_METALS and t[:1] == ["RECT"]:
            m = _RECT.match(ln)
            if m:
                got.setdefault(lay, set()).add(tuple(_nm(v) for v in m.groups()))
    return got


def add_cut_obs(src, dst, cuts):
    """the selected core cuts (select_cuts on the pins of `src`) appended to the OBS of `src` -> `dst` (may be `src`); a cut
    already present is not repeated, every other byte is unchanged.  -> {cut layer: rects added}"""
    src, dst = Path(src), Path(dst)
    lines = src.read_text().splitlines(keepends=True)
    W = H = macro = None
    for ln in lines:
        t = ln.split()
        if t[:1] == ["MACRO"] and macro is None:
            macro = t[1]
        m = re.match(r"\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", ln)
        if m:
            W, H = _nm(m.group(1)), _nm(m.group(2))
            break
    if W is None or macro is None:
        raise ValueError("%s: no MACRO / SIZE" % src)
    have = existing_cut_obs(lines)
    add = {L: [r for r in rs if r not in have.get(L, set())] for L, rs in select_cuts(cuts, non_pg_pin_rects(lines), W, H).items()}
    add = {L: rs for L, rs in add.items() if rs}
    block = "".join("    LAYER %s ;\n" % L + "".join("     RECT  %.3f %.3f %.3f %.3f ;\n" % tuple(v / 1000 for v in r) for r in rs)
                    for L, rs in sorted(add.items()))
    out, obs, done = [], False, False
    for ln in lines:
        t = ln.split()
        if t == ["OBS"]:
            obs = True
        elif obs and t == ["END"] and not done:
            out.append(block)
            obs, done = False, True
        elif t == ["END", macro] and not done:
            if block:
                out.append("  OBS\n" + block + "  END\n")      # a view without any OBS section gets one
            done = True
        out.append(ln)
    if not done:
        raise ValueError("%s: no OBS section and no END %s" % (src, macro))
    tmp = dst.with_name(dst.name + ".cuts.tmp")
    tmp.write_text("".join(out))
    os.replace(tmp, dst)
    return {L: len(rs) for L, rs in add.items()}


def odb_cuts(odb, blk, layers=tuple(CUT_METALS)):
    """{cut layer: sorted [[x0, y0, x1, y1] nm]} of every via cut of every net of the block (routed wires and special wires), in
    raw block coordinates: the frame write_abstract_lef writes the view in (checked on OpenROAD 26Q3: a DIEAREA ( 1000 2000 ) core
    keeps its pin at 1.988 2 in the LEF, SIZE = the die's upper right).  write_abstract_lef drops exactly these cuts."""
    if blk.getDbUnitsPerMicron() != 1000:
        raise ValueError("cut export expects 1000 database units per micron")
    got = {}

    def vias(via, p):
        x, y = (p.x(), p.y()) if hasattr(p, "x") else p        # tuple on OpenROAD 26Q3, odb.Point on others
        for b in via.getBoxes():
            L = b.getTechLayer()
            if L is not None and L.getName() in layers:
                got.setdefault(L.getName(), set()).add((x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax()))
    it, path, sh = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for n in blk.getNets():
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    v = s.getTechVia() or s.getBlockVia()
                    if v is not None:
                        vias(v, s.getViaXY())
        w = n.getWire()
        if w is None:
            continue
        it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(sh):
                s = sh.shape
                if s.isVia():
                    v = s.getTechVia() or s.getVia()
                    if v is not None:
                        vias(v, s.getViaXY())
    return {L: sorted(list(r) for r in rs) for L, rs in sorted(got.items())}


def cuts_main():
    """openroad -python entry: AE_CUTS_ODB (signed 6_final.odb) -> AE_CUTS_OUT (json of odb_cuts)"""
    import odb
    db = odb.dbDatabase.create()
    r = odb.read_db(db, os.environ["AE_CUTS_ODB"])
    db = r if r is not None and hasattr(r, "getChip") else db
    got = odb_cuts(odb, db.getChip().getBlock())
    out = Path(os.environ["AE_CUTS_OUT"])
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(json.dumps(got))
    os.replace(tmp, out)
    print("AE_CUTS", json.dumps({L: len(v) for L, v in got.items()}))
    return 0


def _stage(msg):
    """one progress line on stderr: a large view takes many minutes and must not look hung (slice_station__t41 11-29)"""
    print("AE_STAGE %s %s" % (time.strftime("%H:%M:%S"), msg), file=sys.stderr, flush=True)


def cut_lint(lef, cuts, near=CUT_NEAR_NM):
    """VIA FIDELITY (S81-COLMERGE-R2 12-16): the cut layers a view OMITS that its own core has at a pin stack or the outline
    -> {cut layer: {"core_selected": n, "view_obs": n}} for every layer where select_cuts() keeps core cuts and the view
    declares none.  Ground truth is the core's own cuts (AE_CUTS_ODB export), not a guess from the view's metal: an abstract
    whose core has a pin-access via it does not declare is the defect that put 447 V4.S.1-2-3 markers in 18 of 18 S81 columns.
    Empty dict = faithful (including a core that genuinely has no cuts)."""
    lines = Path(lef).read_text().splitlines()
    W, H = (None, None)
    for ln in lines:
        t = ln.split()
        if t[:1] == ["SIZE"] and len(t) >= 4:
            W, H = _nm(t[1]), _nm(t[3])
            break
    if W is None:
        raise ValueError("%s has no SIZE" % lef)
    want = select_cuts(cuts, non_pg_pin_rects(lines), W, H, near=near)
    have = existing_cut_obs(lines)
    return {cl: dict(core_selected=len(rs), view_obs=len(have.get(cl, ()))) for cl, rs in want.items() if not have.get(cl)}


def form(base, detail, out, receipt=None, layers="auto", pin_stack=None, cuts=None, require_cuts=False, *,
         wide_obs_clearance=False):
    """splice exact OBS of the blanket or stale routing layers (M4-M7), regrow, check, then add the core's cuts at the pins as
    cut OBS (--cuts) -> rc (0 ok, 1 nothing to do, 2 refused)"""
    base, detail, out = Path(base), Path(detail), Path(out)
    cut_rects = None
    # REFUSE RATHER THAN PUBLISH BLIND (S81-COLMERGE-R2 12-16): with --require-cuts, a form that was offered NO cuts at all
    # refuses instead of writing a view with no cut layer.  gen_phys sets it, so a failed cut export (which only printed
    # "the views get no cut OBS" and carried on) can no longer publish a cut-blind abstract.  An EMPTY --cuts file is a
    # measured "this core has no cuts" and is accepted.
    if require_cuts and not cuts:
        if receipt:
            Path(receipt).write_text(json.dumps(dict(schema="opentallas.abstract_exact.v4", verdict="REFUSED", problems=[
                "--require-cuts: no cuts offered, so the view would carry no cut layer; export them with AE_CUTS_ODB "
                "(a core with no vias still needs an explicit empty --cuts file)"]), indent=1))
        print("ABSTRACT_EXACT refused: --require-cuts and no --cuts offered", file=sys.stderr)
        return 2
    if cuts:
        try:
            cut_rects = json.loads(Path(cuts).read_text())
            if not isinstance(cut_rects, dict) or not all(
                    isinstance(rs, list) and all(isinstance(r, list) and len(r) == 4 and all(isinstance(v, int) for v in r) for r in rs)
                    for rs in cut_rects.values()):
                raise ValueError("expected {cut layer: [[x0, y0, x1, y1] int nm, ...]}")
        except (OSError, ValueError) as e:
            if receipt:
                Path(receipt).write_text(json.dumps(dict(schema="opentallas.abstract_exact.v4", verdict="REFUSED",
                                                         problems=["cuts %s not read: %s" % (cuts, e)]), indent=1))
            return 2
    _stage("census %s (%d MB detail)" % (out.name, detail.stat().st_size >> 20))
    st = {}
    if layers == "auto":
        bl = blanket_layers(base, detail)
        st = stale_layers(base, detail)
        st.update({L: dict(pin_eol=v) for L, v in pin_eol_findings(base).items() if L not in st})   # PIN-EOL in the bound view
        sel = [L for L in STALE_LAYERS if L in bl or L in st]
    else:
        bl = {}
        sel = [L for L in layers.split(",") if L]
    rec = dict(schema="opentallas.abstract_exact.v4", base=str(base), base_sha256=A._sha(str(base)), detail=str(detail),
               detail_sha256=A._sha(str(detail)), layers=sel, blanket=bl, stale=st, obs_before=coverage(base, STALE_LAYERS),
               cuts=str(cuts) if cuts else None, cuts_sha256=A._sha(str(cuts)) if cuts else None)
    if not sel:
        rec["verdict"] = "NOTHING-TO-DO"
        rc = 1
        if cut_rects is not None:       # the routing layers need nothing, the cut layers still do
            src = out if out.is_file() else base         # the view in place (a caller's newer out is never replaced by base)
            try:
                rec["cut_obs_added"] = add_cut_obs(src, out, cut_rects)
                rec["pins_under_cut_obs"] = pins_under_cut_obs(out)
                rec.update(verdict="CUTS-ONLY", cut_obs_source=str(src), out_sha256=A._sha(str(out)))
                rc = 0
            except (OSError, ValueError) as e:         # out untouched (add_cut_obs replaces it only when written)
                rec["cut_obs_error"] = repr(e)
                print("ABSTRACT_EXACT cut OBS not added: %r" % e, file=sys.stderr)
        if receipt:
            Path(receipt).write_text(json.dumps(rec, indent=1))
        return rc
    tmp = out.with_name(out.name + ".exact.tmp")
    _stage("splice %s" % ",".join(sel))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = A.main(["splice", "--base", str(base), "--detail", str(detail), "--layers", ",".join(sel), "--bloat-factor", "0",
                     "--out", str(tmp)])
    sp = json.loads(buf.getvalue() or "{}")
    problems = [p for p in sp.get("problems", []) if p != EXPECTED_PROBLEM]
    rec["splice"] = {k: sp.get(k) for k in ("rects", "pin_clear", "pg_pin_layers", "problems")}
    if rc not in (0, 1) or problems:
        rec["verdict"] = "REFUSED"
        rec["problems"] = problems or ["splice rc %s" % rc]
        if tmp.exists():
            tmp.unlink()
        if receipt:
            Path(receipt).write_text(json.dumps(rec, indent=1))
        return 2
    # PIN-EOL: the pin's own same-layer wire (exact metal, touching the pin) becomes pin shape before the OBS is grown
    with open(tmp) as fh:
        lns = fh.readlines()
    if pin_stack:     # first: the stack becomes pin shape, then its touching exact metal (via enclosures) merges in too
        emitted = []
        lns, rec["pin_stack_rects"] = add_pin_stack(lns, json.load(open(pin_stack)), set(sel), emitted)
    lns, rec["pin_wire_merge"] = A.merge_pin_wires(lns, set(sel))
    if pin_stack:
        lns, rec["enclosed_stack_rects"] = omit_enclosed_stack_rects(lns, emitted)
    # PIN-SLIVER 12-05 (WING-NM): a disconnected pin fragment shorter than the min wire length (write_abstract_lef clips the net at the
    # pin window) leaves the PIN; it is exact metal, so the PIN-METAL step below puts it back as OBS (never exposed)
    lns, rec["pin_slivers"] = A.demote_pin_slivers(lns, set(sel))
    tmp.write_text("".join(lns))
    _stage("regrow")
    # PIN-METAL 11-25: exact BTerm metal the bound pins do not cover (a bound view whose pin shapes differ from the signed DB,
    # e.g. LL*/hcpost/elemA/B) is real metal of that net: it becomes OBS so no foreign wire is routed onto it
    _, _, _, xp0 = layer_rects(detail)
    _, _, _, bp0 = layer_rects(tmp)
    extra = {L: K.union_minus(xp0.get(L, []), bp0.get(L, [])) for L in sel}
    rec["pin_metal_to_obs"] = {L: len(v) for L, v in extra.items() if v}
    if wide_obs_clearance:
        rec["wide_obs_clearance_nm"] = {L: 72 for L in sel if L in ("M4", "M5")}
    rec["regrow"] = regrow(tmp, out, sel, extra, wide_obs_clearance=wide_obs_clearance)
    tmp.unlink()
    _stage("check")
    # the check compares against the base with the same merged pin rects (only RECT lines added inside PIN sections)
    bh, bb, bt = A._split(base.read_text().splitlines(keepends=True))
    nh, _, _ = A._split(Path(out).read_text().splitlines(keepends=True))
    added = list(nh)
    for ln in bh:
        if ln in added:
            added.remove(ln)
    pins_ok = all(_RECT.match(ln) or re.match(r"\s*LAYER\s+M[4-7]\s*;", ln) for ln in added) and [ln for ln in nh if not _RECT.match(ln) and not (pin_stack and re.match(r"\s*LAYER ", ln))] == \
        [ln for ln in bh if not _RECT.match(ln) and not (pin_stack and re.match(r"\s*LAYER ", ln))]
    base_pm = out.with_name(out.name + ".basepm.tmp")
    base_pm.write_text("".join(nh + (bb or []) + bt))
    with contextlib.redirect_stdout(io.StringIO()):
        crc = A.main(["check", "--base", str(base_pm), "--new", str(out), "--layers", ",".join(sel)])
    base_pm.unlink()
    if not pins_ok:
        crc = 2
    _stage("real-metal exposure")
    # every exact metal rect of a replaced layer is still OBS or PIN (the keep-out cut and sliver drops never expose metal)
    _, _, xo, xp = layer_rects(detail)
    _, _, no, np_ = layer_rects(out)
    exposed = {L: round(K._area(K.union_minus(xo.get(L, []) + xp.get(L, []), no.get(L, []) + np_.get(L, []))), 6)
               for L in sel}
    rec["real_metal_exposed_um2"] = {L: v for L, v in exposed.items() if v}
    if rec["real_metal_exposed_um2"]:
        crc = 2
    rec["pin_rects_added"] = len(added)
    # VIEWEOL 11-29 (TOOL-VIEWLINT, FABLE-TOOLING-R2 N1): the view is linted when it is WRITTEN; M5 own-wire stubs inside the line-end keep-out are
    # repaired in place, a view that still has M5 EOL pins is a CHECK-FAIL (acceptance = kit_preflight col_view_eol).  OT_VIEWEOL=off disables.
    import view_eol_lint as VL
    rec["view_eol_lint"] = VL.enforce(out)
    if rec["view_eol_lint"]["verdict"] == "EOL-REMAINS":
        crc = 2
    if cut_rects is not None:       # last: selected on the final pin shapes (stack, merged wires, EOL repairs included)
        _stage("cut OBS")
        try:
            rec["cut_obs_added"] = add_cut_obs(out, out, cut_rects)
            rec["pins_under_cut_obs"] = pins_under_cut_obs(out)
        except (OSError, ValueError) as e:     # a view without its cut OBS is not the formed view: refused (blanket kept)
            rec["cut_obs_error"] = repr(e)
            crc = 2
        # POST-CONDITION (S81-COLMERGE-R2 12-16): the view it just wrote must declare every cut layer its core has at a pin
        # stack or the outline.  Checked on the file, not on what add_cut_obs believed it wrote, so a future change that
        # drops the cuts again fails here instead of shipping another cut-blind abstract.
        rec["cut_missing"] = miss = cut_lint(out, cut_rects)
        if miss:
            rec["problems"] = (rec.get("problems") or []) + [
                "cut layers the core has at a pin and the view does not declare: %s" % ", ".join(sorted(miss))]
            crc = 2
    acc = A.access_report(Path(out).read_text().split("\n"))
    rec.update(check_ok=crc == 0, obs_after=coverage(out, STALE_LAYERS), lef_bytes_before=base.stat().st_size,
               lef_bytes_after=out.stat().st_size, obs_rects_before=sum(1 for ln in open(base) if _RECT.match(ln)),
               obs_rects_after=sum(1 for ln in open(out) if _RECT.match(ln)),
               pins_without_access=sorted(p for p, e in acc["pins"].items() if not e["ok"]),
               pin_eol=pin_eol_findings(out),
               out_sha256=A._sha(str(out)), verdict="OK" if crc == 0 else "CHECK-FAIL")
    if receipt:
        Path(receipt).write_text(json.dumps(rec, indent=1))
    return 0 if crc == 0 else 2


# --------------------------------------------------------------------------- PRECHECK ABSTRACT-BLANKET-OBS (report-only)
LEVEL = "WARN"          # r703: a new check is report-only until COORD rules otherwise


def _hard_core_lefs(raw):
    seen = {}

    def walk(o, t):
        if isinstance(o, dict):
            lef = o.get("lef")
            if isinstance(lef, str) and lef.endswith(".lef"):
                seen.setdefault(lef, set()).add(t)
            for k, v in o.items():
                if k != "lef":
                    walk(v, t)
        elif isinstance(o, list):
            for v in o:
                walk(v, t)
    for t, d in (raw.get("partition_types") or {}).items():
        walk((d or {}).get("hard_cores"), t)
    return seen


def findings(raw, tree, max_list=40):
    """one WARN line per bound hard-core view whose M4-M6 OBS is BLANKET (>= 80 % with <= 4 rects: the
    -bloat_occupied_layers signature), plus one LIST line.  Generated memory macros are skipped.  Never a FAIL."""
    die = raw.get("die", "?")
    out, n, flagged = [], 0, 0
    for lef, types in sorted(_hard_core_lefs(raw).items()):
        if "asap7_memory_macros" in lef or os.path.basename(lef).endswith("_phy.lef"):
            continue
        p = lef if os.path.isabs(lef) else os.path.join(tree or ".", lef)
        if not os.path.isfile(p):
            continue
        n += 1
        try:
            cov = coverage(p)
        except Exception as e:  # noqa: BLE001
            out.append(f"{LEVEL} ABSTRACT-BLANKET-OBS {die}/{os.path.basename(lef)}: not read ({type(e).__name__})")
            continue
        bl = {L: c for L, c in cov.items() if c[0] >= BLANKET_OBS_PCT and c[1] <= 4}
        if not bl:
            continue
        flagged += 1
        if flagged <= max_list:
            ly = ", ".join(f"{L} {c[0]:.0f}%/{c[1]} rect" for L, c in sorted(bl.items()))
            out.append(f"{LEVEL} ABSTRACT-BLANKET-OBS {die}/{os.path.basename(lef)[:-4]}: {ly} (one-rect blanket OBS, "
                       f"write_abstract_lef -bloat_occupied_layers; {len(types)} type(s) e.g. {sorted(types)[0]}); "
                       f"report-only: re-export with tools/die_plan/abstract_exact.py form (exact routing-layer OBS)")
    out.append(f"LIST ABSTRACT-BLANKET-OBS die {die} hard-core views {n} blanket {flagged}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("form")
    f.add_argument("--base", required=True)
    f.add_argument("--detail", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--receipt")
    f.add_argument("--layers", default="auto")
    f.add_argument("--pin-stack", help="pinstack_def.py json of the signed core DEF (same-net metal at each pin -> PIN)")
    f.add_argument("--cuts", help="the core's cuts (AE_CUTS_ODB export): those at the pins become cut-layer OBS")
    f.add_argument("--wide-obs-clearance", action="store_true",
                   help="keep synthetic M4/M5 OBS growth 72 nm from same-layer signal pins, preserving exact metal")
    f.add_argument("--require-cuts", action="store_true",
                   help="refuse (rc 2) when no --cuts are offered, instead of publishing a view with no cut layer")
    cl = sub.add_parser("cut-lint", help="FAIL when a view omits a cut layer its own core has at a pin stack or the outline")
    cl.add_argument("--lef", required=True)
    cl.add_argument("--cuts", required=True, help="the core's cuts (AE_CUTS_ODB export)")
    c = sub.add_parser("census")
    c.add_argument("--lef", required=True)
    c.add_argument("--detail")
    e = sub.add_parser("pin-eol", help="census: signal pins with OBS inside the line-end keep-out (Lef58EolKeepOut class)")
    e.add_argument("lefs", nargs="+")
    x = sub.add_parser("pin-eol-fix", help="move own-wire OBS stubs ending inside the pin line-end keep-out into the pin")
    x.add_argument("--lef", required=True)
    x.add_argument("--out", required=True)
    t = sub.add_parser("tcl")
    t.add_argument("--odb", required=True)
    t.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "form":
        return form(a.base, a.detail, a.out, a.receipt, a.layers, a.pin_stack, a.cuts, a.require_cuts,
                    wide_obs_clearance=a.wide_obs_clearance)
    if a.cmd == "cut-lint":
        miss = cut_lint(a.lef, json.loads(Path(a.cuts).read_text()))
        print(json.dumps(dict(lef=a.lef, lef_sha256=A._sha(a.lef), cuts=a.cuts, cuts_sha256=A._sha(a.cuts),
                              missing=miss, verdict="FAIL" if miss else "PASS")))
        return 2 if miss else 0
    if a.cmd == "pin-eol-fix":
        print(json.dumps(pin_eol_fix(a.lef, a.out)))
        return 0
    if a.cmd == "pin-eol":
        for f in a.lefs:
            try:
                print(json.dumps(dict(lef=f, sha256=A._sha(f), pin_eol=pin_eol_findings(f))))
            except Exception as ex:          # a census row per file, never a crash
                print(json.dumps(dict(lef=f, error=repr(ex))))
        return 0
    if a.cmd == "census":
        res = dict(obs=coverage(a.lef, ("M1", "M2", "M3") + ROUTING + ("M7",)))
        if a.detail:
            res["metal"] = coverage(a.detail, ("M1", "M2", "M3") + ROUTING + ("M7",), with_pins=True)
            res["blanket"] = blanket_layers(a.lef, a.detail)
        print(json.dumps(res))
        return 0
    print("read_db %s\nwrite_abstract_lef -bloat_factor 0 %s" % (a.odb, a.out))
    return 0


if __name__ == "__main__":
    # the cut export runs as `openroad -python abstract_exact.py` (no arguments); any CLI use is the normal tool
    sys.exit(cuts_main() if len(sys.argv) <= 1 and os.environ.get("AE_CUTS_ODB") else main())

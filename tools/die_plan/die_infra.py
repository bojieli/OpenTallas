#!/usr/bin/env python3
"""INFRASTRUCTURE-FIRST die method (OWNER D-INFRA-FIRST 2026-10-26 01:37 PDT; lanes/INFRA-FIRST.md; METHODOLOGY 11).
One shared tool for every die: power, clock and reset become FIXED pre-routes before die signal routing, so the die
signal GRT sees the exact leftover capacity.  Opt-in; die_trial.py / die_clock_mesh.py default paths are unchanged.

    die_infra.py pg      PLAN --out D [...]                  # (1) PG grid sized from per-region IR (infra_pg.py)
    (2) clock: die_clock_mesh.py build/balance (one mesh per clock region, driver islands = apply_clkmesh_sites.py)
    die_infra.py clockkit PLAN --kit KIT --out KC [--pg D/pg.json]
                                                             # clock-ALONE kit: partitions + pre-route PG, no signals;
                                                             # then die_clock_mesh.py combo MESH --kit KC + post.sh =
                                                             # the skew gate on the pre-routed clock alone (4)
    die_infra.py reset   PLAN --out D                        # (3) die reset wavefront + START hops (reset_tree.wf_plan)
    die_infra.py trim    MESH --offsets J --out MESH2 --plan PLAN
                                                             # (COORD 01:4x) die absorbs tile insertion residuals:
                                                             # per-tap stub trim pads from declared core-latency offsets
    die_infra.py freeze  PLAN --out D --clock MESH --guide G [--pg D/pg.json] [--reset D/reset.json]
                                                             # (4) fixed pre-routes: preroute.json (one geometry list),
                                                             # preroute.def (SPECIALNETS, FIXED), preroute_obs.tcl
                                                             # (their footprints as GRT obstructions), tracks.json
    die_infra.py grt     PLAN --kit KIT --pre D --out G [--m89]
                                                             # (5) die signal GRT (>= 50 iterations) on the leftover
    die_infra.py report  --pre D [--grt G ...] [--clock MESH] [--sites S.json] --out R.json
                                                             # (6) GRT overflow, skew TT/FF, IR, clock power, island
                                                             # area per type, leftover M8/M9
    die_infra.py master-plan PLAN --out D [--mesh M] [--tracks T] [--pg P] [--ir R.json ...] [--entries E]
                                                             # METHODOLOGY 12.7/12.8 master plan (master_plan.py):
                                                             # census, roads, bays, entry pins, slices + static gates
    die_infra.py sites   PLAN --out D [--mesh MESH] [--tracks D/preroute.json] [--pg D/pg.json] [--m89] [--bays B]
                                                             # INFRA-SITE SUFFICIENCY gate (infra_sites.py): corridor
                                                             # bay gaps <= reach, cut use, island via-stack porosity,
                                                             # bay/island fill + power, H-tree snap to islands

Pre-route geometry model (one list, three consumers):
  PG    die PG stripes (die.pg.grid or the sized pg.json grid), full-die STRIPE shapes on M8 (H) / M9 (V).
  CLOCK mesh straps (special net ck_mesh, as die_clock_mesh combo) + every routed clock net of the clock-alone GRT
        (route_<corner>.guide): each guide box becomes the clock wire along the box's long axis at the box centreline,
        NDR width; its obstruction is the NDR footprint (width + 2 x space).  GRT counts blocked tracks per gcell, so a
        centreline footprint blocks exactly the tracks the routed clock used in that gcell.
  RESET die wavefront hops parent rst_o_<k> -> child arst_n and START start_o_<k> -> start_i (+ die rst_n/start pins
        to the root): L routes, M8 horizontal then M9 vertical, default width (1 track + space).
GRT does not derate special wires (die_clock_mesh combo note), so every pre-route also goes in as an obstruction.
"""
import argparse
import hashlib
import bisect
import json
import math
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema as S  # noqa: E402
import pair_slack_gate as PSG  # noqa: E402  OWNER 12.25 die clock gate

DBU = 1000                       # asap7_tech_1x_201209.lef DATABASE MICRONS
HV = {"M8": "H", "M9": "V"}      # die PG / clock / reset layers (ASAP7: M8 horizontal, M9 vertical)
SIG_W, SIG_S = 0.04, 0.04        # default M8/M9 width / spacing (tech LEF)
NDR = {"4w": (0.16, 0.08), "8w": (0.32, 0.08), "2w": (0.08, 0.08)}


def load_plan(path):
    return S.Plan(S.load(path), Path(path))


# ------------------------------------------------------------------------------------------------------------- PG
# ASAP7 M8/M9 SPACINGTABLE (asap7_tech_1x_201209.lef, identical for M8 and M9): rows = width thresholds, columns =
# parallel run length thresholds 0 / 0.39975 / 1.19975 / 1.79975 um.  Die PG stripes are long, so a stripe beside
# another uses the last column: 0.04 below 0.49975 um width, 0.5 to 0.99975, 1.0 above (the 1.92-um VDDPHY stripes).
PG_SPACING_PRL = (0.0, 0.39975, 1.19975, 1.79975)
PG_SPACING_TABLE = ((0.0, (0.04, 0.04, 0.04, 0.04)), (0.49975, (0.04, 0.04, 0.04, 0.5)),
                    (0.99975, (0.04, 0.04, 0.04, 1.0)))


def pg_spacing(w, prl=float("inf")):
    """required same-layer M8/M9 spacing (um) for the wider shape width w at parallel run length prl."""
    row = [v for t, v in PG_SPACING_TABLE if w >= t][-1]
    return [s for t, s in zip(PG_SPACING_PRL, row) if prl >= t][-1] if prl > 0 else row[0]


def pg_grid(P, pg=None):
    """the die PG stripe rows in pg_rects form: the core grid (pg.json["grid"] when given, else the plan's die.pg.grid)
    PLUS every die.pg.domains (OWNER decision 7 PHY supply) grid.

    ONE PDN RULE (COORD 10-26 13:13, lane PDN-ONE): with domains, the rows are exactly the regions and rows that
    pg_regions.pdn_tcl hands pdngen (row["region"], row["rect_um"] = the region box, die-origin offset + nets order of
    the plan row), and pg_rects() turns them into pdngen's stripes with pg_regions.region_model (fit-inside-region,
    inner-edge trimming to the last same-net crossing).  pdn_model_match.py checks that model against a real pdngen
    dump per die.  A plan without domains returns the core rows unchanged (byte-identical PG)."""
    import pg_regions
    core = pg_regions.stack13_rows(P.die, json.loads(Path(pg).read_text())["grid"] if pg else P.die.get("pg", {}).get("grid", []))
    doms = P.die.get("pg", {}).get("domains") or []
    if not doms:
        return core
    rows = []
    for r in pg_regions.regions(dict(P.die, outline_um=[P.W, P.H], pg=dict(P.die.get("pg", {}), grid=core))):
        k = "ot_pg_%d" % len({q["region"] for q in rows})
        for g in r["grid"]:
            rows.append(dict(g, nets=list(g.get("nets") or r["nets"]), rect_um=list(map(float, r["rect_um"])),
                             region=k, region_nets=list(r["nets"]), phase="die"))
    return rows


def _cut(lo, hi, holes):
    """[lo, hi] minus the sorted (h0, h1) intervals -> list of kept (a, b)."""
    out, a = [], lo
    for h0, h1 in sorted(holes):
        if h1 <= a or h0 >= hi:
            continue
        if h0 > a:
            out.append((a, h0))
        a = max(a, h1)
    if a < hi:
        out.append((a, hi))
    return out


PG_PADS_ENV = "OT_DIE_PG_PADS"


def pg_pads(P, path=None):
    """[(net, layer, x0, y0, x1, y1)] of the supply pins' pad stacks of a stack-13 die (M8..M11, one rect per layer and
    supply pin; json or json.gz list of {"net", "layer", "um": [x0, y0, x1, y1]}).  A stack-13 die has no die M8/M9
    power straps; die_pg_stack13.py writes only these pad stacks there, so they are the die's M8/M9 PG metal.  path
    defaults to $OT_DIE_PG_PADS; missing with the stack-13 model on = FileNotFoundError.  Any other die: []."""
    import pg_regions
    if not pg_regions.no_die_m8m9(P.die):
        return []
    path = path or os.environ.get(PG_PADS_ENV)
    if not path or not Path(path).is_file():        # COORD 12-23: the switch is on and the pads are missing: an error, never silence
        raise FileNotFoundError("stack-13 PG model on (%s) but the pad-stack file is missing: %s ($%s)" % (
            "die_layers M12/M13" if S.is_stack13_die(P.die.get("layer_budget")) else "$" + pg_regions.PG_MODEL_ENV, path, PG_PADS_ENV))
    import gzip
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as f:
        rows = json.load(f)
    return [(r["net"], r["layer"], *map(float, r["um"])) for r in rows]


def pg_model_record(P, grid_layers=None):
    """COORD 12-23: what the die kit says about the PG grid it used: the model, the switch value, the die M8/M9 stripe layers of the grid,
    the pad-stack file and its sha256 (file bytes).  Checked by pg_model_check; written as pg_model.json next to obs.tcl."""
    import pg_regions
    on = pg_regions.no_die_m8m9(P.die)
    path = os.environ.get(PG_PADS_ENV) or ""
    sha = hashlib.sha256(Path(path).read_bytes()).hexdigest() if path and Path(path).is_file() else None
    return dict(model="stack13" if on else "plan", switch=os.environ.get(pg_regions.PG_MODEL_ENV, ""), die_layers=(P.die.get("layer_budget") or {}).get("die_layers"),
                grid_layers=sorted(grid_layers if grid_layers is not None else {g["layer"] for g in pg_grid(P)}), pads_file=path or None, pads_sha256=sha)


def pg_model_check(rec):
    """-> [why not] when the recorded switch contradicts the grid really drawn: stack-13 model with an M8/M9 stripe in the grid; the pad file given while the
    model is off (its pads would be silently ignored); the pad file's sha256 not the one the producer stated ($OT_DIE_PG_PADS_SHA256)"""
    bad = []
    if rec["model"] == "stack13" and {"M8", "M9"} & set(rec["grid_layers"]):
        bad.append("stack-13 PG model on but the grid still has die %s stripes" % "/".join(sorted({"M8", "M9"} & set(rec["grid_layers"]))))
    if rec["model"] != "stack13" and rec["pads_file"]:
        bad.append("$%s names a pad-stack file but the stack-13 PG model is off: the pads would be ignored" % PG_PADS_ENV)
    want = os.environ.get("OT_DIE_PG_PADS_SHA256")
    if want and rec["pads_sha256"] != want:
        bad.append("pad-stack file sha256 %s is not the producer's %s" % (rec["pads_sha256"], want))
    return bad


def pg_rects(P, grid, pads=None):
    """[(net, layer, x0, y0, x1, y1)] of every die PG stripe; the same stripe rule as die_trial.pg_stripes, with the
    net of every stripe (VDD/VSS alternate within one pitch) and optional region-limited rows (row["rect_um"]).

    Rows from pg_grid() with die.pg.domains also carry phase="die" (offset measured from the die origin, as
    pg_regions.pdn_tcl), clear_um (the stripe's own spacing kept from every region edge that is not the die edge) and
    holes_um (rects the stripe is cut out of, bloated by clear_um: the core grid around the PHY regions).

    A stack-13 die has no die M8/M9 straps (pg_grid drops those plan rows); its supply pins' pad stacks (pads= or
    $OT_DIE_PG_PADS, see pg_pads) are appended as rects instead.  Any other die: unchanged."""
    out = []
    reg = [g for g in grid if g.get("region")]
    if reg:                                   # pg_grid() regions: the pdngen model (pg_regions.region_model)
        import pg_regions
        D = pg_regions.DBU
        out += [(n, L, x0 / D, y0 / D, x1 / D, y1 / D) for n, L, x0, y0, x1, y1 in
                pg_regions.region_model(pg_regions.rows_regions(reg), (0, 0, pg_regions._d(P.W), pg_regions._d(P.H)))]
        grid = [g for g in grid if not g.get("region")]
    for g in grid:
        L = P.layers.get(g["layer"])
        if not L:
            continue
        nets = g.get("nets", ["VDD", "VSS"]) or ["VDD"]
        k = len(nets)
        x0, y0, x1, y1 = g.get("rect_um") or (0.0, 0.0, P.W, P.H)
        V = L["dir"] == "V"
        lo, hi = (x0, x1) if V else (y0, y1)
        alo, ahi = (y0, y1) if V else (x0, x1)
        m = g.get("clear_um")
        if g.get("phase") == "die":
            pos = lo + (g["offset_um"] - lo) % g["pitch_um"]
        else:
            pos = lo + g["offset_um"]
        die_lo, die_hi = 0.0, (P.W if V else P.H)
        die_alo, die_ahi = 0.0, (P.H if V else P.W)
        plo = lo + m if m is not None and lo > die_lo + 1e-9 else None       # keep-in from an inner region edge
        phi = hi - m if m is not None and hi < die_hi - 1e-9 else hi
        a0 = alo + m if m is not None and alo > die_alo + 1e-9 else alo
        a1 = ahi - m if m is not None and ahi < die_ahi - 1e-9 else ahi
        holes = g.get("holes_um") or ()
        mh = m or 0.0
        while pos < hi:
            for j in range(k):
                c = pos + j * g["pitch_um"] / k
                a, b = c - g["width_um"] / 2, c + g["width_um"] / 2
                if b > phi or (plo is not None and a < plo):
                    continue
                # holes that the stripe's perpendicular band meets (bloated by the stripe's own spacing)
                cut = [((h[1], h[3]) if V else (h[0], h[2])) for h in holes
                       if ((h[0], h[2]) if V else (h[1], h[3]))[0] - mh < b and a < ((h[0], h[2]) if V else (h[1], h[3]))[1] + mh]
                for s0, s1 in (_cut(a0, a1, [(h0 - mh, h1 + mh) for h0, h1 in cut]) if cut else [(a0, a1)]):
                    out.append((nets[j], g["layer"]) + ((a, s0, b, s1) if V else (s0, a, s1, b)))
            pos += g["pitch_um"]
    out += pads if pads is not None else pg_pads(P)
    return out


def pg_conflicts(rects, limit=10):
    """same-layer PG stripes of DIFFERENT nets (VDD vs VDDPHY counts) that overlap or sit closer than the ASAP7 LEF
    spacing for their width / parallel run length.  -> dict(shorts, spacing, examples).  The HBM-PG 10-26 gate."""
    B = 4.0
    bins = defaultdict(list)
    shorts = spacing = 0
    ex = []
    for k, r in enumerate(rects):
        n, L, x0, y0, x1, y1 = r
        V = (x1 - x0) < (y1 - y0)
        p0, p1 = (x0, x1) if V else (y0, y1)
        seen = set()
        for i in range(int((p0 - 1.0) // B), int((p1 + 1.0) // B) + 1):
            for j in bins.get((L, i), ()):
                t = rects[j]
                if j in seen or t[0] == n:
                    continue
                seen.add(j)
                gx = max(t[2] - x1, x0 - t[4])
                gy = max(t[3] - y1, y0 - t[5])
                if gx < 0 and gy < 0:
                    hit, kind = True, "short"
                else:
                    w = max(min(x1 - x0, y1 - y0), min(t[4] - t[2], t[5] - t[3]))
                    prl = max(-gx, -gy, 0.0)
                    d = math.hypot(max(gx, 0.0), max(gy, 0.0))
                    hit, kind = d < pg_spacing(w, prl) - 1e-6, "spacing"
                if hit:
                    if kind == "short":
                        shorts += 1
                    else:
                        spacing += 1
                    if len(ex) < limit:
                        ex.append(dict(kind=kind, a=list(r), b=list(t)))
        for i in range(int(p0 // B), int(p1 // B) + 1):
            if k not in bins[(L, i)][-1:]:
                bins[(L, i)].append(k)
    return dict(stripes=len(rects), shorts=shorts, spacing=spacing, examples=ex)


def cmd_pg(a):
    import infra_pg
    P = load_plan(a.plan)
    r = infra_pg.size_grid(P, Path(a.plan).resolve().parent, ir_budget_frac=a.ir_budget_frac, vdd=a.vdd,
                           phy_w_per_macro=a.phy_w, core_w_mm2=a.core_w_mm2)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "pg.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps({k: r[k] for k in ("grid", "tracks")}, indent=1))
    return 0


# ---------------------------------------------------------------------------------------------------------- reset
def reset_wires(P):
    """die reset wavefront + START hops as (net, kind, (x0, y0), (x1, y1)) in the die frame (reset_tree.wf_plan)."""
    import gen_phys
    import reset_tree as RT
    W = RT.wf_plan(P)
    rp = {n: (x, y) for n, _L, x, y in gen_phys.die_root_pins(P)}
    T = W["types"]
    ST = (W.get("start") or {}).get("types", {})
    out = []
    for p, r in W["parts"].items():
        tn = r["type"]
        if tn in T:
            dst = P.to_die(p, T[tn]["in_um"])
        else:                                   # hard leaf: its reset tap is its IN (the type's reset pin)
            dst = tuple(RT.part_reset_pin(P, p))       # already in the die frame
        if r["parent"] is None:
            src = rp.get(RT.die_reset_port(P)) or rp.get("rst_n")
            out.append(("rst_n", "reset", tuple(src), tuple(dst)))
            if tn in ST and "start" in rp:
                out.append(("start", "start", tuple(rp["start"]), tuple(P.to_die(p, ST[tn]["in_um"]))))
            continue
        q = r["parent"]
        k = int(r["source"].rsplit("_", 1)[1])
        o = T[P.parts[q]["type"]]["outs"][k]
        out.append(("rstw_" + re.sub(r"\W", "_", r["source"]), "reset", tuple(P.to_die(q, (o[1], o[2]))), tuple(dst)))
        if tn in ST and P.parts[q]["type"] in ST:
            so = ST[P.parts[q]["type"]]["outs"]
            if k < len(so):
                src = r["source"].replace(".rst_o_", ".start_o_")
                out.append(("stw_" + re.sub(r"\W", "_", src), "start", tuple(P.to_die(q, (so[k][1], so[k][2]))),
                            tuple(P.to_die(p, ST[tn]["in_um"]))))
    return W, out


def l_rects(a, b, w):
    """L route a -> b: M8 horizontal at a.y, then M9 vertical at b.x; [(layer, x0, y0, x1, y1)] wire rects."""
    (x0, y0), (x1, y1) = a, b
    h = w / 2
    r = []
    if abs(x1 - x0) > 1e-6:
        r.append(("M8", min(x0, x1), y0 - h, max(x0, x1), y0 + h))
    if abs(y1 - y0) > 1e-6:
        r.append(("M9", x1 - h, min(y0, y1), x1 + h, max(y0, y1)))
    return r


def cmd_reset(a):
    P = load_plan(a.plan)
    W, wires = reset_wires(P)
    rows = [dict(net=n, kind=k, a=[round(v, 4) for v in s], b=[round(v, 4) for v in d],
                 len_um=round(abs(s[0] - d[0]) + abs(s[1] - d[1]), 2)) for n, k, s, d in wires]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rep = dict(root=W["root"], max_release=W["max_release"], max_die_hop_um=W["max_die_hop_um"],
               hop_um=W["hop_um"], long_hops=W["long_hops"], unreachable=W["unreachable"], nets=len(rows),
               wire_mm=round(sum(r["len_um"] for r in rows) / 1e3, 3), wires=rows)
    (out / "reset.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "wires"}, indent=1))
    return 0


# ---------------------------------------------------------------------------------------------------------- clock
def read_guides(path):
    """OpenROAD write_guides -> {net: [(layer, x0, y0, x1, y1) um]}."""
    G, cur, box = {}, None, None
    for line in open(path):
        s = line.strip()
        if not s:
            continue
        if s == "(":
            box = []
            continue
        if s == ")":
            G[cur] = box
            cur, box = None, None
            continue
        if box is None:
            cur = s
            continue
        f = s.split()
        if len(f) >= 5:
            box.append((f[4], int(f[0]) / DBU, int(f[1]) / DBU, int(f[2]) / DBU, int(f[3]) / DBU))
    return G


def guide_wire(layer, x0, y0, x1, y1, w):
    """the clock wire a guide box stands for: along the box's long axis (the layer's preferred axis when the box is
    a single gcell), at the box centreline, width w."""
    dx, dy = x1 - x0, y1 - y0
    horiz = dx > dy + 1e-6 or (abs(dx - dy) <= 1e-6 and HV.get(layer, "H") == "H")
    h = w / 2
    if horiz:
        yc = (y0 + y1) / 2
        return (x0 + dy / 2, yc - h, x1 - dy / 2, yc + h) if dx > dy else ((x0 + x1) / 2 - h, yc - h, (x0 + x1) / 2 + h, yc + h)
    xc = (x0 + x1) / 2
    return (xc - h, y0 + dx / 2, xc + h, y1 - dx / 2) if dy > dx else (xc - h, (y0 + y1) / 2 - h, xc + h, (y0 + y1) / 2 + h)


def clock_rects(mesh_dir, guide, layers=("M8", "M9")):
    """[(net, layer, x0, y0, x1, y1, width)] of the clock pre-route: mesh straps + routed clock nets (guides)."""
    d = Path(mesh_dir)
    M = json.loads((d / "mesh.json").read_text())
    w, _s = NDR[M["meta"].get("ndr", "4w")]
    xs, ys = M["xs"], M["ys"]
    h = w / 2
    regions = M["meta"].get("regions")
    if M["meta"].get("regions_depth", 0) and not regions:
        raise ValueError("regional clock is missing its physical region strap geometry")
    out = []
    if regions:
        # The clock builder names physically isolated meshes ck_mesh_r<k>.
        # Reconstructing a full-die ck_mesh here would undo the region cuts and
        # silently short clocks whose crossings require real landed hardware.
        for r in regions:
            rx, ry = xs[r["i0"]:r["i1"]], ys[r["j0"]:r["j1"]]
            if not rx or not ry:
                raise ValueError(f"empty clock region {r['k']}")
            x0, y0, x1, y1 = r.get("strap_box_um", [rx[0], ry[0], rx[-1], ry[-1]])
            if not (x0 <= rx[0] <= rx[-1] <= x1 and y0 <= ry[0] <= ry[-1] <= y1):
                raise ValueError(f"clock region {r['k']} straps do not contain their intersections")
            net = f"ck_mesh_r{r['k']}"
            out += [(net, "M8", x0 - h, y - h, x1 + h, y + h, w) for y in ry]
            out += [(net, "M9", x - h, y0 - h, x + h, y1 + h, w) for x in rx]
    elif not xs or not ys:              # CLOCK-128-R4 lattice-tree build: fixed tree wires only, no mesh straps
        out = []
    else:
        out = [("ck_mesh", "M8", xs[0] - h, y - h, xs[-1] + h, y + h, w) for y in ys]
        out += [("ck_mesh", "M9", x - h, ys[0] - h, x + h, ys[-1] + h, w) for x in xs]
    nets = set((d / "clock_nets.txt").read_text().split()) if (d / "clock_nets.txt").exists() else None
    G = read_guides(guide) if guide else {}
    for n, boxes in G.items():
        if nets is not None and n not in nets:
            continue
        for L, x0, y0, x1, y1 in boxes:
            if L not in layers:
                continue
            out.append((n, L) + guide_wire(L, x0, y0, x1, y1, w) + (w,))
    return M, out


# ----------------------------------------------------------------------------------------------------------- trim
def trim_pads(offsets, quantum_ps, reserve=None):
    """COORD 01:4x (the die absorbs residuals): tap t whose tile's measured insertion exceeds plan by off[t] ps must
    get its clock off[t] earlier than the others; a mesh can only ADD delay below the strap, so every other tap gets
    k = round((off_max - off[t]) / quantum) trim pads after its stub buffer.  -> ({tap: k}, {tap: residual ps})."""
    if not offsets:
        return {}, {}
    if reserve is not None:
        # reserve mode: every stub carries `reserve` nominal trim pads (planned latency), so a tile may be faster OR
        # slower than plan: k = reserve - round(off / q), clamped to [0, 2 reserve]; residual = what is not absorbed.
        k = {t: min(2 * reserve, max(0, reserve - int(round(v / quantum_ps)))) for t, v in offsets.items()}
        res = {t: round(-(v + (k[t] - reserve) * quantum_ps), 3) for t, v in offsets.items()}
        return k, res
    top = max(offsets.values())
    k = {t: max(0, int(round((top - v) / quantum_ps))) for t, v in offsets.items()}
    res = {t: round((top - v) - k[t] * quantum_ps, 3) for t, v in offsets.items()}
    return k, res


def cmd_trim(a):
    import die_clock_mesh as DCM
    src, out = Path(a.dir), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    M = json.loads((src / "mesh.json").read_text())
    cells = json.loads((src / "place.json").read_text())
    data = json.loads((src / "nets.json").read_text())
    nets, ports = data["nets"], [tuple(p) for p in data["ports"]]
    raw = json.loads(Path(a.offsets).read_text())
    by_part = defaultdict(list)
    for t in M["taps"]:
        by_part[t["part"]].append(t["port"])
    off = {}
    for key, v in raw.items():                  # key = tap port, "part.tap" or "part" (all its taps)
        if key in by_part:
            for p in by_part[key]:
                off[p] = float(v)
        else:
            m_ = [t["port"] for t in M["taps"] if t["port"] == key or f"{t['part']}.{t['tap']}" == key]
            if not m_:
                raise SystemExit(f"die_infra trim: offset key {key} matches no tap")
            for p in m_:
                off[p] = float(v)
    for t in M["taps"]:
        off.setdefault(t["port"], 0.0)
    q = a.quantum_ps if a.quantum_ps else DCM.pad_delay(a.corner, a.libdir)
    K, res = trim_pads(off, q, a.reserve)
    by_load = {}
    for n in nets:
        for ld in n["loads"]:
            by_load[ld] = n
    added = 0
    for t in M["taps"]:
        k = K.get(t["port"], 0)
        if k <= 0:
            continue
        n = by_load["port:" + t["port"]]           # the net that drives the tap port (stub or split repeater)
        x, y = cells[n["drv"]]["x"], cells[n["drv"]]["y"]
        chain = []
        for i in range(k):
            nm = f"ckm_t_{added}"
            added += 1
            cells[nm] = dict(x=round(x + DCM.BUF_W * (i + 1), 4), y=round(y + 2 * DCM.ROW_Y, 4), kind="pad",
                             level=99, trim_of=t["port"])
            chain.append(nm)
        n["loads"] = [chain[0] if ld == "port:" + t["port"] else ld for ld in n["loads"]]
        for u, w in zip(chain, chain[1:]):
            nets.append(dict(name=f"ckm_w_{u}", drv=u, loads=[w], level=99))
        nets.append(dict(name=f"ckm_w_{chain[-1]}", drv=chain[-1], loads=["port:" + t["port"]], level=99))
    for n in nets:                               # undo write_verilog's port renaming before re-writing
        if n["name"].startswith("t_") and not any(ld == "port:" + n["name"] for ld in n["loads"]):
            n["name"] = f"ckm_w_{n['drv']}"
    ren = DCM.write_verilog(cells, nets, ports, out / "ctree.v")
    for n in nets:
        n["name"] = ren.get(n["name"], n["name"])
    M["meta"]["cells"] = len(cells)
    M["meta"]["trim"] = dict(src=str(src), offsets=str(a.offsets), quantum_ps=round(q, 3), pads=added, reserve=a.reserve,
                             unabsorbed=sorted([t, r] for t, r in res.items() if abs(r) > q / 2 + 1e-6),
                             max_residual_ps=max([abs(v) for v in res.values()] or [0.0]))
    (out / "mesh.json").write_text(json.dumps(M) + "\n")
    (out / "place.json").write_text(json.dumps(cells) + "\n")
    (out / "nets.json").write_text(json.dumps(dict(ports=ports, nets=nets)) + "\n")
    (out / "tap_offsets.json").write_text(json.dumps(off, indent=0) + "\n")
    print(json.dumps(M["meta"]["trim"]))
    return 0


# --------------------------------------------------------------------------------------------------------- freeze
def footprint(layer, r, w, s):
    """obstruction of a wire rect: the wire plus spacing on both sides across the wire (its NDR footprint)."""
    x0, y0, x1, y1 = r
    horiz = (x1 - x0) >= (y1 - y0)
    return (x0, y0 - s, x1, y1 + s) if horiz else (x0 - s, y0, x1 + s, y1)


def clock_shields(P, pg_shapes, clock_shapes, shield_w=0.08, eps=1e-6):
    """METHODOLOGY 12.7a clock shielding: for every clock wire rect (net, layer, x0, y0, x1, y1, ndr spacing) one PG shield on
    each side at the clock NDR spacing s = the wire's footprint spacing.  A side whose shield track is already a
    same-layer PG stripe running the whole wire length is satisfied by that stripe (any supply net); otherwise a
    VSS shield wire of width shield_w is emitted.  A shield that would partly overlap a PG stripe of the same layer
    (short / spacing clash) is a conflict -> shielding incomplete.  Returns (new shield shapes
    [(net, layer, x0, y0, x1, y1)], report dict)."""
    import bisect as _b
    idx = {}
    for net, layer, *box in pg_shapes:
        horiz = P.layers[layer]["dir"] == "H"
        lo, hi = (box[1], box[3]) if horiz else (box[0], box[2])
        idx.setdefault(layer, []).append((lo, hi, net, box))
    for layer, rows in idx.items():
        rows.sort(key=lambda r: r[0])
        idx[layer] = (rows, [r[0] for r in rows], max(r[1] - r[0] for r in rows))
    out, n_seg, by_pg, conflicts, ex, mm = [], 0, 0, 0, [], 0.0
    for cnet, layer, x0, y0, x1, y1, sp in clock_shapes:      # sp = the clock wire's NDR spacing
        horiz = (x1 - x0) >= (y1 - y0)
        n_seg += 1
        for side in (-1, 1):
            if horiz:
                a, b = (y1 + sp, y1 + sp + shield_w) if side > 0 else (y0 - sp - shield_w, y0 - sp)
                al0, al1 = x0, x1
            else:
                a, b = (x1 + sp, x1 + sp + shield_w) if side > 0 else (x0 - sp - shield_w, x0 - sp)
                al0, al1 = y0, y1
            hit, clash = None, None
            if layer in idx:
                rows, starts, widest = idx[layer]
                for lo, hi, net, box in rows[_b.bisect_left(starts, a - widest - sp):_b.bisect_right(starts, b + sp)]:
                    blo, bhi = (box[0], box[2]) if horiz else (box[1], box[3])
                    if bhi < al0 - eps or blo > al1 + eps:
                        continue
                    # distance from the clock wire edge to this stripe's near edge on this side
                    edge = (y1 if horiz else x1) if side > 0 else (y0 if horiz else x0)
                    dist = (lo - edge) if side > 0 else (edge - hi)
                    if dist < -eps and (hi < edge - eps if side > 0 else lo > edge + eps):
                        continue                     # stripe lies on the other side of the wire
                    full = blo <= al0 + eps and bhi >= al1 - eps
                    if sp - eps <= dist < sp + SIG_W + SIG_S - eps and full:
                        hit = net                    # PG stripe closer than one signal track: it IS the shield
                    elif -eps < dist < sp - eps or (sp - eps <= dist < sp + shield_w + sp - eps and not full):
                        clash = (net, box)           # spacing violation / partial stripe where the shield goes
            if hit:
                by_pg += 1
            elif clash:
                conflicts += 1
                if len(ex) < 16:
                    ex.append(dict(clock_net=cnet, layer=layer, side=side, shield_track=[a, b], pg=clash[0],
                                   pg_rect_um=clash[1]))
            else:
                out.append(("VSS", layer) + ((al0, a, al1, b) if horiz else (a, al0, b, al1)))
                mm += (al1 - al0) / 1000.0
    rep_ = dict(rule="METHODOLOGY 12.7a", segments=n_seg, sides=2 * n_seg, shielded_by_pg_stripe=by_pg,
                shield_wires=len(out), shield_wire_mm=round(mm, 2), conflicts=conflicts, examples=ex,
                shield_w_um=shield_w, complete=conflicts == 0 and n_seg > 0)
    return out, rep_


def pg_clock_conflicts(P, pg_shapes, clock_shapes, clearance_um=0.08):
    """Intersect actual PG and mesh strap rectangles on the same metal layer.

    A special wire is not detoured around a PG obstruction by global routing.
    Reserve its real NDR spacing before emitting it, rather than interpreting
    signal GRT0 as evidence that two fixed special wires do not short.
    Index PG by the narrow track axis so full-die stripes stay inexpensive.
    """
    indexed = {}
    for net, layer, *box in pg_shapes:
        horizontal = P.layers[layer]["dir"] == "H"
        lo, hi = (box[1], box[3]) if horizontal else (box[0], box[2])
        indexed.setdefault(layer, []).append((lo, hi, net, box))
    for layer, rows in indexed.items():
        rows.sort(key=lambda r: r[0])
        indexed[layer] = (rows, [r[0] for r in rows], max(r[1] - r[0] for r in rows))
    count, short_count, examples = 0, 0, []
    for net, layer, x0, y0, x1, y1, _width in clock_shapes:
        if layer not in indexed:
            continue
        horizontal = P.layers[layer]["dir"] == "H"
        lo, hi = (y0, y1) if horizontal else (x0, x1)
        rows, starts, widest = indexed[layer]
        first = bisect.bisect_left(starts, lo - clearance_um - widest)
        last = bisect.bisect_right(starts, hi + clearance_um)
        for _, _, supply, (a, b, c, d) in rows[first:last]:
            dx, dy = min(x1, c) - max(x0, a), min(y1, d) - max(y0, b)
            # Include the NDR separation rule, but report an actual metal short
            # separately from a spacing deficit. Touching end caps need spacing.
            if dx < -clearance_um + 1e-9 or dy < -clearance_um + 1e-9:
                continue
            count += 1
            short = dx > 1e-9 and dy > 1e-9
            short_count += short
            if len(examples) < 32:
                examples.append(dict(clock_net=net, supply=supply, layer=layer,
                                     clock_rect_um=[x0, y0, x1, y1], pg_rect_um=[a, b, c, d],
                                     metal_overlap=short))
    return dict(verdict="PASS" if not count else "FAIL", conflicts=count, metal_shorts=short_count,
                clearance_um=clearance_um, examples=examples)


def snap_off_pg(P, pg_shapes, rects, clearance_um, max_shift_um=None):
    """Move fixed special wires off the PG stripes of their own layer (KV-INFRA-R2 2026-10-26).

    rects = [(net, layer, x0, y0, x1, y1, width)].  A wire whose metal plus `clearance_um` (its NDR spacing) touches a
    same-layer PG stripe it runs along/over is shifted ACROSS its own axis to the nearest track centre (P.layers track
    lattice) where it clears every such stripe; its length and width are unchanged.  Wires on layers without PG, or
    already clear, are returned unchanged.  -> (rects', ledger{moved, max_shift_um, unsnappable, examples})."""
    idx = {}
    for _net, layer, *box in pg_shapes:
        idx.setdefault(layer, []).append(tuple(box))
    for layer in idx:
        idx[layer].sort(key=lambda b: (b[1], b[0]) if P.layers[layer]["dir"] == "H" else (b[0], b[1]))
    starts = {L: [(b[1] if P.layers[L]["dir"] == "H" else b[0]) for b in bs] for L, bs in idx.items()}
    widest = {L: max(((b[3] - b[1]) if P.layers[L]["dir"] == "H" else (b[2] - b[0])) for b in bs) for L, bs in idx.items()}
    out, moved, worst, bad, ex = [], 0, 0.0, [], []

    def blockers(L, horiz, a0, a1, lo, hi):
        """PG intervals (across-axis) of stripes that overlap the wire's along-span [a0, a1] near [lo, hi]."""
        bs, st = idx[L], starts[L]
        i0 = bisect.bisect_left(st, lo - clearance_um - widest[L] - 2.0)
        i1 = bisect.bisect_right(st, hi + clearance_um + 2.0)
        res = []
        for b in bs[i0:i1]:
            b0, b1, c0, c1 = (b[0], b[2], b[1], b[3]) if horiz else (b[1], b[3], b[0], b[2])
            if min(a1, b1) - max(a0, b0) > -clearance_um:
                res.append((c0, c1))
        return res
    for r in rects:
        net, L, x0, y0, x1, y1, w = r
        if L not in idx:
            out.append(r)
            continue
        horiz = P.layers[L]["dir"] == "H"
        a0, a1, lo, hi = (x0, x1, y0, y1) if horiz else (y0, y1, x0, x1)
        h, c = (hi - lo) / 2, (lo + hi) / 2

        def free(cc, a0=a0, a1=a1, h=h, L=L, horiz=horiz):
            return all(cc + h <= c0 - clearance_um + 1e-9 or cc - h >= c1 + clearance_um - 1e-9
                       for c0, c1 in blockers(L, horiz, a0, a1, cc - h, cc + h))
        if free(c):
            out.append(r)
            continue
        pitch, off = P.layers[L]["pitch_um"], P.layers[L].get("offset_um", 0.0)
        k0 = round((c - off) / pitch)
        cands = sorted((off + (k0 + j) * pitch for j in range(-int(8.0 / pitch), int(8.0 / pitch) + 1)),
                       key=lambda cc: (abs(cc - c), cc))          # track centres within +-8 um, nearest first
        best = next((cc for cc in cands if free(cc)), None)
        if best is None or (max_shift_um is not None and abs(best - c) > max_shift_um + 1e-9):
            bad.append(dict(net=net, layer=L, rect_um=[x0, y0, x1, y1], best_um=best))
            out.append(r)
            continue
        d = best - c
        moved += 1
        worst = max(worst, abs(d))
        if len(ex) < 16:
            ex.append(dict(net=net, layer=L, shift_um=round(d, 4), rect_um=[x0, y0, x1, y1]))
        out.append((net, L, x0, y0 + d, x1, y1 + d, w) if horiz else (net, L, x0 + d, y0, x1 + d, y1, w))
    return out, dict(moved=moved, max_shift_um=round(worst, 4), unsnappable=len(bad), unsnappable_examples=bad[:16],
                     examples=ex, clearance_um=clearance_um)


def track_use(P, rects, layers=("M8", "M9"), g=10.8):
    """fraction of each layer's track capacity taken by rects [(cls, layer, x0, y0, x1, y1)], counted the way GRT
    counts it (blocked tracks per gcell, capped at the gcell's tracks) -> {layer: {cls: frac, "all": frac}}."""
    import numpy as np
    nx, ny = int(math.ceil(P.W / g)), int(math.ceil(P.H / g))
    out = {}
    for L in layers:
        pitch = P.layers[L]["pitch_um"]
        horiz = P.layers[L]["dir"] == "H"
        cap = g / pitch
        tot = None
        res = {}
        bycls = defaultdict(list)
        for c, l_, *r in rects:
            if l_ == L:
                bycls[c].append(r)
        for c, rs in sorted(bycls.items()):
            A = np.zeros((ny, nx) if horiz else (nx, ny), dtype=np.float32)
            for x0, y0, x1, y1 in rs:
                # along = the preferred axis (H: x), across = the track axis (H: y)
                al0, al1, ac0, ac1 = (x0, x1, y0, y1) if horiz else (y0, y1, x0, x1)
                tr = max(1.0, math.ceil((ac1 - ac0) / pitch - 1e-6))
                j0 = int(max(0, (ac0 + ac1) / 2 // g))
                i0, i1 = int(max(0, al0 // g)), int(min(A.shape[1] - 1, max(0, (al1 - 1e-6) // g)))
                if j0 >= A.shape[0]:
                    continue
                A[j0, i0:i1 + 1] += tr
            A = np.minimum(A, cap)
            res[c] = float(A.sum() / (A.size * cap))
            tot = A if tot is None else np.minimum(tot + A, cap)
        res["all"] = float(tot.sum() / (tot.size * cap)) if tot is not None else 0.0
        out[L] = {k: round(v, 5) for k, v in res.items()}
    return out


def write_def(P, path, shapes):
    """preroute.def: DIEAREA + SPECIALNETS (every pre-route FIXED, rect shapes as width paths)."""
    by = defaultdict(list)
    use = {}
    for net, cls, L, x0, y0, x1, y1, shape in shapes:
        by[net].append((L, x0, y0, x1, y1, shape))
        use[net] = {"pg": "POWER" if net == "VDD" else "GROUND", "clock": "CLOCK", "reset": "RESET",
                    "start": "SIGNAL"}[cls] if cls != "pg" or net in ("VDD", "VSS") else "POWER"

    def u(v):
        return int(round(v * DBU))
    with open(path, "w") as f:
        f.write(f"VERSION 5.8 ;\nDIVIDERCHAR \"/\" ;\nBUSBITCHARS \"[]\" ;\nDESIGN {P.name}_preroute ;\n"
                f"UNITS DISTANCE MICRONS {DBU} ;\nDIEAREA ( 0 0 ) ( {u(P.W)} {u(P.H)} ) ;\n"
                f"SPECIALNETS {len(by)} ;\n")
        for net in sorted(by):
            f.write(f"- {net}\n")
            first = True
            for L, x0, y0, x1, y1, shape in by[net]:
                shape = "STRIPE" if shape == "SHIELD" else shape
                horiz = (x1 - x0) >= (y1 - y0)
                w = (y1 - y0) if horiz else (x1 - x0)
                a = (u(x0), u((y0 + y1) / 2)) if horiz else (u((x0 + x1) / 2), u(y0))
                b = (u(x1), a[1]) if horiz else (a[0], u(y1))
                f.write(f"  {'+ FIXED' if first else 'NEW'} {L} {u(w)} + SHAPE {shape} ( {a[0]} {a[1]} ) "
                        f"( {b[0]} {b[1]} )\n")
                first = False
            f.write(f"  + USE {use[net]} ;\n")
        f.write("END SPECIALNETS\nEND DESIGN\n")


def cmd_freeze(a):
    P = load_plan(a.plan)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    shapes, obs, cls_rects = [], [], []
    power_shapes = pg_rects(P, pg_grid(P, a.pg))
    for net, L, x0, y0, x1, y1 in power_shapes:
        shapes.append((net, "pg", L, x0, y0, x1, y1, "STRIPE"))
        obs.append((L, x0, y0, x1, y1))
        cls_rects.append(("pg", L, x0 - SIG_S, y0, x1 + SIG_S, y1) if HV[L] == "V" else ("pg", L, x0, y0 - SIG_S, x1, y1 + SIG_S))
    meta = {}
    if a.clock:
        M, crs = clock_rects(a.clock, a.guide)
        _w, s = NDR[M["meta"].get("ndr", "4w")]
        snap = {}
        if a.snap:
            # KV-INFRA-R2: a clock built against an older PG grid is moved (across its axis only, <= --snap-max-um)
            # to PG-free tracks of THIS grid; the ledger records every move (the clock lane re-measures if any).
            crs, snap["clock"] = snap_off_pg(P, power_shapes, crs, s, a.snap_max_um)
        # Only physical mesh straps are exact here. Clock-tree guide boxes are
        # still a capacity prototype and must be replaced by actual routed DB
        # wires/vias before connected infrastructure can be frozen.
        mesh_straps = [r for r in crs if r[0].startswith("ck_mesh")]
        clash = pg_clock_conflicts(P, power_shapes, mesh_straps)
        clash["routed_clock_wires"] = {k: v for k, v in pg_clock_conflicts(
            P, power_shapes, [r for r in crs if not r[0].startswith("ck_mesh")]).items() if k != "examples"}
        clash["snap"] = snap.get("clock")
        (out / "pg_clock_conflicts.json").write_text(json.dumps(clash, indent=1) + "\n")
        if clash["conflicts"] or clash["routed_clock_wires"]["conflicts"]:
            raise ValueError(f"PG/clock fixed geometry conflicts: straps {clash['conflicts']} "
                             f"({clash['metal_shorts']} metal shorts), routed clock wires "
                             f"{clash['routed_clock_wires']['conflicts']}; snap straps to actual PG-free tracks (--snap)")
        meta["clock"] = dict(dir=str(a.clock), guide=str(a.guide), ndr=M["meta"].get("ndr"), rects=len(crs),
                             nets=len({r[0] for r in crs}))
        for net, L, x0, y0, x1, y1, w in crs:
            shapes.append((net, "clock", L, x0, y0, x1, y1, "STRIPE" if net.startswith("ck_mesh") else "IOWIRE"))
            fp = footprint(L, (x0, y0, x1, y1), w, s)
            obs.append((L,) + fp)
            cls_rects.append(("clock", L) + fp)
        if a.clock_shield:   # 12.7a: PG shields both sides; their footprint keeps signals out of the shield spacing
            sh, srep = clock_shields(P, power_shapes, [r[:6] + (s,) for r in crs], a.shield_w)
            meta["clock_shielding"] = srep
            for net, L, x0, y0, x1, y1 in sh:
                shapes.append((net, "pg", L, x0, y0, x1, y1, "SHIELD"))
                fp = footprint(L, (x0, y0, x1, y1), a.shield_w, SIG_S)
                obs.append((L,) + fp)
                cls_rects.append(("shield", L) + fp)
            if not srep["complete"]:
                print(f"die_infra freeze: clock shielding INCOMPLETE ({srep['conflicts']} PG clashes)", file=sys.stderr)
        else:
            meta["clock_shielding"] = dict(rule="METHODOLOGY 12.7a", complete=False, note="freeze without --clock-shield")
    if a.reset:
        R = json.loads(Path(a.reset).read_text())
        meta["reset"] = dict(file=str(a.reset), nets=R["nets"], wire_mm=R["wire_mm"])
        rr, kind = [], {}
        for row in R["wires"]:
            kind[row["net"]] = row["kind"]
            for L, x0, y0, x1, y1 in l_rects(tuple(row["a"]), tuple(row["b"]), SIG_W):
                rr.append((row["net"], L, x0, y0, x1, y1, SIG_W))
        if a.snap:
            # blockers = PG + the (already snapped) clock wires; clearance = the clock NDR spacing (>= SIG_S)
            ck_block = [(n, L, x0, y0, x1, y1) for n, c_, L, x0, y0, x1, y1, _s in shapes if c_ == "clock"]
            rr, meta["reset"]["snap"] = snap_off_pg(P, power_shapes + ck_block, rr, NDR["4w"][1], a.snap_max_um)
        # KV-INFRA-R2: the reset L-routes are fixed special wires too; they were never checked against PG
        # (260 of 574 M8/M9 segments shorted to a PG stripe on the KV plan grid).
        rclash = {k: v for k, v in pg_clock_conflicts(P, power_shapes, rr, clearance_um=SIG_S).items()}
        crs_all = [r for r in shapes if r[1] == "clock"]
        rclash["vs_clock"] = {k: v for k, v in pg_clock_conflicts(
            P, [(n, L, x0, y0, x1, y1) for n, _c, L, x0, y0, x1, y1, _s in crs_all], rr,
            clearance_um=NDR["4w"][1]).items() if k != "examples"}
        (out / "pg_reset_conflicts.json").write_text(json.dumps(rclash, indent=1) + "\n")
        if rclash["conflicts"] or rclash["vs_clock"]["conflicts"]:
            raise ValueError(f"PG/reset fixed geometry conflicts: {rclash['conflicts']} ({rclash['metal_shorts']} "
                             f"metal shorts), reset/clock {rclash['vs_clock']['conflicts']}; use --snap")
        for net, L, x0, y0, x1, y1, _w in rr:
            shapes.append((net, kind[net], L, x0, y0, x1, y1, "IOWIRE"))
            fp = footprint(L, (x0, y0, x1, y1), SIG_W, SIG_S)
            obs.append((L,) + fp)
            cls_rects.append(("reset", L) + fp)
    write_def(P, out / "preroute.def", shapes)
    with open(out / "preroute_obs.tcl", "w") as f:
        f.write(f"# GENERATED by tools/die_plan/die_infra.py freeze: fixed pre-route footprints ({len(obs)} rects)\n")
        for L, x0, y0, x1, y1 in obs:
            f.write(f"create_obstruction -region {{{x0:.3f} {y0:.3f} {x1:.3f} {y1:.3f}}} -layer {L}\n")
    tracks = track_use(P, cls_rects)
    # GRT guides are corridors, not detailed wires. The export has no via stack
    # or terminal access, and cmd_grt currently consumes obstructions only.
    # Preserve the useful capacity prototype without calling it a connected
    # infrastructure freeze. The next implementation must materialize routes
    # into the same design and check their actual connections.
    rep = dict(qualification="CAPACITY_RESERVATION_ONLY", connected_preroutes=False,
               missing_implementation=["via_and_terminal_routes", "fixed_route_import_into_signal_design"],
               plan=str(Path(a.plan).resolve()), plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
               pg=str(a.pg) if a.pg else "plan die.pg.grid", pg_file=str(Path(a.pg).resolve()) if a.pg else None, shapes=len(shapes), obstructions=len(obs),
               tracks_taken=tracks, **meta)
    (out / "preroute_shapes.json").write_text(json.dumps(shapes) + "\n")
    (out / "preroute.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1))
    return 0


# ------------------------------------------------------------------------------------------------------- kits/GRT
def base_obs(P, pg=None):
    """die_trial obs WITHOUT the old die H-tree reservation: PG stripes (sized grid when given) + band share stripes."""
    import die_trial as DT
    _bl, regs = DT.band_region_adjust(P, 0.75)
    L = [f"create_obstruction -region {{{x0:.3f} {y0:.3f} {x1:.3f} {y1:.3f}}} -layer {l}"
         for _n, l, x0, y0, x1, y1 in pg_rects(P, pg_grid(P, pg))]
    L += [f"create_obstruction -region {{{a:.3f} {b:.3f} {c:.3f} {d:.3f}}} -layer {l}"
          for l, a, b, c, d in DT.band_share_obs(P, regs)]
    return "\n".join(L) + "\n"


def strip_route(v, keep_reset=False):
    """route.v with every die signal connection removed (clock-alone kit) or only the legacy reset spine removed."""
    if keep_reset:
        return v
    return re.sub(r"(?m)^(\s*[\w$]+\s+[\w$]+\s*)\(\s*\.[^;]*\);", r"\1();", v)   # every instance, any netlist form


def cmd_clockkit(a):
    P = load_plan(a.plan)
    kit, out = Path(a.kit).resolve(), Path(a.out)
    (out / "grt").mkdir(parents=True, exist_ok=True)
    ab = out / "abstracts"
    if not ab.exists():
        ab.symlink_to((kit / "abstracts").resolve())
    for f in ("grt.tcl", "tracks.tcl"):
        (out / "grt" / f).write_text((kit / "grt" / f).read_text())
    (out / "grt" / "obs.tcl").write_text(base_obs(P, a.pg))
    v = (kit / "grt" / "route.v").read_text()
    (out / "grt" / "route.v").write_text(strip_route(v))
    (out / "kit.json").write_text(json.dumps(dict(base_kit=str(kit), pg=str(a.pg) if a.pg else None,
                                                  note="die_infra clockkit: partitions + PG + bands, no signal nets"),
                                             indent=1) + "\n")
    print("clock-alone kit", out)
    return 0


def pg_ir_state(pg):
    """{file, sha256, ir}: ir = PASS only when the sized PG json carries an IR-qualified verdict (psm verdict PASS
    on every domain, or top-level ir_verdict PASS); no PG file / no IR result -> OPEN."""
    import hashlib
    if not pg or not Path(pg).exists():
        return dict(file=str(pg) if pg else None, sha256=None, ir="OPEN")
    raw = Path(pg).read_bytes()
    d = json.loads(raw)
    v = d.get("ir_verdict")
    if v is None and isinstance(d.get("psm"), dict):
        vs = [x.get("verdict") for x in d["psm"].values() if isinstance(x, dict) and "verdict" in x]
        v = "PASS" if vs and all(x == "PASS" for x in vs) else ("FAIL" if vs else None)
    return dict(file=str(pg), sha256=hashlib.sha256(raw).hexdigest(), ir=v or "OPEN")


def materialized_grt_scripts(tcl):
    """Build target placement first, then route the imported physical DB.

    Re-running read_verilog/link_design after importing would discard actual
    routes. Keep the second session strictly read_db + routing configuration.
    """
    match = re.search(r"(?m)^set_routing_layers ", tcl)
    if not match:
        raise ValueError("actual import needs a set_routing_layers split after target placement")
    prepare = tcl[:match.start()] + "write_db /out/target_signal.odb\n"
    route = ("set t0 [clock seconds]\nread_db /out/combined_infra.odb\n" + tcl[match.start():]
             + "write_db /out/routed_signal.odb\n")
    return prepare, route


def install_materialized_grt(out, source, names, provisional, tcl, mem):
    """Stage existing proven importer; the caller launches run_grt.sh via ot-run."""
    source, names = Path(source).resolve(), Path(names).resolve()
    if not source.is_file() or not names.is_file():
        raise ValueError("actual import requires existing --infra-odb and --infra-nets files")
    if not any(line.strip() and not line.startswith("#") for line in names.read_text().splitlines()):
        raise ValueError("actual import requires a nonempty exact infrastructure net inventory")
    # Guide-centreline capacity boxes must not survive as a second clock model.
    tcl = tcl.replace("source /pre/preroute_obs.tcl\n", "")
    prepare, route = materialized_grt_scripts(tcl)
    (out / "prepare_signal.tcl").write_text(prepare)
    (out / "grt.tcl").write_text(route)
    (out / "infra_replay.py").write_bytes(Path(__file__).with_name("infra_replay.py").read_bytes())
    (out / "infra_nets.txt").write_bytes(names.read_bytes())
    extra = ""
    if provisional:
        (out / "infra_provisional.txt").write_bytes(Path(provisional).read_bytes())
        extra = " --provisional-nets /out/infra_provisional.txt"
    (out / "verify_import.py").write_text(
        "import json\nfrom pathlib import Path\nfrom infra_replay import verify\n"
        "result = verify('/out/routed_signal.odb', '/out/import_receipt.json')\n"
        "Path('/out/import_preservation.json').write_text(json.dumps(result, indent=1)+'\\n')\n"
        "print('INFRA_REPLAY', result['verdict'])\n")
    (out / "run_import_inside.sh").write_text("""#!/bin/bash
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
trap 'chown -R "$HUID:$HGID" /out' EXIT
openroad -no_init -exit /out/prepare_signal.tcl > /out/prepare_signal.log 2>&1
openroad -python -exit /out/infra_replay.py --source /infra/source.odb --target /out/target_signal.odb --nets /out/infra_nets.txt --out /out/combined_infra.odb --report /out/import_receipt.json""" + extra + """ > /out/import.log 2>&1
set +e
/usr/bin/time -v openroad -no_init -threads "${CPUS:-16}" -exit /out/grt.tcl > /out/grt.log 2>&1
rc=$?
if [ "$rc" = 0 ]; then
  openroad -python -exit /out/verify_import.py > /out/import_verify.log 2>&1
  rc=$?
fi
echo EXIT "$rc" >> /out/grt.log
exit "$rc"
""")
    return source


def cmd_grt(a):
    if a.iterations < 50:
        raise ValueError("infra-first die GRT requires at least 50 congestion iterations")
    P = load_plan(a.plan)
    kit, pre, out = Path(a.kit).resolve(), Path(a.pre).resolve(), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pg = a.pg or json.loads((pre / "preroute.json").read_text()).get("pg_file")
    (out / "obs_base.tcl").write_text(base_obs(P, pg))
    v = (kit / "grt" / "route.v").read_text()
    # the reset is a pre-route now: drop the legacy reset spine (.arst_n(rst_n) on every partition)
    (out / "route.v").write_text(re.sub(r"\.arst_n\(rst_n\),?\s*", "", v).replace(", )", ")"))
    t = (kit / "grt" / "grt.tcl").read_text()
    t = t.replace("read_verilog /work/grt/route.v", "read_verilog /out/route.v")
    t = t.replace("source /work/grt/obs.tcl", "source /out/obs_base.tcl\nsource /pre/preroute_obs.tcl")
    # METHODOLOGY 12.1c (owner 10-26 D-INFRA-FIRST): die-top signals route on M4-M7 PLUS the leftover M8/M9 after
    # the fixed PG/clock/reset pre-routes (their exact footprints incl. clock NDR spacing are preroute_obs.tcl, so
    # the M8/M9 adjustment is 0: the obstructions ARE the taken capacity).  --m47-only = the 9.3-era legacy
    # diagnostic (never freeze evidence).
    if not any(f"set_routing_layers -signal M4-{L}" in t for L in ("M7", "M9")):
        raise ValueError("die_infra grt: kit grt.tcl has no set_routing_layers -signal M4-M7 / M4-M9 line")
    if a.m47_only:
        t = t.replace("set_routing_layers -signal M4-M9", "set_routing_layers -signal M4-M7")
    else:
        t = t.replace("set_routing_layers -signal M4-M7", "set_routing_layers -signal M4-M9")
        t = re.sub(r"set_global_routing_layer_adjustment M[89] [0-9.]+\n", "", t)
        t = t.replace("global_route ", "set_global_routing_layer_adjustment M8 0\nset_global_routing_layer_adjustment "
                                       "M9 0\nglobal_route ", 1)
    # Record only a request that this generated Tcl actually makes.
    logical_tcl = t.replace("\\\n", " ")
    route_commands = re.findall(r"(?m)^global_route\b[^\n]*", logical_tcl)
    if len(route_commands) != 1 or not re.search(r"-congestion_iterations\s+\d+\b", route_commands[0]):
        raise ValueError("die_infra grt: expected one global_route with explicit -congestion_iterations; no request recorded")
    # METHODOLOGY 12.4e: PG IR is closed BEFORE signal GRT; the PG used is recorded so a later PG growth forces a re-route
    pgq = pg_ir_state(pg)
    if pgq["ir"] != "PASS" and not a.pg_ir_open_trial:
        raise ValueError(f"die_infra grt: PG IR not closed ({pgq}); METHODOLOGY 12.4e -- close PG IR first, or pass "
                         "--pg-ir-open-trial (result is a TRIAL, never freeze evidence)")
    (out / "grt_meta.json").write_text(json.dumps(dict(
        signal_layers="M4-M7" if a.m47_only else "M4-M9 (leftover M8/M9 after pre-routes)",
        rule="METHODOLOGY 12.1c" if not a.m47_only else "LEGACY 9.3 diagnostic (--m47-only), not freeze evidence",
        pg=pgq, pre=str(pre), plan=str(Path(a.plan).resolve()),
        plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
        congestion_iterations_requested=a.iterations,
        trial=bool(a.pg_ir_open_trial and pgq["ir"] != "PASS")), indent=1) + "\n")
    t = re.sub(r"-congestion_iterations \d+", f"-congestion_iterations {a.iterations}", t)
    t = t.replace("/work/grt/congestion.rpt", "/out/congestion.rpt").replace("/work/grt/route.guide", "/out/route.guide")
    (out / "grt.tcl").write_text(t)
    (out / "run_grt.sh").write_text(f"""#!/bin/bash
# GENERATED by die_infra.py grt: die signal GRT on the leftover of the fixed pre-routes (launch via ot-run --mem {a.mem})
D=$(cd $(dirname $0) && pwd); K={kit}; PRE={pre}
docker run --rm --name dinfra-grt-$(basename $D)-$$ --cpus=${{CPUS:-16}} --memory=${{MEM:-{a.mem}}}g --memory-swap=${{MEM:-{a.mem}}}g \\
  -v $K:/work:ro -v $(readlink -f $K/abstracts):/work/abstracts:ro -v $PRE:/pre:ro -v $D:/out openroad/orfs:latest \\
  bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; /usr/bin/time -v openroad -no_init -threads 16 -exit /out/grt.tcl > /out/grt.log 2>&1; rc=\\$?; echo EXIT \\$rc >> /out/grt.log; chown -R $(id -u):$(id -g) /out; exit \\$rc"
""")
    infra_source, infra_nets = getattr(a, "infra_odb", None), getattr(a, "infra_nets", None)
    if bool(infra_source) != bool(infra_nets):
        raise ValueError("--infra-odb and --infra-nets are required together")
    if infra_source:
        import shlex
        source = install_materialized_grt(out, infra_source, infra_nets,
                                          getattr(a, "infra_provisional_nets", None), t, a.mem)
        meta_path = out / "grt_meta.json"
        meta = json.loads(meta_path.read_text())
        meta["actual_fixed_import"] = dict(source=str(source), nets=str(Path(infra_nets).resolve()),
            receipt="import_receipt.json", preservation="import_preservation.json",
            note="actual route import and preservation only; clock/PG/STA freeze gates remain separate")
        meta_path.write_text(json.dumps(meta, indent=1) + "\n")
        (out / "run_grt.sh").write_text(f"""#!/bin/bash
# Launch with ot-run; stage this out dir, kit, and the exact infrastructure ODB path.
D=$(cd $(dirname $0) && pwd); K={kit}; PRE={pre}
INFRA={shlex.quote(str(source))}
docker run --rm --name dinfra-import-$(basename $D)-$$ --cpus=${{CPUS:-16}} --memory=${{MEM:-{a.mem}}}g --memory-swap=${{MEM:-{a.mem}}}g -e HUID=$(id -u) -e HGID=$(id -g) -e CPUS=${{CPUS:-16}} -v "$K:/work:ro" -v "$(readlink -f $K/abstracts):/work/abstracts:ro" -v "$PRE:/pre:ro" -v "$D:/out" -v "$INFRA:/infra/source.odb:ro" openroad/orfs:latest bash /out/run_import_inside.sh
""")
    (out / "run_grt.sh").chmod(0o755)
    print("grt written", out / "grt.tcl")
    return 0


# --------------------------------------------------------------------------------------------------------- report
def parse_grt(log):
    """per-layer resource / demand / usage / overflow of the final GRT congestion report + total overflow."""
    rows, tot = {}, None
    txt = Path(log).read_text(errors="replace")
    blk = txt[txt.rfind("Final congestion report"):] if "Final congestion report" in txt else txt
    for m in re.finditer(r"^\s*(M\d+)\s+(-?\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)", blk, re.M):
        rows[m.group(1)] = dict(resource=int(m.group(2)), demand=int(m.group(3)), usage_pct=float(m.group(4)),
                                overflow=int(m.group(7)))
    m = re.search(r"^\s*Total\s+(-?\d+)\s+(-?\d+)\s+(-?[\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)", blk, re.M)
    if m:
        tot = int(m.group(6))
    rc = (re.findall(r"EXIT (\d+)", txt) or [None])[-1]
    complete = tot is not None and rc == "0" and bool(rows)
    return dict(layers=rows, total_overflow=tot, exit=rc,
                verdict="PASS" if complete and tot == 0 else "FAIL" if complete or rc not in (None, "0") else "NOT RUN")


def _contract_viol(ff_class):
    """OWNER 12.25 (c): block clock-arrival contract violations of one FF class (kit_contract_hold neg pairs; a class
    without the record has no declared window to check -> 0)."""
    return int(((ff_class or {}).get("kit_contract_hold") or {}).get("neg_pairs") or 0)


def related_sta_state(path, pre, post_clock=None):
    """Consume the existing die_sta_related receipt; never promote skew or HB4 estimates."""
    out = dict(file=str(path) if path else None, verdict="NOT RUN", checks={}, reasons=[])
    def stop(verdict, reason):
        out.update(verdict=verdict); out["reasons"].append(reason); return out
    if not path:
        return stop("NOT RUN", "--related-sta is required for the 12.4a freeze gate")
    try:
        rec = json.loads(Path(path).read_text())
    except (OSError, ValueError) as error:
        return stop("NOT RUN", f"related STA receipt unavailable: {error}")
    expected, measured = pre.get("plan_sha256"), rec.get("plan_sha256")
    if not all(isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x) for x in (expected, measured)):
        return stop("NOT RUN", "plan SHA missing from preroute or related STA receipt; legacy paths are not plan identity")
    out["plan_sha256"] = measured
    if post_clock:
        if not rec.get("proof"):
            return stop("NOT RUN", "related STA has no clock proof directory")
        if Path(rec["proof"]).resolve() != Path(post_clock).resolve():
            return stop("FAIL", "related STA did not time the post-signal clock proof")
    if expected != measured:
        return stop("FAIL", "related STA and preroute plans differ")
    try:
        if hashlib.sha256(Path(pre["plan"]).read_bytes()).hexdigest() != expected:
            return stop("FAIL", "preroute plan file changed since infrastructure generation")
    except (OSError, KeyError) as error:
        return stop("NOT RUN", f"preroute plan unavailable: {error}")
    # OWNER 12.24c: nominal pair setup uncertainty 0 (legacy 60 = more pessimistic, still accepted); hold 25 always
    if rec.get("period_ps") != 833 or rec.get("unc_setup_ps") not in (0, 60) or rec.get("unc_hold_ps") != 25:
        return stop("FAIL", "related STA must use 833 ps, setup uncertainty 0 (12.24c nominal) or 60 (legacy), hold 25")
    corners = rec.get("corners", {})
    if not all(c in corners for c in ("TT", "FF")):
        return stop("NOT RUN", "related STA needs both TT and FF corners")
    if not all(str(corners[c].get("basis", "")).startswith("routed RC") for c in ("TT", "FF")):
        return stop("NOT RUN", "related STA clock basis is not the routed-RC export")
    classes = [corners[c].get("classes", {}) for c in ("TT", "FF")]
    required = {"intra", "intra_cross_region", "seam", "landed"}
    if not all(required <= set(x) for x in classes):
        return stop("NOT RUN", "related STA pair classes are incomplete")
    coverage = rec.get("coverage") or {}
    if "uncovered_bits" not in coverage:
        return stop("NOT RUN", "related STA coverage census missing")
    if coverage["uncovered_bits"].get("no_taps", 0):
        return stop("FAIL", "related STA has connected partition bits without clock taps")
    total = 0
    for name in sorted(set(classes[0]) | set(classes[1])):
        if name.upper().endswith("_INFO"):
            continue
        tt, ff = (x.get(name, {}) for x in classes)
        count = tt.get("pairs")
        if not isinstance(count, int) or isinstance(count, bool) or count < 0 or ff.get("pairs") != count:
            return stop("NOT RUN", f"{name}: missing or mismatched TT/FF pair census")
        total += count
        if not count:
            out["checks"][name] = dict(pairs=0, verdict="PASS")
            continue
        if name.startswith("landed"):
            st, ht = tt.get("plan_landing", {}), ff.get("plan_landing", {})
            setup, hold = st.get("setup_margin_ps"), ht.get("hold_margin_ps")
            passed = st.get("verdict") == ht.get("verdict") == "PASS"
        elif ff.get("hold_measured"):
            # FLOW-HOLD-1 (OWNER 12.19): FF hold on pairs with signed real views on both endpoints only; unmeasured
            # pairs -> BLOCKED(kits) (never PASS), a measured pair < 0 -> FAIL.  Setup unchanged.
            hm = ff["hold_measured"]
            setup, hold = tt.get("worst_setup_slack_ps"), hm.get("hold_margin_ps")
            if not (isinstance(setup, (int, float)) and not isinstance(setup, bool) and math.isfinite(setup)):
                return stop("NOT RUN", f"{name}: actual TT setup result missing")
            # OWNER 12.25/11-02: measured FF hold >= HOLD_MIN_PS (0 ps) and 0 block arrival-contract violations
            st = "FAIL" if (tt.get("setup_neg_pairs") != 0 or setup < 0 or hm.get("neg_pairs") or _contract_viol(ff)
                            or (isinstance(hold, (int, float)) and hold < PSG.HOLD_MIN_PS)) else \
                "BLOCKED(kits)" if hm.get("pairs_unmeasured") else "PASS"
            if st == "PASS" and not (isinstance(hold, (int, float)) and math.isfinite(hold) and hold >= PSG.HOLD_MIN_PS):
                return stop("NOT RUN", f"{name}: measured FF hold result missing")
            out["checks"][name] = dict(pairs=count, tt_setup_ps=setup, ff_hold_margin_ps=hold,
                                       hold_pairs_measured=hm.get("pairs_measured"),
                                       hold_pairs_unmeasured=hm.get("pairs_unmeasured"),
                                       missing_views=sorted(hm.get("missing_views") or {}),
                                       contract_violations=_contract_viol(ff), verdict=st)
            continue
        else:
            setup, hold = tt.get("worst_setup_slack_ps"), ff.get("worst_hold_slack_ps")
            passed = tt.get("setup_neg_pairs") == ff.get("hold_neg_pairs") == 0
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in (setup, hold)):
            return stop("NOT RUN", f"{name}: actual TT setup / FF hold result missing")
        # OWNER 12.25: FF hold >= +10 on pair slacks; a landed class keeps its plan landing-window margin >= 0
        passed = passed and setup >= 0 and hold >= (0.0 if name.startswith("landed") else PSG.HOLD_MIN_PS) \
            and not _contract_viol(ff)
        out["checks"][name] = dict(pairs=count, tt_setup_ps=setup, ff_hold_ps=hold, contract_violations=_contract_viol(ff),
                                    verdict="PASS" if passed else "FAIL")
    if not total:
        return stop("NOT RUN", "related STA contains no timed related pairs")
    out["block_model"] = rec.get("block_model", {})
    out["timed_dir"] = rec.get("timed_dir")
    out["rule"] = PSG.RULE
    out["skew_role"] = "TARGET (WARN only, never FAIL)"
    vs = [x["verdict"] for x in out["checks"].values()]
    out["verdict"] = "PASS" if all(v == "PASS" for v in vs) else "FAIL" if any(v != "PASS" and v != "BLOCKED(kits)"
                                                                             for v in vs) else "BLOCKED(kits)"
    return out


def cmd_report(a):
    rep = {}
    pre = json.loads((Path(a.pre) / "preroute.json").read_text())
    rep["qualification"] = pre.get("qualification", "CAPACITY_RESERVATION_ONLY")
    rep["connected_preroutes"] = pre.get("connected_preroutes", False)
    rep["infrastructure_freeze"] = "NOT RUN"
    rep["tracks_taken"] = pre["tracks_taken"]
    rep["leftover_M8_M9"] = {L: round(1 - v["all"], 4) for L, v in pre["tracks_taken"].items()}
    for g in a.grt or []:
        r_ = parse_grt(Path(g) / "grt.log")
        gm = Path(g) / "grt_meta.json"
        if gm.exists():                       # METHODOLOGY 12.4e: PG growth after signal GRT -> signal GRT is stale
            m_ = json.loads(gm.read_text())
            r_["meta"] = m_
            r_["freeze_evidence"] = True
            requested = m_.get("congestion_iterations_requested")
            if not isinstance(requested, int) or isinstance(requested, bool) or requested < 50:
                r_["freeze_evidence"] = False
                r_["qualification_reason"] = "missing recorded request for >=50 routing iterations"
            if m_.get("plan_sha256") != pre.get("plan_sha256") or not pre.get("plan_sha256"):
                r_["freeze_evidence"] = False
                r_["qualification_reason"] = "GRT/preroute plan identity missing or different"
            now = pg_ir_state(m_["pg"]["file"]) if m_["pg"].get("file") else m_["pg"]
            r_["pg_unchanged_since_grt"] = now.get("sha256") == m_["pg"].get("sha256")
            if (not r_["pg_unchanged_since_grt"] or m_.get("trial") or
                    m_["pg"].get("ir") != "PASS" or now.get("ir") != "PASS"):
                r_["freeze_evidence"] = False
            if m_.get("actual_fixed_import"):
                receipt = Path(g) / "import_receipt.json"
                preservation = Path(g) / "import_preservation.json"
                imp = json.loads(receipt.read_text()) if receipt.is_file() else {}
                kept = json.loads(preservation.read_text()) if preservation.is_file() else {}
                imported = imp.get("verdict") == "IMPORTED" and kept.get("verdict") == "PRESERVED"
                r_["actual_fixed_import"] = dict(verdict="PASS" if imported else "FAIL",
                    imported_nets=len(imp.get("nets", {})), preserved_nets=kept.get("nets"),
                    preserved_signals=kept.get("signals"), freeze_qualified=False)
                if not imported:
                    r_["freeze_evidence"] = False
        else:
            r_["freeze_evidence"] = False
            r_["qualification_reason"] = "GRT request metadata missing"
        rep.setdefault("grt", {})[str(g)] = r_
    if a.clock:
        cr = json.loads((Path(a.clock) / "clock_report.json").read_text())
        rep["clock"] = {c: {k: r[k] for k in ("related_pair_max_ps", "verdict", "pairs_over_80", "seam_max_ps",
                                             "intra_max_ps", "insertion_ps", "tap_slew_max_ps", "clock_wire_power_W")
                            if k in r} for c, r in cr["corners"].items()}
    if a.clock_post:   # METHODOLOGY 12.4d: the skew gate is re-run after signal GRT (signals on leftover M8/M9 next
        # to the mesh/spine change the clock RC); freeze needs BOTH the clock-alone and the post-signal report to PASS
        cp = json.loads((Path(a.clock_post) / "clock_report.json").read_text())
        rep["clock_post_signal"] = {c: {k: r[k] for k in ("related_pair_max_ps", "verdict", "pairs_over_80",
                                                          "region_root_related_pair_max_ps", "insertion_ps")
                                        if k in r} for c, r in cp["corners"].items()}
    # 80 ps skew is a design target. Preserve clock verdicts as diagnostics;
    # the propagated related-pair STA receipt supplies the actual freeze gate.
    clk_ok = all(c in rep.get("clock", {}) for c in ("TT", "FF"))
    post_ok = all(c in rep.get("clock_post_signal", {}) for c in ("TT", "FF"))
    grt_ok = bool(rep.get("grt")) and all(g_["verdict"] == "PASS" and g_.get("freeze_evidence", False)
                                          for g_ in rep["grt"].values())
    connected_ok = (pre.get("connected_preroutes") is True and
                    pre.get("qualification") != "CAPACITY_RESERVATION_ONLY")
    sta = related_sta_state(getattr(a, "related_sta", None), pre, a.clock_post)
    rep["related_sta"] = sta
    known_fail = (not connected_ok or sta["verdict"] == "FAIL" or
                  any(g_["verdict"] == "FAIL" for g_ in rep.get("grt", {}).values()))
    ready = connected_ok and clk_ok and post_ok and grt_ok and sta["verdict"] == "PASS"
    if ready:
        rep["infrastructure_freeze"] = "PASS"
    rep["freeze_gate"] = dict(rule="METHODOLOGY 12.4a/d/e", clock_alone=clk_ok, clock_post_signal=post_ok,
        clock_skew_role="DIAGNOSTIC target only", signal_grt0=grt_ok, connected_preroutes=connected_ok,
        related_pair_sta=sta["verdict"], verdict="PASS" if ready else "FAIL" if known_fail else
        "BLOCKED(kits)" if sta["verdict"] == "BLOCKED(kits)" else "NOT RUN")
    if not connected_ok:
        rep["freeze_gate"]["reasons"] = [
            "capacity reservations do not import fixed wires/vias/terminals into the signal design"]
        rep["missing_implementation"] = pre.get("missing_implementation", [])
    if a.pg:
        pg = json.loads(Path(a.pg).read_text())
        rep["pg"] = {k: pg.get(k) for k in ("grid", "tracks", "regions", "psm")}
    if a.sites:
        rep["islands"] = json.loads(Path(a.sites).read_text()).get("types_summary") or \
            json.loads(Path(a.sites).read_text())
    Path(a.out).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1)[:4000])
    return 0


# ---------------------------------------------------------------------------------------------------------- sites
def cmd_sites(a):
    """INFRA-SITE SUFFICIENCY gate (opt-in, read-only): infra_sites.run -> D/infra_sites.json + summary + tables;
    exit 1 unless every check PASSes (fail-closed: a check without data is NOT RUN, never PASS)."""
    import infra_sites as IS
    P = load_plan(a.plan)
    bays = json.loads(Path(a.bays).read_text()) if a.bays else None
    rep = IS.run(P, mesh_dir=a.mesh, tracks_file=a.tracks, pg_file=a.pg, m89=a.m89, bays=bays, reach=a.reach,
                 detour=a.detour_um, core_obs_top=a.core_obs_top, stack_util=a.stack_util,
                 lower_pg_frac=a.lower_pg_frac, island_w_mm2=a.island_w_mm2, via_imax_ma=a.via_imax_ma,
                 clock_reach=a.clock_reach, reset_reach=a.reset_reach, with_reset=not a.no_reset)
    IS.write(rep, a.out)
    if a.render:
        IS.render(P, rep, str(Path(a.out) / "infra_sites.png"))
        for i, w in enumerate(a.window or []):
            IS.render(P, rep, str(Path(a.out) / f"infra_sites_zoom{i}.png"), window=[float(v) for v in w.split(",")])
    s = rep["summary"]
    print(json.dumps({k: s[k] for k in ("verdict", "checks", "corridors", "corridors_fail", "cores_needing_in_core_bay",
                                        "cuts_over", "stack_limit_per_gcell", "island_worst")}, indent=1, default=str))
    return 0 if s["verdict"] == "PASS" else 1


# --------------------------------------------------------------------------------------------------------- render
def cmd_render(a):
    """the frozen pre-routes from preroute.def: partitions (grey), hard cores / keep-outs (light), PG (VDD orange /
    VSS brown, thin), clock (mesh straps blue, routed clock nets red), reset (green) / START (purple).  --window
    x0,y0,x1,y1 crops a zoom (PG stripes are 4 um apart, so only a zoom shows them one by one)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Rectangle
    import die_clock as DC
    P = load_plan(a.plan)
    win = [float(v) for v in a.window.split(",")] if a.window else [0, 0, P.W, P.H]
    ww, wh = win[2] - win[0], win[3] - win[1]
    sc = max(ww, wh) / 18.0
    fig, ax = plt.subplots(figsize=(ww / sc, wh / sc), dpi=a.dpi)

    def inwin(r):
        return r[2] >= win[0] and r[0] <= win[2] and r[3] >= win[1] and r[1] <= win[3]
    for n in P.parts:
        r = P.rect(n)
        if inwin(r):
            ax.add_patch(Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1], fill=False, lw=0.25, ec="0.55"))
            if a.window:
                ax.text((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, n, fontsize=4, color="0.4", ha="center", clip_on=True)
    for r in DC.keepouts(P):
        if inwin(r):
            ax.add_patch(Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1], fc="0.88", ec="none"))
    col = {"VDD": "tab:orange", "VSS": "saddlebrown", "ck_mesh": "tab:blue"}
    polys = defaultdict(list)
    net, use = None, None
    pend = []
    for line in open(Path(a.pre) / "preroute.def"):
        m_ = re.match(r"- (\S+)", line)
        if m_:
            net, pend = m_.group(1), []
            continue
        m_ = re.search(r"(?:FIXED|NEW) (M\d) (\d+) \+ SHAPE \w+ \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)", line)
        if m_:
            L, w, x0, y0, x1, y1 = m_.group(1), int(m_.group(2)) / DBU, *(int(v) / DBU for v in m_.groups()[2:])
            h = w / 2                                  # edges (linewidths) keep thin wires visible
            r = (min(x0, x1) - (h if x0 == x1 else 0), min(y0, y1) - (h if y0 == y1 else 0),
                 max(x0, x1) + (h if x0 == x1 else 0), max(y0, y1) + (h if y0 == y1 else 0))
            pend.append(r)
            continue
        m_ = re.search(r"\+ USE (\w+)", line)
        if m_ and net:
            use = m_.group(1)
            key = net if net in col else {"CLOCK": "clock", "RESET": "reset"}.get(use, "start" if net.startswith(
                ("stw_", "start")) else "other")
            if key in ("VDD", "VSS") and not a.window and not a.pg_full:
                pend = pend[::max(1, int(len(pend) / 300))]   # die view: a sample of the stripes (they are ~4 um apart)
            polys[key] += [[(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])] for r in pend if inwin(r)]
            net = None
    col.update(clock="tab:red", reset="tab:green", start="tab:purple", other="k")
    lw = {"VDD": 0.15, "VSS": 0.15, "ck_mesh": 0.4, "clock": 0.6, "reset": 0.8, "start": 0.5, "other": 0.3}
    for k in ("VDD", "VSS", "ck_mesh", "clock", "start", "reset", "other"):
        if polys.get(k):
            ax.add_collection(PolyCollection(polys[k], facecolors=col[k], edgecolors=col[k], linewidths=lw[k],
                                             alpha=0.5 if k in ("VDD", "VSS") else 0.9, label=f"{k} ({len(polys[k])})"))
    rep = json.loads((Path(a.pre) / "preroute.json").read_text())
    tt = rep["tracks_taken"]
    ax.set_xlim(win[0], win[2])
    ax.set_ylim(win[1], win[3])
    ax.set_aspect("equal")
    ax.legend(loc="upper right", fontsize=5)
    ax.set_title(f"{P.name} infra-first fixed pre-routes: M8 taken {tt['M8']['all']:.1%} "
                 f"({', '.join(f'{k} {v:.1%}' for k, v in tt['M8'].items() if k != 'all')}), M9 taken "
                 f"{tt['M9']['all']:.1%} ({', '.join(f'{k} {v:.1%}' for k, v in tt['M9'].items() if k != 'all')})"
                 + (f"  window {win}" if a.window else ""), fontsize=6)
    out = a.out or str(Path(a.pre) / ("preroute_zoom.png" if a.window else "preroute.png"))
    fig.savefig(out, bbox_inches="tight")
    print(out)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pg")
    p.add_argument("plan")
    p.add_argument("--out", required=True)
    p.add_argument("--ir-budget-frac", type=float, default=0.05)
    p.add_argument("--vdd", type=float, default=0.7)
    p.add_argument("--phy-w", type=float, default=4.37)
    p.add_argument("--core-w-mm2", type=float)
    r = sub.add_parser("reset")
    r.add_argument("plan")
    r.add_argument("--out", required=True)
    k = sub.add_parser("clockkit")
    k.add_argument("plan")
    k.add_argument("--kit", required=True)
    k.add_argument("--out", required=True)
    k.add_argument("--pg")
    t = sub.add_parser("trim")
    t.add_argument("dir")
    t.add_argument("--offsets", required=True, help="JSON {tap port | part.tap | part: measured - planned insertion ps}")
    t.add_argument("--out", required=True)
    t.add_argument("--plan")
    t.add_argument("--corner", default="TT")
    t.add_argument("--quantum-ps", type=float, help="trim pad delay (default: BUFx24 pad delay from the liberty)")
    t.add_argument("--reserve", type=int, help="nominal trim pads per stub (tiles may be faster or slower than plan)")
    t.add_argument("--libdir", default=str(Path("~/.cache/opentallas/asap7_nldm").expanduser()))
    f = sub.add_parser("freeze")
    f.add_argument("plan")
    f.add_argument("--out", required=True)
    f.add_argument("--pg")
    f.add_argument("--clock")
    f.add_argument("--guide")
    f.add_argument("--reset")
    f.add_argument("--clock-shield", action="store_true", help="PG shields both sides of every clock wire (12.7a)")
    f.add_argument("--shield-w", type=float, default=0.08, help="emitted VSS shield width um")
    f.add_argument("--snap", action="store_true", help="move clock/reset special wires off same-layer PG stripes "
                                                       "(across their axis, onto PG-free tracks) before the gate")
    f.add_argument("--snap-max-um", type=float, default=2.0, help="largest allowed snap move (um)")
    g = sub.add_parser("grt")
    g.add_argument("plan")
    g.add_argument("--kit", required=True)
    g.add_argument("--pre", required=True)
    g.add_argument("--out", required=True)
    g.add_argument("--pg")
    g.add_argument("--m89", action="store_true", help="no-op: leftover M8/M9 is the default now (METHODOLOGY 12.1c)")
    g.add_argument("--m47-only", action="store_true", help="LEGACY 9.3 diagnostic: die signals M4-M7 only")
    g.add_argument("--pg-ir-open-trial", action="store_true",
                   help="allow signal GRT before PG IR is closed (TRIAL only, METHODOLOGY 12.4e)")
    g.add_argument("--infra-odb", help="actual routed infrastructure ODB; replay clock/PG/reset wires+vias before signal GRT")
    g.add_argument("--infra-nets", help="exact complete infrastructure net inventory for infra_replay guards")
    g.add_argument("--infra-provisional-nets", help="explicit provisional target infrastructure nets permitted to reconnect")
    g.add_argument("--iterations", type=int, default=50)
    g.add_argument("--mem", type=int, default=256)
    q = sub.add_parser("report")
    q.add_argument("--pre", required=True)
    q.add_argument("--grt", action="append")
    q.add_argument("--clock")
    q.add_argument("--clock-post", help="clock report dir re-run AFTER signal GRT (METHODOLOGY 12.4d)")
    q.add_argument("--related-sta", help="die_sta_related.json on the same plan, TT setup / FF hold (12.4a)")
    q.add_argument("--pg")
    q.add_argument("--sites")
    q.add_argument("--out", required=True)
    v = sub.add_parser("render")
    v.add_argument("plan")
    v.add_argument("--pre", required=True)
    v.add_argument("--window", help="x0,y0,x1,y1 um zoom")
    v.add_argument("--out")
    v.add_argument("--dpi", type=int, default=200)
    v.add_argument("--pg-full", action="store_true")
    st = sub.add_parser("sites")
    st.add_argument("plan")
    st.add_argument("--out", required=True)
    st.add_argument("--mesh", help="die_clock_mesh build dir (mesh.json/place.json/clock_report.json)")
    st.add_argument("--tracks", help="freeze preroute.json (tracks_taken -> leftover M8/M9)")
    st.add_argument("--pg", help="sized pg.json (else the plan die.pg.grid)")
    st.add_argument("--m89", action="store_true", help="count leftover M8/M9 tracks in the cut check")
    st.add_argument("--bays", help="JSON {core module: [[x0,y0,x1,y1] core-local in-core bays]} (what-if)")
    st.add_argument("--reach", type=float)
    st.add_argument("--detour-um", type=float, default=405.0)
    st.add_argument("--core-obs-top", default="M5")
    st.add_argument("--stack-util", type=float, default=0.5)
    st.add_argument("--lower-pg-frac", type=float, default=0.25)
    st.add_argument("--island-w-mm2", type=float, default=2.0)
    st.add_argument("--via-imax-ma", type=float, default=0.05)
    st.add_argument("--clock-reach", type=float)
    st.add_argument("--reset-reach", type=float, default=1000.0)
    st.add_argument("--no-reset", action="store_true")
    st.add_argument("--render", action="store_true")
    st.add_argument("--window", action="append", help="x0,y0,x1,y1 zoom render (repeatable)")
    import master_plan as MP                      # METHODOLOGY 12.7/12.8 master-plan mode (MASTER-PLAN lane)
    MP.add_args(sub.add_parser("master-plan", help="master plan + static plan gates (master_plan.py)"))
    a = ap.parse_args(argv)
    if a.cmd == "master-plan":
        return MP.cmd(a)
    return dict(sites=cmd_sites, pg=cmd_pg, reset=cmd_reset, clockkit=cmd_clockkit, trim=cmd_trim, freeze=cmd_freeze, grt=cmd_grt,
                report=cmd_report, render=cmd_render)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

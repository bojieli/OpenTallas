#!/usr/bin/env python3
"""HARD-RING-SEAT (KV-SPLIT 11-29, C-CELLCAP-NATIVE, OWNER 11-28 "build EDA tooling"): realise soft clock-landing rings of a
partition type as SIGNED hard child ring cores (the KV-HUBWO-SPLIT / KV-D28-HUBRING form), tool-seated, 0 added cycles.

    hard_ring_seat.py PLAN.json --type T --rtl BOUND_PART.sv --out OUT_PLAN.json --report REP.json
                      [--buses b1,b2 | --auto] [--drop-param NARROW] [--grid 8.64] [--halo 4.32] [--reach 402.84]

Why: a soft ot_dp_clk_landing_cas ring is synthesised flat into its parent (kv3_hub_Wi: 84 rings = 217k of 406,762 cells, over
the 400k run cap).  A signed ring master with the EXACT parent parameters is a hard sub-block: the ring becomes a macro of the
parent (0 std cells there), its ports are the ring's existing ports (no new nets cross a new boundary, no cycles).

Every value is derived, none is typed in:
  master    the plan's own catalogue: every partition_types[*].hard_cores[] entry with param_wrap.base ot_dp_clk_landing_cas
            (module, lef, lib, pins_file, outline_um, cells, track_offset_um).  A ring takes a master only when the master's
            params equal the ring's BOUND params (parsed from the bound part RTL, `ot_dp_clk_landing_cas #(...) u_cland_<bus>`)
            minus --drop-param (default NARROW: the hub_Wo precedent "exact parent params without NARROW"), and the master's
            face class (_ew_ / _ns_ in its name) matches the face of the ring's landing pin.  No match -> the ring is reported
            NO-MASTER and left soft (never an approximate master).
  orient    ew master: d face W.  Landing pin on the W face -> R0, E face -> MY.  ns master: d face S; S -> R0, N -> MX.
  origin    least shift from the band centre on the --grid lattice (G0 hard_cores lattice), box grown by --halo clear of the
            cland_band_fit planning obstacle set (hard cores + reset clearance, keepouts, other SOFT bands, ft bit sites /
            stations, reset relay / start / status groups, collector tree sites, PHY supply) and of the cores seated earlier
            in the same run, inside the outline margin, far corner <= --reach from the landing pin (cland_band_fit REACH).
  reset_net the ring's bound rst_n net (the reader-start relay that already drives it).
  core tap  one early clock.taps row per seated ring (kind core, <inst>.clk), the KV-ASTK-EARLYTAP form the same masters carry
            on hub_Wo/Eo/Ei: insertion_ps / insertion_ff_ps = the master view's SIGNED clock_contract.json pin-register means
            (clk, tt / ff; beside the master LEF), budget_owner SIGNED:<signoff_source>, xy = the master's clk pin
            (pins_file, core R0 frame) under orient at origin.  Without it plan_timing_audit flags the core clock depth
            (> budget - 50 ps, no early tap).  A master with no signed contract -> NO-CONTRACT, the ring stays soft.
  wreg      a master signed with WREG=1 lists its bus in clock.landing_ring_wreg.buses (created as {buses, dsrep, write_chunk}
            from the master's DSREP / WRITE_CHUNK when the type has none: the hub_Wo form).  The soft ring took WREG from the
            reach default (clock_landings.ring_wreg_reach), which a hard child never gets, so without the listing the bound
            ring drops WREG / WRITE_CHUNK and the strict bind fails EMIT "bound ring ... differs from its signed hard child".
  band      keeps its rect (a hard-ring band is not a placement region: landing_band_core HARD-RING-BAND-1) and gains hard_core.
Rings are seated largest width first.  Exit 0 when every requested ring is seated (or --auto: when >= 1 ring is seated).

LAND-RESEAT (KV-LANDREACH 11-29, C-LAND-REACH): two options for rings that are ALREADY hard.
  --reseat      a hard ring (band hard_core / u_bound.u_cland_<bus> in hard_cores) is taken out first: its hard_cores row,
                its <inst>.clk core tap row and its landing_ring_wreg listing go, then it is seated as above (master by the
                SAME rules: exact bound params, face class of the landing pin, so an ns ring on a W/E-face bus becomes the
                ew master of the same params).  Without --reseat a hard ring is skipped as before.
  --land-reach UM  the landing leg is a HALF-cycle capture (fall-edge fclk, 416.5 ps less the 166.6 ps input delay and
                setup): a seat is kept only if every data bit's face pin -> ring d pin Manhattan (pins spread over the face
                at face_pins_per_um around the landing pin, the d pins of the master's pins_file under orient, bit order
                either way) is <= UM; candidates are ranked by that worst bit first, then the band shift.  0 = off (stock).
"""
import argparse
import copy
import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_RT = HERE if (HERE / "cland_band_fit.py").exists() else Path(os.environ.get("OT_RT_CURRENT", "")) / "tools" / "die_plan"
sys.path.insert(0, str(_RT))
sys.path.insert(0, str(_RT.parent))

RING_BASES = ("ot_dp_clk_landing_cas",)
GRID = 8.64
HALO = 4.32
MARGIN = 8.64
REACH = 405 - 2.16
FALLBACK_GRIDS = (2.16, 0.432)   # finer lattices when the G0 8.64 lattice has no clear seat (G0C WARN, as the hub_Wo rings)


def bound_ring_params(rtl_text):
    """{bus: {param: int}} of every `ot_dp_clk_landing_cas #(...) u_cland_<bus> (` in the bound part RTL, plus the rst_n net."""
    out = {}
    for m in re.finditer(r"\b(ot_dp_clk_landing_cas)\s*#\s*\((.*?)\)\s*u_cland_(\w+)\s*\((.*?)\);", rtl_text, re.S):
        ps = {k: int(v) for k, v in re.findall(r"\.(\w+)\s*\(\s*(-?\d+)\s*\)", m.group(2))}
        rst = re.search(r"\.rst_n\s*\(\s*([\w\[\]]+)\s*\)", m.group(4))
        out[m.group(3)] = dict(base=m.group(1), params=ps, rst_n=rst.group(1) if rst else None)
    return out


def master_catalogue(raw):
    """{module: record} of the signed ring masters the plan already instantiates (any type)."""
    cat = {}
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        for hc in t.get("hard_cores") or []:
            pw = hc.get("param_wrap") or {}
            if pw.get("base") not in RING_BASES or not hc.get("module"):
                continue
            m = hc["module"]
            if m in cat:
                continue
            face = "ew" if "_ew_" in m else "ns" if "_ns_" in m else None
            cat[m] = dict(module=m, base=pw["base"], params={k: int(v) for k, v in pw["params"].items()}, face=face,
                          lef=hc.get("lef"), lib=hc.get("lib"), pins_file=hc.get("pins_file"),
                          outline_um=list(hc["outline_um"]), cells=hc.get("cells"),
                          track_offset_um=list(hc.get("track_offset_um") or [0.0, 0.0]), from_type=tn)
    return cat


def _kit_cells(d):
    """std cell count of a master's kit (native_cell_count.json); a hard_cores row needs an integer `cells` (schema)."""
    for f in sorted(Path(d).glob("kits/*/native_cell_count.json")):
        return int(json.loads(f.read_text())["stdcells"])
    return None


def master_dir_entry(d):
    """C-OVERSIZE 11-29 (QC-R3-OVERSIZE): a catalogue record of a NEW ring master from its cland_ring_master.py prep dir (config.json,
    pins.json) and, once signed, its view (lef / tt lib / clock_contract.json in DIR/view, else DIR).  The plan catalogue only knows masters
    some type already instantiates; a first-use master enters through --master-dir.  No signed contract -> the ring reports NO-CONTRACT."""
    d = Path(d)
    c = json.loads((d / "config.json").read_text())
    m = c["master"]
    view = d / "view" if (d / "view").is_dir() else d
    lef, lib = view / f"{m}.lef", view / f"{m}_tt.lib"
    return dict(module=m, base=c["base"], params={k: int(v) for k, v in c["params"].items()}, face=c.get("orient"),
                lef=str(lef.resolve()), lib=str(lib.resolve()) if lib.exists() else None, pins_file=str((d / "pins.json").resolve()),
                outline_um=list(c["outline_um"]), cells=c.get("cells") or _kit_cells(d), track_offset_um=[0.0, 0.0], from_type=f"master-dir {d}")


def station_obstacles(t, eps=0.1, tile=4.32):
    """the sites a seated core must not cover: every station register / relay site GEOM-STATION-IN-CORE checks
    (plan_gate_pre.type_sites) and every internal-station bit site (cland_band_fit covers ft_slots only), the latter as
    horizontal runs of occupied tile x tile squares (a stage's bounding box blocks free area its bits never use)."""
    import plan_gate_pre as PGP
    obs = []
    for _name, p in PGP.type_sites(t):
        try:
            x, y = float(p[0]), float(p[1])
        except (TypeError, ValueError, IndexError):
            continue
        obs.append([x - eps, y - eps, x + eps, y + eps])
    rows = {}
    for s in t.get("internal_stations") or []:
        cw, ch = s.get("bit_site_cell_um") or [1.404, 0.27]
        for st in s.get("bit_sites_um") or []:
            for x, y in st or []:
                for i in range(int(x // tile), int((x + cw - 1e-6) // tile) + 1):
                    for j in range(int(y // tile), int((y + ch - 1e-6) // tile) + 1):
                        rows.setdefault(j, set()).add(i)
    for j, cols in sorted(rows.items()):
        run = []
        for i in sorted(cols) + [None]:
            if run and (i is None or i != run[-1] + 1):
                obs.append([run[0] * tile, j * tile, (run[-1] + 1) * tile, (j + 1) * tile])
                run = []
            if i is not None:
                run.append(i)
    return obs


def landing_pin(F, t, lc, bus):
    """the ring's landing pin: cland_band_fit.pin_xy (bus face window / monitor ready pin), else the forwarded clock entry
    pin fclk_in_<bus> of landing_contract.pins (ft-slot buses whose windows are inferred from the die ports carry no
    window in the type, but their fclk pin sits in the same face window as the data)."""
    p = F.pin_xy(t, lc, bus)
    if p is not None:
        return tuple(p)
    for q in lc.get("pins", []) or []:
        if q.get("name") == f"fclk_in_{bus}" and q.get("xy_um"):
            return tuple(q["xy_um"])
    return None


def _xf(x, y, w, h, orient):
    return {"R0": (x, y), "MY": (w - x, y), "MX": (x, h - y), "R180": (w - x, h - y)}[orient]


def _resolve(rel, bases):
    for b in bases:
        f = Path(b) / rel
        if f.exists():
            return f
    return None


def core_tap_row(m, inst, org, orient, bases, event="HARD-RING-SEAT"):
    """the early core tap row of a seated ring from the master's signed view (None, why) when the view has no signed contract."""
    lef = _resolve(m["lef"] or "", bases)
    pins = _resolve(m["pins_file"] or "", bases)
    if lef is None or pins is None:
        return None, f"master lef/pins_file not found ({m['lef']}, {m['pins_file']})"
    cc = lef.parent / "clock_contract.json"
    if not cc.exists():
        return None, f"no clock_contract.json beside {lef}"
    c = json.loads(cc.read_text())
    clk = (c.get("pins") or {}).get("clk") or {}
    if not (c.get("signed") and c.get("signoff_verdict") == "SIGNED" and "tt" in clk and "ff" in clk):
        return None, f"{cc}: not a SIGNED clk tt/ff contract"
    pin = [q for q in json.loads(pins.read_text()).get("pins", []) if q.get("name") == "clk"]
    if len(pin) != 1:
        return None, f"{pins}: {len(pin)} clk pins"
    w, h = m["outline_um"]
    px, py = _xf(float(pin[0]["x"]), float(pin[0]["y"]), w, h, orient)
    return dict(budget_owner=f"SIGNED:{c['signoff_source']}",
                insertion_basis=f"pin_register_mean SPEF n={clk['tt']['n']} ({m['module']} signed view)",
                insertion_ff_ps=round(float(clk["ff"]["mean_ps"]), 3), insertion_ps=round(float(clk["tt"]["mean_ps"]), 3),
                kind="core", name=f"{inst}.clk",
                note=(f"{event}: hard ring core clock pin on its own early tap (KV-ASTK-EARLYTAP form; signed "
                      f"clock_contract means; hard_ring_seat.py)"),
                xy=[round(org[0] + px, 4), round(org[1] + py, 4)]), None


def resite_covered_taps(raw_before, out, tn, plan_path, step=0.054):
    """--resite-taps: every ADDED clock tap that the seated cores made illegal is moved by added_tap_recentre.resite_covered
    (COVERED-TAP-1129: the sinks it served on the plan BEFORE the seat, their minimax box candidates nearest the old site,
    the first site legal by the taps.grid_explicit_sites rule); grid taps never move; the type must then pass the kit tap
    rule (added_tap_recentre.check).  Edits out in place.  -> list of moves."""
    import added_tap_recentre as ATR
    import schema as S
    P0 = S.Plan(json.loads(json.dumps(raw_before)), plan_path)
    return ATR.resite_covered(P0, S.Plan(out, plan_path), out, tn, step)


def pin_face(pxy, W, H):
    x, y = pxy
    d = {"W": x, "E": W - x, "S": y, "N": H - y}
    return min(d, key=d.get)


ORIENT = {("ew", "W"): "R0", ("ew", "E"): "MY", ("ns", "S"): "R0", ("ns", "N"): "MX"}


def _hit(b, O):
    return any(min(b[2], o[2]) > max(b[0], o[0]) + 1e-6 and min(b[3], o[3]) > max(b[1], o[1]) + 1e-6 for o in O)


def land_worst_fn(m, orient, pxy, face, W, H, ppu, bases):
    """worst-bit landing distance of the master at origin (x, y): face window pins (n = d pins, ppu per um, centred on the
    landing pin) -> d[i] under orient, both bit orders; None when the pins_file is missing"""
    pf = _resolve(m["pins_file"] or "", bases)
    if pf is None or pxy is None:
        return None
    pins = json.loads(pf.read_text()).get("pins", [])
    pins = pins.values() if isinstance(pins, dict) else pins
    ds = sorted((int(re.search(r"\[(\d+)\]", q["name"]).group(1)), q) for q in pins if q.get("name", "").startswith("d["))
    w, h = m["outline_um"]
    rel = [_xf(float(q["x"]), float(q["y"]), w, h, orient) for _, q in ds]
    n = len(rel)
    if not n:                                   # a pins file without d[] pins: no landing measure (stock seat only)
        return None
    L = n / ppu
    win = []
    for k in range(n):
        t = (k + 0.5) / n * L - L / 2
        win.append((min(max(pxy[0] + t, 0.0), W), pxy[1]) if face in ("N", "S") else (pxy[0], min(max(pxy[1] + t, 0.0), H)))

    def worst(x, y):
        best = None
        for order in (rel, rel[::-1]):
            d = max(abs(a[0] - (x + b[0])) + abs(a[1] - (y + b[1])) for a, b in zip(win, order))
            best = d if best is None else min(best, d)
        return best
    return worst


def own_corridor(t, pxy, face, W, H, touch=21.6):
    """LAND-RESEAT: the clock keepouts that are the ring's OWN landing corridor (they touch the landing face within touch um
    and span the landing pin along it), as cland_band_fit.obstacles expands them; a re-seated ring may sit in its corridor"""
    import cland_band_fit as F
    if pxy is None:
        return []
    halo = max(F.RT.CLEAR_UM, 8.64)          # the halo cland_band_fit.obstacles puts on a clock keepout
    out = []
    for x0, y0, x1, y1 in (t.get("clock") or {}).get("keepouts_um", []):
        near = {"W": x0 <= touch, "E": x1 >= W - touch, "S": y0 <= touch, "N": y1 >= H - touch}[face]
        span = (y0 <= pxy[1] <= y1) if face in ("W", "E") else (x0 <= pxy[0] <= x1)
        if near and span:
            out.append([x0 - halo, y0 - halo, x1 + halo, y1 + halo])
    return out


def seat(band, cw, ch, W, H, obs, pxy, grid=GRID, halo=HALO, margin=MARGIN, reach=REACH, land=None, land_reach=0.0):
    """least-shift lattice origin of a cw x ch box near the band centre, box+halo clear of obs, far corner <= reach.
    land_reach > 0 (LAND-RESEAT): only origins whose worst-bit landing distance land(x, y) <= land_reach, nearest first."""
    bx, by = (band[0] + band[2]) / 2 - cw / 2, (band[1] + band[3]) / 2 - ch / 2
    lo_x, hi_x = math.ceil(margin / grid - 1e-9), math.floor((W - margin - cw) / grid + 1e-9)
    lo_y, hi_y = math.ceil(margin / grid - 1e-9), math.floor((H - margin - ch) / grid + 1e-9)
    # candidate abscissae / ordinates: the band-centred origin and every obstacle edge (box+halo just clear of it), snapped up
    # onto the lattice (the cland_band_fit.resite candidate rule); on the coarse 8.64 lattice the whole lattice as well
    up = lambda v: math.ceil(v / grid - 1e-6)   # noqa: E731
    ix = {up(bx), up(bx) - 1} | {up(o[2] + halo) for o in obs} | {up(o[0] - halo - cw) - 1 for o in obs} | {lo_x, hi_x}
    iy = {up(by), up(by) - 1} | {up(o[3] + halo) for o in obs} | {up(o[1] - halo - ch) - 1 for o in obs} | {lo_y, hi_y}
    if grid >= GRID - 1e-9:
        ix |= set(range(lo_x, hi_x + 1)); iy |= set(range(lo_y, hi_y + 1))
    xs = sorted(round(i * grid, 4) for i in ix if lo_x <= i <= hi_x)
    ys = sorted(round(j * grid, 4) for j in iy if lo_y <= j <= hi_y)
    cands = []
    for x in xs:
        for y in ys:
            if pxy is not None and max(abs(xx - pxy[0]) + abs(yy - pxy[1]) for xx in (x, x + cw) for yy in (y, y + ch)) > reach:
                continue
            if land_reach and land is not None:
                lw = land(x, y)
                if lw > land_reach:
                    continue
                cands.append((round(lw, 3), abs(x - bx) + abs(y - by), x, y))
            else:
                cands.append((0.0, abs(x - bx) + abs(y - by), x, y))
    cands.sort()
    for _l, _d, x, y in cands:
        if not _hit([x - halo, y - halo, x + cw + halo, y + ch + halo], obs):
            return [x, y]
    return None


def run(raw, tn, rtl_text, buses=None, auto=False, **kw):
    """KEEP-UNSEATED (KV-LANDREACH 11-29): a requested ring that ends with no master / site / contract is left EXACTLY as the
    input plan has it (its hard core under --reseat, else its soft band), and that core / band is an obstacle for the others:
    the pass reruns without those buses until none fails.  Before, --reseat removed the old core of a ring it then could not
    place, and other rings were seated over its soft band (KV row L: 22 G0 landing_band_core errors)."""
    bands = (((raw["partition_types"][tn].get("clock") or {}).get("landing_contract") or {}).get("bands") or {})
    want = sorted(bands) if auto else list(buses or [])
    kept = dict(no_master=[], no_site=[], no_contract=[])
    while True:
        out, rep = _seat_pass(raw, tn, rtl_text, buses=want, **kw)
        bad = {r["bus"] for k in kept for r in rep[k]}
        if not bad:
            break
        for k in kept:
            kept[k] += [r for r in rep[k] if not (auto and k == "no_master" and not r.get("masters_same_params"))]
        want = [b for b in want if b not in bad]
    rep.update(kept)
    return out, rep


def _seat_pass(raw, tn, rtl_text, buses=None, auto=False, drop=("NARROW",), grid=GRID, halo=HALO, reach=REACH, event="HARD-RING-SEAT",
        bases=(".",), resite_collector=False, resite_taps=False, plan_path=None, reseat=False, land_reach=0.0, master_dirs=()):
    import cland_band_fit as F
    out = copy.deepcopy(raw)
    t = out["partition_types"][tn]
    W, H = t["outline_um"]
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    bands = lc.get("bands") or {}
    bound = bound_ring_params(rtl_text)
    cat = master_catalogue(raw)
    for md in master_dirs:                              # first-use masters (cland_ring_master prep dirs); the plan's own win
        e = master_dir_entry(md)
        cat.setdefault(e["module"], e)
    hard_insts = {h.get("physical_inst") for h in t.get("hard_cores") or []}
    want = sorted(bands) if auto else list(buses or [])
    rep = dict(type=tn, seated=[], no_master=[], no_site=[], no_contract=[], skipped=[], soft_cells_removed_est=0, reseated_from={})
    picks = []
    for bus in want:
        b = bands.get(bus)
        if b is None or bus not in bound:
            rep["skipped"].append(dict(bus=bus, why="no band" if b is None else "no bound ring in the RTL"))
            continue
        if b.get("hard_core") or f"u_bound.u_cland_{bus}" in hard_insts:
            if not reseat:
                rep["skipped"].append(dict(bus=bus, why="already hard"))
                continue
            old = [h for h in t.get("hard_cores") or [] if h.get("physical_inst") == f"u_bound.u_cland_{bus}"
                   or h.get("inst") == b.get("hard_core")]
            for h in old:
                t["hard_cores"].remove(h)
                ck = t.get("clock") or {}
                ck["taps"] = [x for x in ck.get("taps") or [] if x.get("name") != f"{h['inst']}.clk"]
                wr = ck.get("landing_ring_wreg")
                if isinstance(wr, dict) and bus in (wr.get("buses") or []):
                    wr["buses"] = [x for x in wr["buses"] if x != bus]
            rep["reseated_from"][bus] = [dict(inst=h["inst"], module=h["module"], orient=h.get("orient"),
                                              origin_um=h["origin_um"]) for h in old]
            b.pop("hard_core", None)
        need = {k: v for k, v in bound[bus]["params"].items() if k not in drop}
        pxy = landing_pin(F, t, lc, bus)
        face = pin_face(pxy, W, H) if pxy is not None else None
        ms = [m for m in cat.values() if m["params"] == need and m["base"] == bound[bus]["base"]]
        ok = [m for m in ms if (m["face"], face) in ORIENT]
        if not ok:
            if not auto or ms:
                rep["no_master"].append(dict(bus=bus, params=need, face=face,
                                             masters_same_params=[m["module"] for m in ms]))
            continue
        picks.append((need.get("W", 0), bus, sorted(ok, key=lambda m: m["module"])[0], pxy, face))
    picks.sort(key=lambda p: (-p[0], p[1]))
    sel = {p[1] for p in picks}
    lc_obs = dict(lc)
    lc_obs["bands"] = {k: v for k, v in bands.items() if k not in sel and not v.get("hard_core")}
    if resite_collector and lc.get("collector_tree"):
        # --resite-collector: the movable relays of the published collector_tree (kind pad / wire / cland_copy) are not
        # obstacles; the caller re-solves the reset tree on the new plan (the seated core is a wall for reset_tree) and
        # republishes it (type_split._reset_trees rule).  Fixed points stay obstacles: the clock-tap reset terminals (kind
        # tap, the tap sites), the tree root and the plan's reset.local_taps_um (reset_tree refuses a blocked local tap).
        ct = lc["collector_tree"]
        fixed = [] if resite_taps else [r for r in ct.get("relays", []) if r.get("kind") == "tap"]
        fixed += [dict(xy=list(map(float, xy)), kind="local_tap") for xy in (t.get("reset") or {}).get("local_taps_um", [])]
        lc_obs["collector_tree"] = dict(ct, relays=fixed)
    seated_boxes = []
    for _w, bus, m, pxy, face in picks:
        obs = F.obstacles(t, tn, None, None, lc_obs, bus) + station_obstacles(t) + seated_boxes
        if bus in rep["reseated_from"]:
            own = own_corridor(t, pxy, face, W, H)
            if own:
                obs = [o for o in obs if not any(all(abs(u - v) < 1e-6 for u, v in zip(o[:4], k)) for k in own)]
                rep.setdefault("own_corridor", {})[bus] = own
        cw, ch = m["outline_um"]
        org, used_grid = None, grid
        for g in [grid] + [x for x in FALLBACK_GRIDS if x < grid]:
            land = (land_worst_fn(m, ORIENT[(m["face"], face)], pxy, face, W, H, float(t.get("face_pins_per_um") or 10.5), bases)
                    if land_reach else None)
            org = seat(bands[bus]["rect_um"], cw, ch, W, H, obs, pxy, grid=g, halo=halo, reach=reach, land=land,
                       land_reach=land_reach)
            if org is not None:
                used_grid = g
                break
        if org is None:
            rep["no_site"].append(dict(bus=bus, master=m["module"], face=face))
            continue
        orient = ORIENT[(m["face"], face)]
        inst = f"cl_{bus}"
        tap, why = core_tap_row(m, inst, org, orient, bases, event)
        if tap is None:
            rep["no_contract"].append(dict(bus=bus, master=m["module"], why=why))
            continue
        taps = t.setdefault("clock", {}).setdefault("taps", [])
        if any(x.get("name") == tap["name"] for x in taps):
            rep["skipped"].append(dict(bus=bus, why=f"tap row {tap['name']} already exists"))
            continue
        taps.append(tap)
        hc = dict(cells=m["cells"], cells_basis=f"signed ring master native cell count ({event})", inst=inst, lef=m["lef"],
                  lib=m["lib"], module=m["module"],
                  note=(f"{event}: landing ring u_cland_{bus} as a hard child ring core (master {m['module']} SIGNED, exact "
                        f"bound params without {','.join(drop) or '-'}; seated by hard_ring_seat.py: least shift from the band "
                        f"centre on the {used_grid:g}-um lattice, {halo:g}-um halo clear of the planning obstacles; 0 added cycles"
                        + (f"; LAND-RESEAT C-LAND-REACH: worst-bit landing <= {land_reach:g} um, was "
                           f"{rep['reseated_from'][bus]}" if bus in rep["reseated_from"] else "") + ")"),
                  orient=orient, origin_um=org, outline_um=list(m["outline_um"]),
                  param_wrap=dict(base=m["base"], params=dict(sorted(m["params"].items()))),
                  physical_inst=f"u_bound.u_cland_{bus}", physical_master=m["module"], pins_file=m["pins_file"],
                  reset_net=bound[bus]["rst_n"], track_offset_um=list(m["track_offset_um"]))
        t.setdefault("hard_cores", []).append(hc)
        if int(m["params"].get("WREG", 0)):
            ck = t.setdefault("clock", {})
            wr = ck.get("landing_ring_wreg")
            if not isinstance(wr, dict):
                wr = ck["landing_ring_wreg"] = dict(buses=[], dsrep=int(m["params"].get("DSREP", 1)),
                                                    write_chunk=int(m["params"].get("WRITE_CHUNK", 16)))
            if bus not in wr["buses"]:
                wr["buses"] = sorted(wr["buses"] + [bus])
        bands[bus]["hard_core"] = inst
        dx, dy = m["track_offset_um"]
        seated_boxes.append([org[0] + dx, org[1] + dy, org[0] + dx + cw, org[1] + dy + ch])
        far = None if pxy is None else round(max(abs(x - pxy[0]) + abs(y - pxy[1]) for x in (org[0], org[0] + cw)
                                                  for y in (org[1], org[1] + ch)), 2)
        lw = land_worst_fn(m, orient, pxy, face, W, H, float(t.get("face_pins_per_um") or 10.5), bases)
        rep["seated"].append(dict(land_worst_um=(round(lw(*org), 1) if lw else None), bus=bus, inst=inst, grid_um=used_grid, master=m["module"], orient=orient, origin_um=org, outline_um=[cw, ch],
                                  band_rect_um=bands[bus]["rect_um"], pin_um=pxy, face=face, far_corner_hop_um=far,
                                  reset_net=bound[bus]["rst_n"], master_cells=m["cells"], core_tap=tap))
        rep["soft_cells_removed_est"] += int(m["cells"] or 0)
    if rep["seated"] and resite_taps:
        rep["tap_moves"] = resite_covered_taps(raw, out, tn, plan_path)
    if rep["seated"]:
        t["note"] = (t.get("note") or "") + (f" | {event}: {len(rep['seated'])} landing rings as signed hard ring cores "
                                             f"({', '.join(s['bus'] for s in rep['seated'])}; hard_ring_seat.py, 0 cycles)")
    return out, rep


def _default_bases(plan):
    d = Path(plan).resolve().parent
    out = [d]
    for u in d.parents:
        if (u / "physical").is_dir():
            out.append(u)
            break
    return tuple(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan"); ap.add_argument("--type", required=True); ap.add_argument("--rtl", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--report", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--buses"); g.add_argument("--auto", action="store_true")
    ap.add_argument("--drop-param", default="NARROW"); ap.add_argument("--grid", type=float, default=GRID)
    ap.add_argument("--halo", type=float, default=HALO); ap.add_argument("--reach", type=float, default=REACH)
    ap.add_argument("--event", default="HARD-RING-SEAT")
    ap.add_argument("--reseat", action="store_true", help="LAND-RESEAT: re-seat rings that are already hard (see the doc)")
    ap.add_argument("--land-reach", type=float, default=0.0,
                    help="LAND-RESEAT: worst-bit face pin -> d pin limit in um (half-cycle landing), nearest first; 0 = off")
    ap.add_argument("--resite-collector", action="store_true",
                    help="do not treat published collector_tree relay sites as obstacles (republish the tree afterwards)")
    ap.add_argument("--resite-taps", action="store_true",
                    help="with --resite-collector: clock-tap reset terminals are not obstacles either (the caller re-sites the "
                         "covered ADDED taps with added_tap_recentre.py; reset.local_taps_um stay fixed)")
    ap.add_argument("--root", action="append", default=[],
                    help="base dirs for master lef (repo-relative) / pins_file (plan-dir relative); default: plan dir + its tree")
    ap.add_argument("--master-dir", action="append", default=[],
                    help="a cland_ring_master.py prep dir of a first-use master (config.json, pins.json; signed view in DIR/view)")
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan).read_text())
    out, rep = run(raw, a.type, Path(a.rtl).read_text(errors="replace"), buses=a.buses.split(",") if a.buses else None,
                   auto=a.auto, drop=tuple(x for x in a.drop_param.split(",") if x), grid=a.grid, halo=a.halo,
                   reach=a.reach, event=a.event, bases=tuple(a.root) or _default_bases(a.plan),
                   resite_collector=a.resite_collector, resite_taps=a.resite_taps, plan_path=a.plan,
                   reseat=a.reseat, land_reach=a.land_reach, master_dirs=a.master_dir)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(f"HARD-RING-SEAT {a.type}: seated {len(rep['seated'])}, no_master {len(rep['no_master'])}, no_site "
          f"{len(rep['no_site'])}, no_contract {len(rep['no_contract'])}, skipped {len(rep['skipped'])}; master cells ~{rep['soft_cells_removed_est']:,}")
    for s in rep["seated"]:
        print(f"  {s['bus']}: {s['master']} {s['orient']} at {s['origin_um']} (band {s['band_rect_um']}, pin face "
              f"{s['face']}, far corner {s['far_corner_hop_um']} um, landing worst bit {s['land_worst_um']} um)"
              + (f" was {rep['reseated_from'][s['bus']]}" if s["bus"] in rep["reseated_from"] else ""))
    for s in rep["no_master"] + rep["no_site"] + rep["no_contract"]:
        print(f"  NOT SEATED {s}")
    want = len(a.buses.split(",")) if a.buses else 1
    return 0 if len(rep["seated"]) >= want else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""kit_dly_ram.py -- FIX-KV-PV-MESOFIFO 11-23 (ledger rc128, VIS-KV "pad FIFO" ruling): landing-pad trunks held in SRAM rings
(tools/die_plan/ot_dp_dly_ram.sv) instead of reset-less flop lines.  Kit RTL post-pass at GEN, opt-in per plan type.

Why (measured on the D28 seal bind, 17 kv3_pv* types): 1,247,833 landing-pad flops, 1,111,268 of them in W=1 trunks of
in-lane buses that are 256-bit groups of one depth +- a few cycles (kv3_pv_v6n: i_astk_W owner response 768 b x 46..65
and 256 b x 63..67, i_vport_E_N_vo 256 b x 22..28).  Placed, they form the pad-delay column (VIS-KV pad_delay_column on
19 KV types, rc128 pv_v8 GRT-0228: one ~100 um channel carries the trunk lines, the clock trunk and the stacked taps;
kv3_pv_v6n 87 k sequential cells = 60 % of the kit flops, + 22 k kit_dly_lockup latches).  One ot_sram_1r1w_128x256 holds
256 bits x up to 130 cycles in 95 x 41 um with three registers per bit on the clock tree instead of D.

Same cycles: ot_dp_dly_ram #(.W(n), .D(r)) is cycle-exact to ot_dp_dly #(.W(n), .D(r)) (rtl/test/dp_dly_ram bench), so
every sink keeps its bound depth: bind, bind_latency, LATCHECK and the R8 table are untouched (this pass runs on the kit's
staged copy of the bound RTL, after the bind).  LEC is kit RTL vs netlist, both after this pass; the SRAM is a black box on
both sides.

Form, per in-lane bus b of a selected type (plan partition_types[t].pad_ram = {"min_d": 8, "min_flops": 4096, ...}):
  candidates  W=1 ot_dp_dly / ot_dp_dly_keep statements of the bind marked `landing pad trunk` (tail-split trunk) or
              `landing pad:` (unsplit pad) whose d is an in-boundary bit <b>_q[j] and whose D >= min_d.  Tail copies,
              chained trunk pieces (d = another trunk's q), intra-partition pipes and strap banks are never touched.
  chunks      the bits of b sorted by (D, j), cut into chunks of <= 256 bits; chunk base B = min D of the chunk.
  per chunk   lead L = ceil(pin -> RAM distance / hop_um) reset-less stages per bit (u_pd<L>_ram_<k>_<j>, `landing pad
              trunk` marker, so kit_dly_lockup segments and dly_spread sites them like any trunk), then one
              ot_dp_dly_ram #(.W(n), .D(R)) u_pdram_<k> with R = min(B - L, 130), then per bit the residual D - L - R
              stages under the ORIGINAL instance name and q wire (absent when 0: the RAM slice drives the q wire).
              Taken only when n x R >= min_flops and R >= 4; otherwise the chunk stays as bound.
  placement   each RAM macro (u_bound.u_pdram_<k>.g_b[0].u_m, R0) at the free site nearest to the centroid of the hard cores
              its bits feed (tail-copy `for core <tag>` markers, or the cores reading the pad directly): inside the outline
              (edge margin), clear of hard cores, content macros, earlier RAMs, fixed stations/relay seats and clock taps by `clear_um`, never in a gap
              narrower than the macro + 2 x clear_um (the centre trunk channel stays free).  No site = the chunk stays
              as bound (recorded), never an error.
Outputs: rewritten *_bound.sv, record dly_ram.json, extra macros for gen_phys (type_macros form), extra source files.

Usage: kit_dly_ram.py BOUND.sv --type-json T.json [--pins PINS.json] [--out OUT.sv] [--report R.json]
"""
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_zl_lockup import LkError, _close, conns, instances  # noqa: E402

DLY = ("ot_dp_dly", "ot_dp_dly_keep")
TAIL_MARK = "landing pad tail copy for core"
TRUNK_MARK = "landing pad trunk"
PAD_MARK = "landing pad:"
INLANE = re.compile(r"^([A-Za-z_]\w*)_q\[(\d+)\]$")
IDENT = re.compile(r"[A-Za-z_]\w*")
MACRO = "ot_sram_1r1w_128x256_m1_r2c2"
MACRO_DIR = "physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2"
MACRO_UM = (94.824, 41.064)
WM, DMAX, DMIN_RAM = 256, 130, 4
DEFAULTS = dict(min_d=8, min_flops=4096, hop_um=300.0, clear_um=10.0, edge_um=10.0, grid_um=4.32, max_macros=16, max_resid=8,
                keepout_um=(), wide_min_d=0)
# KV-PV-CAP 11-23 (wide_min_d > 0): WIDE delay lines too -- a plain multi-bit ot_dp_dly (W > 1, D >= wide_min_d, not a tail copy, not
# a kept line) is the latency padding of a whole bus (kv3_pv_v1n u_d73_vport_E_out_v_lo W 512 D 73 + u_d68_vport_W_out_v_lo: 72k
# flops of the type).  Per line: one lead line (W x L), one ot_dp_dly_ram per 256-bit slice (D R, each its own macro site), and the
# residual (W x D-L-R) under the ORIGINAL instance name and q wire, so the line's consumers, names and cycles stay as bound.
# L / the residual cover the hops source cores -> RAM -> farthest consumer core (hop_um; an end with no placed core counts from the
# farthest outline corner); the RAM sits at the midpoint of the source and consumer centroids.


def cfg_of(t):
    """plan partition_types[t].pad_ram -> config (absent / false -> None)"""
    v = t.get("pad_ram")
    if v is None or v is False:        # an empty object {} means "on, defaults"
        return None
    c = dict(DEFAULTS)
    if isinstance(v, dict):
        unknown = set(v) - set(DEFAULTS) - {"v4n_channel"}
        if type(v.get("v4n_channel", False)) is not bool:
            raise ValueError("pad_ram.v4n_channel must be boolean")
        if unknown:
            raise ValueError(f"pad_ram: unknown keys {sorted(unknown)}")
        c.update(v)
    return c


def _param(params, key, default=1):
    m = re.search(r"\.%s\(\s*(\d+)\s*\)" % key, params)
    return int(m.group(1)) if m else default


def _norm(s):
    s = s[2:] if s.startswith("u_") else s
    return re.sub(r"_+", "_", s)


def _body(txt):
    mod = re.search(r"\bmodule\s+\w+\s*(#\((?:[^()]|\([^()]*\))*\))?\s*\(", txt)
    if not mod:
        raise LkError("no module header")
    hdr_end = txt.index(";", _close(txt, mod.end() - 1)) + 1
    return hdr_end


def scan(txt):
    """-> (candidates {name: rec}, readers {q wire: set(core tags)}) of a bound module text"""
    hdr = _body(txt)
    body = txt[hdr:]
    insts = instances(body)
    cand, qmap, tails = {}, {}, []
    core_conn = []
    wide, dpin = {}, []
    for mt, params, name, s, e, lp in insts:
        cs = conns(body, lp, e)
        end = body.index(";", e) + 1
        eol = body.find("\n", end)
        rest = body[end:eol if eol >= 0 else len(body)]
        if mt in DLY and "d" in cs:
            dpin.append((name, cs["d"][0], cs.get("q", ("",))[0].strip()))
        if mt == "ot_dp_dly" and _param(params, "W") > 1 and "d" in cs and "q" in cs and IDENT.fullmatch(cs["q"][0].strip()) \
                and TAIL_MARK not in rest:
            wide[name] = dict(mt=mt, W=_param(params, "W"), D=_param(params, "D"), d=cs["d"][0].strip(), q=cs["q"][0].strip(),
                              span=(hdr + s, hdr + end), rest=rest.rstrip(), clk=cs.get("clk", ("clk",))[0].strip())
        if mt in DLY:
            if TAIL_MARK in rest:
                m = re.search(TAIL_MARK + r"\s+([A-Za-z_]\w*)", rest)
                if m and "d" in cs:
                    tails.append((cs["d"][0].strip(), m.group(1)))
                continue
            if _param(params, "W") != 1 or "d" not in cs or "q" not in cs:
                continue
            if TRUNK_MARK not in rest and PAD_MARK not in rest:
                continue
            m = INLANE.match(cs["d"][0].strip())
            q = cs["q"][0].strip()
            if not m or not IDENT.fullmatch(q):
                continue
            cand[name] = dict(mt=mt, D=_param(params, "D"), bus=m.group(1), bit=int(m.group(2)), q=q,
                              span=(hdr + s, hdr + end), rest=rest.rstrip(), clk=cs.get("clk", ("clk",))[0].strip())
            qmap[q] = name
        elif not mt.startswith("ot_dp_"):
            core_conn.append((name, [x[0] for x in cs.values()]))
    readers = {}
    for d, tag in tails:
        w = IDENT.match(d)
        if w and w.group(0) in qmap:
            readers.setdefault(w.group(0), set()).add(tag)
    for name, exprs in core_conn:              # cores reading an unsplit pad directly
        for ex in exprs:
            for w in set(IDENT.findall(ex)):
                if w in qmap:
                    readers.setdefault(w, set()).add(name)
    scan.wide = (wide, core_conn, dpin)
    return cand, readers


def read_bits(txt, q, W, own_span):
    """bits of wire q (width W) that anything reads: every use of q outside its declaration and its own driver statement;
    q[i] / q[a:b] count those bits, any other use (whole bus, computed index) counts all W"""
    live = set()
    for m in re.finditer(r"(?<![\w$.])%s(?![\w$])(\s*\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?" % re.escape(q), txt):
        if own_span[0] <= m.start() < own_span[1]:
            continue
        ls = txt.rfind("\n", 0, m.start()) + 1
        if re.match(r"\s*(wire|reg|logic)\b", txt[ls:m.start()]):
            continue
        if m.group(2) is None:
            return set(range(W))
        a, b = int(m.group(2)), int(m.group(3) if m.group(3) is not None else m.group(2))
        live.update(range(min(a, b), max(a, b) + 1))
    return live


def wide_ends(wide, core_conn, dpin):
    """{line: (source core insts, consumer core insts)}: cores on the d idents / on the q ident, one ot_dp_* stage deep"""
    by_id = {}
    for name, exprs in core_conn:
        for ex in exprs:
            for w in set(IDENT.findall(ex)):
                by_id.setdefault(w, set()).add(name)
    rd = {}
    for name, dex, q in dpin:
        for w in set(IDENT.findall(dex)):
            rd.setdefault(w, []).append(q)
    out = {}
    for n, x in wide.items():
        src = set().union(*[by_id.get(w, set()) for w in IDENT.findall(x["d"])] or [set()])
        dst = set(by_id.get(x["q"], set()))
        for q2 in rd.get(x["q"], ()):
            dst |= by_id.get(q2, set())
        out[n] = (sorted(src), sorted(dst))
    return out


def _seat_points(entries):
    for item in entries:
        if not isinstance(item, (tuple, list)):
            continue
        if len(item) >= 2 and all(isinstance(coord, (int, float)) for coord in item[:2]):
            yield item[0], item[1]
        else:
            yield from _seat_points(item)


def _seat_obstacles(t, clock_sites):
    """Coalesce nearby exact seats so search cost depends on occupied regions."""
    groups = [(t.get("relay_sites") or {}).values(), ((x, y) for _, x, y in clock_sites)]
    for row in (*(t.get("internal_stations") or ()), *(t.get("ft_slots") or ())):
        groups.extend((row.get("regs_um") or (), row.get("bit_sites_um") or ()))
    tiles = {}
    for entries in groups:
        for x, y in _seat_points(entries):
            key = int(x // 43.2), int(y // 43.2)
            box = tiles.setdefault(key, [x, y, x, y])
            box[0], box[1] = min(box[0], x), min(box[1], y)
            box[2], box[3] = max(box[2], x), max(box[3], y)
    # Seats can be cell lower-left coordinates, while tap sites are pin centres.
    return [(x0, y0, x1 + 1.404, y1 + 0.27) for x0, y0, x1, y1 in tiles.values()]


def type_geom(t, pins=(), clock_sites=()):
    """obstacles [(x0, y0, x1, y1)] + core centres {norm(inst): (x, y)} + pin centroid per bus, in the type frame"""
    obs, centre = [], {}
    for c in list(t.get("hard_cores", [])) + list(t.get("contents", [])):
        parts = [c] + list(c.get("physical_parts") or [])
        for q in parts:
            if "origin_um" in q and "outline_um" in q:
                x, y = q["origin_um"]
                w, h = q["outline_um"]
                o = q.get("orient", "R0")
                if o in ("R90", "R270", "MXR90", "MYR90"):
                    w, h = h, w
                obs.append((x, y, x + w, y + h))
                if q is c:
                    centre[_norm(c["inst"])] = (x + w / 2, y + h / 2)
    acc = {}
    for port, _bit, _ln, x, y, _f in pins:
        a = acc.setdefault(port, [0.0, 0.0, 0])
        a[0] += x
        a[1] += y
        a[2] += 1
    pin = {k: (v[0] / v[2], v[1] / v[2]) for k, v in acc.items()}
    return dict(outline=tuple(t["outline_um"]), obstacles=obs + _seat_obstacles(t, clock_sites), centre=centre, pins=pin,
                bands=_band_obstacles(t))


# a macro's row cut reaches about 2.12 um past its box (kv3_hub_Wo: macro x 282.16, rows taken from 280.04)
BAND_CLEAR_UM = 2.16


def _band_obstacles(t):
    """KV-HUB 11-30 (kv3_hub_Wo place 'no legal ... (ring:monitor_0)'): the soft clock-landing ring bands.  The plan sizes and
    re-sites them clear of its own macros (cland_band_fit), but these RAMs are sited at kit generation: u_pdramw_1 landed
    on monitor_0 and cut 18 of its 26 um of rows.  A band realised as a hard child (hard_core) is already a macro."""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    hard = {c.get("inst") for c in t.get("hard_cores", [])}
    return [tuple(r) for name, b in (lc.get("bands") or {}).items()
            if not b.get("hard_core") and "cl_" + name not in hard
            for r in (b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else []))]


def _bus_pin(geom, bus):
    p = geom["pins"]
    for k in (bus, re.sub(r"_p(_\d+)?$", "", bus)):
        if k in p:
            return p[k]
    return None


def _free(box, obs, clear):
    x0, y0, x1, y1 = box
    for a0, b0, a1, b1 in obs:
        if x0 < a1 + clear and a0 - clear < x1 and y0 < b1 + clear and b0 - clear < y1:
            return False
    return True


def site(geom, target, placed, c):
    """origin (x, y) of a free R0 macro site whose centre is nearest (Manhattan) to target, or None"""
    W, H = geom["outline"]
    mw, mh = MACRO_UM
    g, e, cl = c["grid_um"], c["edge_um"], c["clear_um"]
    obs = geom["obstacles"] + placed + [tuple(r) for r in c.get("keepout_um") or ()]
    nx, ny = int((W - 2 * e - mw) / g), int((H - 2 * e - mh) / g)
    if nx < 0 or ny < 0:
        return None
    tx, ty = target
    best = None
    # candidates ordered by distance: scan every grid origin once (a 2160 x 1520 type is ~0.7 M points at 2.16 um; the
    # obstacle test only runs on points that beat the best so far)
    xs = sorted(range(nx + 1), key=lambda i: abs(e + i * g + mw / 2 - tx))
    ys = sorted(range(ny + 1), key=lambda j: abs(e + j * g + mh / 2 - ty))
    for i in xs:
        x = round(e + i * g, 4)
        dx = abs(x + mw / 2 - tx)
        if best and dx >= best[0]:
            break
        for j in ys:
            y = round(e + j * g, 4)
            d = dx + abs(y + mh / 2 - ty)
            if best and d >= best[0]:
                break
            box = (x, y, x + mw, y + mh)
            if _free(box, obs, cl) and _free(box, geom.get("bands") or (), BAND_CLEAR_UM):
                best = (d, x, y)
                break
    return None if best is None else (best[1], best[2])


# The V4n VPORT and ASTK trunks independently choose the same four-consumer
# centroid. Their residual flops and lockups meet between RAMs 0 and 2.
# Only move these two RAMs after packing, never re-pack the other six.
_V4N_CHANNEL = {
    # index: (bus, physical width incl. strap, face, donor, trial, snapped)
    0: ("i_vport_E_N_vo_d3", 544, "S", [1030.88, 672.32], [914.24, 737.12], [914.24, 737.10]),
    2: ("i_astk_W__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p", 1025, "E",
        [1030.88, 737.12], [1147.52, 819.20], [1147.52, 819.18]),
}


def _v4n_channel(chunks, t, pins, clocks, geom, c):
    """Keep all stage counts, bit groupings and actual fanout. Reject drift before rewriting RTL."""
    if (t.get("module") != "kv3_pv_v4n" or list(geom["outline"]) != [2160, 1520.64]
            or len(chunks) != 8 or any(ch.get("kind") or ch.get("dead") for ch in chunks)
            or (c["grid_um"], c["edge_um"], c["clear_um"], c["hop_um"]) != (4.32, 20, 20, 300)):
        raise ValueError("v4n_channel requires the eight-ring V4n profile")
    w, h = geom["outline"]
    required = {"clk", "arst_n", "start_i"} | {f"clk_t{j}" for j in range(1, 144)} | {f"clk_c{j}" for j in range(16)}
    required.update(edge["port"] for edge in t.get("clock", {}).get("edge_clocks", []))
    if (len(clocks) != 174 or len(required) != 174
            or {name for name, x, y in clocks if 0 <= x <= w and 0 <= y <= h} != required):
        raise ValueError("v4n_channel missing or invalid clock or reset sites")
    loc = {name: (x, y) for name, x, y in clocks}
    if len(set(loc.values())) != len(loc):
        raise ValueError("v4n_channel overlapping clock sites")
    # The 144 die taps snap from their plan centres to the M7 grid.
    taps = {tap["name"]: tap["xy"] for tap in t["clock"].get("taps", []) if tap["name"] in required}
    if len(taps) != 144 or any(max(abs(x - a), abs(y - b)) > .032001
                               for n, (x, y) in taps.items() for a, b in [loc[n]]):
        raise ValueError("v4n_channel missing or shifted die taps")
    for i, ch in enumerate(chunks):
        if ch["inst"] != f"u_pdram_{i}" or ch["physical_inst"] != f"u_bound.u_pdram_{i}.g_b[0].u_m":
            raise ValueError("v4n_channel changed instance order")
    for i, (bus, width, face, donor, trial, snapped) in _V4N_CHANNEL.items():
        ch = chunks[i]
        group = [pin for pin in pins if pin[0] == bus]
        sites = {(layer, x, y) for _, bit, layer, x, y, side in group if side == face and type(bit) is int
                 and ((side == "S" and layer in ("M5", "M7") and y == 0 and 0 <= x <= w)
                      or (side == "E" and layer in ("M4", "M6") and x == w and 0 <= y <= h))}
        if len(sites) != width or sorted(p[1] for p in group) != list(range(width)):
            raise ValueError(f"v4n_channel incomplete pins for {bus}")
        stages = tuple(ch[k] for k in ("bits", "base", "lead", "ram_d", "trail", "resid"))
        expected = (256, 131, 4, 127, 0, 896) if i == 0 else (128, 60, 5, 55, 0, 928)
        expected_cores = [f"pvg{g}_p{p}" for g in (0, 2) for p in ((0, 2) if i == 0 else (1, 3))]
        if (ch["bus"] != bus or ch["origin_um"] != donor or stages != expected or ch["cores"] != expected_cores
                or ch["target"] != [1080, 691.2] or any(n not in geom["centre"] for n in ch["cores"])):
            raise ValueError(f"v4n_channel stale placement or stage contract for {bus}")
        fixed = geom["obstacles"] + list(c.get("keepout_um") or ())
        for j, other in enumerate(chunks):
            if i != j:
                x, y = _V4N_CHANNEL[j][4] if j in _V4N_CHANNEL else other["origin_um"]
                fixed.append((x, y, x + MACRO_UM[0], y + MACRO_UM[1]))
        for x, y in (snapped, trial):
            box = (x, y, x + MACRO_UM[0], y + MACRO_UM[1])
            if not _free(box, fixed, c["clear_um"]) or not _free(box, geom["bands"], BAND_CLEAR_UM):
                raise ValueError(f"v4n_channel obstructed site for {bus}")
            cx, cy = x + MACRO_UM[0] / 2, y + MACRO_UM[1] / 2
            px, py = geom["pins"][bus]
            dist = abs(px - cx) + abs(py - cy)
            off = abs(cx - 1080) + abs(cy - 691.2)
            if math.ceil(dist / c["hop_um"]) != ch["lead"] + 1 or off > c["hop_um"]:
                raise ValueError(f"v4n_channel changed hop budget for {bus}")
        ch.update(origin_um=list(trial), dist_um=round(dist, 1), off_um=round(off, 1))


def check_v4n_snaps(placed, tracks):
    """Recheck both physical boxes, including other snapped SRAMs and actual pin tracks."""
    import macro_grid_snap as snap
    specs = {}
    boxes = {}
    for p in placed:
        key = (p["lef"], p["master"])
        if key not in specs:
            specs[key] = snap.lef_master(*key)
        spec = specs[key]
        if not spec or p["inst"] in boxes:
            raise ValueError("v4n_channel missing LEF or duplicate placed instance")
        boxes[p["inst"]] = snap._box(spec, p["x"], p["y"], p["o"])
    rams = {p["inst"] for p in placed if p["master"] == MACRO and p["inst"].startswith("u_bound.u_pdram_")}
    if rams != {f"u_bound.u_pdram_{i}.g_b[0].u_m" for i in range(8)}:
        raise ValueError("v4n_channel missing or unexpected delay RAM")
    buses = {"r_addr_in": 7, "w_addr_in": 7, "rr_addr": 14, "rr_en": 2, "cr_en": 2,
             "cr_sel": 16, "wd_in": 256, "w_mask_in": 256, "rd_out": 256}
    pins = {"clk", "r_ce_in", "w_ce_in"} | {f"{n}[{i}]" for n, w in buses.items() for i in range(w)}
    for i, entry in _V4N_CHANNEL.items():
        name = f"u_bound.u_pdram_{i}.g_b[0].u_m"
        row = next((q for q in placed if q["inst"] == name), None)
        if not row or row["master"] != MACRO or row["o"] != "R0" or [row["x"], row["y"]] != entry[5]:
            raise ValueError(f"v4n_channel unexpected snap for {name}")
        spec = specs[row["lef"], MACRO]
        if (tuple(spec[:2]) != MACRO_UM or len(spec[2]) != len(pins)
                or {pin[0] for pin in spec[2] if pin[1] in tracks} != pins
                or any(snap.off_track(spec, row["x"], row["y"], "R0", tracks).values())):
            raise ValueError(f"v4n_channel off-track pins on {name}")
        if not _free(boxes[name], [box for n, box in boxes.items() if n != name], 20):
            raise ValueError(f"v4n_channel insufficient snapped clearance for {name}")


def plan(txt, t, pins=(), c=None, tag="", *, clock_sites=()):
    """-> (chunks [dict], record) without changing txt"""
    c = c or cfg_of(t) or dict(DEFAULTS)
    if c.get("v4n_channel"):
        pins, clock_sites = list(pins), list(clock_sites)
    cand, readers = scan(txt)
    geom = type_geom(t, pins, clock_sites)
    W, H = geom["outline"]
    by_bus = {}
    for n, x in cand.items():
        if x["D"] >= c["min_d"]:
            by_bus.setdefault(x["bus"], []).append(n)
    chunks, skipped, placed = [], [], []
    srings = plan_strap_rings(txt, t, geom, placed, c) if "ot_dp_dly_ram_cnt" in txt else []
    k = 0
    order = sorted(by_bus, key=lambda b: -sum(cand[n]["D"] for n in by_bus[b]))
    for bus in order:
        names = sorted(by_bus[bus], key=lambda n: (cand[n]["D"], cand[n]["bit"]))
        groups, cur = [], []
        for n in names:
            if cur and (len(cur) == WM or cand[n]["D"] - cand[cur[0]]["D"] > c["max_resid"]):
                groups.append(cur)
                cur = []
            cur.append(n)
        if cur:
            groups.append(cur)
        for ch in groups:
            base = cand[ch[0]]["D"]
            cores = set()
            for n in ch:
                for tg in readers.get(cand[n]["q"], ()):
                    cores.add(_norm(tg))
            pts = [geom["centre"][x] for x in sorted(cores) if x in geom["centre"]]
            target = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else (W / 2, H / 2)
            rec = dict(bus=bus, bits=len(ch), base=base, cores=sorted(cores), target=[round(target[0], 2), round(target[1], 2)])
            if len(chunks) >= c["max_macros"]:
                skipped.append(dict(rec, why="max_macros"))
                continue
            org = site(geom, target, placed, c)
            if org is None:
                skipped.append(dict(rec, why="no free site"))
                continue
            pin = _bus_pin(geom, bus)
            cx, cy = org[0] + MACRO_UM[0] / 2, org[1] + MACRO_UM[1] / 2
            dist = abs(pin[0] - cx) + abs(pin[1] - cy) if pin else (W + H) / 2
            lead = max(0, math.ceil(dist / c["hop_um"]) - 1)    # the in-boundary flop is the first stage of the hop chain
            # trail: the tail copies were sized (bind_pad_tail_split K) from a trunk end at the consumer centroid; a RAM
            # sited away from it gets the missing hops after its output register
            off = abs(target[0] - cx) + abs(target[1] - cy)
            trail = max(0, math.ceil(off / c["hop_um"]) - 1)
            r = min(base - lead - trail, DMAX)
            if r < DMIN_RAM or len(ch) * r < c["min_flops"]:
                skipped.append(dict(rec, why=f"ram depth {r} x {len(ch)} below min_flops / {DMIN_RAM}"))
                continue
            placed.append((org[0], org[1], org[0] + MACRO_UM[0], org[1] + MACRO_UM[1]))
            inst = f"u_pdram_{tag}{k}"
            chunks.append(dict(rec, inst=inst, lead=lead, trail=trail, ram_d=r, names=ch, off_um=round(off, 1), origin_um=[org[0], org[1]],
                               pin=[round(pin[0], 2), round(pin[1], 2)] if pin else None, dist_um=round(dist, 1),
                               physical_inst=f"u_bound.{inst}.g_b[0].u_m",
                               resid=sum(cand[n]["D"] - lead - trail - r for n in ch)))
            k += 1
    wchunks, wskip = [], []
    if c.get("wide_min_d"):
        wide, core_conn, dpin = scan.wide
        ends = wide_ends(wide, core_conn, dpin)

        def cen(insts):
            pts = [geom["centre"][_norm(i)] for i in insts if _norm(i) in geom["centre"]]
            return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None
        for n in sorted((n for n, x in wide.items() if x["D"] >= c["wide_min_d"]), key=lambda n: -wide[n]["W"] * wide[n]["D"]):
            x = wide[n]
            src, dst = (cen(e) for e in ends[n])
            a, b = src or dst or (W / 2, H / 2), dst or src or (W / 2, H / 2)
            target = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            nsl_all = (x["W"] + WM - 1) // WM
            # a 256-bit slice none of whose q bits is read gets NO macro (synthesis would delete the ring and GEN would place a RAM
            # the netlist does not have): it stays a plain flop line of the same depth (unread, removed by synthesis)
            live = read_bits(txt, x["q"], x["W"], x["span"])
            dead = [j for j in range(nsl_all) if not live & set(range(j * WM, min(x["W"], (j + 1) * WM)))]
            nsl = nsl_all - len(dead)
            if nsl == 0:
                wskip.append(dict(line=n, W=x["W"], D=x["D"], why="no read bit"))
                continue
            rec = dict(line=n, W=x["W"], D=x["D"], src=ends[n][0], dst=ends[n][1], target=[round(target[0], 2), round(target[1], 2)])
            if len(chunks) + len(wchunks) + nsl > c["max_macros"]:
                wskip.append(dict(rec, why="max_macros"))
                continue
            orgs, tmp = [], list(placed)
            for _ in range(nsl):
                org = site(geom, target, tmp, c)
                if org is None:
                    break
                orgs.append(org)
                tmp.append((org[0], org[1], org[0] + MACRO_UM[0], org[1] + MACRO_UM[1]))
            if len(orgs) < nsl:
                wskip.append(dict(rec, why="no free site"))
                continue
            # reach (never fewer stages than the hops): lead = RAM -> farthest source core, trail = RAM -> farthest consumer core;
            # an end with no placed core (soft source, port) counts from the farthest outline corner
            def far(cx, cy, insts):
                pts = [geom["centre"][_norm(i)] for i in insts if _norm(i) in geom["centre"]] or [(0, 0), (W, 0), (0, H), (W, H)]
                return max(abs(px - cx) + abs(py - cy) for px, py in pts)
            lead = trail = 0
            for org in orgs:
                cx, cy = org[0] + MACRO_UM[0] / 2, org[1] + MACRO_UM[1] / 2
                lead = max(lead, max(0, math.ceil(far(cx, cy, ends[n][0]) / c["hop_um"]) - 1))
                trail = max(trail, max(0, math.ceil(far(cx, cy, ends[n][1]) / c["hop_um"]) - 1))
            r = min(x["D"] - lead - trail, DMAX)
            if r < DMIN_RAM or x["W"] * r < c["min_flops"]:
                wskip.append(dict(rec, why=f"ram depth {r} x {x['W']} below min_flops / {DMIN_RAM}"))
                continue
            placed[:] = tmp
            it = iter(orgs)
            for j in range(nsl_all):
                lo, hi = j * WM, min(x["W"], (j + 1) * WM)
                if j in dead:
                    wchunks.append(dict(rec, kind="wide", dead=True, inst=f"u_pdramw_{tag}{k}_dead", slice=[lo, hi], bits=hi - lo,
                                        lead=lead, trail=trail, ram_d=r, resid=x["D"] - lead - r))
                    k += 1
                    continue
                org = next(it)
                inst = f"u_pdramw_{tag}{k}"
                wchunks.append(dict(rec, kind="wide", inst=inst, slice=[lo, hi], bits=hi - lo, lead=lead, trail=trail, ram_d=r,
                                    resid=x["D"] - lead - r, origin_um=[org[0], org[1]], physical_inst=f"u_bound.{inst}.g_b[0].u_m"))
                k += 1
    chunks = chunks + wchunks
    skipped = skipped + wskip
    stats = dict(candidates=len(cand), candidate_flops=sum(x["D"] for x in cand.values()),
                 chunks=sum(1 for x in chunks if not x.get("dead")), wide_dead_slices=sum(1 for x in chunks if x.get("dead")),
                 ram_flops=sum(x["bits"] * x["ram_d"] for x in chunks if not x.get("dead")),
                 lead_flops=sum(x["bits"] * (x["lead"] + x["trail"]) for x in chunks if x.get("kind") != "wide"),
                 resid_flops=sum(x["resid"] for x in chunks if x.get("kind") != "wide"), skipped=skipped,
                 wide_lines=len({x["line"] for x in wchunks}), wide_ram_flops=sum(x["bits"] * x["ram_d"] for x in wchunks if not x.get("dead")),
                 wide_lead_flops=sum(x["bits"] * x["lead"] for x in wchunks),
                 wide_resid_flops=sum(x["bits"] * x["resid"] for x in wchunks))
    if c.get("v4n_channel"):
        _v4n_channel(chunks, t, pins, clock_sites, geom, c)
    return chunks + srings, stats, cand


def rewrite(txt, chunks, cand):
    """apply the chunks to txt -> new text (each candidate statement replaced in place, RAMs before endmodule)"""
    chunks = [ch for ch in chunks if ch.get("kind") != "strap"]      # already in the bound text
    if not chunks:
        return txt
    edits, decl, rams = [], [], []
    used = set(re.findall(r"\b[A-Za-z_]\w*\b", txt))
    wide = [ch for ch in chunks if ch.get("kind") == "wide"]
    chunks = [ch for ch in chunks if ch.get("kind") != "wide"]
    if wide:
        scan(txt)
    wl = scan.wide[0] if wide else {}

    def fresh(n):
        if n in used:
            raise LkError(f"name collision: {n}")
        used.add(n)
        return n
    for ch in chunks:
        ins, outs = [], []
        for j, n in enumerate(ch["names"]):
            x = cand[n]
            src = f"{x['bus']}_q[{x['bit']}]"
            if ch["lead"]:
                lw = fresh(f"pd{ch['lead']}_ram_{ch['inst'][2:]}_{j}")
                decl.append(f"    wire [0:0] {lw};")
                rams.append(f"    ot_dp_dly_keep #(.W(1), .D({ch['lead']})) {fresh('u_' + lw)} (.clk({x['clk']}), .d({src}), "
                            f".q({lw}));  // landing pad trunk: kit_dly_ram lead of {n} ({ch['inst']})")
                src = f"{lw}[0]"
            ins.append(src)
            tr = ch["trail"]
            res = x["D"] - ch["lead"] - tr - ch["ram_d"]
            ind = re.match(r"[ \t]*", txt[x["span"][0]:]).group(0)
            after = x["q"]                       # what the RAM slice (or its trail line) finally drives
            if res:
                after = fresh(f"pdr_{ch['inst'][2:]}_{j}")
                decl.append(f"    wire [0:0] {after};")
                new = (f"{ind}{x['mt']} #(.W(1), .D({res})) {n} (.clk({x['clk']}), .d({after}[0]), .q({x['q']}));"
                       f"{x['rest']}  // kit_dly_ram: residual {res} of D {x['D']} after {ch['inst']}")
            else:
                new = (f"{ind}// kit_dly_ram: {n} D {x['D']} = lead {ch['lead']} + {ch['inst']} D {ch['ram_d']}"
                       f" + trail {tr}")
            if tr:
                tw = fresh(f"pdt_{ch['inst'][2:]}_{j}")
                decl.append(f"    wire [0:0] {tw};")
                rams.append(f"    ot_dp_dly_keep #(.W(1), .D({tr})) {fresh('u_pd' + str(tr) + '_ramt_' + ch['inst'][2:] + '_' + str(j))} "
                            f"(.clk({x['clk']}), .d({tw}[0]), .q({after}));  // landing pad trunk: kit_dly_ram trail of {n} ({ch['inst']})")
                outs.append(tw)
            else:
                outs.append(after)
            edits.append((x["span"][0], x["span"][1] + len(x["rest"]), new))
        # MSB first in the concatenations: bit j of the RAM word is chunk bit j
        rams.append(f"    ot_dp_dly_ram #(.W({ch['bits']}), .D({ch['ram_d']})) {fresh(ch['inst'])} (.clk({cand[ch['names'][0]]['clk']}), "
                    f".d({{{', '.join(reversed(ins))}}}), .q({{{', '.join(reversed(outs))}}}));  "
                    f"// kit_dly_ram: {ch['bus']} {ch['bits']} b, pad base {ch['base']} = lead {ch['lead']} + ram {ch['ram_d']} + trail {ch['trail']}")
    lines = {}
    for ch in wide:
        lines.setdefault(ch["line"], []).append(ch)
    for n, chs in lines.items():
        x = wl.get(n)
        if x is None:
            raise LkError(f"kit_dly_ram wide: line {n} not found")
        L, R, W = chs[0]["lead"], chs[0]["ram_d"], x["W"]
        res = x["D"] - L - R
        ind = re.match(r"[ \t]*", txt[x["span"][0]:]).group(0)
        src = x["d"]
        if L:
            lw = fresh(f"{n[2:] if n.startswith('u_') else n}_ramld")
            decl.append(f"    wire [{W - 1}:0] {lw};")
            rams.append(f"    ot_dp_dly #(.W({W}), .D({L})) {fresh('u_' + lw)} (.clk({x['clk']}), .d({src}), .q({lw}));"
                        f"  // kit_dly_ram wide: lead {L} of {n}")
            src = lw
        rq = fresh(f"{n[2:] if n.startswith('u_') else n}_ramq")
        decl.append(f"    wire [{W - 1}:0] {rq};")
        for ch in chs:
            lo, hi = ch["slice"]
            if ch.get("dead"):
                rams.append(f"    ot_dp_dly #(.W({hi - lo}), .D({R})) {fresh(ch['inst'])} (.clk({x['clk']}), .d({src}[{hi - 1}:{lo}]), "
                            f".q({rq}[{hi - 1}:{lo}]));  // kit_dly_ram wide: {n} bits {lo}..{hi - 1} never read: flop line, no macro")
                continue
            rams.append(f"    ot_dp_dly_ram #(.W({hi - lo}), .D({R})) {fresh(ch['inst'])} (.clk({x['clk']}), .d({src}[{hi - 1}:{lo}]), "
                        f".q({rq}[{hi - 1}:{lo}]));  // kit_dly_ram wide: {n} bits {lo}..{hi - 1} = lead {L} + ram {R} + residual {res}")
        if res:
            new = (f"{ind}{x['mt']} #(.W({W}), .D({res})) {n} (.clk({x['clk']}), .d({rq}), .q({x['q']}));{x['rest']}"
                   f"  // kit_dly_ram wide: residual {res} of D {x['D']}")
        else:
            new = f"{ind}assign {x['q']} = {rq};  // kit_dly_ram wide: {n} D {x['D']} = lead {L} + ram {R}"
        edits.append((x["span"][0], x["span"][1] + len(x["rest"]), new))
    for a, b, new in sorted(edits, reverse=True):
        eol = txt.find("\n", a)
        if eol < 0 or eol < b:
            eol = b
        txt = txt[:a] + new + txt[eol:]
    head = [f"    // kit_dly_ram (FIX-KV-PV-MESOFIFO 11-23): {len(chunks)} landing-pad SRAM rings ot_dp_dly_ram"
            + (f", {len(wide)} wide-line rings (KV-PV-CAP)" if wide else "")] + decl
    hdr = _body(txt)
    txt = txt[:hdr] + "\n" + "\n".join(head) + txt[hdr:]
    txt, n = re.subn(r"(\n\s*endmodule\b)", lambda m: "\n" + "\n".join(rams) + m.group(1), txt, count=1)
    if n != 1:
        raise LkError("no endmodule")
    return txt


def macros_of(chunks):
    """gen_phys type_macros rows for the RAM macros: (inst, module, lef, lib, x, y, orient)"""
    return [(ch["physical_inst"], MACRO, f"{MACRO_DIR}/{MACRO}.lef", f"{MACRO_DIR}/{MACRO}_tt.lib",
             ch["origin_um"][0], ch["origin_um"][1], "R0") for ch in chunks if not ch.get("dead")]


def has_strap_ring(t):
    import strap_pads
    return strap_pads.has_ring(t)


def strap_ring_sources(base):
    """files a bind with strap rings needs: the ring cell (beside this tool) and the SRAM black box of the source tree"""
    return [str(Path(__file__).resolve().parent / "ot_dp_dly_ram_cnt.sv"), str(Path(base).resolve() / f"{MACRO_DIR}/{MACRO}_bb.v")]


STRAP_RING = re.compile(r"^\s*ot_dp_dly_ram_cnt #\(\.W\((\d+)\)\) (u_(r8b_\w+)_[sx](\d+)) \(.*// strap_pads ring of (\w+) \(", re.M)


def plan_strap_rings(txt, t, geom, placed, c):
    """PAD-RING 12-25: one macro site per ot_dp_dly_ram_cnt of the bound text (the RTL is not touched).  Site = the plan rows'
    sites_um (one per macro of the bus, in statement order) or the free site nearest to the readers.  A ring without a site is an
    error: its hardware is already in the netlist."""
    import strap_pads
    rings = [dict(inst=m[2], q=m[3], bus=m[5], bits=int(m[1])) for m in STRAP_RING.finditer(txt)]
    if len(rings) != len(re.findall(r"^\s*ot_dp_dly_ram_cnt\b", txt, re.M)):
        raise LkError("strap ring: an ot_dp_dly_ram_cnt statement is not in the bind's form")
    if not rings:
        return []
    _wide, core_conn, _dpin = scan.wide
    rows, own = {}, {}
    for r in strap_pads.rows_of(t):
        if r.get("form") == "ring":
            rows.setdefault(strap_pads.stem(r), r)
            own.setdefault(strap_pads.stem(r), []).extend(r.get("sites_um") or [])
    declared = {b for b, v in own.items() if v}
    W, H = geom["outline"]
    mw, mh = MACRO_UM
    out = []
    for r in rings:
        cores = sorted({_norm(n) for n, ex in core_conn if any(r["q"] in IDENT.findall(e) for e in ex)} & set(geom["centre"]))
        pts = [geom["centre"][x] for x in cores] or [_bus_pin(geom, r["bus"]) or (W / 2, H / 2)]      # a sender bank: at its out pins
        target = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        if r["bus"] in declared:
            if not own[r["bus"]]:
                raise LkError(f"strap ring {r['inst']}: bus {r['bus']} has fewer sites_um than macros")
            org = tuple(own[r["bus"]].pop(0))
            box = (org[0], org[1], org[0] + mw, org[1] + mh)
            if not (0 <= box[0] and 0 <= box[1] and box[2] <= W and box[3] <= H) or not _free(box, geom["obstacles"] + placed, 0):
                raise LkError(f"strap ring {r['inst']}: plan site {list(org)} is outside the type or on a macro or seat")
        else:
            org = site(geom, target, placed, c)
            if org is None:
                raise LkError(f"strap ring {r['inst']}: no free macro site")
        placed.append((org[0], org[1], org[0] + mw, org[1] + mh))
        cx, cy = org[0] + mw / 2, org[1] + mh / 2
        pin, row = _bus_pin(geom, r["bus"]), rows.get(r["bus"], {})
        hop_in = (abs(pin[0] - cx) + abs(pin[1] - cy)) / (row.get("lead", 0) + 1) if pin else None
        hop_out = max(abs(x - cx) + abs(y - cy) for x, y in pts) / (row.get("trail", 0) + 1)
        out.append(dict(r, kind="strap", cores=cores, target=[round(v, 2) for v in target], origin_um=list(org),
                        hop_in_um=round(hop_in, 1) if pin else None, hop_out_um=round(hop_out, 1),
                        long_hop=bool(max(hop_in or 0, hop_out) > c["hop_um"]), physical_inst=f"u_bound.{r['inst']}.g_b[0].u_m"))
    left = {b: len(own[b]) for b in declared if own[b]}
    if left:
        raise LkError(f"strap ring: sites_um without a macro {left}")
    return out


def extra_sources(t=None):
    """files the rewritten RTL needs: the delay-ring cell (beside this pass: it travels with the rt tools) and the SRAM
    black box (a design-root path: gen_phys resolves it like the macro views)"""
    if t is not None and has_strap_ring(t) and not cfg_of(t):
        return [], []                              # strap rings only: the bound kit already lists both files
    return [Path(__file__).resolve().parent / "ot_dp_dly_ram.sv"], [f"{MACRO_DIR}/{MACRO}_bb.v"]


def plan_kit(rtl_files, t, pins=(), *, clock_sites=()):
    """gen_phys entry, BEFORE the macro block: {bound file name: (chunks, stats, cand)} of the type's bound RTL"""
    c = cfg_of(t)
    out = {}
    if not c:
        for f in map(Path, rtl_files if has_strap_ring(t) else ()):      # PAD-RING 12-25: only macro sites, the RTL stays as bound
            txt = f.read_text() if f.name.endswith("_bound.sv") else ""
            if "ot_dp_dly_ram_cnt" in txt:
                cand, _readers = scan(txt)
                rings = plan_strap_rings(txt, t, type_geom(t, pins, clock_sites), [], dict(DEFAULTS))
                out[f.name] = (txt, rings, dict(chunks=len(rings), ram_flops=0, lead_flops=0, resid_flops=0), cand)
        return out
    if c.get("v4n_channel"):
        rtl_files = list(rtl_files)
        if sum(Path(f).name.endswith("_bound.sv") for f in rtl_files) != 1:
            raise ValueError("v4n_channel requires one bound source")
    for f in rtl_files:
        f = Path(f)
        if not f.name.endswith("_bound.sv"):
            continue
        txt = f.read_text()
        if "ot_dp_dly" not in txt:
            continue
        out[f.name] = (txt,) + plan(txt, t, pins, c, clock_sites=clock_sites)
    if c.get("v4n_channel") and not out:
        raise ValueError("v4n_channel missing delay lines")
    return out


def apply_kit(rtl_dir, planned):
    """gen_phys entry, AFTER staging: rewrite each staged bound file (must be byte-identical to the planned source)."""
    rec = {}
    for name, (src, chunks, stats, cand) in planned.items():
        f = Path(rtl_dir) / name
        if f.read_text() != src:
            raise LkError(f"kit_dly_ram: staged {name} differs from the planned source")
        if chunks:
            tmp = f.with_name(f.name + ".dram_tmp")
            tmp.write_text(rewrite(src, chunks, cand))
            tmp.replace(f)
        rec[name] = dict(stats, rams=[{k: v for k, v in ch.items() if k != "names"} for ch in chunks])
    return rec


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        raise SystemExit(__doc__)

    def opt(k, d=None):
        return argv[argv.index(k) + 1] if k in argv else d
    src = Path(argv[0])
    t = json.loads(Path(opt("--type-json")).read_text())
    pins = [tuple(p) for p in json.loads(Path(opt("--pins")).read_text())] if opt("--pins") else []
    txt = src.read_text()
    chunks, stats, cand = plan(txt, t, pins, cfg_of(t) or dict(DEFAULTS))
    if opt("--out"):
        Path(opt("--out")).write_text(rewrite(txt, chunks, cand))
    rep = dict(stats, rams=[{k: v for k, v in ch.items() if k != "names"} for ch in chunks])
    if opt("--report"):
        Path(opt("--report")).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k not in ("rams", "skipped")} | dict(skipped=len(stats["skipped"]))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

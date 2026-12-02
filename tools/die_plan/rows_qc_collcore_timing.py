#!/usr/bin/env python3
"""QC-PUB-COLL row C-COLLCORE-TIMING v4 (= v3 + OT_TP8S_WDMUX: per-face write-data mux copies, unseated)
QC-TIMING-COLL row C-COLLCORE-TIMING v3 (coll_core, base r002k/r002l), 0 added data cycles (face-codec CRC fault report +1).

Needs the RTL of main with the opt-in defines OT_TP8S_ODSEL / WDSEL / RDQREG / REDREP / PEREP / PFNAN in
rtl/rom/ot_coll_tp8_static.sv, and OT_QFD_FACE_TCOPY / OT_QFD_FACE_RXPIPE in the face-codec RTL.  The row
  1. drops OT_TP8S_INLOCK (every u_coll input of this partition is driven by an internal rising-edge flop of the bound
     wrapper, so the falling-edge lockup only halves two budgets) and adds the six defines;
  2. removes the seats of the registers that no longer exist (*_n, tfv_q, g_wd tcv/gd, pe_q);
  3. seats the new select / valid / error copies and re-seats the flops that drive the far fold slices, each at the
     point minimising the worst (L1 distance + path offset) over its fixed start and end points;
  4. leaves the ring read registers (g_rq.rd_q) unseated: the placer puts them between the macro pins and their loads.
usage: row_collcore_timing.py IN OUT REPORT [--lef-dir DIR]   (macro LEFs found next to the plan's tree by default)"""
import json
import re
import sys
from pathlib import Path

src, out, rep = sys.argv[1:4]
raw = json.loads(Path(src).read_text())
t = raw["partition_types"]["coll_core"]
rs = t["relay_sites"]
P = "u_io_collective_u_io_u_collective.u_coll."
NEW = ["OT_TP8S_ODSEL", "OT_TP8S_WDSEL", "OT_TP8S_WDMUX", "OT_TP8S_RDQREG", "OT_TP8S_REDREP", "OT_TP8S_PEREP", "OT_TP8S_PFNAN",
       "OT_TP8S_RED2PRE", "OT_QFD_FACE_TCOPY", "OT_QFD_FACE_RXPIPE"]
vd = t["verilog_defines"]
assert "OT_TP8S_INLOCK" in vd and not set(NEW) & set(vd), ("conflict: defines", vd)
assert {"OT_TP8S_SRDREG", "OT_TP8S_ODPRE", "OT_TP8S_RDPIPE"} <= set(vd), vd
vd.remove("OT_TP8S_INLOCK")
vd.extend(NEW)

core = {c["inst"]: c for c in t["hard_cores"]}


def find_lef(rel):
    for base in [Path(a) for a in sys.argv[4:]] + list(Path(src).resolve().parents) + [Path.cwd()]:
        if (base / rel).is_file():
            return base / rel
    raise SystemExit("LEF not found: " + rel)


def lef_pins(f):
    pins, cur = {}, None
    for line in f.read_text().split("\n"):
        a = line.split()
        if not a:
            continue
        if a[0] == "PIN":
            cur = a[1]
        elif a[0] == "RECT" and cur and cur not in pins:
            pins[cur] = ((float(a[1]) + float(a[3])) / 2, (float(a[2]) + float(a[4])) / 2)
    return pins


LEF = {}


def mpin(inst, pin):
    c = core[inst]
    assert c.get("orient", "R0") == "R0", inst
    if c["lef"] not in LEF:
        LEF[c["lef"]] = lef_pins(find_lef(c["lef"]))
    x, y = LEF[c["lef"]][pin]
    return (c["origin_um"][0] + x, c["origin_um"][1] + y)


def pf(s, pin):
    return mpin("g_pf_%d" % s, pin)


def xf(s, pin):
    return mpin("g_xf_%d" % s, pin)


def seat_of(name):
    return tuple(rs[P + name])


def have(name):
    return P + name in rs


# ---- 2. removed registers
dead = re.compile(r"^(ir_n\[\d+\]|iv_n|g_sri\[\d\]\.srr_n\[\d+\]|srv_n\[\d\]|drr_n\[\d+\]|drv_n|tfv_q\[\d\]|"
                  r"g_wd\[\d\]\.u_(tcv|gd)/q|pe_q)$")
removed = [k for k in rs if k.startswith(P) and dead.match(k[len(P):])]
assert len(removed) >= 2700, ("conflict: expected lockup / select seats", len(removed))
for k in removed:
    del rs[k]

# ---- moved registers (old seats freed first)
MOVE = (["lo_q[%d]" % b for b in range(384, 512)] + ["hi_q[%d]" % b for b in range(384, 512)] +
        ["g_sring[0].s_rd_q[%d]" % b for b in range(128)] + ["pf_q[%d]" % b for b in range(384, 512)] + ["f_ar"])
old = {}
for k in MOVE:
    assert have(k), ("conflict: seat missing", k)
    old[k] = rs.pop(P + k)

others = [tuple(v) for v in rs.values()] + [tuple(r) for e in t["internal_stations"] for r in e["regs_um"]]
for e in t["count_straps"]:
    others += [tuple(v) for v in e.get("sites_um", [])]
grid = {}


def occupy(p):
    grid.setdefault((int(p[0] // 3), int(p[1] // 1)), []).append(p)


for p in others:
    occupy(p)
W, H = t["outline_um"]
boxes = []
for c in t["hard_cores"]:
    (x0, y0), (w, h), m = c["origin_um"], c["outline_um"], c.get("halo_um", 4.32)
    boxes.append((x0 - m, y0 - m, x0 + w + m, y0 + h + m))


def free(x, y):
    if not (6.0 <= x <= W - 6.0 and 6.0 <= y <= H - 6.0):
        return False
    if any(a < x < c and b < y < d for a, b, c, d in boxes):
        return False
    i, j = int(x // 3), int(y // 1)
    return not any(abs(x - a) < 2.7 and abs(y - b) < 0.54
                   for di in (-1, 0, 1) for dj in (-1, 0, 1) for a, b in grid.get((i + di, j + dj), []))


def snap(x, y):
    return (round(round(x / 0.054) * 0.054, 3), round(int(y / 0.27) * 0.27 + 0.135, 3))


def seat(name, target):
    return seat_key(P + name, target)


def seat_key(key, target):
    assert key not in rs, ("conflict: seat exists", key)
    cx, cy = target
    for ring in range(1, 200):
        r = ring * 1.5
        cand = []
        n = int(r / 0.54) + 1
        for j in range(-n, n + 1):
            dy = j * 0.54
            dx = r - abs(dy)
            if dx < 0:
                continue
            k = int(dx / 3.024)
            cand += [snap(cx + i * 3.024, cy + dy) for i in range(-k, k + 1)]
        cand = sorted(set(cand), key=lambda p: (abs(p[0] - cx) + abs(p[1] - cy), p))
        for p in cand:
            if free(*p):
                occupy(p)
                rs[key] = list(p)
                return p
    raise SystemExit("no free site near %s for %s" % (target, key))


man = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])


def best(ends, step=6.0):
    """ends = [(point, offset_um)]: the L1 point minimising max(distance + offset); ties by the sum.  L1 balls are
    squares in (u, v) = (x + y, x - y), so scan a grid over the end points' bounding box."""
    xs = [p[0] for p, _ in ends]
    ys = [p[1] for p, _ in ends]
    cand = []
    x = max(6.0, min(xs))
    while x <= min(W - 6.0, max(xs)) + step:
        y = max(6.0, min(ys))
        while y <= min(H - 6.0, max(ys)) + step:
            if not any(a - 3 < x < c + 3 and b - 3 < y < d + 3 for a, b, c, d in boxes):
                d = [man((x, y), p) + o for p, o in ends]
                cand.append((max(d), sum(d), x, y))
            y += step
        x += step
    m = min(cand)
    return (m[2], m[3]), m[0]


report = dict(row="C-COLLCORE-TIMING", type="coll_core", added_cycles=0, removed_seats=len(removed), groups={})
def note(g, cost, target, ends):
    r = report["groups"].setdefault(g, dict(n=0, worst_um_plus_offset=0.0, longest_hop_um=0.0))
    r["n"] += 1
    r["worst_um_plus_offset"] = round(max(r["worst_um_plus_offset"], cost), 1)
    r["longest_hop_um"] = round(max(r["longest_hop_um"], max(man(target, p) for p, _ in ends)), 1)


def place(name, ends, group):
    tgt, cost = best(ends)
    p = seat(name, tgt)
    note(group, cost, p, ends)
    return p


# f_ar first: its pins are the per-slice error flops' end point.  Hops e_out -> pev_q -> f_ar are halves.
far_ends = [(pf(s, "e_out"), 0.0) for s in range(4)]
far_ends = [(p, o) for p, o in far_ends] + [(seat_of("xe_q"), 150.0)]
place("f_ar", far_ends, "f_ar")
for s in range(4):
    place("pev_q[%d]" % s, [(pf(s, "e_out"), 60.0), (pf(s, "v_out"), 60.0), (seat_of("f_ar"), 100.0)], "pev_q")

# fold-slice 3 feeders (upper-left slice, 600+ um from the old seats)
for b in range(384, 512):
    j = b % 128
    # a flop capture has ~130 ps more than a fold-slice pin (its library setup carries the core insertion): offset 40
    wsinks = [(seat_of("g_sring[3].s_wd_q[%d]" % j), 40.0)] + \
             [(seat_of("g_sxo[%d].u_face/qdata[%d]" % (f, b)), 40.0) for f in range(3)]
    srcs = [(mpin("u_bound." + P + "u_pring.g_b[%d].u_m" % k, "rd_out[%d]" % b), 150.0) for k in (0, 1)] + [(seat_of("dpr_q[%d]" % b), 100.0)]
    for fam, base in (("lo_q", 0), ("hi_q", 128)):
        place("%s[%d]" % (fam, b), srcs + wsinks + [(pf(3, "src[%d]" % (base + j)), 150.0)], fam + " slice3")
# S-ring slice 0 read registers -> fold slice 0 of the cross fold (all four ranks' src pins) and the gather register
for b in range(128):
    ends = [(mpin("u_bound." + P + "g_sring[0].u_m", "rd_out[%d]" % b), 220.0), (seat_of("gq_q[%d]" % b), 40.0)] + \
           [(xf(0, "src[%d]" % (q * 128 + b)), 170.0) for q in range(4)]
    place("g_sring[0].s_rd_q[%d]" % b, ends, "s_rd_q ring0")
for b in range(384, 512):
    j = b % 128
    ends = [(pf(3, "sum[%d]" % j), 60.0), (seat_of("g_sring[3].s_wd_q[%d]" % j), 80.0)] + \
           [(seat_of("g_sxo[%d].u_face/qdata[%d]" % (f, b)), 80.0) for f in range(3)]
    place("pf_q[%d]" % b, ends, "pf_q slice3")


def wloads(k, off):
    bits = range(k * 32, k * 32 + 32)
    e = [(seat_of("g_sring[%d].s_wd_q[%d]" % (b // 128, b % 128)), off) for b in bits]
    e += [(seat_of("g_sxo[%d].u_face/qdata[%d]" % (f, b)), off) for f in range(3) for b in bits]
    return e


# The output-mux (g_ods) and write-data (g_wds) select copies are NOT seated: their 2:1 muxes sit where the data flops
# are, ~300 um from the sinks; seats at the sink centre made both classes worse at post-place (-246 / -271 ps measured).
for k in range(16):
    s = k // 4
    place("g_pfn[%d].u_pfe/q" % k, [(pf(s, "e_out"), 60.0)] + wloads(k, 80.0), "pf error select")
# red_in copies: token -> r1 -> r2 -> red_in pin, three hops balanced
tok = seat_of("tab[215]")
for s in range(4):
    pin = pf(s, "red_in")
    d = man(tok, pin)
    h2 = (d + 60 + 150) / 3.0
    f1 = min(1.0, max(0.0, (h2 - 60) / d))
    f2 = min(1.0, max(0.0, 1 - (h2 - 150) / d))
    for name, f in (("r1", f1), ("r2", f2)):
        tgt = (tok[0] + f * (pin[0] - tok[0]), tok[1] + f * (pin[1] - tok[1]))
        p = seat("g_red[%d].u_%s/q" % (s, name), tgt)
        note("red " + name, h2, p, [(tok if name == "r1" else pin, 0)])

# ---- face codecs (ot_qfd_coll_static_face): TCOPY replaces the CDC pointer / bank hit flops that fed the SRAM pins and
# the fanout by kept copies; RXPIPE adds the CRC compare stage (its flops are unseated, placed next to rf / rx_v).
F = "u_io_collective_u_io_g_face_%d_u_face."
face_dead = re.compile(r"^u_io_collective_u_io_g_face_[01]_u_face\.(u_(rx|tx)\.(wa\[\d\]|wp)|"
                       r"g_codec\.u_codec\.g_bank\[\d\]\.u_store\.hit_age[01])$")
fdead = [k for k in rs if face_dead.match(k)]
assert len(fdead) >= 4 * 7, ("conflict: face pointer seats", len(fdead))
for k in fdead:
    old_seat = rs.pop(k)
    i, j = int(old_seat[0] // 3), int(old_seat[1] // 1)
    if tuple(old_seat) in grid.get((i, j), []):
        grid[(i, j)].remove(tuple(old_seat))
    elif old_seat in grid.get((i, j), []):
        grid[(i, j)].remove(old_seat)
removed += fdead


def fseat(face, name, ends, group):
    tgt, cost = best(ends)
    key = F % face + name
    p = seat_key(key, tgt)
    note(group, cost, p, ends)


for face in (0, 1):
    for ch in ("rx", "tx"):
        mem = "u_bound." + F % face + "u_%s.u_mem" % ch
        cal = F % face + "u_%scal." % ch
        for (ptr, en, cnt, apin, epin) in (("wa_m", "wp_m", "u_wc", "w_addr_in", "w_ce_in"),
                                           ("ra_m", "rp_m", "u_rc", "r_addr_in", "r_ce_in")):
            for b in range(6):
                # calendar counter -> copy (flop to flop) and copy -> SRAM pin (setup of the macro: +120 um)
                fseat(face, "u_%s.g_ptr.%s[%d]" % (ch, ptr, b),
                      [(tuple(rs[cal + cnt + ".c[%d]" % b]), 0.0), (mpin(mem, "%s[%d]" % (apin, b)), 120.0)], "face %s" % ptr)
            fseat(face, "u_%s.g_ptr.%s" % (ch, en), [(tuple(rs[cal + cnt + ".c[0]"]), 0.0), (mpin(mem, epin), 120.0)], "face %s" % en)

report["added_cycles_note"] = "data lanes 0; RXPIPE reports a face-codec CRC fault (fault_cause[0] / epoch_abort) 1 cycle later"
# P-COMPOSE-DROP-FORM: every removed seat is a declared drop (its register no longer exists in the six-define RTL)
lit = lambda p: "".join("[%s]" % c if c in "[*?" else c for c in p)
report["removed_seats"] = len(removed)
report["intended_drops"] = ["DROP %s  # C-COLLCORE-TIMING: register removed" % lit("partition_types.coll_core.relay_sites." + k) for k in removed]


# RED2PRE: one red_in flop per cross-fold slice between the S-ring macro 4 read pins (bits 545, 546, 549) and its pin.
mem4 = "u_bound." + P + "g_sring[4].u_m"
for s in range(4):
    place("g_red2[%d].u_r2d/q" % s, [(mpin(mem4, "rd_out[%d]" % b), 220.0) for b in (33, 34, 37)] +
          [(xf(s, "red_in"), 170.0)], "red2 per slice")
# r002k's C-COLLCORE-REDSEAT gathered the red2 sources at the fold-slice side; red2 no longer drives the slices, so the
# macro read bits and the warm counter go back beside the S ring (their r002j sites, nearest free site).
BACK = {"warm[0]": (435.24, 1099.575), "warm[1]": (435.24, 1099.305), "warm[2]": (435.24, 1099.035),
        "warm[3]": (435.24, 1098.765), "warm[4]": (435.24, 1098.495), "warm[5]": (435.24, 1098.225),
        "warm[6]": (433.08, 1100.115), "warm[7]": (435.24, 1097.955), "warm[8]": (433.08, 1099.845),
        "warm[9]": (435.24, 1097.685), "g_sring[4].s_rd_q[33]": (435.24, 1099.845),
        "g_sring[4].s_rd_q[34]": (501.976, 1187.106), "g_sring[4].s_rd_q[37]": (489.24, 1159.38)}
for k, v in BACK.items():
    cur = rs.pop(P + k)
    cell = (int(cur[0] // 3), int(cur[1] // 1))
    grid[cell] = [q for q in grid.get(cell, []) if list(q) != cur]
    report.setdefault("restored", {})[k] = dict(r002k=cur, new=list(seat(k, v)))

report["moved"] = {k: dict(old=old[k], new=rs[P + k]) for k in ("f_ar", "lo_q[384]", "hi_q[511]", "g_sring[0].s_rd_q[0]", "pf_q[384]")}
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(rep).write_text(json.dumps(report, indent=1) + "\n")
print("COLLCORE-TIMING removed", len(removed), "moved", len(MOVE), "worst",
      {g: v["worst_um_plus_offset"] for g, v in report["groups"].items()})

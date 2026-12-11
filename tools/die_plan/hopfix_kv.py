#!/usr/bin/env python3
"""hopfix_kv.py PLAN OUT LEDGER [ft_hop_fix args]: ft_hop_fix.py (rt tools) with one KV-REFLOW change.

ft_hop_fix.insert_station / append_station seat the inserted station's per-bit group with ft_seam_fix.group_at, which needs a legal free
site within 20 um of every bit.  Inside a growth strip (the empty band die_frame_stretch opened in a grown type: no floorplan, no site
map yet) there is no such site, so every slot whose long hop crosses the strip failed with 'no legal site' or restored after +16 stations.
Here, when group_at finds no legal sites, the group is moved rigidly by the same delta (the type is rebuilt at the new outline and its
stations re-seated from the kit; the plan records the geometry the die checks need).  The slot note says so.  Everything else is unchanged.
"""
import os, sys
DP = os.environ.get("KVR_DIE_PLAN") or os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DP); sys.path.insert(0, os.path.dirname(DP))
import numpy as np
import ft_seam_fix as SF
import ft_hop_fix as HF
_orig = SF.group_at
STRIP_SEATS = [0]


def group_at(t, s, stage, delta, base=None):
    g = _orig(t, s, stage, delta, base=base)
    if g is not None:
        return g
    rows = s["bit_sites_um"][stage] if base is None else base
    new = [[round(float(bx + delta[0]), 6), round(float(by + delta[1]), 6)] for bx, by in rows]
    boxes = SF.macro_boxes(t)
    cw, ch = s.get("bit_site_cell_um", [1.404, 0.27])
    if any(b[0] < x + cw and x < b[2] and b[1] < y + ch and y < b[3] for x, y in new for b in boxes):
        return None            # a rigid seat on a macro is not a seat (G0 geometry: station cells intersect physical macros): try the next fraction
    STRIP_SEATS[0] += 1
    return new


SF.group_at = group_at
_off = SF.off_macro


def off_macro(boxes, xy, gap=2.0):
    """a station that has to be pushed more than MAX_PUSH_UM out of a macro box is not at the even spacing asked for (hops 480 / 648 um stayed
    after +16 stations at kv3_pv_v3e ft5): refuse it so ft_hop_fix tries the next fraction of the hop."""
    r = _off(boxes, xy, gap)
    if r is None or abs(r[0] - xy[0]) + abs(r[1] - xy[1]) > MAX_PUSH_UM:
        return None
    return r


MAX_PUSH_UM = 40.0
SF.off_macro = off_macro
HF.FRACTIONS = tuple(sorted({round(x / 20.0, 2) for x in range(1, 20)}, key=lambda f: abs(f - 0.5)))
_ins, _app = HF.insert_station, HF.append_station


def _explicit0(s):
    bs = s.get("bit_sites_um")
    return bool(bs) and len(bs) == int(s["stations"])          # explicit_stage0 form: one group per station


def insert_station(t, s, j):
    if not s.get("bit_sites_um") and int(s["stations"]) <= 1:
        return False
    e0 = _explicit0(s); regs0 = [list(r) for r in s["regs_um"]]; bs0 = [list(map(list, g)) for g in s.get("bit_sites_um") or []]
    ok = _ins(t, s, j)
    if ok and e0 and len(s["bit_sites_um"]) == len(bs0):
        mid = s["regs_um"][j + 1]; ref = regs0[j + 1]
        s["bit_sites_um"].insert(j + 1, [[round(x + mid[0] - ref[0], 6), round(y + mid[1] - ref[1], 6)] for x, y in bs0[j + 1]])
    return ok


def synth_group(s, centre):
    """a slot of ONE station has no per-bit seats to copy.  Rule (KV-REFLOW 12-11): the new station's group is a rigid block of `width`
    cells laid out 32 per row (pitch cell width + 0.108 um, row pitch cell height) centred on the inserted station, inside the
    growth strip, which has no legal-site map yet; the type rebuild re-seats it."""
    cw, ch = s.get("bit_site_cell_um", [1.404, 0.27]); n = int(s.get("width", 1)) + 1; cols = 32
    rows = -(-n // cols); x0 = centre[0] - cols * (cw + 0.108) / 2; y0 = centre[1] - rows * ch / 2
    return [[round(x0 + (i % cols) * (cw + 0.108), 6), round(y0 + (i // cols) * ch, 6)] for i in range(n)]


def append_station(t, s, out_pt):
    if not s.get("bit_sites_um") and int(s["stations"]) <= 1:
        ok = _app(t, s, out_pt)
        if ok and int(s["stations"]) == 2 and not s.get("bit_sites_um"):
            s["bit_sites_um"] = [synth_group(s, s["regs_um"][-1])]
            STRIP_SEATS[0] += 1
        return ok
    e0 = _explicit0(s); last = list(s["regs_um"][-1]); bs0 = [list(map(list, g)) for g in s.get("bit_sites_um") or []]
    ok = _app(t, s, out_pt)
    if ok and e0 and len(s["bit_sites_um"]) == len(bs0):
        mid = s["regs_um"][-1]
        s["bit_sites_um"].append([[round(x + mid[0] - last[0], 6), round(y + mid[1] - last[1], 6)] for x, y in bs0[-1]])
    return ok


HF.insert_station, HF.append_station = insert_station, append_station
args = list(sys.argv[1:])
# ft_hop_fix defaults (limit 300 = the generator hop, max-add 8) restore every slot whose hops sit between 300 and 405 um after the first
# insertions and leave the >405 um hops it started with (S81 chains c/m/i: t52 ft4/ft5, slice_station__t44 ft3 "+8 stations leave hops
# [305..312]").  The die check is 405 um: default to it, and to +16 stations, unless the caller says otherwise.
if "--limit" not in args:
    args += ["--limit", "405"]
if "--max-add" not in args:
    args += ["--max-add", "16"]
rc = HF.main(args)
print("hopfix_kv: bit groups seated rigidly (no legal site map in a growth strip):", STRIP_SEATS[0])
sys.exit(rc)

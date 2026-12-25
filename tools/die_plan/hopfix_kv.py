#!/usr/bin/env python3
"""hopfix_kv.py PLAN OUT LEDGER [ft_hop_fix args]: ft_hop_fix.py (rt tools) with one KV-REFLOW change.

ft_hop_fix.insert_station / append_station seat the inserted station's per-bit group with ft_seam_fix.group_at, which needs a legal free
site within 20 um of every bit.  Inside a growth strip (the empty band die_frame_stretch opened in a grown type: no floorplan, no site
map yet) there is no such site, so every slot whose long hop crosses the strip failed with 'no legal site' or restored after +16 stations.
Here, when group_at finds no legal sites, the group is moved rigidly by the same delta (the type is rebuilt at the new outline and its
stations re-seated from the kit; the plan records the geometry the die checks need).  The slot note says so.

S81-HOPS-RESET 12-11 (G0 hops 4 on the S81 die plan q3, three causes the stock tool left alone):
  (1) S0 RE-SITE.  The kit puts station 0 of an ft slot at its in window on the in face (face_flops.tcl; G0 ft_s0_window), so regs_um[0] is the
      plan point of that face flop.  A die-frame stretch shifts the whole station column by the growth strip (+216 um) while the window pins
      stay, so the hop lane source / seam -> S0 grew by the strip (t8 ft10 x_W5_in 492 um) or S0 sat 130 um inside the face (svc rs t1 ft0
      x_W0_in 585 um: 204 um seam + 380 um to S0).  ft_hop_fix refuses hops that END at S0 ("the far side owns it") and the far side (an
      analytic slot) cannot shorten a seam that is the S0 offset.  resite_s0 puts regs_um[0] back on the in face at the window midpoint
      (the pin the lane lands on) for every slot owning such a hop; the S0 -> S1 hop that grows is then the ordinary in-slot hop (station
      inserted, latency priced by ft_hop_fix).  Only slots without a bit group for S0 (len(bit_sites_um) != stations) are touched.
  (2) LENS SEARCH.  insert_station tries the straight line between the two stations at fractions only; in a macro-dense leaf (t10 ft7,
      x_W5_out 551 um) every straight point is on a macro or its rigid bit group overlaps one.  When the straight fractions fail, the
      station goes to the best free point of the Manhattan lens (both hops <= the limit), grid LENS_STEP_UM, tried in order of the larger hop.
"""
import json, os, sys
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


_off = SF.off_macro


def off_macro(boxes, xy, gap=2.0):
    """a station that has to be pushed more than MAX_PUSH_UM out of a macro box is not at the even spacing asked for (hops 480 / 648 um stayed
    after +16 stations at kv3_pv_v3e ft5): refuse it so ft_hop_fix tries the next fraction of the hop."""
    r = _off(boxes, xy, gap)
    if r is None or abs(r[0] - xy[0]) + abs(r[1] - xy[1]) > MAX_PUSH_UM:
        return None
    return r


MAX_PUSH_UM = 40.0
_ins, _app = HF.insert_station, HF.append_station


def _explicit0(s):
    bs = s.get("bit_sites_um")
    return bool(bs) and len(bs) == int(s["stations"])          # explicit_stage0 form: one group per station


LIMIT_UM = [405.0]        # set by main() from --limit; the lens search keeps both hops of an inserted station within it
LENS_STEP_UM = 12.0
LENS_TRIES = 60
LENS_SEATS = [0]


def _lens_points(a, b, lim, size):
    """grid points c with |a-c|_1 <= lim and |c-b|_1 <= lim inside the outline, best (smaller larger hop) first."""
    import numpy as _np
    w, h = size
    x0, x1 = max(0.0, min(a[0], b[0]) - lim), min(w, max(a[0], b[0]) + lim)
    y0, y1 = max(0.0, min(a[1], b[1]) - lim), min(h, max(a[1], b[1]) + lim)
    xs = _np.arange(x0, x1 + 1e-9, LENS_STEP_UM); ys = _np.arange(y0, y1 + 1e-9, LENS_STEP_UM)
    out = []
    for x in xs:
        for y in ys:
            d1 = abs(x - a[0]) + abs(y - a[1]); d2 = abs(x - b[0]) + abs(y - b[1])
            if d1 <= lim and d2 <= lim:
                out.append((max(d1, d2), d1 + d2, float(x), float(y)))
    out.sort()
    return out


def _split_hops(s, j):
    """larger of the two hops around the station just inserted at regs[j+1]."""
    r = s["regs_um"]
    d = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])  # noqa: E731
    return max(d(r[j], r[j + 1]), d(r[j + 1], r[j + 2]) if j + 2 < len(r) else 0.0)


def _insert_lens(t, s, j):
    """insert a station between regs[j] and regs[j+1] at the best free lens point (bit group: the neighbour's, moved there)."""
    regs = s["regs_um"]
    a, b = list(map(float, regs[j])), list(map(float, regs[j + 1]))
    has_sites = bool(s.get("bit_sites_um")) and len(s["bit_sites_um"]) == int(s["stations"]) - 1
    boxes = SF.macro_boxes(t)
    tried = 0
    for _, _, x, y in _lens_points(a, b, LIMIT_UM[0] - 1.0, t["outline_um"]):
        if any(bx[0] < x < bx[2] and bx[1] < y < bx[3] for bx in boxes):
            continue
        tried += 1
        if tried > LENS_TRIES:
            return False
        if has_sites:
            ref = s["bit_sites_um"][j] if j < len(s["bit_sites_um"]) else s["bit_sites_um"][-1]
            g = SF.group_at(t, s, None, np.array([x, y]) - np.array(regs[j + 1], float), base=ref)
            if g is None:
                continue
            s["bit_sites_um"].insert(j, g)
        regs.insert(j + 1, [round(x, 4), round(y, 4)])
        s["stations"] = int(s["stations"]) + 1
        LENS_SEATS[0] += 1
        return True
    return False


def insert_station(t, s, j):
    if not s.get("bit_sites_um") and int(s["stations"]) <= 1:
        return False
    e0 = _explicit0(s); regs0 = [list(r) for r in s["regs_um"]]; bs0 = [list(map(list, g)) for g in s.get("bit_sites_um") or []]
    snap = (json.dumps(s["regs_um"]), json.dumps(s.get("bit_sites_um")), int(s["stations"]))
    ok = _ins(t, s, j)
    if not e0 and (not ok or _split_hops(s, j) > LIMIT_UM[0] - 1.0):
        # the straight-line seat failed, or it was found only far from the middle and leaves a hop over the limit (t10 ft7: .2 of 551 um
        # -> 110 + 441, then two more stations): undo it and take the best free lens point; no lens point -> keep what the stock seat did
        keep = (json.dumps(s["regs_um"]), json.dumps(s.get("bit_sites_um")), int(s["stations"]))
        s["regs_um"][:] = json.loads(snap[0])
        if snap[1] != "null":
            s["bit_sites_um"][:] = json.loads(snap[1])
        s["stations"] = snap[2]
        if _insert_lens(t, s, j):
            ok = True
        else:
            s["regs_um"][:] = json.loads(keep[0])
            if keep[1] != "null":
                s["bit_sites_um"][:] = json.loads(keep[1])
            s["stations"] = keep[2]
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


S0_RESITES = []


def s0_face_point(t, s):
    """plan point of the kit's face flop of station 0: the in face at the midpoint of in_window_um (None when not derivable)."""
    win, face = s.get("in_window_um"), s.get("in_face")
    if not win or face not in ("N", "S", "E", "W") or not t.get("outline_um"):
        return None
    w, h = map(float, t["outline_um"]); m = (float(win[0]) + float(win[1])) / 2.0
    return {"S": [m, 0.0], "N": [m, h], "W": [0.0, m], "E": [w, m]}[face]


def s0_owners(P, found, lim):
    """{(type, slot)} whose station 0 ENDS a hop over lim: lane source / in pin -> S0, or last station of the previous slot -> S0."""
    out = set()
    for lid in sorted({x[0] for x in found}):
        try:
            hops = SF.lane_hops(P, lid); lab = SF.lane_labels(P, lid)
        except Exception:
            continue
        if len(hops) != len(lab) - 1:
            continue
        for i, h in enumerate(hops):
            b = lab[i + 1]
            if h > lim + 1e-6 and len(b) == 3 and b[2] == 0:
                out.add((P.parts[b[0]]["type"], b[1]))
    return sorted(out)


def worst_into_s0(P, tn, sn):
    lids = SF.slot_lanes(P, tn, sn)
    th = HF.touching_hops(P, lids, tn, sn)
    return max((h for h, lid, i, ja, jb in th if jb == 0), default=0.0)


def resite_s0(P, raw, found, lim):
    """station 0 of every slot that ends an over-limit hop goes back to the in face (window midpoint); kept only when the worst hop into
    S0 gets shorter.  Returns the number of slots changed (ledger rows in S0_RESITES)."""
    n = 0
    for tn, sn in s0_owners(P, found, lim):
        t = raw["partition_types"][tn]
        s = next(x for x in t["ft_slots"] if x["name"] == sn)
        regs = s.get("regs_um")
        pt = s0_face_point(t, s)
        bs = s.get("bit_sites_um")
        if not regs or pt is None or (bs and len(bs) == int(s["stations"])):
            continue
        before = worst_into_s0(P, tn, sn); old = list(regs[0])
        if abs(old[0] - pt[0]) + abs(old[1] - pt[1]) < 1e-6:
            continue
        regs[0] = [round(pt[0], 4), round(pt[1], 4)]
        after = worst_into_s0(P, tn, sn)
        if after >= before - 1e-6:
            regs[0] = old
            continue
        s["note"] = (s.get("note", "") + " | S81-HOPS-RESET 12-11: regs_um[0] %s -> %s (kit face flop at the in window midpoint; hop into S0 %.1f -> %.1f um)"
                     % (old, regs[0], before, after)).strip(" |")
        S0_RESITES.append(dict(type=tn, slot=sn, old=old, new=regs[0], hop_before=round(before, 1), hop_after=round(after, 1)))
        n += 1
        print("s0_resite", tn, sn, old, "->", regs[0], "hop into S0 %.1f -> %.1f" % (before, after), flush=True)
    return n


_run_pass = HF.run_pass


def run_pass(P, raw, found, a, led, npass):
    """stock pass first (a seam hop the previous slot's last station can take costs no station); station 0 is re-sited only for the hops
    over the limit that remain, then those slots get the stock pass again (the S0 -> S1 hop that grew is an ordinary in-slot hop)."""
    n = _run_pass(P, raw, found, a, led, npass)
    if os.environ.get("HOPFIX_NO_S0_RESITE"):
        return n
    lids = sorted({x[0] for x in found})
    rest = HF.long_hops(P, a.report, None, lids)
    n0 = resite_s0(P, raw, rest, a.limit)
    if n0:
        led["s0_resite"] = list(S0_RESITES)
        n += n0 + _run_pass(P, raw, HF.long_hops(P, a.report, None, lids), a, led, npass)
    return n




def install():
    """patch ft_hop_fix / ft_seam_fix with the KV wrappers (main() only: importing this module for its tests changes nothing)."""
    SF.group_at = group_at
    SF.off_macro = off_macro
    HF.FRACTIONS = tuple(sorted({round(x / 20.0, 2) for x in range(1, 20)}, key=lambda f: abs(f - 0.5)))
    HF.insert_station, HF.append_station = insert_station, append_station
    HF.run_pass = run_pass


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    # ft_hop_fix defaults (limit 300 = the generator hop, max-add 8) restore every slot whose hops sit between 300 and 405 um after the first
    # insertions and leave the >405 um hops it started with (S81 chains c/m/i: t52 ft4/ft5, slice_station__t44 ft3 "+8 stations leave hops
    # [305..312]").  The die check is 405 um: default to it, and to +16 stations, unless the caller says otherwise.
    if "--limit" not in args:
        args += ["--limit", "405"]
    if "--max-add" not in args:
        args += ["--max-add", "16"]
    LIMIT_UM[0] = float(args[args.index("--limit") + 1])
    install()
    rc = HF.main(args)
    print("hopfix_kv: bit groups seated rigidly (no legal site map in a growth strip):", STRIP_SEATS[0],
          "; S0 re-sited:", len(S0_RESITES), "; lens-point stations:", LENS_SEATS[0])
    return rc


if __name__ == "__main__":
    sys.exit(main())

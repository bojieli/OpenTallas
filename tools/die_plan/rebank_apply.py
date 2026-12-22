#!/usr/bin/env python3
"""REBANK APPLY (SEAM-HOP-1, S81-SVC-PLAN 12-21): consume rebank_proposal.py's OUT.json and re-site the WHOLE exact bit bank
of a slot at the proposed station centres (regs_um), on legal clear row sites, then re-derive the latency rows.

    rebank_apply.py PLAN[.gz] PROPOSAL.json OUT LEDGER [TYPE:SLOT ...]       (no TYPE:SLOT = every slot of the proposal)

A LEGALISER, not a placer.  For every proposed slot (an exact bank: bit_sites_um with stations-1 stages, a plain non-landed,
non-full-stage slot) the current bank is the template: stage j takes the template of stage min(j, k_old-1), translated rigidly
so its centroid sits on the proposed regs_um[j].  Each bit then takes the nearest free row site to its translated position
(RowAllocator, the obstacle model of ft_nudge / ft_reach_fix / ft_add_station: placed macros + 1.08 um keep-off + clock-buffer
halos, every site of every OTHER slot reserved).  A stage is atomic: all bits fit within BIT_RADIUS_UM of the template shape,
with every bit's hop <= reach - SITE_MARGIN_UM, or the stage centre slides (step SLIDE_STEP_UM, <= --max-slide) to the nearest
centre where they do, or the slot is BLOCKED.  Any BLOCKED slot makes the whole run BLOCKED: exit 3, no OUT, no LEDGER (the
ledger is printed on stdout) -- never a half-applied plan.

Writes ONLY ft_slots[slot] (regs_um, bit_sites_um, stations, note) and the latency rows of the lanes whose station count
changes (re-derived with gen.latency_table before/after, the delta added to the plan's rows exactly as path_respace does).
Pins, windows, outlines, cores, orders, ports and every other slot stay byte-identical: apply() verifies it with a structural diff
before returning.  The plan-level `note` gets the PLAN-PROV stamp in main() only (a run that changes nothing writes no stamp, so
applying the same proposal twice gives the same bytes).

Exit codes: 0 applied (or already applied, nothing to do), 3 BLOCKED (no clear sites / hop), 4 REFUSED (the proposal does not
fit the plan: not an exact bank, stale station count, proposal hop > reach, unknown slot, replica disagreement).

Gates after it (not here): check.py station-cell geometry, hops <= 405, station counts vs latency rows, path_respace re-run,
plan_gate_pre, strict bind.
"""
import copy
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))
import schema as S  # noqa: E402
import check as C  # noqa: E402
import path_respace as PR  # noqa: E402
from die_hop_scan import pin_table, station_site, input_site, md, explicit_full  # noqa: E402
from placement_obstacles import placement_boxes  # noqa: E402
from tools.die_trial.legal_sites import RowAllocator  # noqa: E402
from ft_nudge import KEEPOFF, CELL_DEFAULT, MAX_SLIDE, clock_points, near_clock, rect_hits  # noqa: E402
from cbc_rules import SITE_MARGIN_UM  # noqa: E402

EXIT_OK, EXIT_BLOCKED, EXIT_REFUSED = 0, 3, 4
BIT_RADIUS_UM = 10.0        # a bit may leave its rigidly translated template position by at most this (Manhattan)
SLIDE_STEP_UM = 8.0         # candidate stage centres: nudge_explicit's step
CENTRE_TOL_UM = 4.0         # an already-applied stage centroid may differ from its proposed centre by this + the slide bound


class Refused(Exception):
    pass


def _cells(slot):
    return slot.get("bit_site_cell_um") or CELL_DEFAULT


def _centroid(stage, cw, ch):
    a = np.array(stage, dtype=float) + [cw / 2, ch / 2]
    return a.mean(axis=0), a - a.mean(axis=0)


def _obstacles(t):
    """(macro boxes by name, blocked boxes for the allocator, clock points): the ft_add_station obstacle model."""
    macro = placement_boxes(t)
    boxes = [(a - KEEPOFF, b - KEEPOFF, c + KEEPOFF, d + KEEPOFF) for a, b, c, d in macro.values()]
    cpts = clock_points(t)
    hh = C.CLOCK_BUF_HALO_UM + 0.01
    cw0, ch0 = CELL_DEFAULT
    boxes += [(q[0] - hh - cw0, q[1] - hh - ch0, q[0] + hh, q[1] + hh) for q in cpts]
    return macro, boxes, cpts


def _allocator(t, boxes, skip):
    w, h = t["outline_um"]
    alloc = RowAllocator((4.32, 4.32, w - 4.32, h - 4.32), blocked=boxes, cell_size=CELL_DEFAULT,
                         column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
    for s in t["ft_slots"]:
        if s["name"] in skip:
            continue
        cw_, ch_ = _cells(s)
        for st in s.get("bit_sites_um") or []:
            for x, y in st:
                alloc.reserve_rectangle((x, y, x + cw_, y + ch_))
    return alloc


def _chain(slot, bit, ap, bp):
    """per-bit station chain S0..S(k-1) then the out-face inset, the die_hop_scan model."""
    k = int(slot["stations"])
    return [station_site(slot, j, bit, ap, bp) for j in range(k)] + [input_site(bp)]


def _bit_pins(pins, sn):
    pi, po = pins[sn + "_i"], pins[sn + "_o"]
    return pi, po, sorted(set(pi) | set(po))


def _worst_hop(slot, pins):
    pi, po, bits = _bit_pins(pins, slot["name"])
    worst = 0.0
    for b in bits:
        ap = pi.get(b) or po[b]
        bp = po.get(b) or ap
        ch = _chain(slot, b, ap, bp)
        worst = max(worst, max(md(p, q) for p, q in zip(ch, ch[1:])))
    return worst


def verify_slot(t, slot, pins, limit, macro_boxes, cpts):
    """independent re-check of a finished bank: -> list of problems (empty = legal)."""
    bad = []
    w, h = t["outline_um"]
    cw, ch = _cells(slot)
    mb = list(macro_boxes.values())
    for j, st in enumerate(slot.get("bit_sites_um") or []):
        for bi, (x, y) in enumerate(st):
            if x < 0 or y < 0 or x + cw > w or y + ch > h:
                bad.append(f"stage {j + 1} bit {bi} off the outline")
            elif rect_hits((x, y, x + cw, y + ch), mb):
                bad.append(f"stage {j + 1} bit {bi} on a macro")
            elif near_clock(x, y, (cw, ch), cpts):
                bad.append(f"stage {j + 1} bit {bi} in a clock buffer halo")
    seen = {}
    for s in t["ft_slots"]:
        cw_, ch_ = _cells(s)
        for j, st in enumerate(s.get("bit_sites_um") or []):
            for bi, (x, y) in enumerate(st):
                seen.setdefault((int(x // 2.0), int(y // 0.27)), []).append((s["name"], j, bi, x, y, cw_, ch_))
    own = [(j, bi, x, y) for j, st in enumerate(slot.get("bit_sites_um") or []) for bi, (x, y) in enumerate(st)]
    for j, bi, x, y in own:
        kx, ky = int(x // 2.0), int(y // 0.27)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for sn, j2, bi2, x2, y2, cw2, ch2 in seen.get((kx + dx, ky + dy), []):
                    if sn == slot["name"] and (j2, bi2) == (j, bi):
                        continue
                    if min(x + cw, x2 + cw2) - max(x, x2) > 1e-6 and min(y + ch, y2 + ch2) - max(y, y2) > 1e-6:
                        bad.append(f"stage {j + 1} bit {bi} overlaps {sn} stage {j2 + 1} bit {bi2}")
    if not bad:
        hop = _worst_hop(slot, pins)
        if hop > limit + 1e-6:
            bad.append(f"worst hop {hop:.1f} um > {limit:.1f}")
    return bad


def _candidates(max_slide):
    n = int(max_slide // SLIDE_STEP_UM)
    c = [(dx * SLIDE_STEP_UM, dy * SLIDE_STEP_UM) for dx in range(-n, n + 1) for dy in range(-n, n + 1)
         if (abs(dx) + abs(dy)) * SLIDE_STEP_UM <= max_slide + 1e-9]
    return sorted(c, key=lambda d: (abs(d[0]) + abs(d[1]), d))


def _place_stage(alloc, offs, centre, cw, ch, prev_sites, out_sites, limit):
    """all bits of one stage on free row sites near centre + offs, hops to prev (and out) <= limit; -> LL list or None.
    The allocator state is restored on failure."""
    saved = alloc.used.copy()
    ll = []
    for bi, o in enumerate(offs):
        try:
            p, _ = alloc.allocate(centre + o, 1, max_radius_um=BIT_RADIUS_UM)
        except ValueError:
            alloc.used = saved
            return None
        q = p[0]
        if md(prev_sites[bi], q) > limit or (out_sites is not None and md(q, out_sites[bi]) > limit):
            alloc.used = saved
            return None
        ll.append([round(float(q[0] - cw / 2), 6), round(float(q[1] - ch / 2), 6)])
    return ll


def _rebank_slot(P, raw, tn, slot, prop, max_slide):
    """re-site one slot in place (raw); -> ledger dict, status in ok / already_applied / blocked.  Raises Refused."""
    sn = slot["name"]
    t = raw["partition_types"][tn]
    regs = [list(map(float, r)) for r in prop["regs_um"]]
    k_new, k_old = len(regs), int(slot.get("stations", 1))
    bank = slot.get("bit_sites_um") or []
    pins = pin_table(P, tn)
    if sn + "_i" not in pins or sn + "_o" not in pins:
        raise Refused(f"{tn}:{sn} has no pin table")
    pi, po, bits = _bit_pins(pins, sn)
    macro, boxes, cpts = _obstacles(t)
    limit = P.reach - SITE_MARGIN_UM
    cw, ch = _cells(slot)
    # the proposal's own centre chain must be a legal chain: S0 / out at the face insets (pin means), hops <= reach
    ins = lambda p: input_site(p)
    A = np.mean([ins(pi.get(b) or po[b]) for b in bits], axis=0)
    B = np.mean([ins(po.get(b) or pi[b]) for b in bits], axis=0)
    chain = [A] + [np.array(r[:2]) for r in regs[1:]] + [B]
    worst_c = max(md(p, q) for p, q in zip(chain, chain[1:]))
    if worst_c > P.reach + 1e-6:
        raise Refused(f"{tn}:{sn} proposal centre chain has a {worst_c:.1f} um hop > reach {P.reach:.0f}")
    if k_new < 2:
        raise Refused(f"{tn}:{sn} proposal has {k_new} stations (an exact bank needs >= 2)")
    if prop["stations_after"] != k_new:
        raise Refused(f"{tn}:{sn} proposal stations_after {prop['stations_after']} != len(regs_um) {k_new}")
    if len(bank) != k_old - 1:
        raise Refused(f"{tn}:{sn} bank has {len(bank)} stages for {k_old} stations")
    if any(len(st) != len(bits) for st in bank):
        raise Refused(f"{tn}:{sn} bank stage width != the slot's {len(bits)} pin bits")
    prog = dict(type=tn, slot=sn, stations=[k_old, k_new], bits=len(bits))
    if k_old == k_new:
        # already applied: the bank is legal and every stage sits on its proposed centre.  A count that is already the
        # proposal's after a count-changing proposal may have slid by <= max_slide, so that case gets the slide bound.
        tol = CENTRE_TOL_UM if prop["stations_before"] == k_new else max_slide + CENTRE_TOL_UM
        far = [j for j in range(1, k_new) if md(_centroid(bank[j - 1], cw, ch)[0], regs[j]) > tol]
        bad = verify_slot(t, slot, pins, limit, macro, cpts)
        if not bad and not far:
            return dict(prog, status="already_applied")
        if prop["stations_before"] != k_new:
            raise Refused(f"{tn}:{sn} already has {k_old} stations but its bank is not the proposal's "
                          f"({(bad or [f'stage centres {far} away from regs_um'])[0]})")
    elif k_old != prop["stations_before"]:
        raise Refused(f"{tn}:{sn} proposal was made for {prop['stations_before']} stations, the plan has {k_old}")
    alloc = _allocator(t, boxes, {sn})
    new_bank, new_regs, slides = [], [regs[0]], []
    prev = [np.array(input_site(pi.get(b) or po[b])) for b in bits]
    outs = [np.array(input_site(po.get(b) or pi[b])) for b in bits]
    cands = _candidates(max_slide)
    for j in range(1, k_new):
        tmpl = bank[min(j, k_old - 1) - 1]
        _c, offs = _centroid(tmpl, cw, ch)
        target = np.array(regs[j][:2])
        last = j == k_new - 1
        got = None
        pc = np.mean(prev, axis=0)
        for dx, dy in cands:
            ctr = target + [dx, dy]
            if md(ctr, pc) > P.reach + 1e-6 or (last and md(ctr, B) > P.reach + 1e-6):
                continue
            w_, h_ = t["outline_um"]
            if ctr[0] + offs[:, 0].min() - cw / 2 < 0 or ctr[1] + offs[:, 1].min() - ch / 2 < 0 \
                    or ctr[0] + offs[:, 0].max() + cw / 2 > w_ or ctr[1] + offs[:, 1].max() + ch / 2 > h_:
                continue
            ll = _place_stage(alloc, offs, ctr, cw, ch, prev, outs if last else None, limit)
            if ll is not None:
                got = (ll, abs(dx) + abs(dy))
                break
        if got is None:
            bb = (target[0] + offs[:, 0].min() - cw / 2, target[1] + offs[:, 1].min() - ch / 2,
                  target[0] + offs[:, 0].max() + cw / 2, target[1] + offs[:, 1].max() + ch / 2)
            names = sorted(n for n, (a, b, c, d) in macro.items()
                           if a - KEEPOFF < bb[2] and c + KEEPOFF > bb[0] and b - KEEPOFF < bb[3] and d + KEEPOFF > bb[1])
            near = sorted(n for n, (a, b, c, d) in macro.items()
                          if a - KEEPOFF - max_slide < bb[2] and c + KEEPOFF + max_slide > bb[0]
                          and b - KEEPOFF - max_slide < bb[3] and d + KEEPOFF + max_slide > bb[1])
            return dict(prog, status="blocked", stage=j, target_um=[round(float(v), 3) for v in target],
                        max_slide_um=max_slide, blocking_macros=names, macros_within_slide=near,
                        why=f"no whole-bank site set for stage {j} within {max_slide:g} um of regs_um[{j}] "
                            f"(<= {BIT_RADIUS_UM:g} um per bit, hops <= {limit:g} um)")
        ll, sl = got
        new_bank.append(ll)
        slides.append(sl)
        prev = [np.array([x + cw / 2, y + ch / 2]) for x, y in ll]
        c_act = np.array(ll, dtype=float).mean(axis=0) + [cw / 2, ch / 2]
        new_regs.append(regs[j] if sl == 0 else [round(float(c_act[0]), 4), round(float(c_act[1]), 4)])
        for x, y in ll:
            alloc.reserve_rectangle((x, y, x + cw, y + ch))
    slot["bit_sites_um"] = new_bank
    slot["regs_um"] = new_regs
    slot["stations"] = k_new
    slot["note"] = (slot.get("note", "") + " | SEAM-HOP-1 rebank_apply: whole bank re-sited, stations "
                    f"{k_old}->{k_new}").strip(" |")
    bad = verify_slot(t, slot, pins, limit, macro, cpts)
    if bad:
        return dict(prog, status="blocked", why="re-verification of the new bank failed: " + "; ".join(bad[:3]),
                    blocking_macros=[], macros_within_slide=[])
    return dict(prog, status="ok", slide_um=slides, worst_hop_um=round(_worst_hop(slot, pins), 1))


def _changed(a, b, path=()):
    """structural diff: list of the shallowest paths where a and b differ."""
    if type(a) is not type(b):
        return [path]
    if isinstance(a, dict):
        out = []
        for k in set(a) | set(b):
            if k not in a or k not in b:
                out.append(path + (k,))
            else:
                out += _changed(a[k], b[k], path + (k,))
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [path]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += _changed(x, y, path + (i,))
        return out
    return [] if a == b else [path]


def _check_scope(raw, raw2, slots, lanes):
    """only ft_slots[slot] of the named slots and the named latency rows may differ (any note is main()'s stamp)."""
    allowed = {("partition_types", tn, "ft_slots", i) for tn, sn in slots
               for i, s in enumerate(raw["partition_types"][tn]["ft_slots"]) if s["name"] == sn}
    allowed |= {("latency", "lanes", lid) for lid in lanes}
    for p in _changed(raw, raw2):
        if not any(p[:len(a)] == a for a in allowed):
            raise AssertionError(f"rebank_apply changed {'/'.join(map(str, p))} outside the named slots and latency rows")


def read_proposal(prop):
    """rebank_proposal.py OUT.json -> {(type, slot): row}; replicas that disagree are refused."""
    rows = prop["lanes"]
    rows = list(rows.values()) if isinstance(rows, dict) else rows
    out = {}
    for r in rows:
        for s in r.get("slots", []) if isinstance(r, dict) else []:
            part, _, sn = s["slot"].rpartition(".")
            key = (s["type"], sn)
            row = dict(s, part=part)
            if key in out and out[key]["regs_um"] != row["regs_um"]:
                raise Refused(f"{key[0]}:{key[1]} proposed twice with different regs_um (lane {r.get('lane')})")
            out.setdefault(key, row)
    return out


def apply(raw, prop, only=None, max_slide=MAX_SLIDE):
    """-> (status, raw2, ledger).  status 'ok' | 'blocked' | 'refused'; raw2 is None unless ok.  raw is never modified."""
    try:
        want = read_proposal(prop)
        if only:
            miss = sorted(set(only) - set(want))
            if miss:
                raise Refused(f"TYPE:SLOT not in the proposal: {miss}")
            want = {k: v for k, v in want.items() if k in only}
        if not want:
            raise Refused("the proposal names no slot to re-bank")
        P = S.Plan(raw)
        raw2 = copy.deepcopy(raw)
        ledger = []
        for (tn, sn), row in sorted(want.items()):
            if tn not in raw2["partition_types"]:
                raise Refused(f"{tn}:{sn} unknown type")
            if row["part"] not in P.parts or P.parts[row["part"]]["type"] != tn:
                raise Refused(f"{tn}:{sn} part {row['part']!r} is not an instance of {tn}")
            slot = next((s for s in raw2["partition_types"][tn].get("ft_slots") or [] if s["name"] == sn), None)
            if slot is None:
                raise Refused(f"{tn}:{sn} no such ft slot")
            from ft_full_stage import load as _full
            if not row.get("exact_bank") or not slot.get("bit_sites_um") or not slot.get("bit_site_cell_um"):
                raise Refused(f"{tn}:{sn} is not an exact bit bank (proposal exact_bank={row.get('exact_bank')}, "
                              f"plan bit_sites_um {'present' if slot.get('bit_sites_um') else 'absent'}): nothing to re-site")
            if explicit_full(slot) or slot.get("explicit_stage0") or sn in _full(P, tn):
                raise Refused(f"{tn}:{sn} is an explicit-stage0 / full-stage slot: its bank is not the plain stations-1 shape")
            ledger.append(_rebank_slot(P, raw2, tn, slot, row, max_slide))
        if any(r["status"] == "blocked" for r in ledger):
            return "blocked", None, ledger
        import gen
        P2 = S.Plan(raw2)
        t0, t1 = gen.latency_table(P), gen.latency_table(P2)
        lat0 = raw.get("latency", {}).get("lanes", {})
        newlat = {}
        for lid, new in t1.items():
            if t0[lid] == new:
                continue
            if lid not in lat0:
                raise Refused(f"lane {lid}: its station count changes but the plan has no latency row for it")
            row = dict(lat0[lid])
            for k, v in new.items():
                if t0[lid].get(k) != v:
                    row[k] = (row.get(k, 0) + v - t0[lid].get(k, 0)) if isinstance(v, (int, float)) \
                        and not isinstance(v, bool) else v
            newlat[lid] = row
            ledger.append(dict(lane=lid, latency=row, old=lat0[lid]))
        if newlat:
            raw2["latency"] = dict(raw2["latency"], lanes={**lat0, **newlat})
        _check_scope(raw, raw2, list(want), list(newlat))
        return "ok", raw2, ledger
    except Refused as e:
        return "refused", None, [dict(status="refused", why=str(e))]


def main(argv=None):
    a = sys.argv[1:] if argv is None else list(argv)
    if len(a) < 4:
        print(__doc__)
        return 2
    plan, prop_f, out, ledger_f = a[:4]
    only = {tuple(x.split(":", 1)) for x in a[4:]} or None
    text = Path(plan).read_text() if not str(plan).endswith(".gz") else None
    raw = PR._load(plan)
    prop = json.loads(Path(prop_f).read_text())
    status, raw2, ledger = apply(raw, prop, only)
    print(json.dumps(dict(status=status, ledger=ledger)))
    if status == "blocked":
        return EXIT_BLOCKED
    if status == "refused":
        return EXIT_REFUSED
    if _changed(raw, raw2):
        import plan_prov as PROV
        PROV.stamp(raw2, "SEAM-HOP-1", __file__, plan)
    indent = 1 if text and text.startswith("{\n") else None
    Path(out).write_text(json.dumps(raw2, indent=indent) + "\n")
    Path(ledger_f).write_text(json.dumps(ledger, indent=1) + "\n")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

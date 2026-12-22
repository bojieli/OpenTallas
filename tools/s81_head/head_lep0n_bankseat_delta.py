#!/usr/bin/env python3
"""hd_lep0N plan delta: bank-side register seats tied to the macro sites (HEAD-LEP0N 2026-12-22).

Measured on the routed kit of 12-08 (db c6d3baaca18c / setup salvage 9c649b1d45d5, TT 833 ps): 370..443 failing setup
ends, the two largest groups RX SRAM lane 0 -> g_rxh.g_l[0].u_st (700-884 um) and TX SRAM rg0 bank 0 -> g_rp.odr
(807-824 um).  Cause: the seat table (clock.landing_contract.native_stage_groups) was written against an older macro
arrangement and never followed the macros: a seat named for a bank lay 5..564 um from that bank, and the placer
obeyed the seats.

This tool writes a separate candidate plan; it never edits a plan in place and adopts nothing.

  1. macro sites = the sites the counted kit was built with (ASBUILT_SITES: 21 SRAMs shifted by hand off die clock
     spots after the plan copy was made; here they enter the plan, so the kit is generated, not patched)
     1b. four of those hand sites put a macro on or within the 8.64 um clearance of ten clock taps (one tap lies inside
     an RX bank); the generator refuses that ("explicit tap ... violates outline/halo/tap spacing") and the taps are
     pins, so the MACRO moves: nearest site on the 2.16 um grid that clears every tap, every die clock spot (--spots,
     the list the counted kit was built with), every other macro and every seat that stays
  2. every bank-side group (RX dq / wdata / prevdata, TX wdata, TX read register odr) gets a seat rectangle searched
     beside ITS bank's site; the search refuses an overlap with a macro, another seat or the core edge
  3. the RX head rank u_st of lanes 0 and 3 moves between its banks and its consumers (rid / ml_wd); the control rank
     u_ctl moves between the lanes
  4. arm B only: RXH 1 -> 2 (head_lep_rxhn.py), pre-rank seats in the bank seats, control pre-rank beside u_ctl

Arm A changes no latency.  Arm B adds one cycle on ri / mu_rt / landing write (the RXH provider copy of the die).

AFTER this delta, before the plan is generated: a macro move re-solves the reset tree of the type (measured on this row:
534 of 703 relays move, 6 are added), so the five reset_start_raw_exports rows name relays that no longer exist and
gen phys stops at "START raw reset rst_rl_<n> has no registered wavefront driver".  Re-derive them with the standard tool,
inside the plan's prep bundle:
    head_reset_exports.py fix KIT_PLAN.json CANDIDATE.json CANDIDATE_RX.json ; head_reset_exports.py check CANDIDATE_RX.json
    head_reset_stage_rekey.py KIT_PLAN.json CANDIDATE_RX.json hd_lep0N --out CANDIDATE_RX2.json
(12-22: four export rows keep the same physical relay under a new index, rst_start_raw_4 takes another relay 156 um from
its pin; of the 53 stage / local reset rows 52 keep their physical relay under a new name and one takes a same-depth relay
37.6 um away; pin sites, ports and reset outs do not change).  Without the second step 51 of those 53 names still exist in
the new tree and would bind to a different relay without any error.

  head_lep0n_bankseat_delta.py PLAN.json --arm A|B --out CANDIDATE.json [--receipt R.json]
"""
import argparse, copy, hashlib, json, math, os, re
from pathlib import Path

TYPE = 'hd_lep0N'
OUTLINE = [1071.36, 1667.52]
CORE = [4.32, 4.32, 1067.04, 1663.2]
GX, GY = 0.054, 0.27                       # placement site / row
FLOP_UM2 = 1.08 * 0.27                     # DFFHQNx1_ASAP7_75t
RESERVE_UM2 = 138.1 / 256                  # per cell, what landing_placement.tcl reserved for stage:wdq_bank0 (measured 12-22, 3_3_place_gp.log)
FILL = 0.2                                 # flop area / seat area the search sizes for (the old bank seats: 0.19)
TAP_CLEAR = 8.64                           # schema.type_tap_clear of this type (checked against the plan below)
SPOT_HALO = 2.0                            # die_bays.tcl DIE_BAYS_MACRO_HALO_UM default
MACRO_GAP = 4.32                           # between two macros after a move
SITE_STEP = 2.16                           # the hand shifts of 12-09 are multiples of it
TIE_UM = 12.0                              # a bank-side seat farther than this from its bank is refused
CLEAR = 0.54                               # clearance between seats
MCLEAR = 2.16                              # clearance seat to macro (8 rows; the old seats that were at their bank: 5 um)
NBANK, BANK_BITS, LAST_BITS = 5, 128, 41   # 553-bit words in 128-bit banks

# sites of the counted kit (macro_place.tcl of PLACE-HEAD v8-respot-1210 == the routed db, checked 12-22), block frame um
ASBUILT_SITES = {
    'u_core.u.u_land.g_sram.g_t[0].g_128.u_m': [18.6, 291.948],
    'u_core.u.u_land.g_sram.g_t[1].g_128.u_m': [39.336, 248.748],
    'u_core.u.u_land.g_sram.g_t[2].g_128.u_m': [39.336, 349.98],
    'u_core.u.u_land.g_sram.g_t[3].g_128.u_m': [35.88, 393.18],
    'u_core.u.u_land.g_sram.g_t[4].g_128.u_m': [18.6, 436.38],
    'u_core.u.u_lep.u.g_rx[0].g_sa.g_true_sram.u_rx_mem.g_bank[0].u_m': [604.476, 537.852],
    'u_core.u.u_lep.u.g_rx[0].g_sa.g_true_sram.u_rx_mem.g_bank[2].u_m': [797.292, 544.332],
    'u_core.u.u_lep.u.g_rx[0].g_sa.g_true_sram.u_rx_mem.g_bank[3].u_m': [599.148, 596.172],
    'u_core.u.u_lep.u.g_rx[0].g_sa.g_true_sram.u_rx_mem.g_bank[4].u_m': [698.652, 628.572],
    'u_core.u.u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.g_bank[0].u_m': [160.236, 628.572],
    'u_core.u.u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.g_bank[1].u_m': [255.852, 624.252],
    'u_core.u.u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.g_bank[2].u_m': [308.124, 673.932],
    'u_core.u.u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.g_bank[3].u_m': [325.836, 773.292],
    'u_core.u.u_lep.u.g_rx[1].g_sa.g_true_sram.u_rx_mem.g_bank[4].u_m': [175.356, 719.292],
    'u_core.u.u_lep.u.g_rx[2].g_sa.g_true_sram.u_rx_mem.g_bank[0].u_m': [252.276, 727.932],
    'u_core.u.u_lep.u.g_rx[2].g_sa.g_true_sram.u_rx_mem.g_bank[1].u_m': [156.828, 822.972],
    'u_core.u.u_lep.u.g_rx[3].g_sa.g_true_sram.u_rx_mem.g_bank[1].u_m': [988.38, 542.172],
    'u_core.u.u_lep.u.g_rx[3].g_sa.g_true_sram.u_rx_mem.g_bank[3].u_m': [793.404, 596.172],
    'u_rg0.u_txl.g_tx[0].g_safe_write.u_m.g_bank[0].u_m': [690.732, 725.772],
    'u_rg3.u_txl.g_tx[3].g_safe_write.u_m.g_bank[1].u_m': [442.332, 753.852],
    'u_rg3.u_txl.g_tx[3].g_safe_write.u_m.g_bank[2].u_m': [442.332, 825.132],
}

# The two core clock tap pins as built (counted database 9c649b1d45d5, io.tcl of the 12-08 kit as patched 12-09): the kit plan
# still names the pre-growth sites (499.44, 648.0) / (489.84, 648.0), 450 um from the pairs.  These are PINS of the block:
# with them the generated pin script equals the counted database on all 6,931 signal pins (COORD interface freeze 12-22).
ASBUILT_CORE_TAPS = {'u_rg0.u_pair.clk': [544.352, 1097.504], 'u_rg3.u_pair.clk': [527.008, 518.176]}
RXP = 'u_core.u.u_lep.u.g_rx[%d]'
RX_BANK = RXP + '.g_sa.g_true_sram.u_rx_mem.g_bank[%d].u_m'
TX_BANK = 'u_rg%d.u_txl.g_tx[%d].g_safe_write.u_m.g_bank[%d].u_m'
TX_LANES = (0, 3)
RXH_ST = 'u_core.u.u_lep.u.g_rxh.g_l[%d]'
# consumers of the RX head rank (rid / ml_wd registers), centre of the as-built cells of db 9c649b1d45d5
HEAD_SINK = (230.0, 660.0)
MID_LANES = (0, 3)
# share of the way from the farthest bank to the consumers.  Arm A (one rank): the SRAM leg carries 276 ps clock-to-output, so
# the rank sits half way.  Arm B (pre-rank at the bank): the leg into u_st is register to register, u_st sits nearer the consumers.
MID_FRAC = {'A': 0.5, 'B': 0.65}
# RX head control rank u_ctl: its inputs come from all four lanes (measured: lane 3 nonempty flags 583 um away, -32 ps),
# its outputs have > 400 ps slack.  Seat = between the lane logic, not north of lanes 1 / 2.
CTL_XY = (400.0, 680.0)


class Refused(Exception):
    pass


def need(c, msg):
    if not c:
        raise Refused(msg)


def esc(path):
    # OpenDB keeps the backslashes of mapped generate-array names
    return re.escape(path).replace(r'\[', r'\\\[').replace(r'\]', r'\\\]')


def snap(r):
    return [round(round(r[0] / GX) * GX, 3), round(round(r[1] / GY) * GY, 3), round(round(r[2] / GX) * GX, 3), round(round(r[3] / GY) * GY, 3)]


def gap(a, b):
    return max(a[0] - b[2], b[0] - a[2], 0.0) + max(a[1] - b[3], b[1] - a[3], 0.0)


def hit(a, b, clear=CLEAR):
    return a[0] < b[2] + clear and b[0] < a[2] + clear and a[1] < b[3] + clear and b[1] < a[3] + clear


def inside(r, box=CORE):
    return r[0] >= box[0] and r[1] >= box[1] and r[2] <= box[2] and r[3] <= box[3]


def area_for(flops):
    return flops * FLOP_UM2 / FILL


class Floor:
    """macros + seats already fixed; find() returns the free rectangle nearest to an anchor"""

    def __init__(self, macros, seats):
        self.macros = dict(macros)
        self.seats = dict(seats)             # tag -> rect

    def free(self, r, ignore=()):
        if not inside(r):
            return False
        if any(hit(r, m, MCLEAR) for m in self.macros.values()):
            return False
        return not any(hit(r, s) for k, s in self.seats.items() if k not in ignore)

    def beside(self, bank, flops, tag):
        """strip along one edge of the bank, the nearest free one; slides along the edge and steps away by rows"""
        need_a = area_for(flops)
        w, h = bank[2] - bank[0], bank[3] - bank[1]
        best = None
        for away in [MCLEAR + GY * 2 * k for k in range(0, 40)]:
            cands = []
            sh = math.ceil(need_a / w / GY) * GY
            sw = math.ceil(need_a / h / GX) * GX
            for slide in [GX * 100 * k for k in range(-12, 13)]:
                cands.append([bank[0] + slide, bank[3] + away, bank[2] + slide, bank[3] + away + sh])
                cands.append([bank[0] + slide, bank[1] - away - sh, bank[2] + slide, bank[1] - away])
            for slide in [GY * 20 * k for k in range(-6, 7)]:
                cands.append([bank[2] + away, bank[1] + slide, bank[2] + away + sw, bank[3] + slide])
                cands.append([bank[0] - away - sw, bank[1] + slide, bank[0] - away, bank[3] + slide])
            for c in cands:
                c = snap(c)
                if self.free(c):
                    g = gap(c, bank) + 0.01 * (abs((c[0] + c[2]) - (bank[0] + bank[2])) + abs((c[1] + c[3]) - (bank[1] + bank[3])))
                    if best is None or g < best[0]:
                        best = (g, c)
            if best is not None:
                break
        need(best is not None, f'{tag}: no free seat beside the bank at {bank}')
        need(gap(best[1], bank) <= TIE_UM, f'{tag}: nearest free seat is {gap(best[1], bank):.1f} um from its bank (limit {TIE_UM})')
        self.seats[tag] = best[1]
        return best[1]

    def shift(self, r, keys, reach=120.0):
        """the same rectangle at the nearest free site (step SITE_STEP); keys = the seats it replaces"""
        best = None
        n = int(reach / SITE_STEP)
        for k in range(1, n + 1):
            for i in range(-k, k + 1):
                for j in range(-k, k + 1):
                    if max(abs(i), abs(j)) != k:
                        continue
                    c = snap([r[0] + SITE_STEP * i, r[1] + SITE_STEP * j, r[2] + SITE_STEP * i, r[3] + SITE_STEP * j])
                    if self.free(c, ignore=keys):
                        d = abs(i) + abs(j)
                        if best is None or d < best[0]:
                            best = (d, c)
            if best is not None and best[0] <= k:
                break
        need(best is not None, f'no free site within {reach} um for the kept seat at {r}')
        return best[1]

    def near(self, xy, flops, tag, w=32.4):
        """free w x h rectangle nearest to a point"""
        h = math.ceil(area_for(flops) / w / GY) * GY
        best = None
        for k in range(0, 60):
            ring = [(i, j) for i in range(-k, k + 1) for j in range(-k, k + 1) if max(abs(i), abs(j)) == k]
            for i, j in ring:
                c = snap([xy[0] - w / 2 + 5.4 * i, xy[1] - h / 2 + 5.4 * j, xy[0] + w / 2 + 5.4 * i, xy[1] + h / 2 + 5.4 * j])
                if self.free(c):
                    g = abs((c[0] + c[2]) / 2 - xy[0]) + abs((c[1] + c[3]) / 2 - xy[1])
                    if best is None or g < best[0]:
                        best = (g, c)
            if best is not None:
                break
        need(best is not None, f'{tag}: no free seat near {xy}')
        self.seats[tag] = best[1]
        return best[1]


def read_spots(path):
    rows = [l.split() for l in Path(path).read_text().splitlines() if l.strip()]
    need(rows and rows[0] == ['x0', 'y0', 'x1', 'y1'], f'{path}: spot list header')
    return [[float(v) for v in r] for r in rows[1:]]


def tap_table(t):
    ck = t['clock']
    need(ck.get('tap_mode') == 'explicit', 'clock.tap_mode explicit expected')
    return [(q['name'], float(q['xy'][0]), float(q['xy'][1])) for q in ck['taps'] if q.get('kind') != 'core']


def taps_in(rect, taps, clear=TAP_CLEAR):
    return [n for n, x, y in taps if rect[0] - clear < x < rect[2] + clear and rect[1] - clear < y < rect[3] + clear]


DIE_POINTS = ('tap_um', 'start_capture_um')
DIE_TAP_TOL_UM = 0.5


def die_tap_gate(t, die_row):
    """DIE-TAPS gate: every grid tap of the row within DIE_TAP_TOL_UM of the die plan row, same names, same die points.
    Returns the list of failures (empty = pass)."""
    die = {x['name']: x['xy'] for x in die_row['clock']['taps'] if x.get('kind') != 'core'}
    mine = {x['name']: x['xy'] for x in t['clock']['taps'] if x.get('kind') != 'core'}
    bad = [dict(name=n, why='missing in ' + ('row' if n in die else 'die plan')) for n in sorted(set(die) ^ set(mine))]
    for n in sorted(set(die) & set(mine)):
        d = max(abs(die[n][0] - mine[n][0]), abs(die[n][1] - mine[n][1]))
        if d > DIE_TAP_TOL_UM:
            bad.append(dict(name=n, die=die[n], row=mine[n], off_um=round(d, 3)))
    for k in DIE_POINTS:
        if t['clock'].get(k) != die_row['clock'].get(k):
            bad.append(dict(name=k, die=die_row['clock'].get(k), row=t['clock'].get(k)))
    return bad


def tap_legal_sites(t, taps, spots, kept_seats, rec):
    """move every macro that covers a tap clearance to the nearest legal site; returns nothing, edits hard_cores"""
    def rect_of(h, o=None):
        o = o or h['origin_um']
        return [o[0], o[1], o[0] + h['outline_um'][0], o[1] + h['outline_um'][1]]
    cores = t['hard_cores']
    for h in cores:
        if not taps_in(rect_of(h), taps):
            continue
        need(h['module'].startswith('ot_sram_'), f'{h["inst"]}: a tap inside the clearance of a hard core that is not an SRAM')
        others = [rect_of(o) for o in cores if o is not h]
        best = None
        for k in range(1, 40):
            for i in range(-k, k + 1):
                for j in range(-k, k + 1):
                    if max(abs(i), abs(j)) != k:
                        continue
                    o = [round(h['origin_um'][0] + SITE_STEP * i, 3), round(h['origin_um'][1] + SITE_STEP * j, 3)]
                    r = rect_of(h, o)
                    if not inside(r) or taps_in(r, taps):
                        continue
                    if any(hit(r, m, MACRO_GAP) for m in others) or any(hit(r, sp, SPOT_HALO) for sp in spots):
                        continue
                    if any(hit(r, st, MCLEAR) for st in kept_seats):
                        continue
                    d = abs(i) + abs(j)
                    if best is None or d < best[0]:
                        best = (d, o)
            if best is not None:
                break
        need(best is not None, f'{h["inst"]}: no tap-legal site within {40 * SITE_STEP:.0f} um')
        rec['tap_sites'].append(dict(inst=h['inst'], asbuilt=h['origin_um'], new=best[1], taps=taps_in(rect_of(h), taps)))
        h['origin_um'] = best[1]
    for h in cores:
        need(not taps_in(rect_of(h), taps), f'{h["inst"]}: still covers a tap clearance')


def bank_rect(t, inst):
    h = [x for x in t['hard_cores'] if x['inst'] == inst]
    need(len(h) == 1, f'{inst}: {len(h)} hard_cores rows')
    need(h[0]['orient'] == 'R0', f'{inst}: orient {h[0]["orient"]}')
    o, s = h[0]['origin_um'], h[0]['outline_um']
    return [o[0], o[1], o[0] + s[0], o[1] + s[1]]


def bits_of(b):
    return range(b * BANK_BITS, b * BANK_BITS + (LAST_BITS if b == NBANK - 1 else BANK_BITS))


def rows_of(groups, tag):
    return [g for g in groups if g['tag'] == 'stage:' + tag]


def seat_cells(prefix):
    """cells a seat row names, when the prefix says so exactly: one plain numeric alternation (?:0|1|...) = one flop per bit"""
    alts = re.findall(r'\(\?:((?:\d+\|)*\d+)\)', prefix)
    if len(alts) == 1 and '.*' not in prefix and '[0-9]' not in prefix:
        return len(alts[0].split('|'))
    return None


def seat_gate(t):
    """SEAT-LEGAL-AREA (COORD 12-22): every seat row against every macro, from the plan alone, in seconds.
    legal area = seat area minus what macros cover.  It must hold the cells: cells x RESERVE_UM2 (the flow's own figure) where the row counts its bits,
    else density x seat area (the reserve the flow may ask of a seat of that density).  landing_placement.tcl makes the
    same judgement 25 min into the flow ("reserve > band upper bound"); -> list of failures (empty = pass)."""
    macros = [(h['inst'], [h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1]])
              for h in t['hard_cores']]
    bad = []
    for g in t['clock']['landing_contract']['native_stage_groups']['groups']:
        r = g['rect_um']
        area = (r[2] - r[0]) * (r[3] - r[1])
        cover, who = 0.0, []
        for inst, m in macros:                      # macros never overlap each other (checked in apply): the sum is the union
            w, h = min(r[2], m[2]) - max(r[0], m[0]), min(r[3], m[3]) - max(r[1], m[1])
            if w > 0 and h > 0:
                cover += w * h
                who.append(inst)
        if not who:
            continue
        n = seat_cells(g['prefix'])
        want = n * RESERVE_UM2 if n is not None else float(g.get('density', 0.55)) * area
        if area - cover < want - 1e-9:
            bad.append(dict(tag=g['tag'], rect_um=r, seat_um2=round(area, 1), legal_um2=round(area - cover, 1), need_um2=round(want, 1),
                            cells=n, macros=who))
    return bad


def apply(raw, arm, spots):
    need(arm in ('A', 'B'), 'arm A or B')
    p = copy.deepcopy(raw)
    t = p['partition_types'][TYPE]
    need(t['outline_um'] == OUTLINE, f'outline {t["outline_um"]}: this delta is written for {OUTLINE}')
    nsg = t['clock']['landing_contract']['native_stage_groups']
    need(nsg.get('schema') == 'opentallas.native_stage_groups.v2', 'native_stage_groups schema')
    groups = nsg['groups']
    rec = dict(arm=arm, sites=[], tap_sites=[], seats=[], rxh=None)

    # 1. macro sites of the counted kit
    left = dict(ASBUILT_SITES)
    for h in t['hard_cores']:
        if h['inst'] in left:
            new = left.pop(h['inst'])
            if h['origin_um'] != new:
                rec['sites'].append(dict(inst=h['inst'], old=h['origin_um'], new=new))
                h['origin_um'] = list(new)
    need(not left, f'ASBUILT_SITES rows without a hard_cores row: {sorted(left)}')
    left = dict(ASBUILT_CORE_TAPS)
    rec['core_taps'] = []
    for tap in t['clock']['taps']:
        if tap.get('kind') == 'core':
            need(tap['name'] in left, f'core tap {tap["name"]} has no as-built site')
            new = left.pop(tap['name'])
            if tap['xy'] != new:
                rec['core_taps'].append(dict(name=tap['name'], old=tap['xy'], new=new))
                tap['xy'] = list(new)
    need(not left, f'ASBUILT_CORE_TAPS without a core tap row: {sorted(left)}')
    # 2. bank-side seats
    moved = set()
    rx = {(L, b): 'rxbank_l%db%d' % (L, b) for L in range(4) for b in range(NBANK)}
    txw = {(L, b): 'txwd_l%db%d' % (L, b) for L in TX_LANES for b in range(NBANK)}
    for tag in list(rx.values()) + list(txw.values()):
        need(rows_of(groups, tag), f'plan has no stage:{tag} row')
        moved.add(tag)
    odr_rows = {}
    for L in TX_LANES:
        for b in range(NBANK):
            head = esc('u_rg%d.u_txl.g_tx[%d].g_rp.odr' % (L, L))
            rows = [g for g in groups if g['prefix'].startswith(head) and re.fullmatch(r'stage:txread_l%db%d(_odr)?' % (L, b), g['tag'])]
            need(len(rows) == 1, f'odr row of lane {L} bank {b}: {len(rows)}')
            odr_rows[(L, b)] = rows[0]
    for L in MID_LANES:
        need(len(rows_of(groups, 'rxh_l%d' % L)) == 1, f'rxh_l{L} row')
        moved.add('rxh_l%d' % L)
    moved.add('rxh_ctl')
    fixed = {}
    for g in groups:
        k = g['tag'][6:]
        if k in moved:
            continue
        if g is not None and any(g is r for r in odr_rows.values()):
            continue
        fixed[k + '#' + str(len(fixed))] = g['rect_um']
    tap_legal_sites(t, tap_table(t), spots, list(fixed.values()), rec)
    macros = {h['inst']: [h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1]]
              for h in t['hard_cores']}
    names = sorted(macros)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            need(not hit(macros[a], macros[b], 0.0), f'macros overlap: {a} / {b}')

    fl = Floor(macros, fixed)

    def reseat(rows, rect, why, bank=None):
        for g in rows:
            rec['seats'].append(dict(tag=g['tag'], old=g['rect_um'], new=rect, why=why,
                                     **({'bank_gap_um': [round(gap(g['rect_um'], bank), 1), round(gap(rect, bank), 1)]} if bank else {})))
            g['rect_um'] = list(rect)

    pre = 1 if arm == 'B' else 0
    for (L, b), tag in sorted(rx.items()):
        bank = bank_rect(t, RX_BANK % (L, b))
        n = len(bits_of(b))
        rect = fl.beside(bank, (3 + pre) * n, tag)
        reseat(rows_of(groups, tag), rect, 'RX bank side (dq / wdata / prevdata)', bank)
    for (L, b), tag in sorted(txw.items()):
        bank = bank_rect(t, TX_BANK % (L, L, b))
        n = len(bits_of(b))
        rect = fl.beside(bank, 2 * n, tag)
        reseat(rows_of(groups, tag), rect, 'TX bank side (wdata)', bank)
        g = odr_rows[(L, b)]
        rec['seats'].append(dict(tag=g['tag'], old=g['rect_um'], new=rect, why='TX read register odr joins its bank seat',
                                 bank_gap_um=[round(gap(g['rect_um'], bank), 1), round(gap(rect, bank), 1)], new_tag='stage:txodr_l%db%d' % (L, b)))
        g['rect_um'] = list(rect)
        g['tag'] = 'stage:txodr_l%db%d' % (L, b)
        g['density'] = rows_of(groups, tag)[0].get('density', g.get('density'))

    # 3. RX head rank of lanes 0 / 3: between the banks and the consumers
    for L in MID_LANES:
        banks = [bank_rect(t, RX_BANK % (L, b)) for b in range(NBANK)]
        far = max(banks, key=lambda r: abs((r[0] + r[2]) / 2 - HEAD_SINK[0]) + abs((r[1] + r[3]) / 2 - HEAD_SINK[1]))
        f = MID_FRAC[arm]
        mid = ((far[0] + far[2]) / 2 * (1 - f) + HEAD_SINK[0] * f, (far[1] + far[3]) / 2 * (1 - f) + HEAD_SINK[1] * f)
        rect = fl.near(mid, 552, 'rxh_l%d' % L)
        row = rows_of(groups, 'rxh_l%d' % L)
        legs = [round(max(gap(rect, r) for r in banks), 1), round(abs((rect[0] + rect[2]) / 2 - HEAD_SINK[0]) + abs((rect[1] + rect[3]) / 2 - HEAD_SINK[1]), 1)]
        rec['seats'].append(dict(tag=row[0]['tag'], old=row[0]['rect_um'], new=rect, why='RX head rank mid-trunk', legs_um=legs))
        row[0]['rect_um'] = list(rect)

    ctl = rows_of(groups, 'rxh_ctl')
    need(len(ctl) == 1 and ctl[0]['prefix'].endswith(r'\.u_ctl[/.].*'), 'rxh_ctl row')
    rect = fl.near(CTL_XY, 44, 'rxh_ctl', w=16.2)
    rec['seats'].append(dict(tag=ctl[0]['tag'], old=ctl[0]['rect_um'], new=rect, why='RX head control rank between the lanes'))
    ctl[0]['rect_um'] = list(rect)

    # 3b. kept seats that lie on a macro (12-22 measured: stage:wdq_bank0 was 84 % under landing SRAM g_t[0] in the counted
    # kit too; the current landing_placement.tcl refuses it before placement: 256 cells reserve 138.1 um2 > 40.5 um2 legal).
    # Same rectangle, nearest site that is free of macros (MCLEAR) and of every other seat.  Rows that share one rectangle
    # move together.
    under = {}
    for k, r in fixed.items():
        if any(hit(r, m, 0.0) for m in macros.values()):
            under.setdefault(tuple(r), []).append(k)
    kept_rows = {}
    for g in groups:
        kept_rows.setdefault(tuple(g['rect_um']), []).append(g)
    for r0, keys in sorted(under.items()):
        new = fl.shift(list(r0), keys)
        for k in keys:
            fl.seats[k] = new
        for g in kept_rows[r0]:
            rec['seats'].append(dict(tag=g['tag'], old=list(r0), new=new, why='kept seat was on a macro',
                                     moved_um=round(abs(new[0] - r0[0]) + abs(new[1] - r0[1]), 2)))
            g['rect_um'] = list(new)

    # 4. arm B: RXH 2
    if arm == 'B':
        seen = 0
        for holder in (t['contents'], nsg['contents']):
            for c in holder:
                if 'RXH' in (c.get('params') or {}):
                    need(c['params']['RXH'] == 1, f'{c.get("inst") or c.get("content")}: RXH {c["params"]["RXH"]}, expected 1')
                    c['params']['RXH'] = 2
                    seen += 1
        need(seen == 6, f'RXH params changed: {seen}, expected 6 (u_core, u_rg0, u_rg3 in contents and in native_stage_groups)')
        dens = rows_of(groups, 'rxbank_l0b0')[0].get('density')
        for L in range(4):
            for b in range(NBANK):
                dq = [g for g in rows_of(groups, rx[(L, b)]) if g['prefix'].startswith(esc(RXP % L + '.dq'))]
                need(len(dq) == 1, f'dq row of lane {L} bank {b}')
                head = esc(RXP % L + '.dq')
                new = dict(dq[0], prefix=esc(RXH_ST % L + '.g_p[0].u_sp') + '[/.]d_o' + dq[0]['prefix'][len(head):])
                groups.append(new)
        r = ctl[0]['rect_um']
        cp = fl.near(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), 44, 'rxh_cp0', w=16.2)
        groups.append(dict(ctl[0], prefix=ctl[0]['prefix'][:-len(r'\.u_ctl[/.].*')] + esc('.g_cp[0].u_cp') + '[/.].*', rect_um=cp, tag='stage:rxh_cp0',
                           **({'density': dens} if dens is not None else {})))
        rec['seats'].append(dict(tag='stage:rxh_cp0', old=None, new=cp, why='control pre-rank beside u_ctl'))
        rec['rxh'] = 2

    # the tie this delta exists for, on the result
    for (L, b), tag in list(rx.items()) + list(txw.items()):
        bank = bank_rect(t, (RX_BANK % (L, b)) if tag.startswith('rx') else (TX_BANK % (L, L, b)))
        for g in rows_of(groups, tag) + ([odr_rows[(L, b)]] if tag.startswith('tx') else []):
            need(gap(g['rect_um'], bank) <= TIE_UM, f'{g["tag"]}: seat {gap(g["rect_um"], bank):.1f} um from its bank')
    pfx = [g['prefix'] for g in groups]
    need(len(pfx) == len(set(pfx)), 'duplicate prefix')
    bad = seat_gate(t)
    need(not bad, 'SEAT-LEGAL-AREA: ' + '; '.join(f"{b['tag']} legal {b['legal_um2']} um2 < need {b['need_um2']} um2 (under {b['macros'][0]})" for b in bad))
    for g in groups:
        need(inside(g['rect_um'], [0, 0] + OUTLINE), f'{g["tag"]}: outside the outline')
    return p, rec


def same_file(a, b):
    """the same file by inode when both exist (a hard link or another spelling is the same file), else by resolved name"""
    a, b = Path(a), Path(b)
    if a.exists() and b.exists():
        return os.path.samefile(a, b)
    return a.resolve() == b.resolve()


def write_guard(inputs, outputs):
    """never in place: no output may be an input (by inode), outputs differ from each other, and --out (first output) is new"""
    for o in outputs:
        for i in inputs:
            need(not same_file(o, i), f'never in place: output {o} is the input {i}')
    for n, o in enumerate(outputs):
        for q in outputs[n + 1:]:
            need(not same_file(o, q), f'outputs {o} and {q} are the same file')
    need(not Path(outputs[0]).exists(), f'--out {outputs[0]} exists: never overwritten')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan', type=Path)
    ap.add_argument('--arm', choices=('A', 'B'))
    ap.add_argument('--spots', type=Path, help='die clock spot list of the type (x0 y0 x1 y1 um, block frame)')
    ap.add_argument('--out', type=Path)
    ap.add_argument('--die-plan', type=Path, help='with --check: DIE-TAPS gate of PLAN against the die plan row (218 grid taps within 0.5 um, tap_um, start_capture_um); exit 1 on a difference')
    ap.add_argument('--receipt', type=Path)
    ap.add_argument('--check', action='store_true', help='SEAT-LEGAL-AREA gate on PLAN only (any plan with this type); exit 1 on a failure')
    a = ap.parse_args(argv)
    if a.die_plan and not a.check:
        ap.error('--die-plan is a gate: use it with --check')
    if a.check and a.die_plan:
        die_row = json.loads(a.die_plan.read_text())['partition_types'][TYPE]
        badt = die_tap_gate(json.loads(a.plan.read_text())['partition_types'][TYPE], die_row)
        for b in badt:
            print(f'DIE-TAPS FAIL {json.dumps(b)}')
        print(f'DIE-TAPS {"FAIL" if badt else "PASS"}: {len(badt)} difference(s) from the die plan row ({len([x for x in die_row["clock"]["taps"] if x.get("kind") != "core"])} grid taps + {len(DIE_POINTS)} die points checked)')
        if badt:
            return 1
    if a.check:
        bad = seat_gate(json.loads(a.plan.read_text())['partition_types'][TYPE])
        for b in bad:
            print(f"SEAT-LEGAL-AREA FAIL {b['tag']}: seat {b['seat_um2']} um2, legal {b['legal_um2']} um2 < need {b['need_um2']} um2"
                  f" ({'%d cells' % b['cells'] if b['cells'] else 'density reserve'}), under {', '.join(b['macros'])}")
        print(f'SEAT-LEGAL-AREA {"FAIL" if bad else "PASS"}: {len(bad)} seat(s)')
        return 1 if bad else 0
    if not (a.arm and a.spots and a.out):
        ap.error('--arm, --spots and --out are required (or --check)')
    try:
        write_guard([a.plan, a.spots], [a.out] + ([a.receipt] if a.receipt else []))
    except Refused as e:
        print(f'REFUSED: {e}')
        return 1
    raw_b = a.plan.read_bytes()
    try:
        new, rec = apply(json.loads(raw_b), a.arm, read_spots(a.spots))
    except Refused as e:
        print(f'REFUSED: {e}')
        return 1
    out_b = (json.dumps(new, indent=1) + '\n').encode()
    a.out.write_bytes(out_b)
    rec.update(spots=str(a.spots), spots_sha256=hashlib.sha256(a.spots.read_bytes()).hexdigest(), plan=str(a.plan), plan_sha256=hashlib.sha256(raw_b).hexdigest(), out=str(a.out), out_sha256=hashlib.sha256(out_b).hexdigest())
    if a.receipt:
        a.receipt.write_text(json.dumps(rec, indent=1) + '\n')
    worst = max(s['bank_gap_um'][1] for s in rec['seats'] if 'bank_gap_um' in s)
    print(f'arm {a.arm}: {len(rec["sites"])} macro sites, {len(rec["tap_sites"])} moved off taps, {len(rec["seats"])} seat rows, worst bank gap {worst} um, out {hashlib.sha256(out_b).hexdigest()[:12]}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

"""Per-plan lane cycles of the S81 svc programme (table made by the die plan owner, schema opentallas.s81.svc_cycles.v3).

The svc dates in lower_svc.py are measured on lanes of nominal length.  A placed die adds relay stations to the GO, P and
P.V lanes, so the same programme arrives later: per half (W = slices 0..7 behind u_rsv_05, E = slices 8..15 behind
u_rsv_11).  The table names those added cycles for ONE plan; this module reads it and never holds a number of its own.

  adds   PIO / P_ARR (P path, both halves) and PV_LAT_W / PV_LAT_E (P.V return): one value per half is enough, the owner
         slices of a half are padded to the same return
  paths  per slice, the added cycles of each stretch of its way: dn (entry -> slice), in / out (into and out of the
         attention block), start (the slice's start offset, OT_SVC_GDX: it delays the slice's GO only, so the P.V words
         pay it and the SO operand rows do not; v2 had it inside in and booked the write windows late by it), pv (its P.V output, with the slice's P.V pad of the same frame), rt (P.V / SO return tree, slice -> entry), up (done tree).  The SO rows do
         not pass the padded P.V output, so their dates differ from slice to slice: written after in + out, at the entry
         after dn + rt, reported done after dn + up.
         paths_of() makes this section from the res.json of tools/die_plan/svc_arrival_check.py.

level() turns the res.json of an arrival check into the values of the boot CFG frame (start offsets and P.V pads by slice) and the P.V
part of this table; lower_svc.boot_record() makes the frame, lower_svc.check_boot() compares a frame with a bind.

It refuses (ValueError) when
  * the table was made for another plan than the bound one (sha256 of the uncompressed plan json bytes);
  * an owner slice of a half does not return its P.V after exactly the half's latency.  The hardware does not catch every
    case: with one owner one cycle off, 4 of 32 cases gave wrong P.V words and no fault (slices 4 and 10 early, 2 and 15
    late, RTL bench SVC-PV 12-24), so this check is the only guard;
  * the GO reaches the two halves at different cycles (e_minus_w), which no bench has covered;
  * a slice's own stretches do not add up to its P.V return (dn + start + in + pv + rt);
  * the job is not the H8 programme with the SO gather, the only one simulated on placed lanes.
check_seams() and check_p_path() compare the arrival check and the table with the bind itself: a slice whose halves sit in two tiles has
registers between them (seams), and a programme without their dates gives wrong words in all 16 slices without a fault
(RTL bench with the eight split slices, 12-26).
"""
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMA = 'opentallas.s81.svc_cycles.v3'
HALVES = ('W', 'E')
ENTRY_HALF = {'u_rsv_05': 'W', 'u_rsv_11': 'E'}
ADDS = ('PV_LAT_W', 'PV_LAT_E', 'PIO', 'P_ARR')
SIDS = [f'{i:02d}' for i in range(16)]
PATH = ('dn', 'in', 'out', 'pv', 'rt', 'up', 'start')
DRIFT = ('dn', 'start', 'in', 'pv', 'rt')                # the stretches a P.V word pays


def sid_half(sid):
    return 'W' if int(sid) < 8 else 'E'


def plan_sha(path):
    b = Path(path).read_bytes()
    return hashlib.sha256(gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b).hexdigest()


def _count(name, v):
    if type(v) is not int or v < 0:
        raise ValueError(f'svc cycles table: {name} = {v!r} is not a count of added cycles')
    return v


def check_drift(adds, drift):
    """every owner slice returns its P.V after its half's latency, to the cycle"""
    if sorted(drift) != SIDS:
        raise ValueError(f'svc cycles table: pv_drift names slices {sorted(drift)}, not 00..15')
    bad = [f'slice {s}: {v} cycles, half {sid_half(s)} is dated {adds["PV_LAT_" + sid_half(s)]}'
           for s, v in sorted(drift.items()) if v != adds['PV_LAT_' + sid_half(s)]]
    if bad:
        raise ValueError('svc cycles table: P.V return differs inside a half (wrong words, no fault in hardware): '
                         + '; '.join(bad))


def check_paths(paths, drift):
    if sorted(paths) != SIDS:
        raise ValueError(f'svc cycles table: paths names slices {sorted(paths)}, not 00..15')
    for s in SIDS:
        if set(paths[s]) != set(PATH):
            raise ValueError(f'svc cycles table: paths of slice {s} has {sorted(paths[s])}, expected {sorted(PATH)}')
        for k in PATH:
            _count(f'paths {s} {k}', paths[s][k])
    bad = path_mismatches(paths, drift)
    if bad:
        raise ValueError('svc cycles table: ' + '; '.join(bad))


def path_mismatches(paths, drift):
    """the slices of drift whose own stretches do not add up to their P.V return.  An SO gather word is dated from these
    stretches, and one that arrives a cycle beside its date raises no fault in hardware (RTL bench SVC-PV 12-24)"""
    out = []
    for s in sorted(drift):
        tot = sum(paths[s][k] for k in DRIFT)
        if tot != drift[s]:
            out.append(f'slice {s} dn + start + in + pv + rt = {tot}, its P.V returns after {drift[s]}')
    return out


def paths_of(res):
    """the paths section from a svc_arrival_check res.json (its lanes and slices records).  The dn, return and done trees
    of a half have the same edges; a slice's parent is the source of its dn lane (the entries 05 / 11 have none)."""
    lane = {}
    for k, v in res['lanes'].items():
        kind, a, b = k.split('_')
        lane[kind, a, b] = v
    parent = {b: a for kind, a, b in lane if kind == 'dn'}
    start = res.get('start_offsets') or {}               # OT_SVC_GDX: the slice's GO waits; its SO operand rows do not
    pad = res.get('pv_pad') or {}                       # OT_SVC_GDX: cycles its P.V drain starts later; the SO rows do not pass it
    out = {}
    for s in SIDS:
        r, c, dn, rt, up = res['slices'][s], s, 0, 0, 0
        while c in parent:
            dn += lane['dn', parent[c], c]
            rt += lane['pr', c, parent[c]]
            up += lane['up', c, parent[c]]
            c = parent[c]
        if c != ('05' if int(s) < 8 else '11'):
            raise ValueError(f'slice {s} does not reach its entry (ends at {c})')
        out[s] = {'dn': dn, 'in': r['cut_d'] + r['seam_in'], 'out': r['cut_d'] + r['seam_out'],
                  'pv': r['cut_d'] + r['seam_pv'] + pad.get(s, 0), 'rt': rt, 'up': up, 'start': start.get(s, 0)}
    return out


START_MAX = PAD_MAX = 511                                # 9 bits a slice in the boot CFG frame
HOP = 5                                                  # registers of one slice-to-slice hop inside the RTL (svc_arrival_check INTERNAL_HOP)
CHECK = 'opentallas.die_plan.svc_arrival.v1'
ON_PATH = ('dn', 'pr', 'up', 'sg', 'ss', 'seam')         # words whose cycles go into an offset, a pad or a date


def _by_slice(name, v, top):
    if not isinstance(v, dict) or sorted(v) != SIDS:
        raise ValueError(f'svc boot: {name} for slices {sorted(v) if isinstance(v, dict) else v!r}, not 00..15')
    bad = [f'{s}={v[s]!r}' for s in SIDS if type(v[s]) is not int or not 0 <= v[s] <= top]
    if bad:
        raise ValueError(f'svc boot: {name} outside 0..{top} cycles: ' + ', '.join(bad))
    return {s: v[s] for s in SIDS}


def ro_stretch(ro, roles=None):
    """RO_SL = ro (OT_SVC_RO_SL): {slice: extra P.V pad}, {half: added P.V latency}.  The RTL multiplies the slice's drain slot
    rs_pvslot_all by ro, but the slot is its 40-cycle window 40 k (k = tile in the half) less the slice's own tree delay
    (svc_rs_tree.py), and the delay does not stretch.  With r = 40 k - slot, a pad of (ro - 1) (r - min r of the half) puts the
    half's windows exactly 40 ro apart at the entry; every word then arrives -(ro - 1) min r later than ro x its nominal window."""
    zero = dict.fromkeys(SIDS, 0), dict.fromkeys(HALVES, 0)
    if ro == 1:
        return zero
    text = Path(roles or ROOT / 'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs_roles.svh').read_text()
    rom = text[text.index('function automatic [21:0] rs_role'):]
    tile = {f'{int(s):02d}': int(h, 16) & 15 for s, h in re.findall(r"4'd(\d+):\s*rs_role = 22'h([0-9a-fA-F]+)", rom[:rom.index('endfunction')])}
    body = text[text.index('function automatic [9:0] rs_pvslot_all'):]
    body = body[:body.index('endfunction')]
    body = re.sub(r'`ifdef RTLGAP_MUT_ALLQ_SLOT.*?`else(.*?)`endif', r'\1', body, flags=re.S)
    slot = {f'{int(s):02d}': int(v) for s, v in re.findall(r"4'd(\d+):\s*rs_pvslot_all = 10'd(\d+)", body)}
    pvw = int(re.search(r'RS_PVW = (\d+)', text)[1])
    if sorted(slot) != SIDS:
        raise ValueError('svc boot: rs_pvslot_all does not name the 16 slices')
    r = {s: pvw * (tile[s] % 8) - slot[s] for s in SIDS}
    low = {h: min(r[s] for s in SIDS if sid_half(s) == h) for h in HALVES}
    if any(v > 0 for v in low.values()):
        raise ValueError(f'svc boot: drain slots later than their windows: {low}')
    return ({s: (ro - 1) * (r[s] - low[sid_half(s)]) for s in SIDS}, {h: -(ro - 1) * low[h] for h in HALVES})


def level(res, provisional=False, ro=1, roles=None):
    """the boot values of one bind from its svc_arrival_check res.json: start offsets, the P.V pads that let every slice of a half return
    its words after the same delay, and that delay.  One GO starts both halves, so the check has to run with --go-offset 0: the offsets
    then also carry the difference between the halves and the root node needs no second GO.
    A torn word on the way (its bits arrive in different cycles) has no one delay: refused, or with provisional=True dated by the
    majority of its bits and named in the result."""
    if res.get('schema') != CHECK:
        raise ValueError(f'svc boot: schema {res.get("schema")!r}, expected {CHECK}')
    if res.get('e_minus_w') != 0:
        raise ValueError(f'svc boot: arrival check with E - W GO offset {res.get("e_minus_w")!r}; run it with --go-offset 0 (one GO for both halves)')
    if not (res.get('start_offsets_used') or {}).get('used'):
        raise ValueError('svc boot: the check did not count start offsets (the bind has no OT_SVC_GDX)')
    if res.get('rom_hop') != HOP:
        raise ValueError(f'svc boot: role table for {res.get("rom_hop")!r} registers a hop, the stretches count {HOP}')
    torn = [t['word'] for t in res.get('torn') or [] if t['word'].split('_')[0] in ON_PATH]
    other = [e for e in res.get('errors') or [] if e.get('code') != 'SVC_TORN_WORD'] + list(res.get('undetermined') or [])
    if other or res.get('misaligned_nodes') != 0:
        raise ValueError(f'svc boot: the arrival check does not close: {res.get("misaligned_nodes")} nodes, '
                         + '; '.join(f'{e.get("code")} {e.get("why") or e.get("sid", "")}' for e in other))
    if torn and not provisional:
        raise ValueError('svc boot: torn words on the way of GO, scores or P.V: ' + ', '.join(torn))
    start = _by_slice('start offsets', res.get('start_offsets'), START_MAX)
    slices = {s: dict(r) for s, r in res['slices'].items()}
    for s, r in slices.items():
        # the P.V word crosses the att seam together with the other att outputs; when that seam is not torn, its delay is theirs
        if 'seam_pv' not in r:
            if f'seam_out_{s}' in torn:
                raise ValueError(f'svc boot: slice {s}: torn att output seam, the P.V word alone is not in this record')
            r['seam_pv'] = r['seam_out']
    paths = paths_of(dict(res, slices=slices, start_offsets=start, pv_pad=None))
    own = {s: sum(paths[s][k] for k in DRIFT) for s in SIDS}
    lat = {h: max(own[s] for s in SIDS if sid_half(s) == h) for h in HALVES}
    lanes = {s: lat[sid_half(s)] - own[s] for s in SIDS}
    extra, later = ro_stretch(ro, roles)
    pad = _by_slice('P.V pads', {s: lanes[s] + extra[s] for s in SIDS}, PAD_MAX)
    lat = {h: lat[h] + later[h] for h in HALVES}
    # the table's pv: the same added P.V latency for every slice of a half (extra[s] levels the stretched slots, it adds none)
    paths = {s: dict(paths[s], pv=paths[s]['pv'] + lanes[s] + later[sid_half(s)]) for s in SIDS}
    return dict(start_offsets=start, pv_pad=pad, pv_lat_add=lat, pv_drift={s: lat[sid_half(s)] for s in SIDS}, so_paths=paths,
                e_minus_w=0, torn=torn, provisional=bool(torn))


def _arrival_check():
    p = str(ROOT / 'tools/die_plan')
    if p not in sys.path:
        sys.path.insert(0, p)
    import svc_arrival_check
    return svc_arrival_check


def bind_seams(bind_dir):
    """{slice: (in, out)}: the register stages between the two halves of each split slice, from the bind's own bus_groups.json, counted
    like the arrival check counts them (a torn seam: the majority of its bits)"""
    A, f = _arrival_check(), Path(bind_dir) / 'bus_groups.json'
    try:
        bg = json.loads(f.read_text())
    except OSError as e:
        raise ValueError(f'svc seams: {f} not readable ({type(e).__name__}): the registers between the halves of a slice are unknown') from None
    seams, out = A.read_lanes(bg, {})[1], {}
    for s in SIDS:
        ways = [seams.get((int(s), w)) for w in ('in', 'out')]
        split = len({p for p in A.parts_of(bg, f'u_rsv_{s}') if p.startswith('svc_')}) > 1
        if any(ways) or split:
            if not all(ways):
                raise ValueError(f'svc seams: slice {s} sits in two tiles, but its seam is not complete in {f}')
            out[s] = tuple(max(w, key=w.get)[1] for w in ways)
    return out


def check_seams(seams, res):
    """the arrival check has to count exactly the seams of the bind: a record from before the seams, or of another bind, stops"""
    bad = []
    for s in SIDS:
        r = (res.get('slices') or {}).get(s) or {}
        have, want = (r.get('seam_in'), r.get('seam_out')), seams.get(s, (0, 0))
        if have != want:
            bad.append(f'slice {s}: arrival check in/out {have[0]}/{have[1]}, bind {want[0]}/{want[1]}')
    if bad:
        raise ValueError('svc seams: the dates do not contain the registers between the slice halves (wrong words, no fault in hardware): ' + '; '.join(bad))


def p_path_need(res):
    """(PIO, P_ARR) this bind needs at least, in added cycles: the last complete score is in the P store before the P beat reads it, and the
    last P word has landed before a slice reads it (and passes the return tree inside the P window)"""
    A, rtl = _arrival_check(), ROOT / 'rtl/dsrom_sys/s81_dv/svc_rs'
    roles = dict(rs=A.rom_words((rtl / 'dsdv_svc_rs_roles.svh').read_text(), 'rs_role', 22),
                 sx=A.rom_words((rtl / 'dsdv_svc_sx_roles_h8.svh').read_text(), 'sx_role', 44))
    cut, sin, sout = ({int(s): r[k] for s, r in res['slices'].items()} for k in ('cut_d', 'seam_in', 'seam_out'))
    start, lanes = {int(s): v for s, v in res['start_offsets'].items()}, res['lanes']
    pr = lambda *hops: sum(lanes[f'pr_{a:02d}_{b:02d}'] for a, b in hops)  # noqa: E731
    zero = dict.fromkeys(range(16), 0)
    m, m0 = A.Model(roles, lambda k, a, b: lanes[f'{k}_{a:02d}_{b:02d}'], cut, sin, sout, 0, start), A.Model(roles, lambda *_: 0, zero, zero, zero)
    leaf = {s: m.leaf(s)[0] - m0.leaf(s)[0] for s in range(16)}
    root = m.operand(9, roles['sx'][9] & 7)[0] - m0.operand(9, roles['sx'][9] & 7)[0]
    at = {9: root, 11: root + pr((9, 11)), 7: root + pr((9, 7)), 5: root + pr((9, 7), (7, 5))}
    return (max(m.tap(s) - m0.tap(s) - leaf[s] for s in range(16)),
            max([at[5 if s < 8 else 11] - start[s] for s in range(16)] + [t - leaf[n] for n, t in at.items()]))


def check_p_path(adds, res):
    """PIO and P_ARR are written into the table by hand"""
    bad = [f'{k} {adds[k]}, the lanes need {n}' for k, n in zip(('PIO', 'P_ARR'), p_path_need(res)) if adds[k] < n]
    if bad:
        raise ValueError('svc cycles table: the P path is dated too early for this bind: ' + '; '.join(bad))


def bind_table(res, plan_sha256, ro=1):
    """the cycles table as far as a bind knows it, or None.  PIO, P_ARR and the E - W GO offset are measured, not bound:
    they stay null, and load() refuses the table until they are filled in.  ro = RO_SL of the bound RTL (ro_stretch)"""
    if ro > 1:
        v = level(res, ro=ro)
        res = dict(res, pv_lat_add=v['pv_lat_add'], pv_drift=v['pv_drift'], so_paths=v['so_paths'])
    lat, drift = res.get('pv_lat_add') or {}, res.get('pv_drift') or {}
    if set(lat) != set(HALVES) or sorted(drift) != SIDS or not res.get('so_paths'):
        return None
    return dict(schema=SCHEMA, plan=None, plan_sha256=plan_sha256, e_minus_w=res.get('e_minus_w'),
                adds=dict(PV_LAT_W=lat['W'], PV_LAT_E=lat['E'], PIO=None, P_ARR=None), pv_drift=drift,
                paths=res['so_paths'], source='svc_arrival_check.py at the bind')


def load(table, plan):
    """the validated table for the bound plan file"""
    raw = Path(table).read_bytes()
    t = json.loads(raw)
    if t.get('schema') != SCHEMA:
        raise ValueError(f'svc cycles table {table}: schema {t.get("schema")!r}, expected {SCHEMA}')
    have = plan_sha(plan)
    if t.get('plan_sha256') != have:
        raise ValueError(f'svc cycles table {table} is for plan {t.get("plan_sha256")}, the bound plan {plan} is {have}')
    adds = t.get('adds') or {}
    if set(adds) != set(ADDS):
        raise ValueError(f'svc cycles table: adds {sorted(adds)}, expected {sorted(ADDS)}')
    for k in ADDS:
        _count(k, adds[k])
    if t.get('e_minus_w') != 0:
        raise ValueError(f'svc cycles table: GO reaches E {t.get("e_minus_w")!r} cycles after W; only 0 is simulated')
    check_drift(adds, t.get('pv_drift') or {})
    paths = t.get('paths') or {}
    check_paths(paths, t['pv_drift'])
    return dict(adds=adds, paths=paths, plan=t.get('plan'), plan_sha256=have, provisional=bool(t.get('provisional')),
                table_sha256=hashlib.sha256(raw).hexdigest())


def add(cyc, name):
    """an added date of the P path, 0 without a table"""
    return 0 if cyc is None else cyc['adds'][name]


def so_path(cyc, sid):
    """added cycles of slice sid's SO rows: write (operand row -> o row, at the slice), dn (entry -> slice), rt (gather
    word -> entry), up (done -> entry); 0 without a table"""
    if cyc is None:
        return dict(write=0, dn=0, rt=0, up=0)
    p = cyc['paths'][f'{int(sid):02d}']
    return dict(write=p['in'] + p['out'], dn=p['dn'], rt=p['rt'], up=p['up'])


def half_first(cyc, pv_first):
    """nominal first P.V word at the entries -> the cycle at each half's entry"""
    return {h: pv_first + (0 if cyc is None else cyc['adds']['PV_LAT_' + h]) for h in HALVES}


def go_dates(w):
    """the PO / PVO / PIO fields of an emitted GO word (spec [47:0], dsdv_svc_att.sv) -- what the hardware will use"""
    return dict(po=w & 0xFFFF, pvo=(w >> 16) & 0xFFFF, pio=(w >> 32) & 0xFFFF)


def pass_dates(s):
    """a schedule of lower_svc -> its passes as check_schedule wants them, dates decoded from the emitted GO words"""
    out = []
    for p in s.get('passes') or [s]:
        name = 'GO' if 'k' not in p or p['k'] == 0 else f'GO.{p["k"]}'
        (cycle, w), = s['frame_words'][name]
        out.append(dict(go=cycle, pv={h: [p['pv_first_half'][h], p['pv_last_half'][h]] for h in HALVES}, **go_dates(w)))
    return out


def check_schedule(table, ref, got):
    """compare a dated programme with the same job's programme without a table.  Reads the table file again and derives the
    expected difference per pass, so an error in the scheduler's own sums does not hide itself.
    ref / got: list of passes {go, po, pvo, pio (decoded from the emitted GO word), pv: {half: [first, last]}}"""
    a = json.loads(Path(table).read_text())['adds']
    err = []
    if len(ref) != len(got):
        err.append(f'{len(got)} passes, {len(ref)} without the table')
    for k, (r, g) in enumerate(zip(ref, got)):
        move = dict(pio=a['PIO'], po=a['PIO'] + a['P_ARR'], pvo=a['PIO'] + a['P_ARR'])
        for f, m in move.items():
            if g[f] != r[f] + m:
                err.append(f'pass {k} {f.upper()} {g[f]}, table gives {r[f] + m}')
        for h in HALVES:
            for i, end in enumerate(('first', 'last')):
                exp = r['pv'][h][i] - r['go'] + move['pvo'] + a['PV_LAT_' + h]
                if g['pv'][h][i] - g['go'] != exp:
                    err.append(f'pass {k} half {h} {end} P.V word GO + {g["pv"][h][i] - g["go"]}, table gives GO + {exp}')
    if err:
        raise ValueError('svc cycles: programme dates differ from the table: ' + '; '.join(err))


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='print the "paths" section of a cycles table from svc_arrival_check res.json')
    ap.add_argument('res')
    ap.add_argument('--ro', type=int, default=1, help='return slicing factor of the bound RTL (OT_SVC_RO_SL)')
    a = ap.parse_args(argv)
    res = json.loads(Path(a.res).read_text())
    if a.ro == 1:
        print(json.dumps(paths_of(res), indent=1))
        return
    v = level(res, ro=a.ro)
    print(f'PV_LAT_W {v["pv_lat_add"]["W"]} PV_LAT_E {v["pv_lat_add"]["E"]}', file=sys.stderr)
    print(json.dumps(v['so_paths'], indent=1))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""S81-RTLGAP/RG-ENG (10-21): family lowering of the Engram row read (eng.lead_flit / eng.hash / eng.hbm_read) onto
dsdv_eng_rr + 16 dsdv_eng_tap (rtl/dsrom_sys/s81_dv/eng/dsdv_eng_rr.sv; bench results/rtl/s81_rtlgap_eng_1021).

The row read has NO compiler-written rows: it is triggered by the user's token start on the die (f_ks, the s_7N ->
seqhost start lane) and runs at fixed offsets from that edge (measured, tb_dsdv_eng_rr TB_ENG_RR_LAT, CS 2 relay stages a
chain hop):
    window (compiler slot = rotating 0..7)      f_ks + 4
    first one-atom HBM request (54 a window)    f_ks + 26
    responses at the lookup engine              age <= RETURN_AGE 512 (measured 346 / 394 / 435 at HBM 60 / 100 / 160 ns)
    first / last XQ fragment on column 6's rung f_ks + 556 / + 651 (24 x beats x 4 fragments, both rung directions)
    lookup II                                   576 edges: Engram token starts of one die >= 576 edges apart
The compiler's duties: (1) the svc calendar leaves every PC free of svc words while its tap holds the Engram reader
window (f_ks + 27 .. about f_ks + 140); (2) column 6's rung carries no other V word in [f_ks + 555, f_ks + 651]; (3) the
idx reader windows may overlap but no reader word may share an edge with an Engram word on a lane (tap fault);
(4) the frames' engram.wkv phase starts after the 96 x beats (this rank's 24 + 72 from the TP4 all-gather,
eng.rows_allgather = TOK.DS.XDIE) are in the streamers; (5) the HBM image places the Engram tables at sector PCBASE of
every PC, atom-interleaved (atom a -> PC a[4:0], sector PCBASE + a >> 5).
Status PARTIAL until the die netlist binds the cluster (NOTICE in lanes/S81-LINK5.md, lanes/LEAD-S81.md) and the closed
lookup view is re-kitted at RETURN_AGE 512 (closed view 84352a2c7 is RETURN_AGE 128 < the measured service age).
"""
OPS = [r'^eng\.(lead_flit|hash|hbm_read)$']
UNIT = 'dsdv_eng_rr (window former + dsfd_engram_lkp_static14 + head + XQ join) + dsdv_eng_tap x16 on the reader links'
INSTS = ['u_eng (dsdv_eng_rr)'] + [f'u_etap_{k:02d} (dsdv_eng_tap{"_w" if k == 0 else ""})' for k in range(16)]
BENCH = 'results/rtl/s81_rtlgap_eng_1021'
RETURN_AGE = 1536  # main's default of dsdv_eng_rr_e; measured first/last fragment and lookup II are RETURN_AGE + 44 / 139 / 64


def latency(return_age):
    """the row-read table at one lookup RETURN_AGE (the fixed offsets are measured relative to it)"""
    return dict(win=4, first_request=26, return_age=return_age, first_fragment=return_age + 44,
                last_fragment=return_age + 139, ii=return_age + 64)


# Engram round trip: requests run eng -> svc_14 -> .. -> svc_0, answers svc_0 -> .. -> svc_14 -> eng, each through all taps
CHAIN = ['eng'] + [f'svc_{i}' for i in range(14, -1, -2)]
TAPS_WITH_STAGES, MAX_TAP_STAGES = 15, 6      # OT_SVC_TAP_PCX 0..6 (dsdv_eng_tap_c refuses more); the west end tap has none
SERVICE = 401       # measured age 920 with the 519 lane registers of the T29 plan (HBM 160 ns fixed, hash wait 16, no other load); under load longer


CORE_WAITS = 'physical/die_plan/s81/cores/eng/core_waits.json'


def core_wait(plan, root=None, table=None):
    """the record of the finished engine core a plan binds (plan file or its dict): return_age and hash_wait built into it.
    ValueError if the plan binds no single engine core, the core has no record, or its timing view has other bytes"""
    import hashlib
    import json
    import os
    import re
    from pathlib import Path
    root = Path(root) if root else Path(__file__).resolve().parents[3]
    if not isinstance(plan, dict):
        plan = json.loads(Path(plan).read_text())
    libs = {h.get('lib') for t in plan.get('partition_types', {}).values() for h in t.get('hard_cores') or [] if h.get('module') == 'dsdv_eng_rr_e'}
    if len(libs) != 1 or None in libs:
        raise ValueError(f'the plan names {len(libs)} timing views of dsdv_eng_rr_e, needs one')
    lib = libs.pop()
    table = json.loads(Path(table or root / CORE_WAITS).read_text())
    hit = [c for c in table['cores'] if c['module'] == 'dsdv_eng_rr_e' and c['lib'] == lib]
    if len(hit) != 1 or any(type(hit[0].get(k)) is not int for k in ('return_age', 'hash_wait')):
        raise ValueError(f'no record of the waits built into engine core {lib} ({CORE_WAITS})')
    if not re.fullmatch('[0-9a-f]{12}', str(hit[0].get('db_sha12'))):
        raise ValueError(f'the record of engine core {lib} names no finished database (db_sha12): a wait read from a netlist or the source is not enough')
    # the views are not in the repository: OT_S81_VIEW_ROOT names a build tree that has them (the sha256 decides, not the place)
    f = next((r / lib for r in [root] + [Path(x) for x in [os.environ.get('OT_S81_VIEW_ROOT')] if x] if (r / lib).is_file()), None)
    if f is None:
        raise ValueError(f'the timing view of engine core {lib} (database {hit[0]["db_sha12"]}, recorded wait {hit[0]["return_age"]}) is neither in {root} nor in '
                         'OT_S81_VIEW_ROOT, so nobody can say that the recorded core is the bound one')
    if hashlib.sha256(f.read_bytes()).hexdigest() != hit[0]['lib_sha256']:
        raise ValueError(f'engine core {lib} is not the recorded one (other sha256)')
    return hit[0]


def round_trip(bind, hash_wait=16):
    """longest age of an Engram answer in a bind (dir, bind_latency.json or its dict): bound lanes + most tap stages + SERVICE,
    + every edge the core waits longer for the hash than in the measurement (16)"""
    import json
    import re
    from pathlib import Path
    if not isinstance(bind, dict):
        p = Path(bind)
        bind = json.loads((p / 'bind_latency.json' if p.is_dir() else p).read_text())
    hop = {}
    for b in bind.get('buses', []):
        m = re.fullmatch(r'(?:unit|attn|idx)__(eng|svc_\d+)__(eng|svc_\d+)', str(b.get('lane')))
        if m:
            if type(b.get('bound_stages')) is not int:
                raise ValueError(f'{b["lane"]}: no bound_stages')
            hop[m[1], m[2]] = max(hop.get((m[1], m[2]), 0), b['bound_stages'])       # which lane carries the chain differs: the longest
    need = list(zip(CHAIN, CHAIN[1:])) + list(zip(CHAIN[::-1], CHAIN[::-1][1:]))
    miss = [f'{a} -> {b}' for a, b in need if (a, b) not in hop]
    if miss:
        raise ValueError('Engram round trip unknown, the bind has no lane ' + ', '.join(miss))
    lanes, late = sum(hop[x] for x in need), max(0, hash_wait - 16)
    return dict(lanes=lanes, tap_stages=TAPS_WITH_STAGES * MAX_TAP_STAGES, service=SERVICE + late,
                total=lanes + TAPS_WITH_STAGES * MAX_TAP_STAGES + SERVICE + late)


ENG_RE = r'(?<![\w$])(?<!module )(dsdv_eng_rr(?:_e)?)\s*(?:#\s*\((.*?)\))?\s*(\w+)\s*\('


def bound_return_age(rtl_dir):
    """S81-PLAN-1 11-10 (TOK-VERIFY-1: main schedules 1536, the candidate eng partition is 640): the lookup RETURN_AGE
    of a bind = the explicit .RETURN_AGE(n) on every dsdv_eng_rr / dsdv_eng_rr_e instance in its emitted RTL.  At least
    one instance, every one explicit, all equal; else refuse (never fall back to this module's constant)."""
    import re
    from pathlib import Path
    found = []
    for f in sorted(Path(rtl_dir).glob('*.sv')) + sorted(Path(rtl_dir).glob('*.v')):
        text = f.read_text(errors='replace')
        if 'dsdv_eng_rr' not in text:
            continue
        for m in re.finditer(ENG_RE, text, re.S):
            v = re.search(r'\.RETURN_AGE\s*\(\s*(\d+)\s*\)', m.group(2) or '')
            if v is None:
                raise ValueError(f'bound eng instance {m.group(3)} ({m.group(1)}, {f.name}) has no explicit RETURN_AGE')
            found.append((f.name, m.group(3), int(v.group(1))))
    if not found:
        raise ValueError(f'no dsdv_eng_rr / dsdv_eng_rr_e instance in the bound RTL {rtl_dir}')
    ages = {a for _, _, a in found}
    if len(ages) != 1:
        raise ValueError(f'bound eng instances disagree on RETURN_AGE: {found}')
    return ages.pop(), found


def lat_for(ctx=None):
    """the table the compiler schedules: the bind's own RETURN_AGE under --bound-data (ctx['bound_eng']), else the
    OT_BOUND_DATA bind's (tools that import this table at module level), else main's constant"""
    import os
    from pathlib import Path
    if ctx is not None and ctx.get('bound_eng') is not None:
        return latency(ctx['bound_eng']['return_age'])
    if os.environ.get('OT_BOUND_DATA'):
        return latency(bound_return_age(Path(os.environ['OT_BOUND_DATA']) / 'rtl')[0])
    return latency(RETURN_AGE)


LAT = lat_for()


def check_programme(record, rtl_dir):
    """a compiled programme's Engram table (its bound_eng.json record, or a latency dict) against a bind's RTL;
    raises on any difference (a programme compiled at another RETURN_AGE expects the rows early or late)"""
    lat = record.get('latency', record)
    want = latency(bound_return_age(rtl_dir)[0])
    diff = {k: (lat.get(k), v) for k, v in want.items() if lat.get(k) != v}
    if diff:
        raise ValueError(f'programme Engram latency differs from the bind RTL (programme, bind): {diff}')
    return want


def lower(die, op, ctx):
    t = int(ctx.get('t_issue', 0))
    name = op['op']
    ev = []
    LAT = lat_for(ctx)
    if ctx.get('bound_eng') is not None:
        # an answer that is older than the wait built into the finished core is refused there and raises the fault
        be = ctx['bound_eng']
        try:
            core = core_wait(be.get('plan') or {}, be.get('root'), be.get('core_waits'))
            rt, bad = round_trip(be.get('bind') or {}, core['hash_wait']), None
            if core['return_age'] != LAT['return_age']:
                bad = f'the bound source waits {LAT["return_age"]} edges for Engram answers, the finished core {core["lib"]} {core["return_age"]}'
            elif rt['total'] > core['return_age']:
                bad = (f'Engram answers take up to {rt["total"]} edges ({rt["lanes"]} lanes, {rt["tap_stages"]} tap stages, {rt["service"]} '
                       f'memory without other load), the finished core waits {core["return_age"]}')
        except (OSError, ValueError, KeyError) as x:
            bad = f'{type(x).__name__}: {x}'
        if bad:
            return dict(status='GAP', unit=UNIT, insts=INSTS, bench=BENCH, rows=[], templates=[], gunit_rows=[], svc_jobs=[], files={},
                        events=[], latency=LAT, gap=dict(module='lower_eng', port='u_eng RETURN_AGE', missing=bad))
    if name == 'eng.lead_flit':
        ev.append(dict(cycle=t, inst='u_eng', port='f_ks', dir='in', kind='KS', tag=name, plan_only=True,
                       payload='{start, user, tok, pos} of the token start (tap of the s_7N -> seqhost start lane)'))
    elif name == 'eng.hash':
        ev.append(dict(cycle=t + LAT['win'], inst='u_eng', port='(window -> lookup)', dir='int', kind='ENG', tag=name,
                       plan_only=True, payload='4 compressed ids, slot'))
    else:
        ev.append(dict(cycle=t + LAT['first_fragment'], inst='u_eng', port='vo_s / vo_n (column 6 V rung)', dir='out',
                       kind='XQ', tag=name, plan_only=True, payload='24 XQ x beats idx 24 rank .. +23, 4 fragments each'))
    return dict(status='PARTIAL', unit=UNIT, insts=INSTS, bench=BENCH, rows=[], templates=[], gunit_rows=[],
                svc_jobs=[], files={}, events=ev, latency=LAT, engram_starts=[t] if name == 'eng.hash' else [],   # the start flit is on the die when eng.lead_flit has ended
                gap=dict(module='die netlist (S81-LINK5 / LEAD-S81-G3 G4)', port='u_eng / u_etap_* bindings',
                         missing='dsdv_eng_rr + 16 taps not bound in the 72-frame die yet; closed lookup view is '
                                 'RETURN_AGE 128, needs the RETURN_AGE 512 re-kit (critical tile: coordinator)'))

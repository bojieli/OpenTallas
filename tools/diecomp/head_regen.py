#!/usr/bin/env python3
"""AUTOLOOP/CONS-HEAD 2026-12-03: ONE command that regenerates the HEAD die constants that follow lane latency, from the
HEAD lag record (physical/die_plan/s81_head/autoloop_lag.json) and the plan of the RE-BOUND die (lag is read back from
that plan's lane table, never computed as old + requested delta).

  head_regen.py regen --lag L [--plan P [--sidecar SC] [--plan-root DIRS] [--repo-root DIR] [--event NAME]] --out DIR
                [--root TREE]
      absent / empty / all-zero lag  -> DIR holds byte copies of the committed files; the plan is not read
      lane lag                       -> DIR/physical/die_plan/s81_head/lat/{authority, latency, pkg, PROVENANCE}
                                        DIR/results/uarch/s81_head_die.json
      DIR/head_constants.json        record: every constant, DERIVED or not (and what it needs), lanes that moved
      exit 0 regenerated and every check passes; 1 refused or a check failed (nothing is installed in TREE either way)
  head_regen.py check [--dir DIR] [--root TREE] [--plan P [--sidecar SC]]     one PASS / FAIL line per constant
  head_regen.py mutations [--dir DIR] [--root TREE] [--plan P [--sidecar SC]] constant x mutation x FAIL / UNOBSERVED;
                                        exit 1 if a mutation does not give the verdict its row states

It chains tools/s81_head/head_sched_authority.py (gen) and tools/s81_head_die_model.py; it is not a second authority.
Lag scopes: lane:<type>:<bus> (every lane landing there must have moved by >= delta_cycles against the committed
authority), lane:<type>:<bus>:<lane id> (that one lane of a shared bus; id as in the plan / lane table) and
latch:<type> (0 cycles).  Anything else, and rate / access other than 1, is refused (no consumer).
--lag also takes a die lock (schema diecomp.lock.v0, tools/diecomp/count_align.py plus): every entry with
count_aligned_cycles becomes a per-lane entry; crossings of one lane add.
Not run here: bind, phys kits, START numbers, count-align re-solve (consumer_head_lag.steps.md).  Stdlib only."""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / p) for p in ('tools', 'tools/autoloop', 'tools/s81_head', 'tools/die_plan')]
sys.dont_write_bytecode = True

SCHEMA = 'opentallas.s81_head.lag_regen.v1'
LAT = 'physical/die_plan/s81_head/lat/'
AUTH = LAT + 's81_head_authority.json'
DIE_JSON = 'results/uarch/s81_head_die.json'
LOOPS = LAT + 's81_head_loops.json'
LOCK_SCHEMA = 'diecomp.lock.v0'
OUTPUTS = (AUTH, LAT + 's81_head_latency.json', LAT + 's81_head_lat_pkg.sv', LAT + 'PROVENANCE.json', LOOPS, DIE_JSON)
LAG_FILE = 'physical/die_plan/s81_head/autoloop_lag.json'
RTL = 'rtl/dsrom_sys/s81_head/'
MODEL = 'tools/s81_head_die_model.py'
CAL = 'tools/s81_head/lep_calendar_1113/lep_calendar.py'
BQ_TOOL = 'tools/s81_head/mesh_bq_bound.py'
BQ_STALL, BQ_SPACING = 79, 7          # results/arch/head_rtl4_1026/README.md: the bench point the BQ bound is taken at
HOLD_MIN = 64                         # OWNER 2026-11-02 warm-reset contract: >= 64 recovered edges
PROVIDER_COPIES = ('PIN', 'POUT', 'TXI', 'RXH', 'KCRED')


class Refused(Exception):
    pass


def need(c, msg):
    if not c:
        raise Refused(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


class View:
    """Files of the tree, overlaid by a regeneration directory and by in-memory overrides (mutations)."""

    def __init__(self, root=ROOT, out=None, over=None):
        self.root, self.out, self.over = Path(root), Path(out) if out else None, dict(over or {})

    def text(self, rel):
        if rel in self.over:
            return self.over[rel]
        if self.out and (self.out / rel).is_file():
            return (self.out / rel).read_text()
        return (self.root / rel).read_text()

    def json(self, rel):
        return json.loads(self.text(rel))

    def module(self, rel):
        name = 'headregen_%s_%x' % (Path(rel).stem, id(self))
        m = types.ModuleType(name)
        m.__file__ = str(self.root / rel)
        sys.modules[name] = m
        try:
            exec(compile(self.text(rel), m.__file__, 'exec'), m.__dict__)
        finally:
            del sys.modules[name]
        return m

    def die_model(self):
        m = self.module(MODEL)
        m.authority = lambda: self.json(AUTH)
        return m


# ------------------------------------------------------------------------------------------------ the checks
def _num(view, bad, rel, pattern, what):
    """every match of `pattern` (one integer group) in rel; a pattern that no longer matches is a finding, not a skip"""
    hit = [int(x) for x in re.findall(pattern, view.text(rel), re.M)]
    if not hit:
        bad.append('%s: pattern not found in %s' % (what, rel))
    return hit


def adder_skew(view):
    t = view.text(RTL + 'ot_s81hd_tile_native.sv')
    cut = re.search(r"parameter \[8:0\] CUT\s*=\s*9'b([01_]+)", t)
    sp = re.search(r'parameter integer SPLIT9\s*=\s*(\d+)', t)
    return 1 + cut[1].count('1') + int(sp[1]) if cut and sp else None


SK_COPIES = (
    (RTL + 'ot_s81hd_ctl_core.sv', r'module ot_s81hd_ctl_core #\(parameter integer SK=(\d+)'),
    (RTL + 'ot_s81hd_ctl_hsf0_static.sv', r'module ot_s81hd_ctl_hsf0_static #\(parameter integer SK=(\d+)'),
    (RTL + 'ot_s81hd_xb_ingest.sv', r'^\s*parameter integer SK=(\d+)'),
    (RTL + 'ot_s81hd_xstore_replay.sv', r'^\s*parameter integer SK=(\d+)'),
    ('tools/s81_head/head_native_fullweight.py', r'^SK_CLOSED\s*=\s*(\d+)'),
    ('tools/s81_head/head_ctl_sram_capture_proof.py', r'localparam integer SK=(\d+)'),
    ('tools/s81_head/head_source_model.py', r"8192\+7\*SK; SK(\d+)="),
    (MODEL, r'x_stream_cycles=8192 \+ 7 \* (\d+)'),
)
BQ_COPIES = ((RTL + 'ot_s81hd_mesh_ep_core.sv', r'parameter integer BQ\s*=\s*(\d+)'),
             (RTL + 'ot_s81hd_mesh_split.sv', r'parameter integer BQ\s*=\s*(\d+)'))
HOLD_COPIES = ((RTL + 'ot_s81hd_serdes_link_ls.sv', r'parameter integer HOLD_EDGES = (\d+)'),
               ('tools/s81_head/head_serdes_locksafe_delta.py', r'hold_edges\s*=\s*(\d+)'),
               ('tools/die_plan/head_native_release.py', r"get\('HOLD_EDGES'\) != (\d+)"))
DEADLINE_COPIES = (('tools/s81_head/head_provider_entry_gate.py', r'merge_deadline=(\d+)'),
                   ('tools/s81_head/test_head_entry_schedule.py', r'merge_deadline=(\d+)'))
WINDOW_COPIES = (('tools/s81_head/head_provider_entry_gate.py', r'issue_period=(\d+)'),
                 ('tools/s81_head/test_head_entry_schedule.py', r'issue_period=(\d+)'))


def c_window(view, bad):
    M = view.die_model()
    win = M.CAL['head_window']
    for rel, pat in WINDOW_COPIES:
        for v in _num(view, bad, rel, pat, 'issue_period'):
            if v != win:
                bad.append('%s issue_period %d != die model head window %d' % (rel, v, win))
    lat = view.json(DIE_JSON)['latency']
    if lat['calendar_head_window'] != win:
        bad.append('record calendar_head_window %s != die model %d' % (lat['calendar_head_window'], win))
    if lat['total'] > win:
        bad.append('head latency %d exceeds the calendar window %d' % (lat['total'], win))
    for rel, pat in DEADLINE_COPIES:
        for v in _num(view, bad, rel, pat, 'merge_deadline'):
            if lat['total'] > v:
                bad.append('head latency %d exceeds the merge deadline %d of %s' % (lat['total'], v, rel))


def hub_params(A):
    hit = [c['params'] for v in A['live_contents'].values() for c in v.values() if 'hubc' in str(c.get('module'))]
    if not hit:
        raise Refused('no hub core in the authority')
    return hit[0]


def c_lep(view, bad):
    A = view.json(AUTH)
    import head_loops as L
    bad += ['LEP die-effective tuple record stale: ' + x for x in L.check(view.json(LOOPS), A['lanes'])['stale']]
    tup = A['lep_stage_tuple']
    want = {k: str(v) for k, v in hub_params(A).items() if k in tup}
    if tup != want:
        bad.append('authority lep_stage_tuple differs from hd_lep0N u_core params: %s'
                   % sorted(k for k in tup if tup[k] != want.get(k)))
    for typ, insts in A['live_contents'].items():
        if not typ.startswith('hd_lep0N'):
            continue
        for inst, c in insts.items():
            for k in PROVIDER_COPIES:
                if k in c.get('params', {}) and str(c['params'][k]) != tup.get(k):
                    bad.append('%s.%s %s=%s != tuple %s' % (typ, inst, k, c['params'][k], tup.get(k)))
    C = view.module(CAL)
    with tempfile.NamedTemporaryFile('w', suffix='.json') as f:
        json.dump(A, f)
        f.flush()
        try:
            live = {k: str(v) for k, v in C.live_stages(f.name).params().items()}
        except Exception as e:                      # a tuple the calendar rejects is a finding
            bad.append('lep_calendar.live_stages(): %s' % e)
            return
    if live != tup:
        bad.append('lep_calendar.live_stages() differs from the authority tuple: %s'
                   % sorted(k for k in set(live) | set(tup) if live.get(k) != tup.get(k)))


def c_sk(view, bad):
    sk = adder_skew(view)
    if sk is None:
        bad.append('CUT / SPLIT9 not found in ot_s81hd_tile_native.sv')
        return
    if view.json(AUTH)['adder_skew_sk'] != sk:
        bad.append('authority adder_skew_sk %s != 1+popcount(CUT)+SPLIT9 = %d' % (view.json(AUTH)['adder_skew_sk'], sk))
    for rel, pat in SK_COPIES:
        for v in _num(view, bad, rel, pat, 'SK'):
            if v != sk:
                bad.append('%s SK %d != %d' % (rel, v, sk))


def kcred_bound(view):
    """-> (live KCRED, worst K-link credit round trip of the live stage tuple, per-lane RTTs)"""
    A = view.json(AUTH)
    C = view.module(CAL)
    with tempfile.NamedTemporaryFile('w', suffix='.json') as f:
        json.dump(A, f)
        f.flush()
        s = C.live_stages(f.name)
    rtt = [s.credit_rtt(i) for i in range(4)]
    return s.kcred, max(max(r.values()) for r in rtt), rtt


def c_kcred(view, bad):
    A = view.json(AUTH)
    vals = {'%s.%s' % (t, i): int(c['params']['KCRED']) for t, insts in A['live_contents'].items()
            for i, c in insts.items() if 'KCRED' in c.get('params', {})}
    if len(set(vals.values())) != 1:
        bad.append('KCRED differs between the two ends / pieces: %s' % vals)
    try:
        kc, worst, _ = kcred_bound(view)
    except Exception as e:
        bad.append('KCRED bound: %s' % e)
        return
    for k, v in vals.items():
        if v < worst:
            bad.append('%s KCRED %d < worst K credit round trip %d' % (k, v, worst))
    # the same loops with the die seam lanes in them (head_loops.py): record fresh against the die's lane table
    import head_loops as L
    rec = view.json(LOOPS)
    got = L.check(rec, A['lanes'])
    bad += ['loop record stale: ' + x for x in got['stale']] + got['rule']
    if rec['kcred']['value'] != rec['kcred']['live']:
        bad.append('die needs KCRED %d, live %d: plan row (%s plan_edits) not applied'
                   % (rec['kcred']['value'], rec['kcred']['live'], LOOPS))
    for k, v in vals.items():
        if v < rec['kcred']['need']:
            bad.append('%s KCRED %d < round trip with seam lanes %d' % (k, v, rec['kcred']['need']))


def bq_bound(view):
    return view.module(BQ_TOOL).bound(BQ_STALL, BQ_SPACING)[1]


def c_bq(view, bad):
    req = bq_bound(view)
    for rel, pat in BQ_COPIES:
        for v in _num(view, bad, rel, pat, 'BQ'):
            if v < req:
                bad.append('%s BQ %d < bound %d' % (rel, v, req))
    for typ, insts in view.json(AUTH)['live_contents'].items():
        for inst, c in insts.items():
            if 'BQ' in c.get('params', {}) and int(c['params']['BQ']) < req:
                bad.append('%s.%s BQ %s < bound %d' % (typ, inst, c['params']['BQ'], req))


def c_hold(view, bad):
    for rel, pat in HOLD_COPIES:
        for v in _num(view, bad, rel, pat, 'HOLD_EDGES'):
            if v < HOLD_MIN:
                bad.append('%s HOLD_EDGES %d < %d' % (rel, v, HOLD_MIN))
    live = [(t, i, int(c['params']['HOLD_EDGES'])) for t, insts in view.json(AUTH)['live_contents'].items()
            for i, c in insts.items() if 'HOLD_EDGES' in c.get('params', {})]
    if not live:
        bad.append('no live HOLD_EDGES parameter in the authority')
    bad += ['%s.%s HOLD_EDGES %d < %d' % (t, i, v, HOLD_MIN) for t, i, v in live if v < HOLD_MIN]


def c_die_model(view, bad):
    M = view.die_model()
    rows = M.model()['latency']
    rec = view.json(DIE_JSON)['latency']
    for k in sorted(set(rows['rows']) | set(rec['rows'])):
        if rows['rows'].get(k) != rec['rows'].get(k):
            bad.append('record row %s %s != model %s' % (k, rec['rows'].get(k), rows['rows'].get(k)))
    for k in ('total', 'vs_calendar', 'ar_share'):
        if rows[k] != rec[k]:
            bad.append('record %s %s != model %s' % (k, rec[k], rows[k]))
    A = view.json(AUTH)
    lanes = A['lanes']
    # independent of the model: the spine path of the authority's own lane table, and the plan parameters it copies
    sys.path.insert(0, str(view.root / 'tools/s81_head'))
    import head_sched_authority as H
    worst = max(H.spine_paths(lanes).values())
    if worst != A['spine_lane_cycles_worst']:
        bad.append('authority spine_lane_cycles_worst %d != its lane table %d' % (A['spine_lane_cycles_worst'], worst))
    levels = sum(1 for k in lanes if re.fullmatch(r'sp_x\d+', k))
    if rec['rows'].get('spine_merge_fire') != 2 * levels:
        bad.append('spine_merge_fire %s != 2 x %d spine levels of the lane table' % (rec['rows'].get('spine_merge_fire'), levels))
    params = A['live_contents']['hd_tile']['u_core']['params']
    for k, v in M.TILE_PIPE.items():
        if int(params.get(k, -1)) != v:
            bad.append('die model TILE_PIPE %s=%d != plan hd_tile %s' % (k, v, params.get(k)))


CHECKS = (('calendar_window', c_window), ('lep_stage_tuple', c_lep), ('adder_skew_sk', c_sk), ('kcred', c_kcred),
          ('bq', c_bq), ('hold_edges', c_hold), ('die_model', c_die_model))


def run_checks(view, only=None):
    out = {}
    for name, fn in CHECKS:
        if only and name != only:
            continue
        bad = []
        try:
            fn(view, bad)
        except Exception as e:
            bad.append('check raised %s: %s' % (type(e).__name__, e))
        out[name] = bad
    return out


def plan_check(view, plan, sidecar):
    """the plan being gated vs the authority of the view: -> findings"""
    import head_sched_authority as H
    A = view.json(AUTH)
    new = H.derive(plan, sidecar, A['plan']['event'])
    bad = []
    import head_loops as L
    raw = json.loads(Path(plan).read_text())
    now = L.derive(raw, L.lane_table(raw), view.root)
    rec = view.json(LOOPS)
    for k in ('kcred', 'loops', 'die_effective', 'coll0_provider_lanes'):
        if now[k] != rec[k]:
            bad.append('plan credit loops (%s) differ from the record' % k)
    for k in ('lanes', 'lep_stage_tuple', 'live_contents', 'adder_skew_sk', 'mesh_worst_on_die_cycles',
              'spine_lane_cycles_worst', 'tile_straps_sha256'):
        if new[k] != A[k]:
            bad.append('plan %s differs from the authority' % k)
    return bad


# ------------------------------------------------------------------------------------------------ regen
def lock_lag(lock):
    """die lock -> lag table with per-lane scopes; an entry of a form this consumer cannot read is refused"""
    need(lock.get('die') == 'HEAD', 'lock is for die %s' % lock.get('die'))
    entries = []
    for key, e in sorted(lock['entries'].items()):
        c = e.get('count_aligned_cycles')
        need(c and str(e.get('lag_scope', '')).startswith('lane:') and e.get('lane'),
             'lock entry %s: only count-align lane entries are read (NO-CONSUMER)' % key)
        d = c['to'] - c['from']
        need(d >= 0, 'lock entry %s removes cycles' % key)
        entries.append(dict(type=e['lag_scope'].split(':')[1], scope='%s:%s' % (e['lag_scope'], e['lane']),
                            delta_cycles=d, rate=e.get('rate', 1), access_cycles=e.get('access_cycles', 1),
                            request=key, generator_args=[]))
    total = {}
    for e in entries:
        lane = e['scope'].rsplit(':', 1)[1]
        total[lane] = total.get(lane, 0) + e['delta_cycles']
    stated = {k: v['delta_cycles'] for k, v in (lock.get('lag_delta_per_lane') or {}).items()}
    need(not stated or stated == total, 'lock lag_delta_per_lane differs from its entries')
    return dict(die='HEAD', entries=entries)


def load_active(lag_path):
    """-> (active lag entries, all entries).  Absent file or empty / all-zero table: ([], ...)"""
    import cutreq
    if not lag_path or not Path(lag_path).exists():
        return [], []
    head = json.loads(Path(lag_path).read_text()) if Path(lag_path).stat().st_size else {}
    t = lock_lag(head) if head.get('schema') == LOCK_SCHEMA else cutreq.load_lag(str(lag_path))
    need(t['die'] == 'HEAD', 'lag record is for die %s' % t['die'])
    act = []
    for e in t['entries']:
        if (e['delta_cycles'], e['rate'], e['access_cycles']) == (0, 1, 1):
            continue
        need(e['rate'] == 1 and e['access_cycles'] == 1,
             '%s: rate %d / access %d has no HEAD consumer (NO-CONSUMER)' % (e['scope'], e['rate'], e['access_cycles']))
        s = e['scope'].split(':')
        need(len(s) in (3, 4) and s[0] == 'lane', '%s: scope has no HEAD consumer (NO-CONSUMER)' % e['scope'])
        act.append(e)
    return act, t['entries']


def read_back(raw, base_lanes, entries):
    """lanes of the re-bound plan vs the base table; every lane a requested scope names must have moved."""
    from rows_autoloop_lane import dst_lanes
    need(isinstance(raw.get('latency', {}).get('lanes'), dict), 'plan has no latency.lanes table: not a re-bound plan')
    now = {k: v['cycles'] for k, v in raw['latency']['lanes'].items()}
    want = {}
    for e in entries:
        _, tn, bus, *one = e['scope'].split(':')
        ids = dst_lanes(raw, tn, bus)
        need(ids, '%s: no lane lands there' % e['scope'])
        if one:
            need(one[0] in ids, '%s: lane %s does not land on that bus' % (e['scope'], one[0]))
            ids = one
        for i in ids:
            want[i] = want.get(i, 0) + e['delta_cycles']
    short = sorted(i for i, d in want.items() if now.get(i, 0) - base_lanes.get(i, 0) < d)
    need(not short, 'the plan does not carry the requested stages (die not re-bound, or already consumed): %s' % short[:8])
    return {i: dict(before=base_lanes.get(i), after=now.get(i), requested=want.get(i, 0))
            for i in sorted(set(now) | set(base_lanes)) if now.get(i) != base_lanes.get(i)}


def constants(view):
    """the record: value and derivation of every constant of the census"""
    A = view.json(AUTH)
    M = view.die_model()
    lat = view.json(DIE_JSON)['latency']
    kc, worst, rtt = kcred_bound(view)
    return dict(
        calendar_window=dict(value=M.CAL['head_window'], status='NOT DERIVABLE FROM LAG',
                             needs='the system token-pass calendar (position period); consumer = margin below',
                             merge_deadline_margin_cycles=min(int(x) for rel, pat in DEADLINE_COPIES
                                                              for x in re.findall(pat, view.text(rel))) - lat['total'],
                             margin_cycles=M.CAL['head_window'] - lat['total']),
        lep_stage_tuple=dict(value=A['lep_stage_tuple'], die_effective=view.json(LOOPS)['die_effective'],
                             status='native stages DERIVED from the plan hub params; die-effective KRX / TXI DERIVED from the lane table',
                             lane_lag_moves_it='die-effective only'),
        adder_skew_sk=dict(value=adder_skew(view), status='DERIVED from RTL CUT / SPLIT9 (adder depth)',
                           lane_lag_moves_it=False),
        kcred=dict(value=kc, lower_bound_native=worst, rtt_native=rtt, with_seam_lanes=view.json(LOOPS)['kcred'],
                   status='DERIVED from the lane table and plan K stages (head_loops.py)', lane_lag_moves_it=True),
        bq=dict(rtl_default=7, live={'%s.%s' % (t, i): c['params']['BQ'] for t, v in A['live_contents'].items()
                                     for i, c in v.items() if 'BQ' in c.get('params', {})},
                lower_bound=bq_bound(view), status='NOT DERIVABLE FROM LAG: needs replay stall S and record spacing T '
                '(bound at S=%d T=%d)' % (BQ_STALL, BQ_SPACING), lane_lag_moves_it=False),
        hold_edges=dict(value=HOLD_MIN, status='NOT DERIVABLE FROM LAG: owner warm-reset contract (>= 64 edges)',
                        lane_lag_moves_it=False),
        die_model=dict(rows=lat['rows'], total=lat['total'], vs_calendar=lat['vs_calendar'],
                       status=dict(x_fill_and_return='DERIVED: geometry estimate + (spine lane worst - %d)' % M.SPINE_LANE_CYCLES_BASE,
                                   rank_merge='DERIVED: mesh lanes of the authority',
                                   xb_ingress='NOT DERIVABLE: protocol beats, the model counts no die lane',
                                   bundle='NOT DERIVABLE: tile-internal RTL latency (bench measured)',
                                   tile_merge_pipe='NOT LAG: plan hd_tile CMP_STAGES x chain',
                                   spine_merge_fire='NOT LAG: 2 x spine levels',
                                   mtp_seq_token_former='NOT DERIVABLE: ctl-internal literal',
                                   out_hop_issue='NOT DERIVABLE: literal; the model counts no ctl->hop die lane')))


def slack_line(view):
    lat = view.json(DIE_JSON)['latency']
    return 'calendar slack %d cycles (window %d - composed head latency %d)' % (
        lat['calendar_head_window'] - lat['total'], lat['calendar_head_window'], lat['total'])


def regen(a):
    root, out = Path(a.root).resolve(), Path(a.out).resolve()
    need(not out.exists() or not any(out.iterdir()), '--out %s is not empty' % out)
    need(out != root, '--out must not be the tree')
    lag = a.lag if a.lag else str(root / LAG_FILE)
    act, entries = load_active(lag)
    moved = {}
    if not act:
        for rel in OUTPUTS:
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / rel, out / rel)
    else:
        need(a.plan, 'a lane lag needs --plan (the re-bound die plan): lag is read back, never predicted')
        sidecar = a.sidecar or str(Path(a.plan).with_name('source_sidecar.json'))
        raw = json.loads(Path(a.plan).read_text())
        old = json.loads((root / AUTH).read_text())
        need(raw['die']['period_ps'] == old['plan']['period_ps'], 'the plan period differs from the committed authority: '
             'a period change is not a lane lag')
        moved = read_back(raw, old['lanes'], act)
        gen_authority(out / LAT, a.plan, sidecar, a.event, a.plan_root, a.repo_root)
        import head_loops as L
        loops = L.derive(raw, L.lane_table(raw), root)
        loops['plan_sha256'] = sha(Path(a.plan).read_bytes())
        (out / LOOPS).write_text(L.dumps(loops))
        view = View(root, out)
        payload = json.dumps(view.die_model().model(), indent=2, allow_nan=False) + '\n'
        (out / DIE_JSON).parent.mkdir(parents=True, exist_ok=True)
        (out / DIE_JSON).write_text(payload)
    view = View(root, out)
    found = run_checks(view)
    changed = [rel for rel in OUTPUTS if (out / rel).read_bytes() != (root / rel).read_bytes()]
    rec = dict(schema=SCHEMA, die='HEAD', lag=dict(path=str(lag), exists=Path(lag).exists(), entries=len(entries), active=len(act)),
               plan=str(a.plan) if act else None, moved_lanes=moved, changed_outputs=changed,
               outputs={rel: sha((out / rel).read_bytes()) for rel in OUTPUTS}, constants=constants(view),
               checks={k: ('PASS' if not v else v) for k, v in found.items()})
    (out / 'head_constants.json').write_text(json.dumps(rec, indent=1, sort_keys=True) + '\n')
    fail = [k for k, v in found.items() if v]
    print('HEAD_REGEN ' + slack_line(view))
    for k in fail:
        for b in found[k]:
            print('HEAD_REGEN FINDING %s: %s' % (k, b))
    print('HEAD_REGEN %s lag active %d lanes moved %d outputs changed %d -> %s'
          % ('FAIL' if fail else 'PASS', len(act), len(moved), len(changed), out))
    return 1 if fail else 0


def gen_authority(latdir, plan, sidecar, event, plan_root, repo_root):
    """head_sched_authority.py gen with its output directory redirected to `latdir`"""
    import head_sched_authority as H
    keep = H.LAT, H.AUTH, dict(os.environ)
    latdir.mkdir(parents=True, exist_ok=True)
    H.LAT, H.AUTH = latdir, latdir / 's81_head_authority.json'
    try:
        if plan_root:
            os.environ['OT_PLAN_ROOT'] = plan_root
        if repo_root:
            os.environ['OT_REPO_ROOT'] = repo_root
        H.gen(argparse.Namespace(plan=Path(plan).resolve(), sidecar=Path(sidecar).resolve(), event=event))
    finally:
        H.LAT, H.AUTH = keep[0], keep[1]
        os.environ.clear()
        os.environ.update(keep[2])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('regen')
    r.add_argument('--lag'); r.add_argument('--out', required=True); r.add_argument('--plan'); r.add_argument('--sidecar')
    r.add_argument('--plan-root'); r.add_argument('--repo-root'); r.add_argument('--event', default='autoloop-lag')
    r.add_argument('--root', default=str(ROOT))
    for name in ('check', 'mutations'):
        c = sub.add_parser(name)
        c.add_argument('--dir'); c.add_argument('--root', default=str(ROOT)); c.add_argument('--plan'); c.add_argument('--sidecar')
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'regen':
            return regen(a)
        need(not a.plan or a.sidecar, '--plan needs --sidecar')
        if a.cmd == 'mutations':
            import head_regen_mutations as MU
            return MU.report(a.root, a.dir, a.plan, a.sidecar)
        view = View(a.root, a.dir)
        found = run_checks(view)
        if a.plan:
            found['plan_vs_authority'] = plan_check(view, a.plan, a.sidecar)
        print('HEAD_REGEN_CHECK ' + slack_line(view))
        for k, v in found.items():
            print('HEAD_REGEN_CHECK %-18s %s' % (k, 'PASS' if not v else 'FAIL'))
            for b in v:
                print('    ' + b)
        return 1 if any(found.values()) else 0
    except (Refused, LookupError, ValueError) as e:
        print('HEAD_REGEN REFUSED %s' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main())

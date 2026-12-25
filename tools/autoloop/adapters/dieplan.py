#!/usr/bin/env python3
"""AUTOLOOP shared library of the die_plan-family adapters (QC, HEAD).  Use qc.py / head.py.

  <die>.py probe --type T [--plan PLAN]
  <die>.py apply --request cut_request.json --out DIR [--plan PLAN] [--root REPO] [--no-lag-table]

PLAN defaults to <request kit dir>/kit_plan.json (the die plan the kit was generated from).  Constructs:
  latch  a request that starts at a core-input lockup / pad (u_lk_nk_* / u_pc_nk_*) of the type (any family, the macro
         rst_n lockup included): remove the lockups and their HB4 pads (0 cycles).  Exactness: exact_check's netlist rule
         with exact_lockup.py on the kit's real bound RTL, liberty and SDC (fetched from the kit).  Lane constructs carry
         no netlist proof yet, so exact_check fails them (NO-STRUCTURAL).
  reseat (x_action=reseat, 0 cycles, netlist unchanged) re-place the pad-rank seats of one input bus (plan relay_sites,
         tools/autoloop/reseat.py) when a planned leg, routed round the hard cores, is over 405 um.  Asked as construct
         "reseat"; with AUTOLOOP_RESEAT=1 also tried first for a distance-dominated stage ask on a pad chain.  Exactness
         (exact.x_reseat, exact_reseat.py): plan differs in those seats only; bound netlist identity after the row gate.
  lane   a stage for a hop INSIDE an input lane pad chain (u_bin_<bus> / u_lpad_<bus> -> u_lpad_<bus>): +n on every lane into that bus on
         every instance (lane min_cycles).  Consumers (family level): plan latency table -> bind lane pads, LATCHECK,
         latency_consumers.  Die-level calendars belong to DIECOMP; this adapter states the lag and stops at the table.
  cb16   (QC) a lane stage into a cb* partition: applied only with its consumer, the CB16 phase re-solve (cb16.py /
         tools/die_plan/qc_cb16_resolve.py on the die's live bind); without it NO-CONSUMER.
  mcp    (action x_action=mcp, asked construct multicycle) C-cycle access between EXISTING registers (form A): only when
         the measured zero-wire delay of the bundle exceeds the period (under it the case is re-placement, not a
         constraint); SDC from the plan row through emit.py (rows_autoloop_lane scope mcp:), lag 0 / access_cycles C,
         exactness = exact_mcp.py enable lint on the kit netlist (equivalence PENDING until it passes).  Form B (an RTL
         parameter that makes the access 2-cycle) has no knob on this die.
Everything else is REFUSED with a code.  Exit 0 all APPLIED/WIDENED/ALREADY, 3 any REFUSED, other tool error.
"""
import argparse
import copy
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'die_plan'))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ROW = 'tools/die_plan/rows_autoloop_lane.py'    # applied by dieplan_rebuild.py through the row gate
BENCH = 'tools/autoloop/adapters/dieplan_bench.py'
RESEAT_CHECK = 'tools/autoloop/exact_reseat.py'
PRICE = {'tok_s_pct': -0.03, 'basis': 'DERIVED'}      # one lane cycle (TIMING-FUNDAMENTAL 12-03 section 6, per lane class)

PAD = re.compile(r'(?:^|[./])u_(lpad|bin)_([A-Za-z0-9_]+?)(?:\.(?:r\[(\d+)\]|r|q)(?![A-Za-z0-9_])|/|\[|$)')
LATCH = re.compile(r'(?:^|[./])u_(?:lk|pc)_nk_')


class Die:
    def __init__(self, name, tool, reduction_types=None):
        self.name = name
        self.tool = tool
        # partition types whose input lanes are legs of a fixed-phase reduction tree (CB16): a lane stage there needs the
        # whole-tree phase re-solve (physical/die_plan/qwen_compute/bind/cb16_dag.py on a rebound die), not run by any row
        self.reduction = re.compile(reduction_types) if reduction_types else None


def strip_inst(s):
    return re.sub(r'\$_[A-Z0-9_]+_.*$', '', s or '')


def endpoints(bundle):
    return [strip_inst((bundle.get(k) or {}).get('inst', '')) + '/' + (bundle.get(k) or {}).get('pin_or_port', '')
            for k in ('from', 'to')]


def find_pad(q):
    """-> (bus, after rank | None) ONLY for a hop inside one input lane pad chain (u_bin_<bus> / u_lpad_<bus> rank ->
    u_lpad_<bus> rank): a new pad rank splits that hop and nothing else.  A path that leaves the pad (u_lpad.q -> a rank
    of the partition), or that ends before it (input port -> landing ring / in-boundary flop), is NOT shortened by lane
    latency: None.  after = the failing hop's start rank (-1 = in-boundary flop -> r[0])."""
    frm, to = endpoints(q['bundle'])
    mf, mt = PAD.search(frm), PAD.search(to)
    if not (mf and mt and mt.group(1) == 'lpad' and mf.group(2) == mt.group(2)):
        return None
    bus = mt.group(2)
    if mf.group(1) == 'bin':
        return bus, -1
    return bus, (int(mf.group(3)) if mf.group(3) is not None else worst_rank(q, bus))


def worst_rank(q, bus):
    """rank of the launch flop of the worst path when the bundle names the whole pad array (CORE classify: u_lpad_<bus>.r)"""
    wp = q['evidence'].get('worst_path') or ['']
    m = re.search(r'u_lpad_%s\.r\[(\d+)\]\[' % re.escape(bus), wp[0])
    return int(m.group(1)) if m else None


def refuse(rid, reason, widen=None):
    r = {'id': rid, 'status': 'REFUSED', 'reason': reason}
    if widen:
        r['widen_to'] = widen
    return r


def distance_share(q):
    """wire + buffer share of the data delay of the worst path (None when the report gives none)"""
    e = q['evidence']
    d = e.get('x_data_ps') or 0
    return ((e.get('x_wire_ps') or 0) + (e.get('x_buf_ps') or 0)) / d if d else None


def ps_per_um(q):
    """measured wire + buffer delay per um of the failing path itself"""
    e = q['evidence']
    um = e.get('x_detour_path_um') or e.get('path_um') or e.get('dist_um') or 0
    return ((e.get('x_wire_ps') or 0) + (e.get('x_buf_ps') or 0)) / um if um else None


def reseat_info(raw, type_id, q):
    """-> (bus, solve report) when the bundle is a pad chain with seats to move, else (None, why)"""
    import reseat as RS
    p = find_pad(q)
    if p is None:
        return None, ('no seat solver for %s -> %s: only input pad chains u_lpad_<bus>.r[k] are re-seated (a seat move of '
                      'other registers needs a placement-solver field the plan generator does not have)' % tuple(endpoints(q['bundle'])))
    try:
        r = RS.solve(raw['partition_types'][type_id], p[0])
    except RS.ReseatError as x:
        return None, str(x)
    if not r['sites']:
        return None, ('every seated leg of u_lpad_%s is within %.0f um round the cores (or cannot be shortened): the seats '
                      'are not the cause' % (p[0], RS.REACH_UM))
    return p[0], r


def reseat_first(q):
    """opt-in: a distance-dominated stage ask is tried as a 0-cycle re-seat first"""
    return (os.environ.get('AUTOLOOP_RESEAT') == '1' and q['construct'] == 'stage' and q['family'] != 'RESET'
            and not LATCH.search(endpoints(q['bundle'])[0]) and (distance_share(q) or 0) >= 0.5)


def zero_wire_ps(q, records):
    """worst CELL-ONLY delay (data minus wire; keeps repair buffers: an upper bound of the zero-wire delay) of the
    measured paths of the bundle: evidence x_zero_wire_ps, else records.json next to the request.  None = unmeasured."""
    z = (q.get('evidence') or {}).get('x_zero_wire_ps')
    if z is not None:
        return float(z)
    wp = (q.get('evidence') or {}).get('worst_path') or []
    if not wp or not records:
        return None
    start, end = mcp_glob(wp[0]), mcp_glob(wp[-1])
    hits = [r for r in records if mcp_glob(r.get('start', '')).split('/')[0] == start.split('/')[0]
            and mcp_glob(r.get('end', '')).split('/')[0] == end.split('/')[0]]
    vals = [r['cell'] if 'cell' in r else r['data'] - r['wire'] for r in hits
            if 'cell' in r or ('data' in r and 'wire' in r)]
    return max(vals) if vals else None


def mcp_glob(point):
    """a timing point (flop pin, or macro "inst/pin[3]") -> the register / macro-pin glob of the whole word"""
    p = strip_inst(point)
    if '$_' not in point and '/' in point:
        inst, pin = p.rsplit('/', 1)
        if pin in ('D', 'Q', 'QN', 'CLK'):
            p = inst
        else:
            return '%s/%s*' % (inst, re.sub(r'\[.*$', '', pin))
    else:
        p = re.sub(r'/(D|Q|QN|CLK)$', '', p)
    return re.sub(r'(\[\d+\])+$', '', p).split('[')[0] + '*'


def mcp_result(die, type_id, q, records, period):
    rid = q['id']
    c = q['ask'].get('access_cycles') or q['ask'].get('rate')
    if not c or c < 2:
        return refuse(rid, 'NO-GENERATOR-KNOB: a multicycle ask needs access_cycles >= 2')
    if q['construct'] == 'rate':
        return refuse(rid, 'LOOP-NEEDS-RATE: rate 1/C needs a phase enable in the RTL (form B); no such parameter on this die')
    z = zero_wire_ps(q, records)
    if z is None:
        return refuse(rid, 'NO-GENERATOR-KNOB: ZERO-WIRE-UNMEASURED: no cell-only delay for this bundle')
    if z <= period:
        return refuse(rid, 'NO-GENERATOR-KNOB: REPLACE-NOT-MCP: cell-only delay %.0f ps <= period %.0f ps; the miss is wire '
                      'or clock: re-placement, not a timing exception' % (z, period))
    wp = q['evidence'].get('worst_path') or []
    if len(wp) < 2:
        return refuse(rid, 'NO-GENERATOR-KNOB: the request names no worst path to take the from / to sets from')
    frm, to = mcp_glob(wp[0]), mcp_glob(wp[-1])
    if '/' in frm:
        return refuse(rid, 'NO-GENERATOR-KNOB: the path launches at %s, not at a register of the partition' % wp[0])
    name = re.sub(r'\W+', '_', q['bundle']['name']).strip('_')
    return {'id': rid, 'status': 'APPLIED', 'x_action': 'mcp',
            'reason': 'form A: %d-cycle access %s -> %s (existing registers; equivalence PENDING until exact_mcp passes)'
                      % (c, frm, to),
            'x_mcp': {'name': name, 'c': c, 'from': [frm], 'to': [to], 'form': 'A', 'x_zero_wire_ps': z},
            'x_equivalence': 'PENDING',
            'generator': {'tool': ROW, 'args': ['--die', die.name, '--from', frm, '--to', to]},
            'cut': {'bundles': [{'name': q['bundle']['name'], 'bits': q['bundle']['bits']}],
                    'instances': 'all instances of the type'},
            'lag': [{'scope': 'mcp:%s:%s' % (type_id, name), 'delta_cycles': 0, 'rate': 1, 'access_cycles': c}],
            'price': {'tok_s_pct': 0.0, 'basis': 'DERIVED'}}


def decide(die, raw, type_id, q, cb16=False):
    """-> ('latch', None) | ('lane', (bus, after, stages, lane ids)) | ('refuse', result)"""
    import rows_autoloop_lane as R
    rid, fam, con = q['id'], q['family'], q['construct']
    frm, to = endpoints(q['bundle'])
    t = raw['partition_types'][type_id]
    if con == 'reseat' and not LATCH.search(frm):
        bus, info = reseat_info(raw, type_id, q)
        if bus is None:
            return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: ' + info)
        return 'reseat', (bus, info)
    if reseat_first(q):
        bus, info = reseat_info(raw, type_id, q)
        if bus is not None:
            return 'reseat', (bus, info)
    if LATCH.search(frm):
        c = (raw.get('clock') or {}).get('core_input_lockup')
        if c and type_id not in (c.get('no_latch') or []):
            return 'latch', None
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: %s has no core-input lockup left to remove; the residual pad path '
                                'needs a seat change' % type_id)
    if fam == 'RESET' or con == 'reset':
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: no registered reset-tree rank row for the %s wavefront reset' % die.name)
    if fam == 'LOOP' or q['evidence'].get('loop_true') is True:
        return 'refuse', refuse(rid, 'LOOP-NEEDS-RATE: a true loop through the hard cores; no schedule regeneration and no '
                                'phase-enable knob for this die')
    if q['ask'].get('x_outside_loop'):
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: the ask requires a stage proven outside a loop; this adapter has no '
                                'loop membership for lane pads')
    if con != 'stage':
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: only the register stage on an input lane pad and the lockup form '
                                'are generated (asked %s / %s)' % (fam, con))
    p = find_pad(q)
    if p is None:
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: %s -> %s is not a hop inside one input lane pad chain; added lane '
                                'latency does not shorten it, and ranks inside the partition need their own RTL / seat row'
                                % (frm, to))
    bus, after = p
    if bus not in {b['name'] for b in t.get('buses', []) if b.get('dir') == 'in'}:
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: %s has no input bus %s' % (type_id, bus))
    ids = R.dst_lanes(raw, type_id, bus)
    if not ids:
        return 'refuse', refuse(rid, 'NO-GENERATOR-KNOB: no lane lands on %s.%s' % (type_id, bus))
    if die.reduction and die.reduction.fullmatch(type_id) and not cb16:
        return 'refuse', refuse(rid, 'NO-CONSUMER: %s.%s is a leg of the fixed-phase CB16 reduction tree (both legs of a node '
                                'must arrive on one edge); the lag needs the whole-tree phase re-solve on a rebound die'
                                % (type_id, bus), widen='cb16 phase re-solve (die level, lane DIECOMP)')
    return 'lane', (bus, after, q['ask']['stages'], ids)


# register-count parameters of leaf masters (plan form: partition_types[T].leaf_params): the rank pairs of the stage and
# the output pins the added edge delays (qfd_dv_s5_red2p1_leaf header: red_* and fault +1, rd_v exact, busy covers)
LEAF_KNOBS = {'qfd_dv_s5_red2p1_leaf': dict(param='IN_STAGES', default=2, ranks={('ir', 'ic'), ('ir', 'ir')},
                                          outputs=['red_we', 'red_addr', 'red_data', 'fault'])}
INREG = re.compile(r'^u_bound\.(u_[A-Za-z0-9_]+)\.([A-Za-z_]\w*)')


def leaf_bind_dir(die):
    """the die's finished bind readable on this host: $AUTOLOOP_LEAF_BIND, else the wave config's bind_out"""
    d = os.environ.get('AUTOLOOP_LEAF_BIND')
    if not d and die.name == 'QC':
        try:
            c = json.load(open(os.path.join(os.environ.get('OT_COORD') or os.path.expanduser('~/coord'), 'autopilot/kit_wave.json')))
            d = c['dies']['qwen_compute']['kit_rtl']['bind_out']
        except (OSError, ValueError, KeyError):
            return None
    return d if d and BF.exists(os.path.join(d, 'bind_sinks.json')) else None


def in_partition(die, raw, tn, q, bound_text):
    """requests whose path is inside the partition -> a REFUSED result with the exact reason, or None (not such a path).
    (a) both ends in one leaf with a register-count parameter: the lag consumer (leaf_consumer.py) decides;
    (b) input lane pad output -> a leaf register: the word closure (stage_cut.py) decides."""
    frm, to = endpoints(q['bundle'])
    mf, mt = INREG.match(frm), INREG.match(to)
    if not mt or not bound_text:
        return None
    import leaf_consumer as LC
    import stage_cut as SC
    rid = q['id']
    inst = mt.group(1)
    mm = re.search(r'(?m)^[ \t]*([A-Za-z_]\w*)[ \t]*(?:#[ \t]*\([^;\n]*\))?[ \t]+%s[ \t]*\(' % re.escape(inst), bound_text)
    if not mm:
        return None
    master = mm.group(1)
    knob = LEAF_KNOBS.get(master)
    if mf and mf.group(1) == inst and knob and (mf.group(2), mt.group(2)) in knob['ranks']:
        local = inst
        entry = dict(type=tn, scope='leafparam:%s:%s:%s' % (tn, local, knob['param']), delta_cycles=q['ask'].get('stages', 1),
                     rate=1, access_cycles=1, request='%s/0/%s' % (tn, rid),
                     generator_args=['--value', str(knob['default'] + q['ask'].get('stages', 1)), '--outputs', ','.join(knob['outputs'])])
        head = '%s %s: %s %d -> %d' % (master, inst, knob['param'], knob['default'], knob['default'] + q['ask'].get('stages', 1))
        bind = leaf_bind_dir(die)
        if not bind:
            return refuse(rid, 'NO-CONSUMER: %s; no finished bind of the die readable on this host to find its readers' % head)
        load = lambda f: json.load(open(os.path.join(bind, f)))
        try:
            LC.consume(entry, raw, load('bind_names.json'), BF.load(os.path.join(bind, 'bind_sinks.json')), load('bind_latency_consumers.json')['contracts'])
        except LC.Refused as e:
            r = refuse(rid, str(e).replace('NO-CONSUMER: ', 'NO-CONSUMER: %s; ' % head, 1))
            r['x_leaf'] = dict(entry=entry, readers=getattr(e, 'record', {}).get('readers'))
            return r
        return refuse(rid, 'NO-GENERATOR-KNOB: %s has a latency reader, but the response block of a leaf-parameter stage '
                      '(exact.x_instage) is not wired yet' % head)
    pad = PAD.search(frm)
    if pad and pad.group(1) == 'lpad' and not PAD.search(to):
        port = 'd' if re.search(r'(?ms)\b%s[ \t]*\([^;]*?\.d\(' % re.escape(inst), bound_text) else None
        if not port:
            return None
        c = SC.closure(bound_text, [(inst, port)], q['ask'].get('stages', 1))
        if c['reason'].startswith('INEXACT-AS-ASKED'):
            r = refuse(rid, c['reason'] + '; closure: %d leaf-port words, %d flattened readers' % (len(c['words']), c['n_other_readers']),
                       widen='whole input set of the partition: %s' % ', '.join(c['lanes']))
            return r
        return refuse(rid, c['reason'])
    return None


def sha12(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()[:12]


def imports(root):
    for p in (os.path.join(root, 'tools/die_plan'), os.path.join(root, 'tools/autoloop')):
        if p not in sys.path:
            sys.path.insert(0, p)


def fetch(host, remote, local):
    """a kit file onto this host (the driver applies on the hub, the kit lives on its build host) -> local path or None"""
    if os.path.exists(local):
        return local
    os.makedirs(os.path.dirname(local), exist_ok=True)
    if os.path.isfile(remote):
        shutil.copyfile(remote, local)
        return local
    r = subprocess.run(['scp', '-q', '-o', 'ControlPath=none', '-o', 'ConnectTimeout=10', '%s:%s' % (host, remote), local],
                       capture_output=True, timeout=900)
    return local if r.returncode == 0 and os.path.isfile(local) else None


def lockup_proof(raw, tn, kit_get):
    """the x_structural.lockups block from the kit's own bound RTL, cells, SDC and TT liberty; None when one is missing"""
    cores = sorted({c['module'] for c in raw['partition_types'][tn].get('hard_cores', [])})
    want = dict(bound='rtl/%s_bound.sv' % tn, cells='rtl/bind_cells.sv', sdc='constraint.sdc')
    got = {k: kit_get(v) for k, v in want.items()}
    libs = {c: kit_get('macros/%s_tt.lib' % c) for c in cores}
    if not cores or not all(got.values()) or not all(libs.values()):
        return None
    return dict(got, libs=libs, match='u_lk_nk_', clock_port='clk', type=tn)


def run_apply(die, req, raw, plan_path, out, root=ROOT, lag_table=True, kit_get=None, records=None):
    """library entry: -> response dict (also writes OUT/cut_response.json, OUT/plan.json, OUT/lag.json, the lag table)"""
    imports(root)
    import cutreq
    import rows_autoloop_lane as R
    if req['die'] != die.name:
        raise SystemExit('%s adapter: request is for die %s' % (die.name, req['die']))
    tn = req['type']
    if tn not in raw['partition_types']:
        raise SystemExit('%s adapter: plan has no type %s' % (die.name, tn))
    os.makedirs(out, exist_ok=True)
    results, lanes_seen, latch_done, seats_seen = [], {}, False, {}
    cb, inp = None, None
    if die.reduction and die.reduction.fullmatch(tn):
        import cb16 as cb
    have = cb.configured() if cb else None
    bound = kit_get('rtl/%s_bound.sv' % tn) if kit_get else None
    bound_text = open(bound, errors='replace').read() if bound else ''
    period = float(req['clock']['period_ps'])
    for q in req['requests']:
        if q['construct'] in ('multicycle', 'rate'):       # only a request that ASKS for it; stage / lockup asks unchanged
            results.append(mcp_result(die, tn, q, records, period))
            continue
        special = None if (LATCH.search(endpoints(q['bundle'])[0]) or q['construct'] == 'reseat' or reseat_first(q)) else in_partition(die, raw, tn, q, bound_text)
        if special:
            results.append(special)
            continue
        kind, info = decide(die, raw, tn, q, cb16=bool(have))
        if kind == 'refuse':
            results.append(info)
            continue
        if kind == 'reseat':
            bus, r = info
            if bus in seats_seen:
                results.append({'id': q['id'], 'status': 'ALREADY', 'reason': 'seats of %s are moved by request %s' % (bus, seats_seen[bus])})
                continue
            seats_seen[bus] = q['id']
            per = ps_per_um(q)
            gain = round(r['gain_um'] * per, 1) if per else None
            results.append({'id': q['id'], 'status': 'WIDENED', 'x_action': 'reseat',
                            'reason': 're-seat of u_lpad_%s on every instance of the type: %d of %d bit chain(s), worst planned leg '
                            '%.0f -> %.0f um round the cores, %d chain(s) left over reach; 0 cycles' % (
                                bus, r['moved_bits'], r['bits'], r['old_max_leg_um'], r['new_max_leg_um'], r['over_reach_after']),
                            'generator': {'tool': ROW, 'args': ['--die', die.name]},
                            'cut': {'bundles': [{'name': '%s.u_lpad_%s' % (tn, bus), 'bits': r['bits']}],
                                    'instances': 'all instances of the type'},
                            'lag': [{'scope': 'reseat:%s:%s' % (tn, bus), 'delta_cycles': 0, 'rate': 1, 'access_cycles': 1,
                                     'x_scope_kind': 'region'}],
                            'price': {'tok_s_pct': 0.0, 'basis': 'DERIVED'},
                            'x_reseat': {'bus': bus, 'seats_moved': len(r['sites']), 'old_max_leg_um': r['old_max_leg_um'],
                                         'new_max_leg_um': r['new_max_leg_um'], 'over_reach_after': r['over_reach_after'],
                                         'x_predicted_wire_gain_um': r['gain_um'], 'x_ps_per_um': round(per, 3) if per else None,
                                         'x_predicted_wire_gain_ps': gain, 'wns_ps': q['evidence']['wns_ps'],
                                         'basis': 'DERIVED: longest planned leg x measured wire+buffer ps/um of the failing path'},
                            'x_abs': {'relay_sites_moved': len(r['sites'])}})
            continue
        if kind == 'latch':
            args = ['--die', die.name]
            if latch_done:
                results.append({'id': q['id'], 'status': 'ALREADY', 'reason': 'covered by the lockup form of this response'})
                continue
            latch_done = True
            results.append({'id': q['id'], 'status': 'WIDENED', 'reason': 'every core-input lockup of the type (0 cycles)',
                            'generator': {'tool': ROW, 'args': args},
                            'cut': {'bundles': [{'name': 'core_input_lockup', 'bits': q['bundle']['bits']}],
                                    'instances': 'all instances of the type'},
                            'lag': [{'scope': 'latch:' + tn, 'delta_cycles': 0, 'rate': 1, 'access_cycles': 1}],
                            'price': {'tok_s_pct': 0.0, 'basis': 'DERIVED'}})
            continue
        bus, after, n, ids = info
        if bus in lanes_seen:
            results.append({'id': q['id'], 'status': 'ALREADY', 'reason': 'bus %s is staged by request %s' % (bus, lanes_seen[bus])})
            continue
        lanes_seen[bus] = q['id']
        args = ['--die', die.name] + (['--after', str(after)] if after is not None else [])
        width = max(R.lane_width(raw, i) for i in ids)
        results.append({'id': q['id'], 'status': 'WIDENED', 'reason': 'whole bus %s (data + epoch) on all %d lane(s) into the type'
                        % (bus, len(ids)),
                        'generator': {'tool': ROW, 'args': args},
                        'cut': {'bundles': [{'name': '%s.%s' % (tn, bus), 'bits': width}],
                                'instances': '%d lanes, every instance of the type' % len(ids)},
                        'lag': [{'scope': 'lane:%s:%s' % (tn, bus), 'delta_cycles': n, 'rate': 1, 'access_cycles': 1}],
                        'price': dict(PRICE), 'x_lanes': ids})
    resp = {'schema': cutreq.RESPONSE_SCHEMA, 'die': die.name, 'type': tn, 'iter': req['iter'],
            'request_sha': cutreq.request_sha(req), 'results': results, 'outputs': [], 'new_plan': '', 'exact': {}, 'rebuild': {}}
    cbrep = None
    staged = [r for r in results if r['status'] == 'WIDENED' and 'x_lanes' in r]
    if have and staged:                      # the consumer runs first: no consumer result = no cut, nothing written
        lagd = os.path.join(os.path.abspath(out), 'cb16_lag.json')
        outdir = os.path.join(os.path.abspath(out), 'cb16')
        try:
            inp = cb.prepare(have, out)
            inp['plan_sha256'] = cb.check_base(inp)
            want = cutreq.response_lag_entries(req, dict(resp, results=staged))
            cutreq.write_json(cutreq.merge_lag(cutreq.empty_lag(die.name), want, req.get('plan'))[0], lagd)
            repair = os.environ.get('AUTOLOOP_CB16_REPAIR_BASE') == '1'
            cbrep = cb.resolve(root, inp, lagd, outdir, repair)
        except cb.NoConsumer as e:
            for i, r in enumerate(results):
                if r in staged or (r['status'] == 'ALREADY' and r['reason'].startswith('bus ')):
                    results[i] = refuse(r['id'], 'NO-CONSUMER: CB16 phase re-solve did not complete: %s' % e,
                                        widen='cb16 phase re-solve (die level, lane DIECOMP)')
            resp['results'] = results
        else:
            for r in staged:
                r['reason'] += '; CB16 re-solve pads %d companion leg word(s), %d cluster root(s) move' % (
                    len(cbrep['adds']), sum(1 for v in cbrep['root_added'].values() if v))
    mcp = [r for r in results if r.get('x_action') == 'mcp']
    if any(r['status'] == 'WIDENED' for r in results) or mcp:
        entries = cutreq.response_lag_entries(req, resp)
        new = copy.deepcopy(raw)
        rep = R.apply(new, entries)
        after = {x['id']: x for x in new['lanes']}
        for r in results:
            if r.get('x_action') == 'mcp':
                r['x_abs'] = {'mcp': {k: r['x_mcp'][k] for k in ('name', 'c', 'from', 'to')}}
                continue
            if r['status'] != 'WIDENED' or r.get('x_action') == 'reseat':
                continue
            if 'x_lanes' in r:          # absolute knob state after the cut (die lockfile "abs")
                r['x_abs'] = {'lane_min_cycles': {i: after[i]['min_cycles'] for i in r['x_lanes']}}
            else:
                r['x_abs'] = {'core_input_lockup_removed': True}
        out_plan = os.path.join(out, 'plan.json')
        with open(out_plan, 'w') as f:
            f.write(json.dumps(new, indent=1, ensure_ascii=False) + '\n')
        json.dump(rep, open(os.path.join(out, 'row_report.json'), 'w'), indent=1)
        lag_local = os.path.join(os.path.abspath(out), 'lag.json')
        cutreq.write_json(cutreq.merge_lag(cutreq.empty_lag(die.name), entries, req.get('plan'))[0], lag_local)
        if lag_table:
            p = cutreq.lag_path(root, die.name)
            table, ch = cutreq.merge_lag(cutreq.load_lag(p, die.name), entries, req.get('plan'))
            if ch:
                cutreq.write_json(table, p)
        resp['outputs'] = [{'path': os.path.abspath(plan_path), 'sha_before': sha12(plan_path), 'sha_after': sha12(out_plan)}]
        resp['new_plan'] = out_plan
        resp['x_other_types'] = [t for t in rep['types'] if t != tn]
        base = ['python3', BENCH]
        tail = ['--die', die.name, '--plan', os.path.abspath(plan_path), '--lag', lag_local]
        muts = [('stale-latency-table', 'mut-stale-table')]
        if lanes_seen:
            muts += [('one-instance-missed', 'mut-one-instance'), ('half-word-delayed', 'mut-half-word')]
        if latch_done:
            muts += [('extra-register-for-latch', 'mut-latch-register'), ('falling-edge-sink', 'mut-falling-sink')]
        resp['exact'] = {'bench_off': base + ['off'] + tail, 'bench_on': base + ['on'] + tail,
                         'mutations': [{'name': m, 'argv': base + [c] + tail, 'expect': 'FAIL'} for m, c in muts],
                         'lag_table': lag_local}
        empty = os.path.join(os.path.abspath(out), 'empty_lag.json')
        cutreq.write_json(cutreq.empty_lag(die.name), empty)
        off_plan = os.path.join(os.path.abspath(out), 'off_plan.json')
        resp['exact']['x_identity'] = [{'regen': ['python3', ROW, os.path.abspath(plan_path), off_plan, off_plan + '.report',
                                                  '--die', die.name, '--lag', empty], 'out': off_plan,
                                        'ref': os.path.abspath(plan_path)}]
        resp['exact']['x_run'] = {'mem': 10, 'threads': 4}
        if latch_done and not lanes_seen and kit_get:
            proof = lockup_proof(raw, tn, kit_get)
            if proof:
                resp['exact']['x_structural'] = {'lockups': proof}
        if seats_seen:
            resp['x_equivalence'] = 'PENDING: bound netlist identity is checked after the row gate (exact_reseat.py netlist)'
            resp['exact']['x_reseat'] = {'plan_off': os.path.abspath(plan_path), 'plan_on': os.path.abspath(out_plan), 'types': [tn]}
            if not lanes_seen and not latch_done:
                resp['x_action'] = 'reseat'
                geo = ['python3', RESEAT_CHECK, 'geometry', '--types', tn, '--off', os.path.abspath(plan_path), '--on']
                resp['exact']['bench_on'] = geo + [os.path.abspath(out_plan)]
                resp['exact']['bench_off'] = resp['exact']['x_identity'][0]['regen']
                resp['exact']['mutations'] = [{'name': 'option-ignored', 'argv': geo + [os.path.abspath(plan_path)], 'expect': 'FAIL'}]
        if mcp:
            resp['x_action'] = 'mcp'
            specs = mcp_specs(tn, mcp, os.path.abspath(out), kit_get)
            resp['exact']['x_mcp'] = specs
            if len(mcp) == len([r for r in results if r['status'] in ('APPLIED', 'WIDENED')]):
                # no stage: exact_check judges layers off_identity + mcp (the lint runs its own mutations); the v1 keys name
                # the same commands (identity regen, lint, lint of C+1 which must fail)
                lint = lambda p: ['python3', 'tools/autoloop/exact_mcp.py', 'lint', '--spec', p, '--out', p + '.d']
                resp['exact']['bench_off'] = resp['exact']['x_identity'][0]['regen']
                resp['exact']['bench_on'] = lint(specs[0]['spec'])
                resp['exact']['mutations'] = [{'name': 'c-plus-1:%s' % s['name'], 'argv': lint(s['spec_c_plus_1']),
                                               'expect': 'FAIL'} for s in specs]
        resp['rebuild'] = {'types': rep['types'] or [tn],
                           'spec': 'python3 tools/autoloop/adapters/dieplan_rebuild.py --apply %s' % shlex.quote(os.path.abspath(out))}
        if cbrep:
            add_cb16(cb, resp, inp, cbrep, os.path.join(os.path.abspath(out), 'cb16'), plan_path, out_plan, entries)
    errs = cutreq.check_response(resp, req)
    if errs:
        raise SystemExit('%s adapter: response invalid: %s' % (die.name, '; '.join(errs)))
    cutreq.write_json(resp, os.path.join(out, 'cut_response.json'))
    if lag_table and resp['outputs']:
        cutreq.record_lock(root, req, resp)
    return resp


def mcp_specs(tn, mcp, out, kit_get):
    """one exact_mcp spec per mcp result, on the kit's own synthesised netlist and macro libs.  A kit file that cannot be
    fetched leaves the spec naming it: the lint then does not run and the layer is not a pass."""
    get = kit_get or (lambda rel: None)
    net = get('run/results/asap7/dp_%s/base/1_2_yosys.v' % tn)
    macros = []
    cfg = get('config.mk')
    if cfg:
        for line in open(cfg):
            if line.startswith('export ADDITIONAL_LIBS'):
                macros = [get(p[len('/work/'):]) for p in line.split('=', 1)[1].split() if p.startswith('/work/')]
    specs = []
    for r in mcp:
        m = r['x_mcp']
        spec = {'top': tn, 'netlist': [net or 'MISSING-KIT-NETLIST'], 'clocks': ['clk', 'clk_t*', 'clk_c*'], 'c': m['c'],
                'from': m['from'], 'to': m['to'], 'liberty': 'platform',
                'macro_liberty': [x for x in macros if x], 'depth': 4, 'maxsteps': 16}
        p = os.path.join(out, 'mcp_%s.json' % m['name'])
        with open(p, 'w') as f:
            json.dump(spec, f, indent=1)
        p1 = os.path.join(out, 'mcp_%s_cplus1.json' % m['name'])
        with open(p1, 'w') as f:
            json.dump(dict(spec, c=m['c'] + 1), f, indent=1)
        specs.append({'name': m['name'], 'spec': p, 'spec_c_plus_1': p1})
    return specs


def add_cb16(cb, resp, inp, rep, outdir, plan_path, out_plan, entries):
    """the CB16 consumer's artifacts in the response: outputs (preimage files, exact_check convention), exact layers,
    rebuild types / row arguments, lock state"""
    outs = [{'path': os.path.abspath(plan_path), 'sha_before': sha12(plan_path), 'sha_after': sha12(out_plan)}]
    for r in inp['extras']:
        a, b = os.path.join(inp['tree'], r), os.path.join(outdir, 'tables', r)
        if sha12(a) != sha12(b):
            outs.append({'path': a, 'sha_before': sha12(a), 'sha_after': sha12(b)})
    resp['outputs'] = outs
    roots = {c: v for c, v in rep['root_added'].items() if v}
    resp['x_cb16'] = {'bind': inp['bind'], 'asbuilt': inp['asbuilt'], 'repair_base': bool(rep.get('base_repair')),
                      'base_plan_sha': inp['plan_sha256'][:12], 'request_plan_sha': sha12(plan_path),
                      'resolve': os.path.join(outdir, 'resolve.json'), 'compensated': rep['adds'],
                      'cluster_root_added': roots, 'root_calendar_open': rep['root_calendar_open'],
                      'pad_flops_added': rep['pad_flops_added'],
                      'base_repair_edges': len((rep.get('base_repair') or {}).get('edges_changed', {}))}
    for r in resp['results']:
        if 'x_lanes' in r:
            r['x_abs']['cb16'] = {'cluster_root_added': roots, 'compensated': rep['adds']}
    blk = cb.exact_block(inp, rep, outdir, {e['scope']: e['delta_cycles'] for e in entries})
    ex = resp['exact']
    for side in ('bench_off', 'bench_on'):
        ex[side] = cb.both(ex[side], blk.pop(side))
    ex['mutations'] += blk.pop('mutations')
    blk['x_identity'] = ex.get('x_identity', []) + blk['x_identity']
    ex.update(blk)
    resp['rebuild']['types'] = sorted(set(resp['rebuild']['types']) | set(rep['types_pads_changed']))


def probe_info(die, raw, tn):
    import rows_autoloop_lane as R
    t = raw['partition_types'][tn]
    c = (raw.get('clock') or {}).get('core_input_lockup') or {}
    latch = bool(c) and tn not in (c.get('no_latch') or []) and tn in (c.get('latch_except_hb4_by_type') or {})
    buses = {b['name']: len(R.dst_lanes(raw, tn, b['name'])) for b in t.get('buses', []) if b.get('dir') == 'in'}
    red = bool(die.reduction and die.reduction.fullmatch(tn))
    cb_in = False
    if red:
        import cb16
        cb_in = bool(cb16.configured())
    import reseat as RS
    over = []
    for b in sorted(buses):
        try:
            if RS.solve(t, b)['sites']:
                over.append(b)
        except RS.ReseatError:
            pass
    lane = ('NO: CB16 tree leg, needs the die-level phase re-solve (NO-CONSUMER)' if red and not cb_in else
            'PARTIAL: input lane pad bundles, with the CB16 re-solve of the live bind (refused if it cannot run)' if red else
            'PARTIAL: input lane pad bundles only' if any(buses.values()) else 'NO: no input lanes')
    return {'type': tn, 'die': die.name, 'in_bus_lanes': buses,
            'support': {'FF': lane, 'PORT': lane + '; output side NO', 'MACRO': ('PARTIAL: lockup/pad form (0 cycles)' if latch else lane),
                        'LOOP': 'NO: no schedule regeneration / phase enable', 'MCP': 'PARTIAL: form A only, cell-only delay > period', 'RESET': 'NO: no reset rank row',
                        'RESEAT': ('PARTIAL: input pad chains over reach round the cores (%s)' % ', '.join(over)
                                   if over else 'NO: no seated input pad chain is over reach')}}


def main(die, argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('probe'); p.add_argument('--type', required=True); p.add_argument('--plan', required=True)
    q = sub.add_parser('apply'); q.add_argument('--request', required=True); q.add_argument('--out', required=True)
    q.add_argument('--plan'); q.add_argument('--no-lag-table', action='store_true')
    for x in (p, q):
        x.add_argument('--root', default=ROOT)
    a = ap.parse_args(argv)
    a.root = os.path.abspath(a.root)
    imports(a.root)
    import cutreq
    if a.cmd == 'probe':
        print(json.dumps(probe_info(die, json.load(open(a.plan)), a.type), indent=1))
        return 0
    req = cutreq.load_request(a.request)
    host, kit = req['kit']['host'], req['kit']['dir'].rstrip('/')
    store = os.path.join(os.path.abspath(a.out), 'off_kit')

    def kit_get(rel):
        return fetch(host, '%s/%s' % (kit, rel), os.path.join(store, rel))
    plan = a.plan or kit_get('kit_plan.json')
    if not plan:
        raise SystemExit('%s adapter: cannot read %s:%s/kit_plan.json' % (die.name, host, kit))
    rec, records = os.path.join(os.path.dirname(os.path.abspath(a.request)), 'records.json'), None
    if os.path.isfile(rec):
        records = json.load(open(rec)).get('records')
    resp = run_apply(die, req, json.load(open(plan)), plan, a.out, a.root, not a.no_lag_table, kit_get, records)
    bad = sum(r['status'] == 'REFUSED' for r in resp['results'])
    print('%s adapter: %d request(s), %d refused -> %s' % (die.name, len(resp['results']), bad,
                                                           os.path.join(a.out, 'cut_response.json')))
    return 3 if bad else 0

#!/usr/bin/env python3
"""IO-HOLD option A parent check: related-pair FF hold with CPPR on every partition crossing whose receiver kit took
its sender's guaranteed output-min as min input delay (COORD ruling 2026-10-25 10:23; gen_phys.input_hold_min).

    python3 tools/die_plan/io_hold_parent.py PLAN.json DIE_STA.json [--out R.json] [--standin-types t1,t2]
    python3 tools/die_plan/io_hold_parent.py RESET34.json DIE_STA.json --head-turn-inputs
    python3 tools/die_plan/io_hold_parent.py - DIE_STA.json --all-seams      # every seam group, no plan

HEAD turns on the EI32 reset34 plan use legacy port-start obligations. Select --head-turn-inputs
with a fresh die_sta.py run --witness-seam-rc --spine-tree DIR --die-spef PARENT.spef.
It covers all 24 direct turn inputs (data with epoch, reset, start) using the same TT and FF gates.
For W12f, W13s or W14a add --witness-seam-plan PLAN.json at STA launch and select --head-st-inputs to check
hd_st_n3_turn and hd_st_turn. This checks both ring data inputs including epoch, both sets of
ready, fault and forwarded start controls, and the two wavefront inputs at each of five stations.
Each receipt belongs to one plan digest. Every station kit must match that plan and the actual
receiver netlist and SPEF. A matching pin layout alone cannot transfer a receipt to another plan.
Inline parent buffer cells change those direct crossings and require separate timing support.

Under option A the kits no longer pad their inputs for the related tap pair skew between sender and receiver (nor
for the receiver's 12.5-ps hold-uncertainty half, which the sender guarantee already used); that seam is checked ONCE
here, on the assembled parent (die or cluster) with the real views.  DIE_STA.json is the result of the existing die
STA flow on that parent:

    python3 tools/die_plan/die_sta.py run --top <parent top> --parts <real views> --out DIR --mode flat|ilm \
        --corner TT --corner FF [--spine-tree DIR | --die-spef ...]

die_sta times every seam bit with each partition's own routed clock tree propagated, hold uncertainty 25 ps, CPPR on,
and the related launch x capture register pairs of each seam with their CPPR credit (pairskew).  For every plan port
into an A input this script requires real TT setup and FF hold paths with slack >= 0. Related-pair CPPR skew
is measured at TT and FF; 80 ps is a design target/diagnostic (METHODOLOGY 12.4), not a separate failure gate.
Ports whose sender or receiver is a budget stand-in
(--standin-types) are not evidence: NOT_TIMED.  A kit signed off under option A counts only once every one of its A
input ports is PASS here (COORD 10:23).

Verdict: PASS (all A ports PASS) / FAIL (any A port FAIL) / INCOMPLETE (no FAIL, some A port not timed); exit 0 / 1 / 2.
ilm and flat are hold verdicts; etm is refused (its clock->output arcs are MAX-only, die_sta docstring).
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_sta  # noqa: E402
import gen_phys  # noqa: E402
import gen_rtl  # noqa: E402
import schema as S  # noqa: E402
import io_hold_qualification as Q
from io_hold_qualification import view_snapshot, plan_digest
from schema import DIE_PART  # noqa: E402

HOLD_CORNER = "FF"            # owner sign-off: hold at FF (setup TT); never SS
SETUP_CORNER = "TT"
PAIR_CORNERS = ("TT", "FF")


def _timed(path):
    return (isinstance(path, dict) and type(path.get('paths')) is int and path['paths'] > 0
            and type(path.get('neg')) is int and 0 <= path['neg'] <= path['paths']
            and Q._finite_ps(path.get('worst')) and Q._finite_ps(path.get('tns'), path['paths'])
            and path['tns'] <= 0
            and (path['tns'] == 0 or path['neg'] > 0 or path['worst'] < 0)
            and all(isinstance(path.get(k), str) and path[k].strip() for k in ('start', 'end')))


def _measured_pair(pair):
    # die_sta also computes adjusted skew for NA credit using a zero fallback.
    # A missing measurement must remain distinguishable from a measured zero.
    if not isinstance(pair, dict) or type(pair.get('n')) is not int or pair['n'] <= 0:
        return False
    for side, kind, sign in (('max', 'hold', -1), ('min', 'setup', 1)):
        raw, credit, adjusted = pair.get(side), pair.get('crpr_' + kind), pair.get(side + '_cppr')
        if (not all(map(Q._finite_ps, (raw, credit, adjusted))) or credit < 0
                or adjusted != round(raw + sign * credit, 3)):
            return False
    return True


def _groups(corner):
    """{(src inst, dst inst, dst bus): (seam dict, pairskew dict)} of one die_sta corner (keys 'src->dst/bus')."""
    out = {}
    for g, s in (corner.get("seams") or {}).items():
        src, _, rest = g.partition("->")
        dst, _, bus = rest.rpartition("/")
        out[(src, dst, bus)] = (s or {}, (corner.get("pairskew") or {}).get(g))
    return out


def _plan_ring_clocks(P, tn):
    """{sv input port: forwarded write clock} of plan type tn's ring inputs ({} without a plan / rings)."""
    if P is None or tn not in getattr(P, 'types', {}):
        return {}
    import landing_contract as LC
    return {x.split('[')[0]: ck for ck, sel in LC.ring_input_ports(P, tn) for x in sel}


def _all_seam_ports(sta):
    """--all-seams: one pseudo port per die_sta seam group (no plan; every crossing treated as an A crossing)."""
    keys = set()
    for c in (sta.get("corners") or {}).values():
        if isinstance(c, dict):
            keys |= set(_groups(c))
    return [(f"{s}->{d}/{b}", dict(src=dict(part=s, bus=b), dst=dict(part=d, bus=b))) for s, d, b in sorted(keys)]


def kit_ring_clocks(kit):
    """{input port: forwarded write clock} of a receiver kit's source-synchronous ring inputs (constraint.sdc
    landing_contract RING_INPUTS_TAG lines); {} without rings."""
    import landing_contract as LC
    sdc = Path(kit) / 'constraint.sdc'
    out = {}
    if sdc.is_file():
        for line in sdc.read_text().splitlines():
            if line.startswith(LC.RING_INPUTS_TAG + ' '):
                ck, *sel = line[len(LC.RING_INPUTS_TAG):].split()
                out.update({x.split('[')[0]: ck for x in sel})
    return out


def _mapped_inputs(P):
    """Index each physical bus independently, including epoch and implicit controls."""
    inputs = {}
    if P is None:
        return inputs
    for port in list(P.ports.values()) + (P.clock.get('landing_network') or {}).get('edges', []):
        src, dst = port['src'], port['dst']
        if DIE_PART in (src['part'], dst['part']):
            continue
        key = gen_rtl.sv_id(dst['part']), gen_rtl.sv_id(dst['bus'])
        source = gen_rtl.sv_id(src['part']), gen_rtl.sv_id(src['bus']), S.port_pins_count(port)
        inputs.setdefault(key, []).append(source)
    return inputs


def _pin_problems(corners, key, sources, row):
    src, dst, bus = key
    if len(sources) != 1 or sources[0][0] != src or sources[0][2] <= 0:
        return ['ambiguous or mismatched plan sender']
    _, output, width = sources[0]
    name = f'{src}->{dst}/{bus}'
    digest = die_sta.seam_pin_digest((f'{dst}/{bus}[{i}]', f'{src}/{output}[{i}]') for i in range(width))
    row.update(expected_bits=width, expected_pin_sha256=digest)
    why = []
    for corner in PAIR_CORNERS:
        result = corners.get(corner) or {}
        seam = (result.get('seams') or {}).get(name) or {}
        group = seam.get('max' if corner == SETUP_CORNER else 'min') or {}
        observed = (result.get('seam_pin_sha256') or {}).get(name)
        row[f'pin_sha256_{corner}'] = observed
        if (observed != digest or type(group.get('bits')) is not int or group['bits'] != width
                or type(group.get('paths')) is not int or group['paths'] != width):
            why.append(f'{name}: missing or mismatched {corner} timing for {width} planned pin pairs')
    return why


def _ring_problems(sta, key, clock, expected, witness=None):
    """Require the actual forwarded clock net plus its two linked STA witnesses.

    A forwarded clock is classified separately by die_sta.classify_clock_transfers.
    Its presence in the data seam table alone gives no clock propagation evidence.
    """
    src, dst, bus = key
    pins = {clock, clock + '[0]'}
    transfers = [t for t in sta.get('clock_transfers') or []
                 if isinstance(t, dict) and t.get('dst') == dst and t.get('dst_pin') in pins]
    if len(transfers) != 1:
        return [f'{dst}/{clock}: expected exactly one forwarded clock transfer']
    t = transfers[0]
    name = f"{src}->{dst}/{t['dst_pin']}"
    if (t.get('src') != src or t.get('kind') != 'clock_transfer'
            or not all(isinstance(t.get(k), str) and t[k].strip() for k in
                       ('src_pin', 'source_clock_input', 'source_leaf_pin', 'receiver_leaf_pin'))):
        return [f'{name}: mismatched or incomplete forwarded clock transfer']
    if expected and expected != [(src, t['src_pin'].removesuffix('[0]'), 1)]:
        return [f'{name}: forwarded clock driver differs from landing network']
    why = []
    for corner in PAIR_CORNERS:
        result = sta['corners'].get(corner) or {}
        clocks = result.get('clock_transfers')
        proof = clocks.get(name) if isinstance(clocks, dict) else None
        if witness is not None:
            witness['forwarded_clock'] = t
            witness['clock_witness_'+corner] = proof
        data = (result.get('seams') or {}).get(f'{src}->{dst}/{bus}') or {}
        group = data.get('max' if corner == SETUP_CORNER else 'min') or {}
        n = group.get('bits')
        pairs = (result.get('pairskew') or {}).get(f'{src}->{dst}/{bus}') or {}
        if type(pairs.get('n')) is not int or (type(n) is int and pairs['n'] < n):
            why.append(f'{bus}: insufficient related pairs at {corner}')
        if (not isinstance(proof, dict) or proof.get('status') != 'PASS'
                or any(str(proof.get(k)) != '1' for k in ('source_clocks', 'receiver_clocks', 'common'))):
            why.append(f'{name}: no unique propagated clock at {corner}')
    return why


def _turn_ports(P, inputs, st=False):
    """Check plan and landing ports, then resolve reset and start from the wavefront."""
    import reset_tree as rt
    plans = Q.HEAD_ST_PLANS if st else (Q.HEAD_TURN_PLAN,)
    if (P is None or P.name != 's81_head' or plan_digest(P.raw) not in plans
            or not rt.wavefront(P) or not rt.start_broadcast(P)):
        raise ValueError('HEAD turn scope requires an exact supported plan')
    wave = rt.wf_plan(P)['parts']
    expected = Q.head_st_inputs() if st else Q.head_turn_inputs()
    if st:
        for inst, master in Q.head_st_masters().items():
            if P.parts[inst]['type'] != master or P.types[master]['module'] != 'ot_s81' + master:
                raise ValueError(f'{inst} differs from the station turn master map')
    ports = []
    for (s, d, bus), (output, width) in expected.items():
        if bus not in ('arst_n', 'start_i'):
            if inputs.get((d, bus)) != [(s, output, width)]:
                raise ValueError(f'{d}/{bus} differs from HEAD data mapping')
            if st:
                rx, tx = Q.head_st_clock(bus, output)
                clocks = _plan_ring_clocks(P, P.parts[d]['type'])
                if clocks.get(bus) != rx or inputs.get((d, rx)) != [(s, tx, 1)]:
                    raise ValueError(f'{d}/{bus} differs from HEAD station clock mapping')
        else:
            w = wave[d]
            if (w['parent'] != s or w.get('die_relays') or
                    w['source'] != s + '.' + output.replace('start_o_', 'rst_o_') or (d, bus) in inputs):
                raise ValueError(f'{d}/{bus} differs from HEAD direct wavefront')
            inputs[d, bus] = [(s, output, width)]
        ports.append((f'{s}->{d}/{bus}', dict(src=dict(part=s, bus=output), dst=dict(part=d, bus=bus))))
    return ports


def _turn_evidence(sta, row, corners):
    name = row['port']
    stitch = sta.get('stitch')
    if not isinstance(stitch, dict):
        return ['missing parent RC stitch']
    row['stitched_pin_sha256'] = (stitch.get('stitched_pin_sha256') or {}).get(name)
    if not row['stitched_pin_sha256'] or row['stitched_pin_sha256'] != row.get('expected_pin_sha256'):
        return ['missing or disconnected parent RC on planned pin pairs']
    for c in PAIR_CORNERS:
        result = corners.get(c, {})
        n = (result.get('paired_bits') or {}).get(name)
        if type(n) is not int or n != row['expected_bits']:
            return [f'{c} incomplete related clock coverage']
        timed = (result.get('timed_bits') or {}).get(name)
        if type(timed) is not int or timed != n:
            return [f'{c} unmeasured related bits']
        row[f'timed_bits_{c}'] = timed
        row[f'paired_bits_{c}'] = n
        pair = (result.get('pairskew') or {}).get(name) or {}
        if type(pair.get('n')) is not int or pair['n'] < n:
            return [f'{c} insufficient related pairs']
        row[f'related_pairs_{c}'] = pair['n']
        for kind, side, sign in (('hold', 'max', -1), ('setup', 'min', 1)):
            raw, credit, adjusted = pair.get(side), pair.get('crpr_'+kind), pair.get(side+'_cppr')
            if (not all(map(Q._finite_ps, (raw, credit, adjusted)))
                    or credit < 0 or adjusted != round(raw + sign * credit, 3)):
                return [f'{c} missing or inconsistent measured {kind} CPPR']
            path, pins = pair.get(kind+'_path'), pair.get(side+'_pair')
            if (not Q.head_turn_path(path, row['src'], row['dst'], raw, credit)
                    or not isinstance(pins, list) or len(pins) != 2 or not isinstance(pins[0], str)
                    or pins[0] not in (path['launch'], path['start'])
                    or pins[1] != path['capture']):
                return [f'{c} unverified {kind} path endpoints']
            row[f'pair_{kind}_path_{c}'] = path
            row[f'pair_{kind}_skew_{c}'] = raw
            row[f'pair_{kind}_credit_{c}'] = credit
        group = ((result.get('seams') or {}).get(name) or {}).get('max' if c == 'TT' else 'min') or {}
        if (type(group.get('neg')) is not int or group['neg'] < 0 or
                not Q._finite_ps(group.get('tns'), group.get('paths')) or not Q._finite_ps(group.get('worst'))
                or not str(group.get('start')).startswith(row['src'] + '/')
                or not str(group.get('end')).startswith(row['dst'] + '/')):
            return [f'{c} incomplete timing metrics']
    return []


def check(P, sta, standin_types=(), all_seams=False, core_receiver=None, core_type=None, core_ports=(),
          core_module=None, ring_clocks=None, head_turn_inputs=False, head_st_inputs=False):
    """-> dict(verdict, counts, ports=[...]) for every partition->partition plan port into an option-A input
    (all_seams: every die_sta seam group, P may be None)."""
    if sta.get("mode") == "etm":
        raise ValueError("etm die STA is not a hold verdict (MAX-only clock->output arcs); run flat or ilm")
    corners = {c: v for c, v in (sta.get("corners") or {}).items() if isinstance(v, dict)}
    sta = dict(sta, corners=corners)
    policy_problems = []
    if sta.get('mode') not in ('flat', 'ilm'):
        policy_problems.append('real flat/ilm parent STA required')
    # OWNER 12.24c moved nominal setup to 0 ps; older 60-ps receipts remain valid.
    for field, expected in (('period_ps',(833.0,)),('unc_setup_ps',(die_sta.UNC_SETUP_PS,60.0)),('unc_hold_ps',(25.0,))):
        value=sta.get(field)
        if not Q._finite_ps(value) or not any(abs(value-e)<=0.0001 for e in expected):
            policy_problems.append(f'{field} must be '+ '/'.join(f'{e:g}' for e in expected))
    # A single sender instance can launch data on several independent taps.
    # die_sta identifies the forwarded tap but only reports aggregate data
    # groups. It cannot establish a common spine for every bit in the group.
    if sta.get('spine') not in ('tree', 'routed'):
        policy_problems.append('actual parent clock-tree or routed clock evidence required')
    if sta.get('boundary_hold_contract') or sta.get('clock_latency_contract'):
        policy_problems.append('parent contains budget stand-in contract cells')
    views = dict(sta.get('view_evidence') or {})
    def view(module):
        if module not in views:
            path=(sta.get('parts') or {}).get(module)
            views[module]=view_snapshot(path) if path else dict(kind='unknown')
        return views[module]
    miss = [c for c in (HOLD_CORNER,) + PAIR_CORNERS if type(corners.get(c, {}).get("exit")) is not int or corners[c]["exit"] != 0]
    grp = {c: _groups(corners[c]) for c in corners}
    a_cache, rows = {}, []
    inputs = _mapped_inputs(P)
    ring_maps = {}
    receiver_types = {gen_rtl.sv_id(n): part['type'] for n, part in getattr(P, 'parts', {}).items()}
    turn = head_turn_inputs or head_st_inputs
    if turn:
        if (head_turn_inputs and head_st_inputs or all_seams or core_receiver
                or core_type or ring_clocks or core_ports or core_module):
            raise ValueError('HEAD turn scope cannot be combined with another selector')
        ports = _turn_ports(P, inputs, st=head_st_inputs)
        if head_st_inputs:
            evidence = sta.get('seam_rc_sources')
            if not isinstance(evidence, dict) or evidence.get('plan_sha256') != plan_digest(P.raw):
                policy_problems.append('STA measurement plan missing or stale')
        modules = {n: P.types[t]['module'] for n, t in receiver_types.items()}
        if any(type(corners.get(c, {}).get('exit')) is not int for c in PAIR_CORNERS):
            policy_problems.append('missing native corner exit')
        if sta.get('top') != 's81_head_top' or sta.get('instances') != modules:
            policy_problems.append('expected complete HEAD parent instance map')
        if sta.get('spine') != 'tree' or (sta.get('spine_tree') or {}).get('spef') is not True:
            policy_problems.append('extracted parent clock tree required')
        if set(receiver_types.values()).intersection(standin_types) or any(
                not isinstance(views.get(m), dict) or views[m].get('kind') != 'real'
                or views[m].get('spef_present') is not True or not Q._sha(views[m].get('netlist_sha256'))
                or not Q._sha(views[m].get('spef_sha256')) for m in set(modules.values())):
            policy_problems.append('real routed parent views required for every HEAD master')
        if any(((sta.get('netlist_alias') or {}).get(m) or {}).get('verdict') != 'PASS'
               for m in set(modules.values())):
            policy_problems.append('missing or failed master netlist alias checks')
        if any((corners.get(c, {}).get('clock_endpoint_coverage') or {}).get('verdict') != 'PASS'
               for c in PAIR_CORNERS):
            policy_problems.append('missing or incomplete parent clock endpoint coverage')
        names = {name for name, _ in ports}
        turns = {p['dst']['part'] for _, p in ports}
        if any(d in turns and f'{s}->{d}/{b}' not in names for g in grp.values() for s, d, b in g):
            policy_problems.append('unexpected sender or input into a HEAD turn')
    elif core_receiver:
        if not core_type or not core_ports:
            raise ValueError('core receipt needs a receiver master and every option-A input port')
        ports = [(pid, pr) for pid, pr in _all_seam_ports(sta)
                 if pr['dst']['part'] == core_receiver and pr['dst']['bus'] in core_ports]
        covered = {pr['dst']['bus'] for _, pr in ports}
        # Missing buses remain explicit NOT_TIMED obligations, rather than being
        # silently omitted from an otherwise passing parent receipt.
        ports += [(f'missing->{core_receiver}/{bus}',
                   dict(src=dict(part='__missing_parent__', bus=bus), dst=dict(part=core_receiver, bus=bus)))
                  for bus in sorted(set(core_ports) - covered)]
        if (sta.get('instances') or {}).get(core_receiver) not in {core_type, core_module} - {None}:
            policy_problems.append('receiver instance does not bind the requested core master')
    else:
        ports = _all_seam_ports(sta) if all_seams else sorted(P.ports.items())
    for pid, pr in ports:
        s, d = pr["src"]["part"], pr["dst"]["part"]
        if turn:
            dt, st = P.parts[d]['type'], P.parts[s]['type']
            key = (s, d, pr['dst']['bus'])
            a = dict(in_min_ps=None, basis='HEAD station rings and wave controls' if head_st_inputs else 'EI32 HEAD turn data and wave controls')
        elif all_seams or core_receiver:
            dt, st, bus = core_type if core_receiver else d, s, pr["dst"]["bus"]
            a = dict(in_min_ps=None, basis="core-in-partition real parent" if core_receiver else "--all-seams")
            key = (s, d, bus)
        else:
            if DIE_PART in (s, d) or s not in P.parts or d not in P.parts:
                continue
            dt, st = P.parts[d]["type"], P.parts[s]["type"]
            if dt not in a_cache:
                a_cache[dt] = gen_phys.input_hold_min(P, dt)
            bus = gen_rtl.sv_id(pr["dst"]["bus"])
            a = a_cache[dt].get(bus)
            if a is None:
                continue
            key = (gen_rtl.sv_id(s), gen_rtl.sv_id(d), bus)
        row = dict(port=pid, src=s, dst=d, dst_type=dt, src_type=st, bus=pr["dst"]["bus"], in_min_ps=a["in_min_ps"],
                   basis=a["basis"])
        row['sv_bus'] = key[2]
        sm=(sta.get('instances') or {}).get(key[0], P.types[st]['module'] if P is not None and st in P.types else st)
        dm=(sta.get('instances') or {}).get(key[1], P.types[dt]['module'] if P is not None and dt in P.types else dt)
        sv,dv=view(sm),view(dm)
        row['receiver_netlist_sha256']=dv.get('netlist_sha256')
        row['sender_netlist_sha256']=sv.get('netlist_sha256')
        row['receiver_spef_sha256']=dv.get('spef_sha256')
        why = list(policy_problems)
        # Kit tags and the plan describe the same ring independently.
        receiver_type = receiver_types.get(key[1], dt)
        if receiver_type not in ring_maps:
            ring_maps[receiver_type] = _plan_ring_clocks(P, receiver_type)
        planned = ring_maps[receiver_type].get(key[2])
        rck = (ring_clocks or {}).get(key[2], planned)
        if key[1:] in inputs and (turn or rck or all_seams or any(c.get('seam_pin_sha256') for c in corners.values())):
            why.extend(_pin_problems(corners, key, inputs[key[1:]], row))
        elif rck:
            why.append('ring lacks a matching planned pin map')
        if turn:
            row['sender_spef_sha256'] = sv.get('spef_sha256')
            why.extend(_turn_evidence(sta, row, corners))
        if planned and rck != planned:
            why.append('kit forwarded clock differs from the plan')
        if rck:
            if head_st_inputs:
                stitch = sta.get('stitch')
                pins = stitch.get('stitched_pin_sha256') if isinstance(stitch, dict) else None
                name = f'{s}->{d}/{rck}'
                if not isinstance(pins, dict) or name not in pins:
                    why.append(f'{name}: missing forwarded clock RC')
                else:
                    row['clock_pin_sha256'] = pins[name]
            why.extend(_ring_problems(sta, key, rck, inputs.get((key[1], rck)),
                                      witness=row if head_st_inputs else None))
        for module,v in ((sm,sv),(dm,dv)):
            if v.get('kind')!='real' or not v.get('spef_present') or not v.get('netlist_sha256') or not v.get('spef_sha256'):
                why.append(f'{module}: actual routed netlist/SPEF evidence missing or budget stand-in')
        if st in standin_types or dt in standin_types:
            why.append("budget stand-in view")
        if miss:
            why.append(f"corner(s) {','.join(miss)} not run")
        setup = grp.get(SETUP_CORNER, {}).get(key)
        if turn and why:
            row.update(status='NOT_TIMED', why='; '.join(why))
            rows.append(row)
            continue
        if setup is None or not setup[0].get('max'):
            why.append('no TT setup path in die_sta')
        else:
            t = setup[0]['max']
            if not _timed(t):
                why.append('no finite timed TT setup paths')
            else:
                row.update(setup_tt_ps=t['worst'],setup_neg=t['neg'],setup_tns_ps=t['tns'],
                           setup_worst_from=t['start'],setup_worst_to=t['end'])
        seam = grp.get(HOLD_CORNER, {}).get(key)
        if seam is None or not seam[0].get("min"):
            why.append("no FF hold path in die_sta")
        else:
            h = seam[0]["min"]
            if not _timed(h):
                why.append('no finite timed FF hold paths')
            else:
                row.update(hold_ff_ps=h["worst"], neg=h["neg"], tns_ps=h["tns"], worst_from=h["start"], worst_to=h["end"])
        for c in PAIR_CORNERS:
            ps = grp.get(c, {}).get(key, (None, None))[1]
            if _measured_pair(ps):
                row[f"pair_hold_skew_cppr_{c}"] = ps.get("max_cppr")
                row[f"pair_setup_skew_cppr_{c}"] = ps.get("min_cppr")
            elif not miss:
                why.append(f"no related-pair skew (CPPR) at {c} in die_sta (rerun with the current die_sta.py)")
        if why:
            row.update(status="NOT_TIMED", why="; ".join(why))
        else:
            bad = []
            if row['setup_tt_ps'] < 0 or row['setup_neg'] > 0:
                bad.append(f"TT seam setup {row['setup_tt_ps']:g} ps / {row['setup_neg']} ep")
            if row["hold_ff_ps"] < 0 or row['neg'] > 0:
                bad.append(f"FF seam hold {row['hold_ff_ps']:g} ps / {row['neg']} ep")
            diagnostics = []
            for c in PAIR_CORNERS:
                sk = [abs(v) for v in (row.get(f"pair_hold_skew_cppr_{c}"), row.get(f"pair_setup_skew_cppr_{c}"))
                      if v is not None]
                if sk and max(sk) > die_sta.SKEW_PS:
                    diagnostics.append(f"{c} related pair skew (CPPR) {max(sk):g} > design target {die_sta.SKEW_PS:g} ps")
            row.update(status="FAIL" if bad else "PASS", why="; ".join(bad),diagnostics=diagnostics)
        rows.append(row)
    cnt = dict(a_ports=len(rows), pass_=sum(r["status"] == "PASS" for r in rows),
               fail=sum(r["status"] == "FAIL" for r in rows), not_timed=sum(r["status"] == "NOT_TIMED" for r in rows))
    cnt["pass"] = cnt.pop("pass_")
    verdict = "FAIL" if cnt["fail"] else ("INCOMPLETE" if cnt["not_timed"] or not rows else "PASS")
    worst = min((r for r in rows if "hold_ff_ps" in r), key=lambda r: r["hold_ff_ps"], default=None)
    receipt = dict(schema="opentallas.io_hold_parent.v2", plan=P.name if P is not None else None, mode=sta.get("mode"), verdict=verdict,
                counts=cnt, worst=worst, kit_types=sorted(a_cache), plan_sha256=plan_digest(P.raw) if P is not None else None,
                gate=(f"every plan port into an IO-HOLD A input: TT seam setup >= 0 and FF seam hold >= 0 "
                      f"(0/25 ps unc, CPPR, real propagated trees); related pair CPPR measured at TT/FF, "
                      f"{die_sta.SKEW_PS:g} ps design target diagnostic"),
                view_evidence=views, qualification=dict(complete=verdict=='PASS',
                    requirements='833ps TT/FF nominal 0/25 (legacy setup 60 accepted); actual routed views and parent clock; TT setup and FF hold nonnegative; finite related-pair paths; no stand-ins'),
                ports=rows)
    if head_turn_inputs:
        receipt.update(kit_types=list(Q.HEAD_TURN_TYPES), head_turn_inputs=sta.get('seam_rc_sources'),
                       gate='EI32 HEAD turns: all 24 instances including epoch, reset and start. TT setup and FF hold >= 0.')
        if verdict == 'PASS' and not Q.head_turn_complete(receipt):
            receipt['verdict'] = 'INCOMPLETE'
            receipt['qualification'].update(complete=False, problems=['incomplete EI32 provenance or evidence'])
    if head_st_inputs:
        receipt.update(kit_types=list(Q.HEAD_ST_TYPES), head_st_inputs=sta.get('seam_rc_sources'),
                       gate='HEAD station turns, 5 receivers, 50 inputs including wave controls and ring epochs')
        if verdict == 'PASS' and not Q.head_st_complete(receipt):
            receipt['verdict'] = 'INCOMPLETE'
            receipt['qualification'].update(complete=False, problems=['incomplete station turn evidence'])
    return receipt


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan", help="die / parent plan JSON ('-' with --all-seams)")
    ap.add_argument("die_sta_json")
    ap.add_argument("--out")
    ap.add_argument("--standin-types", default="", help="comma list of partition types that are budget stand-ins")
    ap.add_argument("--all-seams", action="store_true", help="check every die_sta seam group (no plan selection)")
    ap.add_argument('--core-instance', help='receiver instance in a flat/ILM parent STA assembly; use with --core-kit')
    ap.add_argument('--core-kit', help='option-A receiver kit; budget.json and sdc_lint.json supply exact scope/ports')
    ap.add_argument('--head-turn-inputs', action='store_true',
                    help='EI32 reset34 only, all HEAD turn inputs. Requires die_sta run --witness-seam-rc')
    ap.add_argument('--head-st-inputs', action='store_true',
                    help='W12f, W13s or W14a HEAD station turns. Use --witness-seam-rc --witness-seam-plan PLAN at STA launch')
    a = ap.parse_args(argv)
    if (a.head_turn_inputs or a.head_st_inputs) and (
            a.head_turn_inputs and a.head_st_inputs or a.all_seams or a.core_instance or a.core_kit):
        ap.error('HEAD turn selectors require exclusive scope')
    P = None if a.all_seams and a.plan == "-" else S.Plan(json.loads(Path(a.plan).read_text()), Path(a.plan))
    extra = dict(head_turn_inputs=a.head_turn_inputs, head_st_inputs=a.head_st_inputs)
    if a.core_instance or a.core_kit:
        if not (a.core_instance and a.core_kit) or P is None:
            ap.error('--core-instance and --core-kit require a real plan')
        from io_hold_qualification import kit_policy
        kd = Path(a.core_kit)
        policy = kit_policy(dict(kit=str(kd), sdc_lint_ctx=str(kd/'sdc_lint.json')))
        if not policy or policy['die'] != P.name or policy['plan_sha256'] != plan_digest(P.raw):
            ap.error('receiver kit lacks matching option-A die/plan metadata; regenerate it from this plan')
        bud = json.loads((kd / 'budget.json').read_text())
        extra = dict(core_receiver=a.core_instance, core_type=policy['receiver_type'], core_ports=policy['input_ports'],
                     core_module=bud.get('module'), ring_clocks=kit_ring_clocks(kd))
    r = check(P, json.loads(Path(a.die_sta_json).read_text()),
              standin_types={x for x in a.standin_types.split(",") if x}, all_seams=a.all_seams, **extra)
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + "\n")
    c = r["counts"]
    w = r["worst"]
    print(f"IO_HOLD_PARENT {r['verdict']} plan {r['plan']} mode {r['mode']} A-ports {c['a_ports']} pass {c['pass']} fail {c['fail']} "
          f"not_timed {c['not_timed']}" + (f" worst {w['port']} {w['hold_ff_ps']:g} ps" if w else ""))
    for x in r["ports"]:
        if x["status"] != "PASS":
            print(f"  {x['status']} {x['port']} {x['src']}->{x['dst']}.{x['bus']}: {x['why']}")
    return {"PASS": 0, "FAIL": 1}.get(r["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())

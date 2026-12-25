"""Real-view evidence and the opt-in IO-HOLD A parent obligation."""
import hashlib
import json
import math
import re
from pathlib import Path


def plan_digest(raw):
    return hashlib.sha256(json.dumps(raw,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def core_kit_budget(plan, module, parent_type):
    """Scope an option-A hard core to the actual plan read by its generator.

    A hard core is the receiver master, not its containing partition type.  The
    latter is retained separately so a parent timing run can locate its owners.
    This records an obligation; it supplies no timing evidence.
    """
    return dict(die=plan['die']['name'], type=module, parent_type=parent_type,
                io_hold=dict(mode='sender_min', plan_sha256=plan_digest(plan), requires_parent=True,
                             receiver_kind='core'))

def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for data in iter(lambda:f.read(1024*1024), b''):
            h.update(data)
    return h.hexdigest()


def view_snapshot(directory):
    root = Path(directory)
    v, sp = root/'6_final.v', root/'6_final.spef'
    result = dict(kind='unknown', netlist=str(v), spef=str(sp), spef_present=sp.is_file())
    if not v.is_file():
        return result
    budget, bare, other = False, 0, 0
    with v.open(errors='replace') as f:
        for line in f:
            if any(x in line for x in ('OT_BHOLD_', 'OT_CLAT_', 'OPENTALLAS_BUDGET_STANDIN')):
                budget = True
            m = re.match(r'\s*(\w+)\s+(\w+)\s*\(', line)
            if m and m[1] not in {'module','input','output','wire','reg','assign'}:
                if m[1]=='DFFHQNx1_ASAP7_75t_R' and re.fullmatch(r'f\d+',m[2]): bare += 1
                else: other += 1
    result['kind'] = 'budget' if budget or bare and not other else 'real'
    result['netlist_sha256'] = digest(v)
    if sp.is_file(): result['spef_sha256'] = digest(sp)
    return result


def _object(path):
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _budget(inputs):
    kit = inputs.get('kit')
    meta = (_object(Path(kit) / 'budget.json') or {}) if kit else {}
    contract = meta.get('io_hold')
    return meta, contract if isinstance(contract, dict) else {}


def _input_context(inputs):
    """Consult the actual kit even on rejudge with an old, absent or relocated context."""
    ctx, kit = inputs.get('sdc_lint_ctx'), inputs.get('kit')
    paths = {Path(ctx)} if ctx else set()
    if kit:
        local = Path(kit) / 'sdc_lint.json'
        if local.exists() or local.is_symlink():
            paths.add(local)
        elif inputs.get('kit_ctx_parent'):
            paths.add(Path(inputs['kit_ctx_parent']) / 'sdc_lint.json')
    required = set()
    for path in paths:
        raw = _object(path)
        if raw is None:
            return None
        limits = raw.get('hold_in_min_ports_ps', {})
        if not isinstance(limits, dict) or not all(k and _finite_ps(v) for k, v in limits.items()):
            return None
        required.update(limits)
    return sorted(required)


def kit_policy(inputs):
    ports = _input_context(inputs)
    if not ports:
        return None
    meta, contract = _budget(inputs)
    return dict(mode='sender_min', die=meta.get('die'), receiver_type=meta.get('type'),
                input_ports=ports, plan_sha256=contract.get('plan_sha256'), requirement='real parent FF hold and TT/FF related-pair CPPR',
                provisional_views_allowed=True)


def port_hold_policy(record, ports):
    """KW-FIX-24 (COORD 11-06 13:2x item 4): the io_hold_parent obligation for a kit whose every FF hold violator
    starts at an input port.  Same record shape as kit_policy; an existing option-A policy (record io_hold or the
    kit's sdc_lint_ctx) is kept and widened by the port-start ports."""
    inputs = record.get('inputs') or {}
    base = record.get('io_hold') or kit_policy(inputs)
    if base:
        base = dict(base)
        base['input_ports'] = sorted(set(base.get('input_ports') or ()) | set(ports))
        base.setdefault('port_start_hold_ports', sorted(set(ports)))
        return base
    meta, contract = _budget(inputs)
    return dict(mode='sender_min', die=meta.get('die'), receiver_type=meta.get('type'),
                input_ports=sorted(set(ports)), plan_sha256=contract.get('plan_sha256'),
                requirement='real parent FF hold and TT/FF related-pair CPPR',
                provisional_views_allowed=True, basis='ff_hold_port_start_only',
                port_start_hold_ports=sorted(set(ports)))


def _bound_views(receipt):
    """v2 names the sender by netlist hash. Its routed view also carries a SPEF."""
    views = receipt.get('view_evidence')
    if not isinstance(views, dict):
        return False
    pairs = {(v['netlist_sha256'], v['spef_sha256']) for v in views.values()
             if isinstance(v, dict) and v.get('kind') == 'real' and v.get('spef_present') is True
             and _sha(v.get('netlist_sha256')) and _sha(v.get('spef_sha256'))}
    senders = {netlist for netlist, _ in pairs}
    seen = set()
    for row in receipt['ports']:
        if not all(isinstance(row.get(k), str) and row[k].strip() for k in
                   ('src', 'dst', 'port', 'dst_type', 'src_type', 'worst_from', 'worst_to',
                    'setup_worst_from', 'setup_worst_to')):
            return False
        bus = row.get('sv_bus', row.get('bus'))
        if not isinstance(bus, str) or not bus or (row['dst'], bus) in seen:
            return False
        seen.add((row['dst'], bus))
        if (not _sha(row.get('sender_netlist_sha256')) or row['sender_netlist_sha256'] not in senders
                or not all(_sha(row.get(k)) for k in ('receiver_netlist_sha256', 'receiver_spef_sha256'))
                or (row['receiver_netlist_sha256'], row['receiver_spef_sha256']) not in pairs):
            return False
        if any(k in row for k in ('expected_bits', 'expected_pin_sha256', 'pin_sha256_TT', 'pin_sha256_FF')):
            expected = row.get('expected_pin_sha256')
            if (type(row.get('expected_bits')) is not int or row['expected_bits'] <= 0 or not _sha(expected)
                    or any(row.get('pin_sha256_' + c) != expected for c in ('TT', 'FF'))):
                return False
    return True


def _passing_parent_rows(receipt):
    """Recheck the v2 producer's joint TT/FF verdict, including every instance."""
    rows = receipt.get('ports')
    if (receipt.get('report_only', False) is not False or receipt.get('mode') not in ('flat', 'ilm')
            or not isinstance(rows, list) or not rows):
        return False
    counts = {'a_ports': len(rows), 'pass': len(rows), 'fail': 0, 'not_timed': 0}
    if receipt.get('counts') != counts or any(type(n) is not int for n in receipt['counts'].values()):
        return False
    for row in rows:
        if not isinstance(row, dict) or row.get('status') != 'PASS':
            return False
        if any(type(row.get(k)) is not int or row[k] != 0 for k in ('neg', 'setup_neg')):
            return False
        if any(not _finite_ps(row.get(k)) or row[k] != 0 for k in ('tns_ps', 'setup_tns_ps')):
            return False
        if any(not _finite_ps(row.get(k)) or row[k] < 0 for k in ('setup_tt_ps', 'hold_ff_ps')):
            return False
        if any(not _finite_ps(row.get(f'pair_{kind}_skew_cppr_{corner}'))
               for corner in ('TT', 'FF') for kind in ('setup', 'hold')):
            return False
    return True


def apply_obligation(record):
    policy = record.get('io_hold') or kit_policy(record.get('inputs') or {})
    if not policy:
        # A previous evaluation is not evidence for the current inputs.
        if 'parent_qualification' in record or 'release_qualified' in record:
            record['release_qualified'] = False
            record.pop('parent_qualification', None)
            record.pop('local_verdict', None)
            record.get('checks', {}).pop('io_hold_parent', None)
        return record
    record['io_hold'] = policy
    local = record['verdict']
    record['local_verdict'] = local
    why, receipt = [], record.get('io_hold_parent_receipt')
    if not receipt:
        path = Path((record.get('inputs') or {}).get('kit') or '')/'io_hold_parent.json'
        if path.is_file():
            receipt = json.loads(path.read_text());record['io_hold_parent_receipt']=receipt
    real = False
    if (not isinstance(receipt, dict) or receipt.get('schema') != 'opentallas.io_hold_parent.v2'
            or receipt.get('verdict') not in ('PASS', 'FAIL')):
        why.append('matching real-parent PASS receipt missing')
    else:
        # A measured TT failure makes io_hold_parent.check emit a FAIL receipt.
        # Check its rows even when aggregate qualification cannot pass.
        if receipt.get('verdict') != 'PASS':
            why.append('matching real-parent PASS receipt missing')
        if not isinstance(receipt.get('qualification'), dict) or receipt['qualification'].get('complete') is not True:
            why.append('parent evidence not qualified')
        if not _passing_parent_rows(receipt):
            why.append('complete parent TT setup, FF hold and related-pair CPPR evidence required')
        if not policy.get('die') or receipt.get('plan')!=policy['die']:
            why.append('parent scope does not match the kit die')
        if not policy.get('plan_sha256') or receipt.get('plan_sha256')!=policy['plan_sha256']:
            why.append('parent plan differs from the generated kit contract')
        # Rejudging can supply a stale policy even when a current kit is
        # available. Never let an old policy and receipt validate each other.
        kit = (record.get('inputs') or {}).get('kit')
        meta, contract = _budget(record.get('inputs') or {})
        if (kit and contract.get('kind') != 'ff_hold_port_start_only'
                and contract.get('mode') not in ('sender_min', 'plan_demand')):
            why.append('unknown receiver hold mode')
        ports = policy.get('input_ports')
        if not isinstance(ports, list) or not all(isinstance(p, str) and p for p in ports):
            ports = []
        if (not _sha(policy.get('plan_sha256')) or not policy.get('receiver_type')
                or not ports or (kit and (
                    meta.get('die') != policy.get('die') or meta.get('type') != policy.get('receiver_type')
                    or contract.get('plan_sha256') != policy.get('plan_sha256')
                    or contract.get('requires_parent') is not True))):
            why.append('receiver policy missing or inconsistent with kit budget')
        current = _input_context(record.get('inputs') or {})
        if (current is None or not set(current) <= set(ports)
                or (kit and not current and contract.get('receiver_kind') != 'core'
                    and contract.get('mode') in ('sender_min', 'plan_demand'))):
            why.append('receiver policy omits kit input ports')
        if (contract.get('kind') == 'ff_hold_port_start_only' or
                (policy.get('plan_sha256') == HEAD_TURN_PLAN and policy.get('receiver_type') in HEAD_TURN_TYPES)):
            if (contract.get('plan_sha256') != HEAD_TURN_PLAN or contract.get('requires_parent') is not True
                    or contract.get('mode') != 'legacy' or contract.get('kind') != 'ff_hold_port_start_only'
                    or meta.get('die') != 's81_head' or policy.get('die') != meta['die']
                    or meta.get('type') not in HEAD_TURN_TYPES or policy.get('receiver_type') != meta['type']
                    or policy.get('plan_sha256') != HEAD_TURN_PLAN):
                why.append('EI32 HEAD receiver policy differs from kit budget')
            if not head_turn_complete(receipt):
                why.append('complete EI32 HEAD turn data and control timing required')
        elif isinstance(receipt.get('ports'), list) and all(isinstance(r, dict) for r in receipt['ports']):
            if not _bound_views(receipt):
                why.append('missing or inconsistent parent endpoints, pin or routed view evidence')
        if ((policy.get('plan_sha256') in HEAD_ST_PLANS and policy.get('receiver_type') in HEAD_ST_TYPES)
                or (contract.get('plan_sha256') in HEAD_ST_PLANS and meta.get('type') in HEAD_ST_TYPES)
                or 'head_st_inputs' in receipt):
            receiver = policy.get('receiver_type')
            instances = sorted(i for i, t in head_st_masters().items() if t == receiver)
            rings = {bus for _, d, bus in head_st_inputs()
                     if d in instances and bus not in ('arst_n', 'start_i')}
            if (receiver not in HEAD_ST_TYPES or policy.get('die') != 's81_head'
                    or meta.get('die') != 's81_head' or meta.get('type') != receiver
                    or meta.get('module') != 'ot_s81'+receiver or meta.get('instances') != instances
                    or contract.get('kind') != 'ring_hold' or contract.get('mode') != 'sender_min'
                    or contract.get('requires_parent') is not True or current is None or set(current) != rings
                    or not _station_limits(record.get('inputs') or {}, rings)
                    or not head_st_complete(receipt)):
                why.append('complete HEAD station turn timing and matching ring kit required')
        evidence = receipt.get('ports')
        rows = [r for r in evidence if isinstance(r, dict) and r.get('dst_type') == policy.get('receiver_type')] \
            if isinstance(evidence, list) else []
        # Older v2 receipts inferred a common spine from a forwarded seam
        # name. Keep the receipt intact, but require fresh parent evidence.
        if any(str(r.get('clock_basis', '')).startswith('ideal spine exact:') for r in rows):
            why.append('parent used an unverified ideal-spine exception')
        covered = {r.get('sv_bus', r.get('bus')) for r in rows
                   if r.get('status') == 'PASS' and isinstance(r.get('sv_bus', r.get('bus')), str)}
        if not set(ports) <= covered:
            why.append('parent does not cover every option-A input port')
        if not rows or any(not _finite_ps(r.get('setup_tt_ps')) or r['setup_tt_ps'] < 0
                           or r.get('setup_neg') != 0 for r in rows):
            why.append('parent lacks passing actual TT setup evidence')
        v=(record.get('inputs') or {}).get('final_v')
        actual=digest(v) if v and Path(v).is_file() else None
        if not actual or any(r.get('receiver_netlist_sha256')!=actual for r in rows) or not rows:
            why.append('parent receiver netlist differs from this routed kit')
        sp=(record.get('inputs') or {}).get('spef')
        rc=digest(sp) if sp and Path(sp).is_file() else None
        if not rc or any(r.get('receiver_spef_sha256')!=rc for r in rows):
            why.append('parent receiver parasitics differ from this routed kit')
        # Only measured failures on this receiver's own current inputs count.
        # NOT_TIMED rows can carry TT numbers from unqualified views.
        if (policy.get('die') and receipt.get('plan') == policy['die']
                and policy.get('plan_sha256') and receipt.get('plan_sha256') == policy['plan_sha256']
                and policy.get('receiver_type') and actual and rc):
            for row in rows:
                if (row.get('status') not in ('PASS', 'FAIL')
                        or row.get('sv_bus', row.get('bus')) not in ports
                        or row.get('receiver_netlist_sha256') != actual
                        or row.get('receiver_spef_sha256') != rc):
                    continue
                tt, neg = row.get('setup_tt_ps'), row.get('setup_neg')
                if (_finite_ps(tt)
                        and (tt < 0 or (type(neg) is int and neg > 0))):
                    real = True
                    break
    # PARENT-HOLD-BUF (OWNER 12-06: "the parent adds delay buffers; this is mechanical and should not block closure";
    # COORD ruling: port-start hold is the parent's job).  The obligation stays on record (parent_qualification
    # status CONTRACT, release_qualified False until a matching receipt), but missing / stale / failing parent PAPER
    # (receipt absent, plan / netlist / parasitics digest, coverage, port-start hold) never withholds SIGNED: the
    # parent closes it by tools/die_plan/parent_hold_buf.py chains.  Only a measured NEGATIVE parent TT setup on the
    # kit's own ports is a real defect and keeps LOCAL_PASS_NEEDS_PARENT.
    status = 'PASS' if not why else 'NEEDS_PARENT' if real else 'CONTRACT'
    record['parent_qualification']=dict(status=status,problems=why,blocks_closure=real,
        parent_hold_contract='tools/die_plan/parent_hold_buf.py' if why else None,
        provisional_views_allowed=True, release_qualified=not why and local=='SIGNED')
    record['release_qualified'] = not why and local=='SIGNED'
    record.setdefault('checks',{})['io_hold_parent'] = dict(verdict='FAIL' if real else 'NOT RUN' if why else 'PASS', required=real, problems=why,
                                                           blocking=real)
    if real:
        if local=='SIGNED':record['verdict']='LOCAL_PASS_NEEDS_PARENT'
        record['reasons'].append('io_hold_parent: NEEDS_PARENT; '+'; '.join(why))
    return record


# Private EI32 reset34. This file also runs standalone inside generated kits.
HEAD_TURN_PLAN = 'ab3a9953a5a065ca60da430dbb9acfc27e4859422e8c5af2149fdb324a5021eb'
HEAD_TURN_TYPES = ('hd_turn_a', 'hd_turn_b')


def head_turn_inputs():
    """Exact (sender, receiver, receiver bus) -> (sender bus, width) including epoch and wave controls."""
    result = {}
    for side in 'WE':
        for lane in range(6):
            stem = f'{side}{lane}'
            a, b = f'turn{stem}a', f'turn{stem}b'
            tile = f't{stem}b10'
            result[f't{stem}o10', a, 't_i'] = 'o', 566
            result[a, b, 't_i'] = 't_o', 566
            for dst, branch in ((a, 2), (b, 3)):
                result[tile, dst, 'arst_n'] = f'rst_o_{branch}', 1
                result[tile, dst, 'start_i'] = f'start_o_{branch}', 1
    return result


def _sha(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def _finite_ps(value, paths=1):
    """Exclude OpenSTA infinity per path. Total negative slack sums many paths."""
    if type(paths) is not int or paths <= 0:
        return False
    try:
        return type(value) in (int, float) and math.isfinite(value) and abs(value) < 1e6 * paths
    except OverflowError:
        return False


def _turn_pin(pin, inst):
    return (isinstance(pin, str) and pin.startswith(inst + '/') and pin.count('/') >= 2
            and all(token.strip() for token in pin.split('/')))


def head_turn_path(path, s, d, skew, credit):
    """Check the related clock endpoints and timing arithmetic on one HEAD seam."""
    if not isinstance(path, dict) or not all(_finite_ps(x) for x in (skew, credit)):
        return False
    for key, inst in (('launch', s), ('start', s), ('capture', d), ('end', d)):
        if not _turn_pin(path.get(key), inst):
            return False
    cell, clk_pin = path['launch'].rsplit('/', 1)
    if (clk_pin not in ('CLK', 'CK', 'clk') or path['start'].rsplit('/', 1)[0] != cell
            or path['end'] != path['capture']):
        return False
    launch, capture = path.get('launch_ps'), path.get('capture_ps')
    if not all(map(_finite_ps, (launch, capture, path.get('slack_ps'), path.get('credit_ps')))):
        return False
    return (min(launch, capture) >= 0 and round(capture - launch, 2) == skew
            and path['credit_ps'] == credit and 0 <= credit <= min(launch, capture) + 0.01)


# Frozen HEAD W12f, W13s and W14a. Each receipt must still match its own kit plan.
HEAD_ST_PLANS = (
    'b66b3d49920f57a67a938a020178dd89c6dadbdbbb0d5377e5d1781710d79b00',
    '03d2f670c4b4e213c86b918464262203a1aba35356556b3d871d22eeffa03458',
    '5182b9966cf4d981842f18b521b8077b100acb81283d43f7c2958f183cbd4fcf',
)
HEAD_ST_TYPES = ('hd_st_n3_turn', 'hd_st_turn')
# receiver, downstream station (also the direct wavefront parent), upstream link
HEAD_ST_LINKS = (('nst3_turn', 'nst4', 'lk_WN1'), ('nst1', 'nst2', 'lk_WN2'),
                 ('nst10', 'nst9', 'lk_EN1'), ('sst1', 'sst2', 'lk_WS1'), ('sst10', 'sst9', 'lk_ES1'))


def _station_limits(inputs, rings):
    # W12f, W13s and W14a each specify exactly eight forwarded inputs at 80 ps.
    # A detached context cannot fill a missing or edited kit declaration.
    if not inputs.get('kit'):
        return False
    paths = {Path(inputs['kit'])/'sdc_lint.json'}
    if inputs.get('sdc_lint_ctx'):
        paths.add(Path(inputs['sdc_lint_ctx']))
    return all((_object(path) or {}).get('hold_in_min_ports_ps') == dict.fromkeys(rings, 80.0)
               for path in paths)


def head_st_masters():
    types = {}
    for dst, down, up in HEAD_ST_LINKS:
        types[dst] = 'hd_st_n3_turn' if dst == 'nst3_turn' else 'hd_st_turn'
        types[down] = 'hd_st_n4' if down == 'nst4' else 'hd_st_str'
        types[up] = 'hd_serdes'
    return types


def head_st_taps():
    # Exact tap_grid names in each of the three supported plans.
    counts = dict(hd_st_n3_turn=22, hd_st_turn=36, hd_st_n4=31, hd_serdes=76, hd_st_str=21)
    return {inst: sorted(['clk'] + [f'clk_t{i}' for i in range(1, counts[master])])
            for inst, master in head_st_masters().items()}


def head_st_inputs():
    """Five receivers. Include the epoch wire, six landing controls and both wave inputs per instance."""
    result = {}
    for dst, down, up in HEAD_ST_LINKS:
        index = '1' if dst == 'nst3_turn' else ''
        for src, bus, output, width in ((down, f'd{index}_i', f'd{index}_o', 513),
                                        (up, f'u{index}_i', 'coll_o0', 515)):
            result[src, dst, bus] = output, width
            for rx, tx in (('fstart_in', 'fstart_out'), ('dn_ready', 'up_ready'), ('dn_fault', 'up_fault')):
                result[src, dst, f'cland_{rx}_{bus}'] = f'cland_{tx}_{output}', 1
        result[down, dst, 'arst_n'] = 'rst_o_0', 1
        result[down, dst, 'start_i'] = 'start_o_0', 1
    return result


def head_st_clock(bus, output):
    if bus in ('arst_n', 'start_i'):
        return None
    # All eight ring ports name their associated data bus as a suffix.
    rx = '_'.join(bus.split('_')[-2:])
    tx = '_'.join(output.split('_')[-2:])
    return 'fclk_in_' + rx, 'fclk_out_' + tx


def head_st_complete(receipt):
    if not _complete_turn_rows(receipt, st=True):
        return False
    evidence = receipt['head_st_inputs']
    taps = evidence.get('station_taps')
    if evidence.get('plan_sha256') != receipt['plan_sha256'] or taps != head_st_taps():
        return False
    expected = head_st_inputs()
    clocks = {}
    for row in receipt['ports']:
        output = expected[row['src'], row['dst'], row['bus']][0]
        clock = head_st_clock(row['bus'], output)
        if clock:
            transfer = row.get('forwarded_clock')
            if (not isinstance(transfer, dict) or transfer.get('src') != row['src']
                    or transfer.get('dst') != row['dst'] or transfer.get('kind') != 'clock_transfer'
                    or transfer.get('dst_pin') not in (clock[0], clock[0]+'[0]')
                    or transfer.get('src_pin') not in (clock[1], clock[1]+'[0]')
                    or transfer.get('source_clock_input') not in taps[row['src']]
                    or not all(transfer.get(k) in ('6_final.sdc', 'ilm.json:clock_ports')
                               for k in ('source_clock_declaration', 'receiver_clock_declaration'))
                    or not all(isinstance(transfer.get(k), str) and re.fullmatch(r'[^\s/]+/[^\s/]+', transfer[k])
                               for k in ('source_leaf_pin', 'receiver_leaf_pin'))):
                return False
            pins = [(f"{row['dst']}/{clock[0]}[0]", f"{row['src']}/{clock[1]}[0]")]
            if row.get('clock_pin_sha256') != plan_digest(pins):
                return False
            key = row['dst'], clock[0]
            witness = (transfer, row.get('clock_witness_TT'), row.get('clock_witness_FF'))
            if clocks.setdefault(key, witness) != witness:
                return False
            for c in ('TT', 'FF'):
                proof = row.get('clock_witness_'+c)
                if (not isinstance(proof, dict) or proof.get('status') != 'PASS'
                        or proof.get('transfer_sha256') != plan_digest(transfer)
                        or any(str(proof.get(k)) != '1' for k in ('source_clocks', 'receiver_clocks', 'common'))):
                    return False
    return True


def head_turn_complete(receipt):
    return _complete_turn_rows(receipt, st=False)


def _complete_turn_rows(receipt, st):
    """Do not let a generic v2 receipt for one instance discharge an entire master."""
    expected = head_st_inputs() if st else head_turn_inputs()
    plans = HEAD_ST_PLANS if st else (HEAD_TURN_PLAN,)
    types = HEAD_ST_TYPES if st else HEAD_TURN_TYPES
    masters = head_st_masters() if st else {}
    counts = {'a_ports': len(expected), 'fail': 0, 'not_timed': 0, 'pass': len(expected)}
    if (not isinstance(receipt, dict) or receipt.get('schema') != 'opentallas.io_hold_parent.v2'
            or receipt.get('report_only', False) is not False
            or receipt.get('plan') != 's81_head' or receipt.get('plan_sha256') not in plans
            or receipt.get('kit_types') != list(types)
            or receipt.get('verdict') != 'PASS' or not isinstance(receipt.get('qualification'), dict)
            or receipt['qualification'].get('complete') is not True
            or receipt.get('counts') != counts or any(type(n) is not int for n in receipt['counts'].values())
            or not isinstance(receipt.get('ports'), list) or len(receipt['ports']) != len(expected)):
        return False
    proof = receipt.get('head_st_inputs' if st else 'head_turn_inputs')
    if (not isinstance(proof, dict) or not all(_sha(proof.get(k)) for k in
            ('die_spef', 'tree_spef', 'tree_v', 'top_v', 'tree_rc_sha256', 'terminals_sha256')) or receipt.get('mode') not in ('flat', 'ilm')):
        return False
    views = receipt.get('view_evidence')
    if not isinstance(views, dict):
        return False
    for row in receipt['ports']:
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) for k in ('src', 'dst', 'bus')):
            return False
        s, d, bus = row['src'], row['dst'], row['bus']
        if row.get('port') != f'{s}->{d}/{bus}' or str(row.get('clock_basis', '')).startswith('ideal spine exact:'):
            return False
        item = expected.pop((s, d, bus), None)
        if not item or row.get('sv_bus') != bus or row.get('status') != 'PASS':
            return False
        output, width = item
        pins = plan_digest(sorted((f'{d}/{bus}[{i}]', f'{s}/{output}[{i}]') for i in range(width)))
        if any(type(row.get(k)) is not int or row[k] != width for k in
               ('expected_bits', 'paired_bits_TT', 'paired_bits_FF')):
            return False
        if any(row.get(k) != pins for k in
               ('expected_pin_sha256', 'pin_sha256_TT', 'pin_sha256_FF', 'stitched_pin_sha256')):
            return False
        for inst, side, field in ((s, 'src', 'sender'), (d, 'dst', 'receiver')):
            master = masters[inst] if st else ('hd_turn_' + inst[-1] if inst.startswith('turn') else 'hd_tile')
            hashes = tuple(row.get(f'{field}_{k}_sha256') for k in ('netlist', 'spef'))
            module = 'ot_s81hd_tile_p' if master == 'hd_tile' else 'ot_s81' + master
            view = views.get(module)
            if (row.get(side+'_type') != master or not all(map(_sha, hashes))
                    or not isinstance(view, dict) or view.get('kind') != 'real'
                    or view.get('spef_present') is not True
                    or hashes != (view.get('netlist_sha256'), view.get('spef_sha256'))):
                return False
        for prefix in ('worst_', 'setup_worst_'):
            if not _turn_pin(row.get(prefix + 'from'), s) or not _turn_pin(row.get(prefix + 'to'), d):
                return False
        if any(type(row.get(k)) is not int or row[k] != 0 for k in ('neg', 'setup_neg')):
            return False
        for k in ('tns_ps', 'setup_tns_ps'):
            if type(row.get(k)) not in (int, float) or row[k] != 0:
                return False
        for k in ('setup_tt_ps', 'hold_ff_ps'):
            if not _finite_ps(row.get(k)) or row[k] < 0:
                return False
        for corner in ('TT', 'FF'):
            timed = row.get(f'timed_bits_{corner}')
            pairs = row.get(f'related_pairs_{corner}')
            if type(timed) is not int or timed != width or type(pairs) is not int or pairs < width:
                return False
            for kind in ('setup', 'hold'):
                value = row.get(f'pair_{kind}_skew_cppr_{corner}')
                skew = row.get(f'pair_{kind}_skew_{corner}')
                credit = row.get(f'pair_{kind}_credit_{corner}')
                if not all(map(_finite_ps, (value, skew, credit))) or credit < 0:
                    return False
                path = row.get(f'pair_{kind}_path_{corner}')
                if not head_turn_path(path, s, d, skew, credit):
                    return False
                if (corner, kind) in (('TT', 'setup'), ('FF', 'hold')) and path['slack_ps'] < 0:
                    return False
                adjusted = skew - credit if kind == 'hold' else skew + credit
                if value != round(adjusted, 3):
                    return False
    return not expected

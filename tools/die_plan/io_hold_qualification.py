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


def kit_policy(inputs):
    ctx = inputs.get('sdc_lint_ctx')
    if not ctx or not Path(ctx).is_file(): return None
    raw = json.loads(Path(ctx).read_text())
    ports = raw.get('hold_in_min_ports_ps') or {}
    if not ports: return None
    budget = Path(inputs.get('kit') or '')/'budget.json'
    meta = json.loads(budget.read_text()) if budget.is_file() else {}
    return dict(mode='sender_min', die=meta.get('die'), receiver_type=meta.get('type'),
                input_ports=sorted(ports), plan_sha256=(meta.get('io_hold') or {}).get('plan_sha256'), requirement='real parent FF hold and TT/FF related-pair CPPR',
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
    budget = Path(inputs.get('kit') or '')/'budget.json'
    meta = json.loads(budget.read_text()) if budget.is_file() else {}
    return dict(mode='sender_min', die=meta.get('die'), receiver_type=meta.get('type'),
                input_ports=sorted(set(ports)), plan_sha256=(meta.get('io_hold') or {}).get('plan_sha256'),
                requirement='real parent FF hold and TT/FF related-pair CPPR',
                provisional_views_allowed=True, basis='ff_hold_port_start_only',
                port_start_hold_ports=sorted(set(ports)))


def apply_obligation(record):
    policy = record.get('io_hold') or kit_policy(record.get('inputs') or {})
    if not policy: return record
    record['io_hold'] = policy
    local = record['verdict']
    record['local_verdict'] = local
    why, receipt = [], record.get('io_hold_parent_receipt')
    if not receipt:
        path = Path((record.get('inputs') or {}).get('kit') or '')/'io_hold_parent.json'
        if path.is_file():
            receipt = json.loads(path.read_text());record['io_hold_parent_receipt']=receipt
    real = False
    if (not receipt or receipt.get('schema') != 'opentallas.io_hold_parent.v2'
            or receipt.get('verdict') not in ('PASS', 'FAIL')):
        why.append('matching real-parent PASS receipt missing')
    else:
        # A measured TT failure makes io_hold_parent.check emit a FAIL receipt.
        # Check its rows even when aggregate qualification cannot pass.
        if receipt.get('verdict') != 'PASS':
            why.append('matching real-parent PASS receipt missing')
        if not receipt.get('qualification',{}).get('complete'):
            why.append('parent evidence not qualified')
        if not policy.get('die') or receipt.get('plan')!=policy['die']:
            why.append('parent scope does not match the kit die')
        if not policy.get('plan_sha256') or receipt.get('plan_sha256')!=policy['plan_sha256']:
            why.append('parent plan differs from the generated kit contract')
        rows=[r for r in receipt.get('ports',[]) if r.get('dst_type')==policy.get('receiver_type')]
        # Older v2 receipts inferred a common spine from a forwarded seam
        # name. Keep the receipt intact, but require fresh parent evidence.
        if any(str(r.get('clock_basis', '')).startswith('ideal spine exact:') for r in rows):
            why.append('parent used an unverified ideal-spine exception')
        covered={r.get('sv_bus',r.get('bus')) for r in rows if r.get('status')=='PASS'}
        if not set(policy['input_ports']) <= covered:
            why.append('parent does not cover every option-A input port')
        if not rows or any(type(r.get('setup_tt_ps')) not in (int,float)
                           or not math.isfinite(r['setup_tt_ps']) or r['setup_tt_ps'] < 0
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
                        or row.get('sv_bus', row.get('bus')) not in policy['input_ports']
                        or row.get('receiver_netlist_sha256') != actual
                        or row.get('receiver_spef_sha256') != rc):
                    continue
                tt, neg = row.get('setup_tt_ps'), row.get('setup_neg')
                if (type(tt) in (int, float) and math.isfinite(tt)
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

"""C147 HEAD turn kits bind a plan without changing legacy timing."""
import copy
import json
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys
import io_hold_qualification as iq
import schema

ENV = 'OT_HEAD_PORT_HOLD_PLAN_SHA256'


@pytest.fixture
def parent(tmp_path, monkeypatch):
    # Exercise plan matching without distributing the private C147 plan.
    # Only the test substitutes the public plan's digest for the reviewed one.
    path = HERE.parents[1] / 'physical/die_plan/s81_head/die_plan.json'
    raw = json.loads(path.read_text())
    local = tmp_path / 'plan.json'
    local.write_text(json.dumps(raw))
    monkeypatch.delenv('OT_IO_HOLD', raising=False)
    return schema.Plan(raw, local)


def enable(parent, monkeypatch):
    expected = iq.plan_digest(parent.raw)
    monkeypatch.setattr(gen_phys, '_HEAD_PORT_HOLD_PLAN', expected)
    monkeypatch.setenv(ENV, expected)
    return expected


@pytest.mark.parametrize('tn', ['hd_turn_a', 'hd_turn_b'])
def test_legacy_policy_bound_without_changing_delays(parent, tmp_path, monkeypatch, tn):
    monkeypatch.delenv(ENV, raising=False)
    assert gen_phys.head_port_hold_budget(parent, tn) is None
    monkeypatch.setenv(ENV, iq.plan_digest(parent.raw))
    with pytest.raises(ValueError, match='matching complete'):
        gen_phys.head_port_hold_budget(parent, tn)
    expected = enable(parent, monkeypatch)
    hold = gen_phys.head_port_hold_budget(parent, tn)
    assert hold == dict(mode='legacy', kind='ff_hold_port_start_only',
                        plan_sha256=expected, requires_parent=True)
    assert gen_phys.io_hold_mode(parent, tn) == 'legacy'
    (tmp_path / 'budget.json').write_text(json.dumps(dict(die=parent.name, type=tn, io_hold=hold)))
    rec = dict(inputs=dict(kit=str(tmp_path)), verdict='SIGNED')
    rec['io_hold'] = iq.port_hold_policy(rec, ['t_i', 'arst_n', 'start_i'])
    assert rec['io_hold']['plan_sha256'] == expected
    iq.apply_obligation(rec)
    assert not rec['release_qualified']
    assert rec['parent_qualification']['status'] == 'CONTRACT'


@pytest.mark.parametrize('case', ['empty', 'digest', 'file', 'coverage', 'projected', 'resolved', 'scope', 'mode'])
def test_refuse_before_creating_kit(parent, monkeypatch, tmp_path, case):
    enable(parent, monkeypatch)
    tn = 'hd_turn_b'
    if case == 'empty':
        monkeypatch.setenv(ENV, '')
    elif case == 'digest':
        monkeypatch.setenv(ENV, '0' * 64)
    elif case == 'file':
        parent.path.write_text('{}')
    elif case == 'coverage':
        parent.raw['ports'].pop()
        monkeypatch.setenv(ENV, iq.plan_digest(parent.raw))
    elif case == 'projected':
        parent.io_hold_parent_raw = copy.deepcopy(parent.raw)
        parent.raw['partition_types'][tn]['outline_um'][0] += 1
    elif case == 'resolved':
        parent.ports.pop(next(iter(parent.ports)))
    elif case == 'scope':
        tn = 'hd_tile'
    else:
        monkeypatch.setenv('OT_IO_HOLD', 'sender_min')
    with pytest.raises(ValueError, match=ENV):
        gen_phys.write_type_kit(parent, tn, tmp_path, [])
    assert not (tmp_path / tn).exists()


def test_even_exact_head_turn_report_only_is_not_release_evidence(tmp_path):
    rec = _head_case(tmp_path)
    rec['io_hold_parent_receipt']['report_only'] = True
    assert not iq.head_turn_complete(rec['io_hold_parent_receipt'])
    assert not iq.apply_obligation(rec)['release_qualified']


def _head_case(tmp_path):
    assert iq.HEAD_TURN_PLAN == gen_phys._HEAD_PORT_HOLD_PLAN
    kit = dict(type='hd_turn_b', die='s81_head', io_hold=dict(
        plan_sha256=iq.HEAD_TURN_PLAN, mode='legacy', kind='ff_hold_port_start_only', requires_parent=True))
    (tmp_path / 'budget.json').write_text(json.dumps(kit))
    v, sp = tmp_path / '6_final.v', tmp_path / '6_final.spef'
    v.write_text('netlist')
    sp.write_text('parasitics')
    rec = dict(inputs=dict(kit=str(tmp_path), final_v=str(v), spef=str(sp)), verdict='SIGNED', reasons=[])
    rec['io_hold'] = iq.port_hold_policy(rec, ['t_i', 'arst_n', 'start_i'])
    views = dict(hd_tile=('1'*64, '2'*64), hd_turn_a=('3'*64, '4'*64), hd_turn_b=(iq.digest(v), iq.digest(sp)))
    rows = []
    for (s, d, bus), (out, width) in iq.head_turn_inputs().items():
        src = 'hd_turn_a' if s.startswith('turn') else 'hd_tile'
        dst = 'hd_turn_' + d[-1]
        pins = iq.plan_digest(sorted((f'{d}/{bus}[{j}]', f'{s}/{out}[{j}]') for j in range(width)))
        row = dict(src=s, dst=d, bus=bus, sv_bus=bus, port=f'{s}->{d}/{bus}', src_type=src, dst_type=dst,
                   sender_netlist_sha256=views[src][0], sender_spef_sha256=views[src][1], status='PASS',
                   receiver_netlist_sha256=views[dst][0], receiver_spef_sha256=views[dst][1],
                   expected_pin_sha256=pins, stitched_pin_sha256=pins, expected_bits=width,
                   hold_ff_ps=1, setup_tt_ps=2, neg=0, setup_neg=0, tns_ps=0.0, setup_tns_ps=0.0)
        row.update(worst_from=s+'/f/CLK', worst_to=d+'/f/D', setup_worst_from=s+'/g/CLK', setup_worst_to=d+'/g/D')
        for c in ('TT', 'FF'):
            row[f'paired_bits_{c}'] = width
            row[f'timed_bits_{c}'] = width
            row[f'related_pairs_{c}'] = width
            row[f'pin_sha256_{c}'] = pins
            for k, adj in [('hold', 2), ('setup', 4)]:
                row[f'pair_{k}_path_{c}'] = dict(launch=f'{s}/f/CLK', capture=f'{d}/f/D',
                    start=f'{s}/f/Q', end=f'{d}/f/D', launch_ps=100, capture_ps=103, credit_ps=1, slack_ps=1)
                row[f'pair_{k}_skew_{c}'] = 3
                row[f'pair_{k}_credit_{c}'] = 1
                row[f'pair_{k}_skew_cppr_{c}'] = adj
        rows.append(row)
    rec['io_hold_parent_receipt'] = dict(
        schema='opentallas.io_hold_parent.v2', plan='s81_head', plan_sha256=iq.HEAD_TURN_PLAN,
        kit_types=list(iq.HEAD_TURN_TYPES), mode='flat', qualification=dict(complete=True), verdict='PASS',
        view_evidence={('ot_s81hd_tile_p' if t == 'hd_tile' else 'ot_s81'+t):
                       dict(kind='real', spef_present=True, netlist_sha256=v, spef_sha256=p)
                       for t, (v, p) in views.items()},
        counts={'a_ports': 72, 'pass': 72, 'not_timed': 0, 'fail': 0}, ports=rows,
        head_turn_inputs=dict(die_spef='5'*64, tree_spef='6'*64, tree_v='7'*64, top_v='8'*64,
                              tree_rc_sha256='9'*64, terminals_sha256='a'*64))
    return rec


def test_exact_turn_parent_coverage(tmp_path):
    rec = _head_case(tmp_path)
    assert iq.apply_obligation(rec)['release_qualified']
    receipt = rec['io_hold_parent_receipt']
    receipt['ports'][-1] = receipt['ports'][0]
    assert not iq.apply_obligation(rec)['release_qualified']
    receipt['ports'] = receipt['ports'][:3]
    assert not iq.apply_obligation(rec)['release_qualified']


@pytest.mark.parametrize('key,bad', [
    ('hold_ff_ps', None), ('hold_ff_ps', -9), ('hold_ff_ps', float('nan')), ('hold_ff_ps', True),
    ('setup_tt_ps', float('inf')), ('neg', 1), ('neg', False), ('setup_neg', 0.0), ('tns_ps', -1),
    ('timed_bits_FF', 565), ('related_pairs_TT', 565), ('pair_setup_path_TT', None),
    ('paired_bits_FF', 565), ('pin_sha256_TT', 'a'*64), ('stitched_pin_sha256', None),
    ('pair_setup_skew_cppr_FF', None), ('pair_hold_skew_cppr_TT', -3),
    ('pair_hold_credit_TT', -1), ('pair_setup_credit_FF', None), ('pair_hold_skew_FF', False),
    ('worst_from', 'turnW1a/f/CLK'), ('setup_worst_to', 'turnW0b/D'),
    ('sv_bus', []), ('sender_spef_sha256', 'b'*64), ('receiver_netlist_sha256', None), ('status', 'FAIL')])
def test_incomplete_parent_preserves_contract(tmp_path, key, bad):
    rec = _head_case(tmp_path)
    rec['io_hold_parent_receipt']['ports'][1][key] = bad
    iq.apply_obligation(rec)
    assert rec['verdict'] == 'SIGNED' and not rec['release_qualified']
    assert rec['parent_qualification']['status'] == 'CONTRACT'


def test_actual_setup_failure_still_blocks(tmp_path):
    rec = _head_case(tmp_path)
    rec['io_hold_parent_receipt']['ports'][1]['setup_tt_ps'] = -0.01
    iq.apply_obligation(rec)
    assert rec['verdict'] == 'LOCAL_PASS_NEEDS_PARENT' and not rec['release_qualified']


def test_stale_policy_and_parent_cannot_bypass_turn_check(tmp_path):
    rec = _head_case(tmp_path)
    for r in (rec['io_hold'], rec['io_hold_parent_receipt']):
        r['plan_sha256'] = '0' * 64
    iq.apply_obligation(rec)
    assert not rec['release_qualified'] and rec['parent_qualification']['status'] == 'CONTRACT'


@pytest.mark.parametrize('field,value', [
    ('launch', 'turnW0a/f/Q'), ('start', 'turnW0a/wrong/Q'), ('start', 'turnW0a/Q'),
    ('capture', 'turnW0b/g/D'), ('end', 'turnW0a/f/D'), ('launch_ps', True),
    ('capture_ps', float('nan')), ('capture_ps', 103.01), ('launch_ps', -1),
    ('credit_ps', 0), ('slack_ps', -1)])
def test_endpoint_witness_required(tmp_path, field, value):
    rec = _head_case(tmp_path)
    row = rec['io_hold_parent_receipt']['ports'][1]
    row['pair_hold_path_FF'][field] = value
    assert not iq.apply_obligation(rec)['release_qualified']


@pytest.mark.parametrize('key', ['tree_rc_sha256', 'terminals_sha256'])
def test_tree_and_terminal_witness_required(tmp_path, key):
    rec = _head_case(tmp_path)
    del rec['io_hold_parent_receipt']['head_turn_inputs'][key]
    assert not iq.apply_obligation(rec)['release_qualified']


def test_path_credit_bound_and_diagnostic_corner(tmp_path):
    rec = _head_case(tmp_path)
    row = rec['io_hold_parent_receipt']['ports'][1]
    path = row['pair_hold_path_TT']
    path.update(slack_ps=-1, launch='turnW0a/f/CK', start='turnW0a/f/CK')
    assert iq.apply_obligation(rec)['release_qualified']
    path.update(launch_ps=0.9, capture_ps=3.9)
    assert not iq.apply_obligation(rec)['release_qualified']


@pytest.mark.parametrize('field,value', [('kind', 'budget'), ('spef_present', 1), ('spef_sha256', '0'*64)])
def test_sender_view_must_match_receipt(tmp_path, field, value):
    rec = _head_case(tmp_path)
    rec['io_hold_parent_receipt']['view_evidence']['ot_s81hd_tile_p'][field] = value
    assert not iq.apply_obligation(rec)['release_qualified']

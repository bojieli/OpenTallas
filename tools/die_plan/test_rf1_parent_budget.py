import hashlib
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rf1_parent_budget as rb  # noqa: E402

MODULE = 'ot_s81sl_xrt3'


def reservations(out, plan, module, plan_dir=None):
    for path in ['rf1_M8_reservation.json', 'rf1_M9_reservation.json', 'rf1_provisional.guide']:
        (out / path).write_text(module + path)
    return 'reserve M8 M9'


@pytest.fixture
def trial(tmp_path, monkeypatch):
    kit = tmp_path / 'kit'
    pins = kit / 'declared_pin_contract'
    pins.mkdir(parents=True)
    (kit / 'DO_NOT_COUNT').touch()
    (kit / 'core.json').write_text(json.dumps(dict(module=MODULE, plan_type='IQ')))
    table = dict(module=MODULE, pins=[dict(name='dl_w[835]', x=103.788)], lef='master.lef')
    for dest in (pins / f'{MODULE}_rf1.json', tmp_path / 'pins.json'):
        dest.write_text(json.dumps(table))
    staged = pins / f'{MODULE}_rf1.json'
    digest = rb.hold.digest(staged)
    (kit / 'freeze.json').write_text(json.dumps(dict(
        module=MODULE, plan_type='IQ', pins_staged_file=str(staged.relative_to(kit)),
        pins_staged_sha256=digest, pins_sha256=digest)))
    hook = dict(inst='u_xr', module=MODULE, obs_max='M9', outline_um=[207.36, 164.16], pins_file='pins.json', lef='master.lef')
    owners = ['IQ', 'C3']
    plan = dict(die=dict(name='s81'), partition_types={t: dict(hard_cores=[hook.copy()]) for t in owners},
                partitions=[dict(name=t, type=t) for t in owners])
    monkeypatch.setattr(rb.xrt, 'reserve_layers', reservations)
    monkeypatch.setattr(rb.xrt, 'verify', lambda k: None)
    for file in ('io.tcl', 'config.mk', 'make_tracks.tcl'):
        (kit / file).touch()
    (kit / 'pdn.tcl').write_text(reservations(kit, plan, MODULE))

    def run(expected=None):
        path = tmp_path / 'plan.json'
        path.write_text(json.dumps(plan))
        rb.attach(kit, path, expected or hashlib.sha256(path.read_bytes()).hexdigest(), tmp_path)
    return kit, plan, run


def test_scope_and_no_release_without_receipt(trial):
    kit, plan, run = trial
    run()
    data = rb.read(kit / 'budget.json')
    assert data['parent_types'] == ['C3', 'IQ']
    assert data['parent_type'] == 'IQ'
    assert data['io_hold']['requires_parent']
    record = dict(inputs=dict(kit=str(kit)), verdict='SIGNED', reasons=[])
    record['io_hold'] = rb.hold.port_hold_policy(record, ['dl_w'])
    assert record['io_hold']['plan_sha256'] == rb.hold.plan_digest(plan)
    assert record['io_hold']['receiver_type'] == MODULE
    rb.hold.apply_obligation(record)
    assert record['release_qualified'] is False
    with pytest.raises(FileExistsError):
        run()


@pytest.mark.parametrize('change', ['absent', 'wrong', 'stack', 'child', 'pins', 'digest', 'M8', 'M9', 'guide', 'signed', 'staged', 'owner', 'pdn'])
def test_reject_drift(trial, change):
    kit, plan, run = trial
    other = plan['partition_types']['C3']['hard_cores'][0]
    if change == 'absent':
        plan['partitions'].pop(0)
    elif change == 'wrong':
        plan['partition_types']['IQ']['hard_cores'].clear()
    elif change == 'stack':
        other['obs_max'] = 'M6'
    elif change == 'child':
        other['pins_file'] = str(kit.parent / 'pins.json')
    elif change == 'pins':
        table = rb.read(kit.parent / 'pins.json')
        table['pins'][0]['x'] = 103.740
        (kit.parent / 'pins.json').write_text(json.dumps(table))
    elif change in ('M8', 'M9'):
        (kit / f'rf1_{change}_reservation.json').write_text('stale')
    elif change == 'guide':
        (kit / 'rf1_provisional.guide').write_text('stale')
    elif change == 'staged':
        (kit / 'declared_pin_contract' / f'{MODULE}_rf1.json').write_text('{}')
    elif change == 'owner':
        (kit / 'core.json').write_text(json.dumps(dict(module=MODULE, plan_type='C3')))
    elif change == 'pdn':
        (kit / 'pdn.tcl').write_text('reserve M8')
    elif change == 'signed':
        (kit / 'signoff').mkdir()
    with pytest.raises(ValueError):
        run('0' * 64 if change == 'digest' else None)
    assert not (kit / 'budget.json').exists()


def test_stale_plan_during_guide_rebuild(trial, monkeypatch):
    kit, plan, run = trial

    def mutate(out, raw, module, plan_dir):
        assert plan_dir == kit.parent
        reservations(out, raw, module)
        (plan_dir / 'plan.json').write_text('{}')
        return 'reserve M8 M9'

    monkeypatch.setattr(rb.xrt, 'reserve_layers', mutate)
    with pytest.raises(ValueError, match='changed'):
        run()
    assert not (kit / 'budget.json').exists()


@pytest.mark.parametrize('change', ['match', 'other_plan', 'netlist', 'parasitics', 'uncovered'])
def test_release_requires_matching_receiver_evidence(trial, change):
    kit, plan, run = trial
    run()
    v, spef = kit / '6_final.v', kit / '6_final.spef'
    v.write_text('module trial; endmodule\n')
    spef.write_text('*SPEF fixture\n')
    record = dict(inputs=dict(kit=str(kit), final_v=str(v), spef=str(spef)), verdict='SIGNED', reasons=[])
    record['io_hold'] = rb.hold.port_hold_policy(record, ['dl_w'])
    row = dict(src='src', dst='dst', port='dl_w', src_type='sender', sender_netlist_sha256='a'*64,
               worst_from='src/Q', worst_to='dst/D', setup_worst_from='src/Q', setup_worst_to='dst/D',
               status='PASS', dst_type=MODULE, bus='dl_w', setup_tt_ps=1.0, setup_neg=0,
               hold_ff_ps=0, neg=0, tns_ps=0, setup_tns_ps=0, pair_hold_skew_cppr_TT=1,
               pair_hold_skew_cppr_FF=1, pair_setup_skew_cppr_TT=-1, pair_setup_skew_cppr_FF=-1,
               receiver_netlist_sha256=rb.hold.digest(v), receiver_spef_sha256=rb.hold.digest(spef))
    if change == 'other_plan':
        plan['partitions'].reverse()
    elif change == 'netlist':
        v.write_text('module changed; endmodule\n')
    elif change == 'parasitics':
        spef.write_text('*SPEF changed\n')
    elif change == 'uncovered':
        row['bus'] = 'other'
    record['io_hold_parent_receipt'] = dict(
        schema='opentallas.io_hold_parent.v2', verdict='PASS', mode='flat',
        counts={'a_ports': 1, 'pass': 1, 'fail': 0, 'not_timed': 0}, plan='s81', plan_sha256=rb.hold.plan_digest(plan),
        view_evidence=dict(sender=dict(kind='real', spef_present=True, netlist_sha256='a'*64, spef_sha256='b'*64),
                           receiver=dict(kind='real', spef_present=True, netlist_sha256=row['receiver_netlist_sha256'],
                                         spef_sha256=row['receiver_spef_sha256'])),
        qualification=dict(complete=True), ports=[row])
    rb.hold.apply_obligation(record)
    assert record['release_qualified'] == (change == 'match')

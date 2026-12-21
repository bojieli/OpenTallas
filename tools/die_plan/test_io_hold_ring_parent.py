"""IO-HOLD ring clocks must be linked through a timed parent spine."""
import pytest
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import io_hold_parent as parent
from test_io_hold import _plan, bind_seam
from test_io_hold_core_parent import core_sta


def ring_sta(fwd=True):
    sta = core_sta()
    sta['spine'] = 'ideal'
    for c in sta['corners'].values():
        if fwd:
            c['seams']['pfa->pfb/fclk_in_x_i'] = copy.deepcopy(c['seams']['pfa->pfb/z_i'])
    return sta


def add_transfer(sta, src, dst, clock, tap='clk_t104'):
    sta.setdefault('clock_transfers', []).append(dict(
        src=src, dst=dst, src_pin='fclk_out_data', dst_pin=clock,
        kind='clock_transfer', source_clock_input=tap,
        source_leaf_pin='cland_fwd/Y', receiver_leaf_pin='ring_buf/A'))
    for corner in sta['corners'].values():
        corner.setdefault('clock_transfers', {})[f'{src}->{dst}/{clock}'] = dict(
            status='PASS', source_clocks='1', receiver_clocks='1', common='1')


def check_ring(sta):
    return parent.check(_plan(), sta, core_receiver='pfb', core_type='cfg7', core_ports=['x_i', 'z_i'],
                        ring_clocks={'x_i': 'fclk_in_x_i', 'z_i': 'fclk_in_x_i'})


@pytest.mark.parametrize('spine', ['ideal', 'branch', '', None, 'unknown'])
def test_clock_name_does_not_prove_common_taps(spine):
    sta = ring_sta()
    sta['spine'] = spine
    for c in sta['corners'].values():
        c['seams']['pfa->pfb/fclk_in_x_i'] = {}
    assert check_ring(sta)['verdict'] == 'INCOMPLETE'
    add_transfer(sta, 'pfa', 'pfb', 'fclk_in_x_i')
    assert check_ring(sta)['verdict'] == 'INCOMPLETE'


@pytest.mark.parametrize('spine', ['tree', 'routed'])
@pytest.mark.parametrize('clock', ['fclk_in_x_i', 'fclk_in_x_i[0]'])
def test_forwarded_transfer_requires_both_corners_and_same_sender(spine, clock):
    sta = ring_sta(False)
    sta['spine'] = spine
    assert check_ring(sta)['verdict'] == 'INCOMPLETE'
    add_transfer(sta, 'pfa', 'pfb', clock)
    assert check_ring(sta)['verdict'] == 'PASS'
    for corner in ('TT', 'FF'):
        for key, value in [('status', 'FAIL'), ('common', '0'), ('source_clocks', 2), ('receiver_clocks', '')]:
            damaged = copy.deepcopy(sta)
            damaged['corners'][corner]['clock_transfers'][f'pfa->pfb/{clock}'][key] = value
            assert check_ring(damaged)['counts']['not_timed'] == 2
        damaged = copy.deepcopy(sta)
        del damaged['corners'][corner]['clock_transfers']
        assert check_ring(damaged)['verdict'] == 'INCOMPLETE'
    for key, value in [('src', 'wrong'), ('dst', 'wrong'), ('dst_pin', 'wrong'), ('source_clock_input', '')]:
        damaged = copy.deepcopy(sta)
        damaged['clock_transfers'][0][key] = value
        assert check_ring(damaged)['verdict'] == 'INCOMPLETE'
    add_transfer(sta, 'other', 'pfb', clock)
    assert check_ring(sta)['verdict'] == 'INCOMPLETE'


def test_ideal_spine_never_passes_without_ring_forwarded_seam():
    for ring, fwd in (({'x_i': 'fclk_in_x_i'}, True),           # z_i is not a ring input
                      ({'x_i': 'fclk_in_x_i', 'z_i': 'fclk_in_x_i'}, False),   # fclk not driven by the sender
                      ({}, True)):
        r = parent.check(_plan(), ring_sta(fwd), core_receiver='pfb', core_type='cfg7', core_ports=['x_i', 'z_i'],
                         ring_clocks=ring)
        assert r['verdict'] == 'INCOMPLETE', (ring, fwd)
        assert any('clock-tree or routed clock' in q.get('why', '') for q in r['ports'])


def test_receiver_partition_module_binds_type():
    sta = core_sta()
    sta['instances']['pfb'] = 'ot_cfg7_mod'
    sta['view_evidence']['ot_cfg7_mod'] = sta['view_evidence']['cfg7']
    r = parent.check(_plan(), sta, core_receiver='pfb', core_type='cfg7', core_ports=['x_i', 'z_i'],
                     core_module='ot_cfg7_mod')
    assert r['verdict'] == 'PASS'
    r = parent.check(_plan(), sta, core_receiver='pfb', core_type='cfg7', core_ports=['x_i', 'z_i'],
                     core_module='other')
    assert r['verdict'] != 'PASS'


def test_kit_ring_clocks_reads_ring_tags(tmp_path):
    (tmp_path / 'constraint.sdc').write_text('# OT_FWD_RING_MIN 80.0000\n'
                                             '# OT_FWD_RING_INPUTS fclk_in_rx_i rx_i[*] cland_dn_ready_rx_i\n'
                                             'set_input_delay -min 80 -clock fclk_in_rx_i [get_ports {rx_i[*]}]\n')
    assert parent.kit_ring_clocks(tmp_path) == {'rx_i': 'fclk_in_rx_i', 'cland_dn_ready_rx_i': 'fclk_in_rx_i'}


def test_ring_hold_kit_budget_records_plan_digest():
    import schema
    import gen_phys
    import sdc_lint
    from test_ring_input_sdc import _ring_kit
    P0, tn, _b, _w = _ring_kit()
    assert not gen_phys.ring_hold_obligation(P0, tn)          # no clock.ring_hold: no obligation (byte-identical)
    raw = copy.deepcopy(P0.raw)
    raw['clock']['ring_hold'] = dict(sender_ps=80.0)
    P = schema.Plan(raw)
    assert gen_phys.ring_hold_obligation(P, tn)
    assert sdc_lint._io_hold_ctx(P, tn).get('hold_in_min_ports_ps')  # the obligation signoff.py applies


def test_io_hold_kit_bind_refuses_mismatch(tmp_path):
    import json
    import io_hold_kit_bind as B
    import schema
    import sdc_lint
    import landing_contract as LC
    from test_ring_input_sdc import _ring_kit
    P0, tn, _b, _w = _ring_kit()
    raw = copy.deepcopy(P0.raw)
    raw['clock']['ring_hold'] = dict(sender_ps=80.0)
    P = schema.Plan(raw)
    (tmp_path / 'plan.json').write_text(json.dumps(raw))
    kd = tmp_path / 'kit'
    kd.mkdir()
    (kd / 'budget.json').write_text(json.dumps(dict(die=P.name, type=tn)))
    (kd / 'sdc_lint.json').write_text(json.dumps(sdc_lint._io_hold_ctx(P, tn)))
    (kd / 'constraint.sdc').write_text('x\n' + LC.ring_input_sdc(P, tn))
    assert B.main([str(tmp_path / 'plan.json'), str(kd), '--write']) == 0
    bud = json.loads((kd / 'budget.json').read_text())
    assert bud['io_hold']['mode'] == 'sender_min' and bud['io_hold']['kind'] == 'ring_hold' and len(bud['io_hold']['plan_sha256']) == 64
    assert B.main([str(tmp_path / 'plan.json'), str(kd)]) == 1          # already bound
    (kd / 'budget.json').write_text(json.dumps(dict(die=P.name, type=tn)))
    (kd / 'sdc_lint.json').write_text(json.dumps(dict(hold_in_min_ports_ps={'other': 1.0})))
    assert B.main([str(tmp_path / 'plan.json'), str(kd)]) == 1          # obligation differs


def _ring_record(tmp_path, receipt=None):
    import json
    import io_hold_qualification as Q
    kd = tmp_path / 'kit'
    kd.mkdir(exist_ok=True)
    v, sp = tmp_path / '6_final.v', tmp_path / '6_final.spef'
    v.write_text('module m; endmodule\n'); sp.write_text('*SPEF\n')
    (kd / 'budget.json').write_text(json.dumps(dict(die='d', type='hd_r', io_hold=dict(
        mode='sender_min', kind='ring_hold', plan_sha256='e' * 64, requires_parent=True))))
    (kd / 'sdc_lint.json').write_text(json.dumps(dict(hold_in_min_ports_ps={'rx_i': 80.0, 'cland_dn_ready_rx_i': 80.0})))
    if receipt:
        rows = [dict(src='src', dst='dst', port=b, src_type='sender', sender_netlist_sha256='a'*64,
                     worst_from='src/Q', worst_to='dst/D', setup_worst_from='src/Q', setup_worst_to='dst/D',
                     dst_type='hd_r', sv_bus=b, status='PASS', setup_tt_ps=10.0, setup_neg=0,
                     hold_ff_ps=0, neg=0, tns_ps=0, setup_tns_ps=0, pair_hold_skew_cppr_TT=1,
                     pair_hold_skew_cppr_FF=1, pair_setup_skew_cppr_TT=-1, pair_setup_skew_cppr_FF=-1,
                     receiver_netlist_sha256=Q.digest(v), receiver_spef_sha256=Q.digest(sp))
                for b in ('rx_i', 'cland_dn_ready_rx_i')]
        (kd / 'io_hold_parent.json').write_text(json.dumps(dict(
            schema='opentallas.io_hold_parent.v2', verdict='PASS', mode='flat',
            counts={'a_ports': 2, 'pass': 2, 'fail': 0, 'not_timed': 0}, qualification=dict(complete=True),
            view_evidence=dict(sender=dict(kind='real', spef_present=True, netlist_sha256='a'*64, spef_sha256='b'*64),
                               receiver=dict(kind='real', spef_present=True, netlist_sha256=Q.digest(v), spef_sha256=Q.digest(sp))),
            plan='d', plan_sha256='e' * 64, ports=rows)))
    return dict(verdict='SIGNED', reasons=[], checks={}, inputs=dict(
        kit=str(kd), sdc_lint_ctx=str(kd / 'sdc_lint.json'), final_v=str(v), spef=str(sp)))


def test_ring_only_kit_signs_with_matching_receipt_and_keeps_contract_without(tmp_path):
    import io_hold_qualification as Q
    r = Q.apply_obligation(_ring_record(tmp_path / 'a' if (tmp_path / 'a').mkdir() is None else None, receipt=True))
    assert r['verdict'] == 'SIGNED' and r['parent_qualification']['status'] == 'PASS', r['reasons']
    assert r['release_qualified'] is True
    (tmp_path / 'b').mkdir()
    r = Q.apply_obligation(_ring_record(tmp_path / 'b'))
    assert r['verdict'] == 'SIGNED' and r['parent_qualification']['status'] == 'CONTRACT'
    assert r['parent_qualification']['blocks_closure'] is False
    assert r['release_qualified'] is False

def test_old_ideal_exception_cannot_release_a_kit(tmp_path):
    import json
    import io_hold_qualification as Q
    r = _ring_record(tmp_path, receipt=True)
    path = tmp_path / 'kit' / 'io_hold_parent.json'
    old = json.loads(path.read_text())
    old['ports'][0]['clock_basis'] = 'ideal spine exact: ring input captured on sender forwarded clock'
    r['io_hold_parent_receipt'] = old
    checked = Q.apply_obligation(r)
    assert checked['verdict'] == 'SIGNED'
    assert not checked['release_qualified']
    assert checked['parent_qualification']['status'] == 'CONTRACT'


def test_qc337_mixed_launch_taps_are_not_a_common_spine():
    # Joint DEF 1b60f768, x_su_l0_stm_o. The 118 raw negative FF outputs
    # share a forwarded tap, yet 32 launch on tap 103 and 86 on tap 104.
    # Use actual endpoint names and a synthetic passing parent timing group.
    sta = core_sta()
    src, dst = 'sl_W5_su_c', 'sl_W5_stm'
    bus, clock = 'x_su_l0_i', 'fclk_in_x_su_l0_i'
    plan = _plan()
    plan.clock['landing_network'] = dict(edges=[dict(
        kind='clock', width=1, epoch=False, src=dict(part=src, bus='fclk_out_x_su_l0_stm_o'), dst=dict(part=dst, bus=clock))])
    plan.ports['stm'] = dict(src=dict(part=src, bus='x_su_l0_stm_o'),
                             dst=dict(part=dst, bus=bus), width=228, kind='data')
    sta['instances'] = {src: sta['instances']['pfa'], dst: 'cfg7'}
    for corner in sta['corners'].values():
        key = f'{src}->{dst}/{bus}'
        seam = corner['seams']['pfa->pfb/x_i']
        for path in seam.values():
            path.update(paths=118, bits=118, start=f'{src}/u_bound.u_ft_x_su_l0_stm_o_3/q[13]$_DFF_P_/QN')
        corner['seams'] = {key: seam}
        corner['pairskew'] = {key: dict(corner['pairskew']['pfa->pfb/x_i'], n=118)}
        # Time the full bus, including the epoch bit, even for 118 affected outputs.
        bind_seam(corner, key, 'x_su_l0_stm_o', 229)
    add_transfer(sta, src, dst, clock)
    transfer = sta['clock_transfers'][0]
    transfer['src_pin'] = 'fclk_out_x_su_l0_stm_o[0]'

    def verdict():
        return parent.check(plan, sta, core_receiver=dst, core_type='cfg7', core_ports=[bus],
                            ring_clocks={bus: clock})['verdict']

    assert verdict() == 'PASS'
    sta['spine'] = 'ideal'
    assert verdict() == 'INCOMPLETE'
    sta['spine'] = 'routed'
    assert verdict() == 'PASS'
    group = sta['corners']['TT']['seams'][key]['max']
    for paths, bits in [(0, 0), (117, 118), (117, 117), (True, 1)]:
        group.update(paths=paths, bits=bits)
        assert verdict() == 'INCOMPLETE'
    group.update(paths=229, bits=229)
    pairs = sta['corners']['FF']['pairskew'][key]
    pairs['n'] = 117
    assert verdict() == 'INCOMPLETE'
    pairs['n'] = 229
    transfer['src_pin'] = 'fclk_out_x_sc_o'
    assert verdict() == 'INCOMPLETE'


@pytest.mark.parametrize('mode', ['core', 'all'])
def test_partial_width_and_null_corner_never_pass(mode):
    sta = core_sta()
    add_transfer(sta, 'pfa', 'pfb', 'fclk_in_x_i')
    plan = _plan()
    plan.types['fb']['clock'] = dict(landing_contract=dict(
        bands={'x_i': {}}, pins=[dict(name='fclk_in_x_i', kind='clock', dir='in')]))
    kwargs = dict(all_seams=True) if mode == 'all' else dict(
        core_receiver='pfb', core_type='cfg7', core_ports=['x_i'], ring_clocks={})

    def verdict(value):
        return parent.check(plan, value, **kwargs)['verdict']

    assert verdict(sta) == 'PASS'
    for width in [1, 10, 275, 276, 278]:
        bad = copy.deepcopy(sta)
        for corner in bad['corners'].values():
            bind_seam(corner, 'pfa->pfb/x_i', 'x_o', width)
        assert verdict(bad) == 'INCOMPLETE'
    for name in ('TT', 'FF'):
        bad = copy.deepcopy(sta)
        bad['corners'][name] = None
        assert verdict(bad) == 'INCOMPLETE'
    del sta['clock_transfers']
    assert verdict(sta) == 'INCOMPLETE'


@pytest.mark.parametrize('wiring, expected', [
    ('{a,b}', 'PASS'), ('{b,a}', 'INCOMPLETE'), ('{a,a}', 'INCOMPLETE'),
    ('{a,b,b}', 'INCOMPLETE'), ('b', 'INCOMPLETE')])
def test_real_seam_bit_map(tmp_path, wiring, expected):
    """Exercise actual die_seams allocation, Tcl table and report parser."""
    import subprocess
    import die_sta as D
    plan = _plan()
    plan.ports['x'].update(width=2, epoch=False)
    parts = {}
    for module, decl in [('tx', 'output [1:0] x_o'), ('rx', 'input [1:0] x_i')]:
        d = tmp_path / module
        d.mkdir()
        (d / '6_final.v').write_text(f'module {module} (x);\n{decl};\nendmodule\n')
        parts[module] = d
    top = tmp_path / 'top.v'
    top.write_text('module top ();\nwire a,b;\ntx pfa (.x_o({a,b}));\n'
                   f'rx pfb (.x_i({wiring}));\nendmodule\n')
    seams = D.die_seams(D.read_verilog(top)['top'], parts)
    (key, pairs), = D.seam_groups(seams)
    assert key == 'pfa->pfb/x_i'
    sta = core_sta()
    add_transfer(sta, 'pfa', 'pfb', 'fclk_in_x_i')
    for c, result in sta['corners'].items():
        report = tmp_path / f'{c}.txt'
        script = D.sta_tcl(str(top), 'top', {}, {}, c, [], str(report), 'flat', 833, [(key, pairs)])
        loop = script.split('foreach g $OT_SEAMS {', 1)[1].splitlines()[:2]
        code = f'source {tmp_path}/{c}_seams.tcl\nset fh stdout\nforeach g $OT_SEAMS {{' + '\n'.join(loop) + '\n}\n'
        report.write_text(subprocess.check_output(['tclsh'], input=code, text=True))
        bind_seam(result, key, 'x_o', len(pairs))
        result['seam_pin_sha256'] = D.parse_sta(report)['seam_pin_sha256']
    r = parent.check(plan, sta, core_receiver='pfb', core_type='cfg7', core_ports=['x_i'],
                     ring_clocks={'x_i': 'fclk_in_x_i'})
    assert r['verdict'] == expected, r['ports']


@pytest.mark.parametrize('which', ['duplicate_destination', 'duplicate_pair', 'swapped_sources', 'unrelated_lane'])
def test_matching_counts_do_not_prove_endpoint_identity(which):
    from die_sta import seam_pin_digest
    sta = core_sta()
    add_transfer(sta, 'pfa', 'pfb', 'fclk_in_x_i')
    pairs = [(f'pfb/x_i[{i}]', f'pfa/x_o[{i}]') for i in range(277)]
    if which == 'duplicate_destination':
        pairs[1] = pairs[0][0], pairs[1][1]
    elif which == 'duplicate_pair':
        pairs[1] = pairs[0]
    elif which == 'swapped_sources':
        pairs[0], pairs[1] = (pairs[0][0], pairs[1][1]), (pairs[1][0], pairs[0][1])
    else:
        pairs[0] = pairs[0][0], 'pfa/x_p1_o[0]'
    sta['corners']['FF']['seam_pin_sha256']['pfa->pfb/x_i'] = seam_pin_digest(pairs)
    assert check_ring(sta)['verdict'] == 'INCOMPLETE'

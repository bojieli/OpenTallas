"""EI32 producer contracts. Synthetic timing is confined to these tests."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as D
import io_hold_parent as I
import io_hold_qualification as Q
import reset_tree as RT


@pytest.fixture
def case(monkeypatch):
    return synthetic(monkeypatch)


def synthetic(monkeypatch, station=False):
    P = SimpleNamespace(name='s81_head', parts={}, types={}, ports={}, raw={}, clock={})
    wave = {}
    corners = {c: dict(exit=0, seams={}, seam_pin_sha256={}, paired_bits={}, timed_bits={}, pairskew={}) for c in ('TT', 'FF')}
    sta = dict(top='s81_head_top', instances={}, mode='flat', corners=corners, view_evidence={}, period_ps=833,
               spine='tree', spine_tree=dict(spef=True), unc_setup_ps=0, unc_hold_ps=25,
               seam_rc_sources=dict.fromkeys(('die_spef', 'top_v', 'tree_spef', 'tree_v', 'terminals_sha256', 'tree_rc_sha256'), 'c'*64),
               stitch=dict(stitched_pin_sha256={}))
    groups = Q.head_turn_inputs()
    if station:
        groups = Q.head_st_inputs()
        masters = Q.head_st_masters()
        clocks = {}
        sta['clock_transfers'] = []
        sta['seam_rc_sources'].update(plan_sha256=Q.plan_digest(P.raw), station_taps=Q.head_st_taps())
        P.clock['landing_network'] = dict(edges=[])
        monkeypatch.setattr(I, '_plan_ring_clocks', lambda p, t: clocks[t])
        monkeypatch.setattr(Q, 'HEAD_ST_PLANS', (Q.plan_digest(P.raw),))
    for (s, d, bus), (output, width) in groups.items():
        for inst in (s, d):
            t = 'hd_turn_' + inst[-1] if inst.startswith('turn') else 'hd_tile'
            if station:
                t = masters[inst]
            P.parts[inst] = dict(type=t)
            m = 'ot_s81hd_tile_p' if t == 'hd_tile' else 'ot_s81'+t
            P.types[t] = dict(module=m)
            sta['instances'][inst] = m
            sta['view_evidence'][m] = dict(kind='real', spef_present=True, netlist_sha256='a'*64, spef_sha256='b'*64)
        name = f'{s}->{d}/{bus}'
        if bus == 't_i':
            P.ports[name] = dict(src=dict(part=s, bus=output), dst=dict(part=d, bus=bus), width=565, epoch=True)
        if station and bus not in ('arst_n', 'start_i'):
            rx, tx = Q.head_st_clock(bus, output)
            clocks.setdefault(masters[d], {})[bus] = rx
            edges = P.clock['landing_network']['edges']
            if width > 1:
                P.ports[name] = dict(src=dict(part=s, bus=output), dst=dict(part=d, bus=bus),
                                     width=width - 1, epoch=True)
                edges.append(dict(src=dict(part=s, bus=tx), dst=dict(part=d, bus=rx), width=1, epoch=False))
                sta['clock_transfers'].append(dict(src=s, dst=d, src_pin=tx, dst_pin=rx, kind='clock_transfer',
                                                   source_clock_input='clk', source_leaf_pin='f/Y', receiver_leaf_pin='b/A',
                                                   source_clock_declaration='6_final.sdc', receiver_clock_declaration='6_final.sdc'))
                sta['stitch']['stitched_pin_sha256'][f'{s}->{d}/{rx}'] = D.seam_pin_digest([(f'{d}/{rx}', f'{s}/{tx}')])
                for result in corners.values():
                    result.setdefault('clock_transfers', {})[f'{s}->{d}/{rx}'] = dict(
                        status='PASS', source_clocks=1, receiver_clocks=1, common=1,
                        transfer_sha256=Q.plan_digest(sta['clock_transfers'][-1]))
            else:
                edges.append(dict(src=dict(part=s, bus=output), dst=dict(part=d, bus=bus), width=1, epoch=False))
        if bus == 'arst_n':
            wave[d] = dict(parent=s, source=s+'.'+output)
        pins = D.seam_pin_digest((f'{d}/{bus}[{i}]', f'{s}/{output}[{i}]') for i in range(width))
        sta['stitch']['stitched_pin_sha256'][name] = pins
        for c, result in corners.items():
            result['seam_pin_sha256'][name] = pins
            result['paired_bits'][name] = result['timed_bits'][name] = width
            path = dict(launch=s+'/f/CLK', capture=d+'/f/D', start=s+'/f/QN', end=d+'/f/D',
                        launch_ps=100, slack_ps=1, credit_ps=1)
            pins_pair = [path['launch'], path['end']]
            result['pairskew'][name] = dict(n=width, max=4, min=-2, crpr_hold=1, crpr_setup=1,
                                            max_cppr=3, min_cppr=-1, min_pair=pins_pair, max_pair=pins_pair,
                                            setup_path=dict(path, capture_ps=98), hold_path=dict(path, capture_ps=104))
            result['seams'][name] = {'max' if c == 'TT' else 'min':
                                     dict(bits=width, paths=width, neg=0, tns=0, worst=1, start=path['launch'], end=path['end'])}
    sta['netlist_alias'] = {t: dict(verdict='PASS') for t in sta['view_evidence']}
    for result in corners.values():
        result['clock_endpoint_coverage'] = dict(verdict='PASS')
    monkeypatch.setattr(RT, 'wavefront', lambda p: True)
    monkeypatch.setattr(RT, 'start_broadcast', lambda p: True)
    monkeypatch.setattr(RT, 'wf_plan', lambda p: dict(parts=wave))
    monkeypatch.setattr(Q, 'HEAD_TURN_PLAN', Q.plan_digest(P.raw))
    return P, sta


def test_complete(case):
    r = I.check(*case, head_turn_inputs=True)
    assert Q.head_turn_complete(r) and len(r['ports']) == 72
    assert sum(x['expected_bits'] for x in r['ports']) == 13632


def test_exclusive_scope(case):
    with pytest.raises(ValueError):
        I.check(*case, head_turn_inputs=True, all_seams=True)
    case[0].raw['changed'] = True
    with pytest.raises(ValueError):
        I.check(*case, head_turn_inputs=True)


DATA = 'turnW0a->turnW0b/t_i'
CTRL = 'tE4b10->turnE4b/start_i'


@pytest.mark.parametrize('mutate', [
    lambda s: s['corners']['FF']['seams'].pop(CTRL),
    lambda s: s['corners']['TT']['seams'][DATA]['max'].update(bits=565, paths=565),
    lambda s: s['corners']['TT']['seam_pin_sha256'].update({DATA: '0'*64}),
    lambda s: s['corners']['FF']['seams'].update({'wrong->turnE4b/start_i': {}}),
    lambda s: s['corners']['FF']['paired_bits'].update({DATA: 565}),
    lambda s: s['stitch']['stitched_pin_sha256'].pop(DATA),
    lambda s: s['view_evidence']['ot_s81hd_tile_p'].update(kind='budget'),
    lambda s: s['instances'].pop('turnW0a'),
    lambda s: s['spine_tree'].update(spef=False),
    lambda s: s.pop('seam_rc_sources'),
    lambda s: s['netlist_alias']['ot_s81hd_tile_p'].update(verdict='FAIL'),
    lambda s: s['corners']['FF'].pop('clock_endpoint_coverage'),
    lambda s: s['corners']['FF']['pairskew'][CTRL].update(crpr_hold=None),
    lambda s: s['corners']['FF']['pairskew'][CTRL].pop('crpr_setup'),
    lambda s: s['corners']['TT']['pairskew'][DATA].update(crpr_setup=float('nan')),
    lambda s: s['corners']['TT']['pairskew'][DATA].update(max_cppr=2),
    lambda s: s['corners']['TT']['pairskew'][DATA].update(min_pair=['q/Q', 'r/R']),
    lambda s: s['corners']['TT']['pairskew'][DATA].update(crpr_setup=1000000, min_cppr=999998),
    lambda s: s['corners']['TT']['pairskew'][DATA]['setup_path'].update(start='wrong/f/Q'),
    lambda s: s['corners']['TT']['pairskew'][DATA].update(n=565),
    lambda s: s['corners']['FF']['timed_bits'].update({DATA: 565}),
])
def test_incomplete(case, mutate):
    mutate(case[1])
    assert I.check(*case, head_turn_inputs=True)['verdict'] == 'INCOMPLETE'


@pytest.mark.parametrize('corner,group,key', [('FF', 'min', CTRL), ('TT', 'max', DATA)])
def test_fail(case, corner, group, key):
    case[1]['corners'][corner]['seams'][key][group].update(worst=-1, tns=-1, neg=1)
    assert I.check(*case, head_turn_inputs=True)['verdict'] == 'FAIL'


@pytest.mark.parametrize('missing', [False, True])
def test_stitched_pin_evidence(tmp_path, missing):
    from test_die_sta import _TOP_V, _PART_V, _PART_SPEF, _HDR, _dnet
    top, v, sp, die = (tmp_path / f for f in ('top.v', '6_final.v', 'part.spef', 'die.spef'))
    top.write_text(_TOP_V)
    v.write_text(_PART_V)
    sp.write_text(_PART_SPEF)
    dst = 'w:2' if missing else 'u1:a_i'
    die.write_text(_HDR + '\n' + _dnet('w', ['*I u0:a_o O', '*I u1:a_i I'], [('w:1', 0.002)],
                                       [('u0:a_o', 'w:1', 500), ('w:1', dst, 500)]))
    nl = D.read_verilog(top)['top']
    seams = D.die_seams(nl, {'part': tmp_path})
    stats = D.write_stitch(nl, {'part': D.port_dirs(v)}, {'u0': sp, 'u1': sp}, tmp_path / 'out',
                           die, witness_seams=seams)[3]
    assert stats['merged_die_nets'] == 1
    expected = {'u0->u1/a_i': D.seam_pin_digest([('u1/a_i', 'u0/a_o')])}
    assert stats['stitched_pin_sha256'] == ({} if missing else expected)


def test_clock_probe(tmp_path):
    txt = tmp_path / 'out'
    tcl = D.sta_tcl('top.v', 'top', {}, {}, 'TT', [], txt, 'flat', 833, [], witness_pairs=True)
    assert 'ot_crpr $pe NA' in tcl and 'PAIRED_BITS $gname' in tcl
    txt.write_text('PAIRED_BITS g 1\n')
    assert D.parse_sta(txt)['paired_bits'] == {'g': 1}


def test_clock_tap_requires_linked_rc(tmp_path):
    from test_die_sta import _CTREE_SPEF, _PART_SPEF
    ports = {}
    for i, text in ((D.CTREE_INST, _CTREE_SPEF), ('u0', _PART_SPEF)):
        path = tmp_path / i
        path.write_text(text)
        ports[i] = D.spef_split(path, tmp_path / (i + '.core'))[0]
    m = 'ot_s81hd_tile_p'
    mapping = {('u0', 'clk'): 'tap', (D.CTREE_INST, 't_u0__clk'): 'tap'}
    args = {'u0': m}, {m: {'clk': ('input', None, None)}}, mapping, ports
    D._require_tap_rc(*args)
    mapping['u0', 'clk'] = 'wrong'
    with pytest.raises(SystemExit, match='missing extracted clock tap'):
        D._require_tap_rc(*args)
    mapping['u0', 'clk'] = 'tap'
    ports[D.CTREE_INST]['t_u0__clk'].res.clear()
    with pytest.raises(SystemExit, match='missing extracted clock tap'):
        D._require_tap_rc(*args)


@pytest.mark.parametrize('dst', ['turnW0a', 'nst3_turn', 'sst10'])
def test_native_rc_and_paired_bits(tmp_path, monkeypatch, dst):
    import test_die_sta as f
    if not f._have_sta():
        pytest.skip('needs OpenSTA and the ASAP7 NLDM libs')
    # Deliberately exclude every generic pair so only reserved turn CPPR probes run.
    monkeypatch.setattr(f, '_TOP_V', f._TOP_V.replace('u1', dst))
    monkeypatch.setattr(f, '_CTREE_V', f._CTREE_V.replace('u1', dst))
    monkeypatch.setattr(f, '_CTREE_SPEF', f._CTREE_SPEF.replace('u1', dst))
    die = tmp_path / 'die.spef'
    die.write_text(f._HDR + '\n' + f._dnet('w', ['*I u0:a_o O', f'*I {dst}:a_i I'], [('w:1', 0.002)],
                                           [('u0:a_o', 'w:1', 500), ('w:1', f'{dst}:a_i', 500)]))
    r = f._die(tmp_path, 'flat', True, ['--die-spef', str(die), '--crpr-pairs', '0', '--witness-seam-rc'])
    name = f'u0->{dst}/a_i'
    for c in ('TT', 'FF'):
        result = r['corners'][c]
        assert result['exit'] == 0 and result['paired_bits'][name] == 1
        assert result['seam_pin_sha256'][name] == r['stitch']['stitched_pin_sha256'][name]
        assert result['timed_bits'][name] == 1
        pair = result['pairskew'][name]
        for kind, side in (('hold', 'max'), ('setup', 'min')):
            assert Q.head_turn_path(pair[kind+'_path'], 'u0', dst, pair[side], pair['crpr_'+kind])


@pytest.mark.parametrize('change,problem', [
    ('missing clock', 'missing or disconnected clock nets'),
    ('broken clock', 'disconnected internal clock RC'),
    ('wrong load', 'SPEF terminals differ from netlist'),
    ('wrong driver', 'SPEF terminals differ from netlist'),
])
def test_reject_before_sta(tmp_path, monkeypatch, change, problem):
    import test_die_sta as f
    if change == 'missing clock':
        monkeypatch.setattr(f, '_CTREE_SPEF', f._CTREE_SPEF.replace(f._dnet('n0', *f._N0), ''))
    elif change == 'broken clock':
        monkeypatch.setattr(f, '_CTREE_SPEF', f._CTREE_SPEF.replace('n0:1 b2:A', 'n0:1 n0:2'))
    else:
        token = 'ib:A' if change == 'wrong load' else 'ob:Y'
        monkeypatch.setattr(f, '_PART_SPEF', f._PART_SPEF.replace(token, 'missing:A'))
    def reject_sta(*args):
        pytest.fail('bad extraction reached native STA')
    monkeypatch.setattr(D, 'run_sta', reject_sta)
    monkeypatch.setattr(D, 'corner_libs', lambda *a: [])
    die = tmp_path / 'die.spef'
    die.write_text(f._HDR + '\n' + f._dnet('w', ['*I u0:a_o O', '*I u1:a_i I'], [('w:1', 0.002)],
                                           [('u0:a_o', 'w:1', 500), ('w:1', 'u1:a_i', 500)]))
    with pytest.raises(SystemExit, match=problem):
        f._die(tmp_path, 'flat', True, ['--die-spef', str(die), '--witness-seam-rc'])


def test_coupling_at_second_terminal():
    net = D.SpefNet('a_i')
    net.ports, net.pins = [('a_i', 'I')], [('ib:A', 'I')]
    net.caps, net.res = [('other:1', 'a_i', 0.002)], [('a_i', 'ib:A', 50)]
    assert D._port_rc({'u1': {'a_i': net}}, 'u1', 'a_i')


@pytest.mark.parametrize('witness', [False, True])
def test_unmeasured_cppr_is_distinct_from_zero(tmp_path, witness):
    import subprocess
    tcl = D.sta_tcl('top.v', 'top', {}, {}, 'TT', [], tmp_path / 'out', 'flat', 833, [], witness_pairs=witness)
    proc = next(line for line in tcl.splitlines() if line.startswith('proc ot_crpr '))
    seam = next(line for line in tcl.splitlines() if 'set credit [ot_crpr' in line)
    assert ' NA]' in seam
    script = proc + """
proc zero {cmd} {return 0.0}
puts [ot_crpr zero NA]
puts [ot_crpr unavailable NA]
namespace eval sta {
    proc redirect_string_begin {} {}
    proc report_path_end {pe} {if {$pe eq "broken"} {error fail}}
    proc redirect_string_end {} {return $::text}
}
set text "no credit"
puts [ot_crpr unavailable NA]
puts [ot_crpr unavailable]
set text " 0.00  45.00 clock reconvergence pessimism"
puts [ot_crpr unavailable NA]
puts [ot_crpr broken NA]
set text " -1.23  45.00 clock reconvergence pessimism"
puts [ot_crpr unavailable NA]
"""
    out = subprocess.check_output(['tclsh'], input=script, text=True)
    assert out.splitlines() == ['0.0', 'NA', 'NA', '0.0', '0.0', 'NA', '1.23']


def test_tns_range_scales_with_seam_width(case):
    case[1]['corners']['TT']['seams'][DATA]['max'].update(worst=-3000, tns=-1100000, neg=500)
    assert I.check(*case, head_turn_inputs=True)['verdict'] == 'FAIL'


@pytest.fixture
def station(monkeypatch):
    return synthetic(monkeypatch, station=True)


def test_station_turns(station):
    r = I.check(*station, head_st_inputs=True)
    assert r['verdict'] == 'PASS' and Q.head_st_complete(r)
    assert len(r['ports']) == 50 and sum(t['expected_bits'] for t in r['ports']) == 5180
    assert sum('forwarded_clock' in t for t in r['ports']) == 40
    assert {t['dst'] for t in r['ports']} == {'nst1', 'nst10', 'sst1', 'sst10', 'nst3_turn'}
    with pytest.raises(ValueError):
        I.check(*station, head_st_inputs=True, head_turn_inputs=True)
    station[0].raw['changed'] = True
    with pytest.raises(ValueError):
        I.check(*station, head_st_inputs=True)


@pytest.mark.parametrize('mutation', [
    lambda s: s['corners']['TT']['seams'].pop('nst4->nst3_turn/start_i'),
    lambda s: s['corners']['FF']['seams'].pop('sst9->sst10/arst_n'),
    lambda s: s['corners']['TT']['seams'].pop('lk_WN1->nst3_turn/cland_dn_ready_u1_i'),
    lambda s: s['corners']['FF']['paired_bits'].update({'lk_WN2->nst1/u_i': 514}),
    lambda s: s['corners']['TT']['clock_transfers']['lk_WS1->sst1/fclk_in_u_i'].update(common=0),
    lambda s: s['clock_transfers'][0].update(src_pin='wrong'),
    lambda s: s['clock_transfers'][0].update(source_leaf_pin='stale/Y'),
    lambda s: s['clock_transfers'][0].update(source_clock_input='bad clock'),
    lambda s: s['stitch']['stitched_pin_sha256'].pop('lk_WN1->nst3_turn/fclk_in_u1_i'),
    lambda s: s['seam_rc_sources'].update(plan_sha256='f'*64),
    lambda s: s['seam_rc_sources']['station_taps'].pop('lk_WN1'),
    lambda s: s['seam_rc_sources']['station_taps'].update(nst1=['clk']),
    lambda s: s['stitch']['stitched_pin_sha256'].pop('lk_ES1->sst10/u_i'),
    lambda s: s['instances'].update(nst1='ot_s81hd_st_n3_turn'),
    lambda s: s['netlist_alias'].pop('ot_s81hd_serdes'),
    lambda s: s['view_evidence']['ot_s81hd_st_str'].pop('spef_sha256'),
    lambda s: s.pop('seam_rc_sources'),
])
def test_station_needs_actual_paths(station, mutation):
    mutation(station[1])
    assert I.check(*station, head_st_inputs=True)['verdict'] == 'INCOMPLETE'


@pytest.mark.parametrize('mutation', [
    lambda r: r['ports'].pop(),
    lambda r: r['ports'].__setitem__(1, r['ports'][0]),
    lambda r: r['ports'][0]['clock_witness_FF'].update(source_clocks=0),
    lambda r: r['ports'][0]['forwarded_clock'].update(src_pin='fclk_out_wrong'),
    lambda r: r['ports'][0].update(forwarded_clock=dict(r['ports'][0]['forwarded_clock'], source_leaf_pin='x/Y')),
    lambda r: r['ports'][0].update(receiver_spef_sha256='d'*64),
    lambda r: r['head_st_inputs'].pop('plan_sha256'),
    lambda r: r['ports'][0].pop('clock_pin_sha256'),
    lambda r: r['ports'][0]['forwarded_clock'].update(source_clock_input='wrong'),
    lambda r: r['ports'][0]['clock_witness_TT'].pop('transfer_sha256'),
    lambda r: r['ports'][0].update(sender_netlist_sha256='d'*64),
    lambda r: r['ports'][0].update(hold_ff_ps=-1),
    lambda r: r['ports'][0].update(pair_hold_credit_FF=-1),
    lambda r: r.update(plan_sha256='f'*64),
])
def test_station_rechecks(station, mutation):
    r = I.check(*station, head_st_inputs=True)
    assert Q.head_st_complete(r)
    mutation(r)
    assert not Q.head_st_complete(r)


@pytest.mark.parametrize('receiver', Q.HEAD_ST_TYPES)
def test_station_kit_requires_all_instances(station, tmp_path, receiver):
    import json
    p, sta = station
    meta = dict(die=p.name, type=receiver, module='ot_s81'+receiver,
                instances=sorted(i for i, part in p.parts.items() if part['type'] == receiver),
                io_hold=dict(mode='sender_min', kind='ring_hold',
                requires_parent=True, plan_sha256=Q.plan_digest(p.raw)))
    (tmp_path/'budget.json').write_text(json.dumps(meta))
    ports = I._plan_ring_clocks(p, receiver)
    (tmp_path/'sdc_lint.json').write_text(json.dumps(dict(hold_in_min_ports_ps=dict.fromkeys(ports, 80))))
    v, sp = tmp_path/'6_final.v', tmp_path/'6_final.spef'
    v.write_text('netlist')
    sp.write_text('extraction')
    sta['view_evidence']['ot_s81'+receiver].update(netlist_sha256=Q.digest(v), spef_sha256=Q.digest(sp))
    receipt = I.check(p, sta, head_st_inputs=True)
    inputs = dict(kit=str(tmp_path), final_v=str(v), spef=str(sp))

    def check():
        policy = Q.port_hold_policy(dict(inputs=inputs), ['arst_n', 'start_i'])
        return Q.apply_obligation(dict(verdict='SIGNED', inputs=inputs,
                                       io_hold=policy, io_hold_parent_receipt=receipt))['release_qualified']

    assert check()
    lint = tmp_path/'sdc_lint.json'
    copy = tmp_path/'previous.json'
    copy.write_text(lint.read_text())
    inputs['sdc_lint_ctx'] = str(copy)
    for bad in ({}, dict.fromkeys(ports, -70.0)):
        lint.write_text(json.dumps(dict(hold_in_min_ports_ps=bad)))
        assert not check()
    lint.write_text(copy.read_text())
    (tmp_path/'budget.json').write_text(json.dumps(dict(meta, instances=[])))
    assert not check()
    (tmp_path/'budget.json').write_text(json.dumps(meta))
    sp.write_text('stale')
    assert not check()
    sp.write_text('extraction')
    assert check()
    # A generic v2 check could cover each bus of the master with a single instance.
    receipt['ports'] = [r for r in receipt['ports'] if r['dst'] != 'sst1']
    receipt['counts'].update(a_ports=40, **{'pass': 40})
    assert Q._passing_parent_rows(receipt)
    assert not check()


def test_station_reserves_cppr(tmp_path):
    import subprocess
    tcl = D.sta_tcl('top.v', 'top', {}, {}, 'TT', [], tmp_path/'out', 'flat', 833, [], witness_pairs=True)
    probe = next(line for line in tcl.splitlines() if 'regexp -- {->' in line)
    code = ('set ot_crpr_k 0; set ot_cand {{3 setup a->nst3_turn/start_i} {2 hold b->sst10/u_i} '
            '{1 setup a->nst11/d_i} {0 hold a->turnE2b/t_i}}\n' + probe + '\nputs [lindex $c 2]\n}\n')
    assert subprocess.check_output(['tclsh'], text=True, input=code).splitlines() == [
        'a->nst3_turn/start_i', 'b->sst10/u_i', 'a->turnE2b/t_i']


def test_station_cli(station, tmp_path, monkeypatch):
    import json
    p, sta = station
    plan, data, receipt = (tmp_path/n for n in ('plan.json', 'sta.json', 'receipt.json'))
    plan.write_text(json.dumps(p.raw))
    data.write_text(json.dumps(sta))
    monkeypatch.setattr(I.S, 'Plan', lambda raw, path: p)
    argv = [str(plan), str(data), '--head-st-inputs', '--out', str(receipt)]
    assert I.main(argv) == 0
    assert Q.head_st_complete(json.loads(receipt.read_text()))
    with pytest.raises(SystemExit):
        I.main(argv + ['--all-seams'])


def test_station_plan_is_bound_at_sta(tmp_path, monkeypatch):
    import json
    raw = dict(partition_types={'hd_st_turn': dict(module='m')},
               partitions=[dict(name='nst1', type='hd_st_turn')])
    p = tmp_path/'plan.json'
    p.write_text(json.dumps(raw))
    monkeypatch.setattr(Q, 'HEAD_ST_PLANS', (Q.plan_digest(raw),))
    assert D._station_plan(p, 's81_head_top', {'nst1': 'm'}) == Q.plan_digest(raw)
    with pytest.raises(SystemExit):
        D._station_plan(p, 's81_head_top', {'nst1': 'other'})
    p.write_text(json.dumps(dict(raw, name='another')))
    with pytest.raises(SystemExit):
        D._station_plan(p, 's81_head_top', {'nst1': 'm'})


@pytest.mark.parametrize('master', sorted(set(Q.head_st_masters().values())))
def test_station_clock_rc(master, monkeypatch, tmp_path):
    from test_die_sta import _CTREE_SPEF, _PART_SPEF
    monkeypatch.setattr(Q, 'head_st_masters', lambda: {'u0': master})
    ports = {}
    for i, text in ((D.CTREE_INST, _CTREE_SPEF), ('u0', _PART_SPEF)):
        path = tmp_path / i
        path.write_text(text)
        ports[i] = D.spef_split(path, tmp_path / (i + '.core'))[0]
    module = 'ot_s81'+master
    mapping = {('u0', 'clk'): 'tap', (D.CTREE_INST, 't_u0__clk'): 'tap'}
    args = {'u0': module}, {module: {'clk': ('input', None, None)}}, mapping, ports
    assert D._require_tap_rc(*args, station=True) == {'u0': ['clk']}
    ports['u0']['clk'].res.clear()
    with pytest.raises(SystemExit, match='missing extracted clock tap'):
        D._require_tap_rc(*args, station=True)

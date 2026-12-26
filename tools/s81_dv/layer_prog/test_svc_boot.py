"""The boot CFG frame (start offsets, P.V pads) from an arrival check: right values, and every wrong, missing or foreign value stops."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_svc as L  # noqa: E402
import svc_cycles as SC  # noqa: E402
from test_svc_seams import groups  # noqa: E402

PLANS = json.loads((HERE / 'svc/lanes_bench.json').read_text())['plans']


def res(name='T29rows'):
    p = copy.deepcopy(PLANS[name])
    return dict(schema=SC.CHECK, bind='test', e_minus_w=0, start_offsets_used=dict(used=True), rom_hop=SC.HOP, torn=[], errors=[], undetermined=[],
                misaligned_nodes=0, lanes=p['lanes'], slices=p['slices'], start_offsets=p['start_offsets'])


@pytest.mark.parametrize('name', sorted(PLANS))
def test_the_frame_loads_the_values_of_the_bind(name):
    rec = L.boot_record(res(name))
    assert L.boot_values(rec['frame']) == {s: (PLANS[name]['start_offsets'][s], PLANS[name]['pv_pad'][s]) for s in SC.SIDS}
    assert not rec['provisional'] and rec['torn'] == []
    w = int(rec['frame'], 16)
    assert w >> 508 == 12 and w >> 54 & 1 == 0 and w >> 57 & 1 == 0             # a CFG header without job owner, ALLQ or die position


def test_each_slice_reads_its_own_field():
    """RTL dsdv_svc_att.sv: gdx_r <= q_d[59 + 9*tile +: 9], pvd_r <= q_d[203 + 9*tile +: 9]"""
    r = res()
    w = int(L.boot_record(r)['frame'], 16)
    for s in range(16):
        t = L.tile_of(s)
        assert (w >> (59 + 9 * t) & 511) == r['start_offsets'][f'{s:02d}'] and (w >> (203 + 9 * t) & 511) == PLANS['T29rows']['pv_pad'][f'{s:02d}']
    assert sorted(map(L.tile_of, range(16))) == list(range(16)) and any(L.tile_of(s) != s for s in range(16))


@pytest.mark.parametrize('sid', SC.SIDS)
@pytest.mark.parametrize('field', [59, 203])
def test_a_frame_with_one_value_off_is_refused(sid, field):
    r = res()
    w = int(L.boot_record(r)['frame'], 16)
    with pytest.raises(ValueError, match=f'slice {sid}: frame'):
        L.check_boot(w ^ 1 << (field + 9 * L.tile_of(int(sid))), r)


def test_the_frame_of_another_bind_is_refused():
    with pytest.raises(ValueError, match='bind needs'):
        L.check_boot(L.boot_record(res('T28h'))['frame'], res('T29rows'))


def test_a_job_cfg_is_no_boot_frame():
    for w in (L.hdr(12, 0, 0, spec=L.cfg_spec()), L.boot_cfg([0] * 16)[1][0] ^ 1 << 508):
        with pytest.raises(ValueError, match='loads no start offsets'):
            L.check_boot(w, res())


@pytest.mark.parametrize('sid', SC.SIDS)
def test_a_missing_offset_stops(sid):
    r = res()
    r['start_offsets'] = {k: v for k, v in r['start_offsets'].items() if k != sid}
    with pytest.raises(ValueError, match='not 00..15'):
        L.boot_record(r)


@pytest.mark.parametrize('v', [512, 4096, -1, 1.0, True, None, '7'])
def test_an_offset_outside_nine_bits_stops(v):
    r = res()
    r['start_offsets'] = dict(r['start_offsets'], **{'07': v})
    with pytest.raises(ValueError, match='start offsets outside 0..511 cycles: 07='):
        L.boot_record(r)


def test_the_largest_offset_is_loaded():
    r = res()
    more = 511 - max(r['start_offsets'].values())
    r['start_offsets'] = {k: v + more for k, v in r['start_offsets'].items()}
    assert max(g for g, _ in L.boot_values(L.boot_record(r)['frame']).values()) == 511


def test_a_pad_above_nine_bits_stops():
    r = res()
    r['lanes']['pr_03_05'] += 600
    with pytest.raises(ValueError, match='P.V pads outside'):
        L.boot_record(r)


@pytest.mark.parametrize('kw, msg', [
    (dict(e_minus_w=None), 'go-offset 0'), (dict(e_minus_w=94), 'go-offset 0'), (dict(start_offsets_used=dict(used=False)), 'OT_SVC_GDX'),
    (dict(start_offsets_used=None), 'OT_SVC_GDX'), (dict(start_offsets=None), 'not 00..15'), (dict(rom_hop=6), 'registers a hop'),
    (dict(misaligned_nodes=1), 'does not close'), (dict(misaligned_nodes=None), 'does not close'), (dict(schema='x'), 'schema'),
    (dict(errors=[dict(code='SVC_START_RANGE', why='above 511')]), 'SVC_START_RANGE'),
    (dict(undetermined=[dict(code='ROOT_GO_UNPROVEN', sid=9)]), 'ROOT_GO_UNPROVEN')])
def test_a_check_that_does_not_close_stops(kw, msg):
    with pytest.raises(ValueError, match=msg):
        L.boot_record(dict(res(), **kw))


def test_torn_words():
    """on the way of GO, scores or P.V: stop, or a frame marked provisional.  The HBM read beat is not on that way"""
    r = dict(res(), torn=[dict(word='pr_00_01')], errors=[dict(code='SVC_TORN_WORD', word='pr_00_01')])
    with pytest.raises(ValueError, match='torn words .*pr_00_01'):
        L.boot_record(r)
    rec = L.boot_record(r, provisional=True)
    assert rec['provisional'] and rec['torn'] == ['pr_00_01']
    assert not L.boot_record(dict(r, torn=[dict(word='hbm_09_pc1')]))['provisional']


def test_the_att_seam_gives_the_pv_delay_only_when_it_is_not_torn():
    r = res()
    want = {s: v.pop('seam_pv') for s, v in r['slices'].items()}
    for s, v in r['slices'].items():
        v['seam_out'] = want[s]
    assert L.boot_values(L.boot_record(r)['frame']) == {s: (r['start_offsets'][s], PLANS['T29rows']['pv_pad'][s]) for s in SC.SIDS}
    with pytest.raises(ValueError, match='slice 09: torn att output seam'):
        L.boot_record(dict(r, torn=[dict(word='seam_out_09')]), provisional=True)


def test_command_line(tmp_path, capsys):
    a, b, f = tmp_path / 'a.json', tmp_path / 'b.json', tmp_path / 'boot.json'
    a.write_text(json.dumps(res())), b.write_text(json.dumps(res('T28h')))
    assert L.main(['boot', str(a), '--out', str(f)]) == 0
    assert L.main(['boot', str(a), '--check', str(f)]) == 0
    assert L.main(['boot', str(b), '--check', str(f)]) == 1 and 'bind needs' in capsys.readouterr().out
    v = SC.level(res())
    tab = tmp_path / 'cycles.json'
    tab.write_text(json.dumps(dict(paths=v['so_paths'])))
    assert L.main(['boot', str(a), '--check', str(f), '--svc-cycles', str(tab)]) == 0
    v['so_paths']['04']['start'] += 1
    tab.write_text(json.dumps(dict(paths=v['so_paths'])))
    assert L.main(['boot', str(a), '--check', str(f), '--svc-cycles', str(tab)]) == 1 and 'slice 04: cycles table start' in capsys.readouterr().out
    f.write_text(json.dumps(dict(json.loads(f.read_text()), provisional=True)))
    assert L.main(['boot', str(a), '--check', str(f)]) == 1


# ----------------------------------------------------------------------------------------- inputs of a layer compile on a placed die
def bound(tmp_path, name='T29rows', **kw):
    """bind folder, plan, table and arrival check that fit together"""
    d, plan, tab, arr = tmp_path / 'bind', tmp_path / 'plan.json', tmp_path / 'cycles.json', tmp_path / 'res.json'
    d.mkdir(exist_ok=True), plan.write_text('{}\n')
    r = dict(res(name), bind=str(d))
    (d / 'bus_groups.json').write_text(json.dumps(groups({s: (v['seam_in'], v['seam_out']) for s, v in r['slices'].items() if int(s) % 2})))
    v = SC.level(r)
    arr.write_text(json.dumps(r))
    tab.write_text(json.dumps(dict(schema=SC.SCHEMA, plan='test', plan_sha256=SC.plan_sha(plan), e_minus_w=0, pv_drift=v['pv_drift'], paths=v['so_paths'],
                                   adds=dict(PV_LAT_W=v['pv_lat_add']['W'], PV_LAT_E=v['pv_lat_add']['E'], PIO=PLANS[name]['PIO'], P_ARR=PLANS[name]['P_ARR']))))
    return dict(dict(defines=['OT_SVC_ALLQ', 'OT_SVC_GDX'], cycles=tab, arrival=arr, plan=plan, bind_plan_sha=SC.plan_sha(plan), bind_dir=d), **kw)


def test_a_placed_die_gets_table_and_frame(tmp_path):
    kw = bound(tmp_path)
    assert L.bound_inputs(tmp_path / 'out', **kw) == dict(table=str(kw['cycles']), plan=str(kw['plan']))
    rec = json.loads((tmp_path / 'out/prog/svc_boot_cfg.json').read_text())
    L.check_boot(rec['frame'], json.loads(kw['arrival'].read_text()))


def test_without_a_bind_nothing_is_written(tmp_path):
    assert L.bound_inputs(tmp_path / 'out', ['OT_SVC_ALLQ']) is None and not (tmp_path / 'out').exists()


def test_a_bound_die_without_offsets_still_needs_its_table(tmp_path):
    (tmp_path / 'bus_groups.json').write_text(json.dumps(groups({})))
    with pytest.raises(ValueError, match='SVC_CYCLES_MISSING.*--svc-cycles.*OT_SVC_CYCLES'):
        L.bound_inputs(tmp_path / 'out', ['OT_SVC_ALLQ'], bind_dir=tmp_path)
    assert json.loads((tmp_path / 'out/svc_cycles_missing.json').read_text())['bind'] == str(tmp_path) and not (tmp_path / 'out/prog').exists()
    assert L.bound_inputs(tmp_path / 'diag', ['OT_SVC_ALLQ'], bind_dir=tmp_path, diagnostic=True) is None
    assert (tmp_path / 'diag/svc_cycles_missing.json').is_file()


@pytest.mark.parametrize('miss', ['cycles', 'arrival'])
def test_a_die_with_offsets_stops_without_its_inputs(tmp_path, miss):
    kw = bound(tmp_path, **{miss: None})
    with pytest.raises(ValueError, match=f'SVC_BOOT_MISSING.*--svc-{miss}'):
        L.bound_inputs(tmp_path / 'out', **kw)
    assert not (tmp_path / 'out/prog').exists() and (tmp_path / 'out/svc_boot_missing.json').is_file()


def test_foreign_inputs_stop(tmp_path):
    kw = bound(tmp_path)
    (tmp_path / 'b').mkdir()
    other = bound(tmp_path / 'b', 'T28h')
    for bad, msg in ((dict(arrival=other['arrival']), 'arrival check is for bind'), (dict(bind_plan_sha='0' * 64), 'made from plan'),
                     (dict(defines=['OT_SVC_ALLQ']), 'no start offsets')):
        with pytest.raises(ValueError, match=msg):
            L.bound_inputs(tmp_path / 'out', **dict(kw, **bad))
    r = json.loads(other['arrival'].read_text())                           # the right folder name, another bind's lanes
    kw['arrival'].write_text(json.dumps(dict(r, bind=str(kw['bind_dir']))))
    with pytest.raises(ValueError, match='svc seams'):
        L.bound_inputs(tmp_path / 'out', **kw)
    (kw['bind_dir'] / 'bus_groups.json').write_text((other['bind_dir'] / 'bus_groups.json').read_text())        # and the same seams: the table is for other lanes
    with pytest.raises(ValueError, match='cycles table'):
        L.bound_inputs(tmp_path / 'out', **kw)
    assert not (tmp_path / 'out/prog').exists()


def test_provisional_inputs_only_for_a_diagnostic_compile(tmp_path):
    kw = bound(tmp_path)
    r = json.loads(kw['arrival'].read_text())
    kw['arrival'].write_text(json.dumps(dict(r, torn=[dict(word='sg_07_09')])))
    with pytest.raises(ValueError, match='torn words'):
        L.bound_inputs(tmp_path / 'out', **kw)
    assert L.bound_inputs(tmp_path / 'out', diagnostic=True, **kw)
    assert json.loads((tmp_path / 'out/prog/svc_boot_cfg.json').read_text())['provisional']

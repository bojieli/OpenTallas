"""A programme for a die whose service slices are split (registers between the halves) needs their dates; without them all 16 slices give wrong
words and no fault.  Reference: the set that ran in RTL with all eight split slices (svc/seams_ov28rs.json)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_svc as L  # noqa: E402
import svc_cycles as SC  # noqa: E402
import test_svc_dates_vs_rtl as R  # noqa: E402

REF = json.loads((HERE / 'svc/seams_ov28rs.json').read_text())
A = SC._arrival_check()
NONE = {}
FIVE = {s: v for s, v in REF['seams'].items() if s not in ('03', '07', '09')}          # the red control of the RTL run
DEF = ['OT_SVC_ALLQ', 'OT_SVC_GDX']


@pytest.fixture(autouse=True)
def stages():
    L.set_stage_dates(1)
    yield
    L.set_stage_dates(0)


def groups(seams, torn=None):
    """bus_groups.json as bind.py writes it, as far as the seam registers go; every slice also has a landing inside one tile"""
    rows = []
    for s in SC.SIDS:
        a, b = f'svc_lo_{s}', f'svc_lo_{s}' if s not in seams else f'svc_lo_{s}_att'
        mem = lambda src, n, w: dict(source=src, sink_bits=[[0, w - 1]], asbuilt_stages=0, landed_stages=n)  # noqa: E731
        n_in, n_out = seams.get(s, (0, 0))
        ins = [mem(f'u_rsv_{s}.cs_r', n_in, 800)] + ([mem(f'u_rsv_{s}.cs_x', n_in + 1, 5)] if torn == s else [])
        rows += [dict(sink=f'u_rsv_{s}.u_att.q', sink_part=b, src_part=a, members=ins),
                 dict(sink=f'u_rsv_{s}.ak_o', sink_part=a, src_part=b, members=[mem(f'u_rsv_{s}.u_att.o', n_out, 2198)])]
    return dict(landing=rows)


def arrival(seams, bind='test'):
    """the record svc_arrival_check.py --go-offset 0 makes of these lanes: its own model solves the start offsets"""
    sl = {s: dict(cut_d=int(s) % 2, seam_in=seams.get(s, (0, 0))[0], seam_out=seams.get(s, (0, 0))[1]) for s in SC.SIDS}
    for r in sl.values():
        r['seam_pv'] = r['seam_out']
    col = lambda k: {int(s): r[k] for s, r in sl.items()}  # noqa: E731
    m = A.Model(dict(rs=R.RS, sx=R.SX), lambda k, a, b: REF['lanes'][f'{k}_{a:02d}_{b:02d}'], col('cut_d'), col('seam_in'), col('seam_out'))
    start = m.solve_start(across=True)
    assert all(n['diff'] == 0 for n in m.nodes())
    return dict(schema=SC.CHECK, bind=bind, e_minus_w=0, start_offsets_used=dict(used=True), rom_hop=SC.HOP, torn=[], errors=[], undetermined=[],
                misaligned_nodes=0, lanes=REF['lanes'], slices=sl, start_offsets={f'{s:02d}': v for s, v in start.items()})


def bound(tmp, bind_seams, dated_seams, PIO=REF['PIO'], P_ARR=REF['P_ARR'], **kw):
    """a bind with bind_seams; arrival record and table that fit each other, made for dated_seams"""
    d, plan, tab, arr = tmp / 'bind', tmp / 'plan.json', tmp / 'cycles.json', tmp / 'res.json'
    d.mkdir(exist_ok=True), plan.write_text('{}\n')
    (d / 'bus_groups.json').write_text(json.dumps(groups(bind_seams)))
    r = arrival(dated_seams, str(d))
    v = SC.level(r)
    arr.write_text(json.dumps(r))
    tab.write_text(json.dumps(dict(schema=SC.SCHEMA, plan='test', plan_sha256=SC.plan_sha(plan), e_minus_w=0, pv_drift=v['pv_drift'], paths=v['so_paths'],
                                   adds=dict(PV_LAT_W=v['pv_lat_add']['W'], PV_LAT_E=v['pv_lat_add']['E'], PIO=PIO, P_ARR=P_ARR))))
    return dict(dict(defines=DEF, cycles=tab, arrival=arr, plan=plan, bind_plan_sha=SC.plan_sha(plan), bind_dir=d), **kw)


# ------------------------------------------------------------------------------------------------------------ the right dates
def test_the_bind_gives_exactly_the_dates_that_ran(tmp_path):
    kw = bound(tmp_path, REF['seams'], REF['seams'])
    assert L.bound_inputs(tmp_path / 'out', **kw)
    rec = json.loads((tmp_path / 'out/prog/svc_boot_cfg.json').read_text())
    assert L.boot_values(rec['frame']) == {s: (REF['start_offsets'][s], REF['pv_pad'][s]) for s in SC.SIDS}
    assert rec['pv_lat_add'] == REF['lat'] and rec['seams'] == REF['seams']
    assert json.loads(kw['cycles'].read_text())['paths'] == REF['paths']


def walked(tmp_path, dated):
    """dates of the programme made for `dated`, against the words walked through the lanes and the real seams"""
    r = arrival(dated)
    v = SC.level(r)
    real = arrival(REF['seams'])
    plan = dict(lanes=REF['lanes'], slices=real['slices'], PIO=REF['PIO'], P_ARR=REF['P_ARR'])
    num = lambda d: {int(s): x for s, x in d.items()}  # noqa: E731
    w = R.walk(REF['lanes'], R.around(plan), num(v['start_offsets']), num(v['pv_pad']))
    t, p = R.table(tmp_path, plan, num(v['start_offsets']), num(v['pv_pad']), v['pv_lat_add'], paths=v['so_paths'])
    return w, R.deviations(w, R.programme()[1], R.programme(t, p)[1], plan)


def test_the_programme_meets_every_word_behind_the_seams(tmp_path):
    w, off = walked(tmp_path, REF['seams'])
    assert off == [] and all(d == 0 for _, d in w['met'])


@pytest.mark.parametrize('dated', [NONE, FIVE], ids=['no seam', 'five of eight'])
def test_without_the_seams_scores_do_not_meet_and_dates_are_off(tmp_path, dated):
    w, off = walked(tmp_path, dated)
    assert any(d for _, d in w['met']) and off


# ------------------------------------------------------------------------------------------------------------ the stops
@pytest.mark.parametrize('dated, names', [(NONE, sorted(REF['seams'])), (FIVE, ['03', '07', '09'])], ids=['no seam', 'five of eight'])
def test_a_record_and_table_from_before_the_seams_stop(tmp_path, dated, names):
    """both fit each other and name the right bind folder and plan; only the bind itself knows better"""
    with pytest.raises(ValueError, match='do not contain the registers between the slice halves') as e:
        L.bound_inputs(tmp_path / 'out', **bound(tmp_path, REF['seams'], dated))
    assert [s for s in SC.SIDS if f'slice {s}:' in str(e.value)] == names and not (tmp_path / 'out/prog').exists()


@pytest.mark.parametrize('sid', sorted(REF['seams']))
@pytest.mark.parametrize('way', [0, 1])
def test_one_register_off_stops(tmp_path, sid, way):
    seams = {s: list(v) for s, v in REF['seams'].items()}
    seams[sid][way] += 1
    with pytest.raises(ValueError, match=f'slice {sid}: arrival check'):
        L.bound_inputs(tmp_path / 'out', **bound(tmp_path, seams, REF['seams']))


def test_seams_that_the_bind_does_not_have_stop(tmp_path):
    with pytest.raises(ValueError, match='bind 0/0'):
        L.bound_inputs(tmp_path / 'out', **bound(tmp_path, NONE, REF['seams']))


def test_a_split_die_without_start_offsets_or_inputs_stops(tmp_path):
    kw = bound(tmp_path, REF['seams'], REF['seams'])
    none = dict(kw, defines=['OT_SVC_ALLQ'], arrival=None)
    for bad in (none, dict(none, cycles=None)):
        with pytest.raises(ValueError, match='SVC_SEAMS_UNDATED: slices 01, 03'):
            L.bound_inputs(tmp_path / 'out', **bad)
    (kw['bind_dir'] / 'bus_groups.json').write_text(json.dumps(groups(NONE)))
    with pytest.raises(ValueError, match='SVC_CYCLES_MISSING'):                 # without seams the table is still needed
        L.bound_inputs(tmp_path / 'out', **dict(none, cycles=None))


def test_a_bind_that_cannot_be_read_or_is_half_there_stops(tmp_path):
    kw = bound(tmp_path, REF['seams'], REF['seams'])
    f = kw['bind_dir'] / 'bus_groups.json'
    bg = groups(REF['seams'])
    bg['landing'] = [g for g in bg['landing'] if g['sink'] != 'u_rsv_07.ak_o']
    f.write_text(json.dumps(bg))
    with pytest.raises(ValueError, match='slice 07 sits in two tiles, but its seam is not complete'):
        L.bound_inputs(tmp_path / 'out', **kw)
    f.unlink()
    with pytest.raises(ValueError, match='not readable'):
        L.bound_inputs(tmp_path / 'out', **kw)


def test_a_torn_seam_counts_with_most_of_its_bits(tmp_path):
    (tmp_path / 'bus_groups.json').write_text(json.dumps(groups(REF['seams'], torn='07')))
    assert SC.bind_seams(tmp_path) == {s: tuple(v) for s, v in REF['seams'].items()}


# ------------------------------------------------------------------------------------------------------------ PIO and P_ARR, written by hand
def test_the_need_of_the_p_path_is_the_one_of_the_rtl_side():
    r = arrival(REF['seams'])
    w = R.walk(REF['lanes'], R.around(r), *({int(s): v for s, v in REF[k].items()} for k in ('start_offsets', 'pv_pad')))
    want = max(w['tap'][s] - w['jcs'][s] for s in R.S), max([w['p_land'][s] - w['go'][s] for s in R.S] + [w['p_at'][n] - w['jcs'][n] for n in (5, 7, 9, 11)])
    assert SC.p_path_need(r) == want == tuple(REF['need'])


@pytest.mark.parametrize('name, i', [('PIO', 0), ('P_ARR', 1)])
def test_a_p_date_one_cycle_too_early_stops(tmp_path, name, i):
    assert L.bound_inputs(tmp_path / 'out', **bound(tmp_path, REF['seams'], REF['seams'], **{name: REF['need'][i]}))
    with pytest.raises(ValueError, match=f'{name} {REF["need"][i] - 1}, the lanes need {REF["need"][i]}'):
        L.bound_inputs(tmp_path / 'out', **bound(tmp_path, REF['seams'], REF['seams'], **{name: REF['need'][i] - 1}))

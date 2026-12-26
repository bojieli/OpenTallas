"""The compiler stop for a P read before its softmax row: against the RTL-side walk, against the bench, and red one cycle below the need."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p_read_check as P  # noqa: E402
import test_svc_dates_vs_rtl as T  # noqa: E402

PLANS = T.DATA['plans']


def res(name='T29rows', **seams):
    p = copy.deepcopy(PLANS[name])
    for s, (i, o) in seams.items():
        p['slices'][s[1:]].update(seam_in=i, seam_out=o, seam_pv=o)
    return dict(lanes=p['lanes'], slices=p['slices'], start_offsets=p['start_offsets'])


def limit(r, core=P.CORE_ROWS):
    """smallest PIO add that passes"""
    return P.LEAST - min(P.slack(r, 0, core).values())


@pytest.mark.parametrize('name', sorted(PLANS))
def test_the_row_need_is_the_one_of_the_rtl_walk(name):
    r = res(name)
    pad = {s: 0 for s in range(16)}
    w = T.walk(r['lanes'], T.around(r), {int(s): v for s, v in r['start_offsets'].items()}, pad)
    assert P.row_needs(r['lanes'], r['slices'], r['start_offsets']) == {s: w['tap'][s] - w['jcs'][s] for s in range(16)}


@pytest.mark.parametrize('seams', [{}, dict(s15=(2, 2)), dict(s05=(10, 10), s11=(10, 2), s13=(4, 6), s01=(8, 11))])
def test_the_walk_agrees_with_seams_of_split_slices(seams):
    r = res(**seams)
    w = T.walk(r['lanes'], T.around(r), {int(s): v for s, v in r['start_offsets'].items()}, dict.fromkeys(range(16), 0))
    assert P.row_needs(r['lanes'], r['slices'], r['start_offsets']) == {s: w['tap'][s] - w['jcs'][s] for s in range(16)}


def test_without_lanes_nothing_is_added():
    r = res()
    zero = dict(lanes=dict.fromkeys(r['lanes'], 0), slices={s: dict(cut_d=0, seam_in=0, seam_out=0, seam_pv=0) for s in r['slices']},
                start_offsets=dict.fromkeys(r['start_offsets'], 0))
    assert set(P.row_needs(**{k: zero[k] for k in ('lanes', 'slices')}, start=zero['start_offsets']).values()) == {0}
    assert P.slack(zero, 0, 0) == P.NOMINAL


@pytest.mark.parametrize('name', sorted(PLANS))
def test_one_cycle_below_the_need_is_refused_by_slice(name):
    r = res(name)
    n = limit(r)
    assert min(P.check(r, n).values()) == P.LEAST == 1            # dsdv_svc_rs.sv: missing = rows_ready <= row, rows_ready is a register
    tight = [s for s, v in P.slack(r, n).items() if v == P.LEAST]
    with pytest.raises(ValueError, match='SVC_P_READ_EARLY') as e:
        P.check(r, n - 1)
    assert all(f'slice {s:02d} 1 cycles too early' in str(e.value) for s in tight) and str(e.value).count('slice ') == len(tight)
    assert f'at least {n} needed' in str(e.value)


def test_the_core_registers_are_counted():
    r = res()
    n = limit(r, 0)
    P.check(r, n, 0)
    with pytest.raises(ValueError, match='SVC_P_READ_EARLY'):
        P.check(r, n)
    P.check(r, n + 6)


def test_a_slice_started_later_reads_later():
    """a start offset moves the slice's own counter, not only its scores: the check has to see the offsets really loaded"""
    r = res()
    n = limit(r)
    s = min(P.slack(r, n), key=P.slack(r, n).get)
    r['start_offsets'][f'{s:02d}'] = 0
    if PLANS['T29rows']['start_offsets'][f'{s:02d}']:
        with pytest.raises(ValueError, match='SVC_P_READ_EARLY'):
            P.check(r, n)
    q = res()
    q['start_offsets'] = {k: 0 for k in q['start_offsets']}
    assert limit(q) != n


@pytest.mark.parametrize('bad', [None, 1.0, '7', True])
def test_no_date_is_no_pass(bad):
    with pytest.raises(ValueError, match='cycle counts'):
        P.check(res(), bad)


def test_the_nominal_slack_is_the_one_measured():
    """bench reference, start phase 1, T29 lanes with PIO + 416: first row of slice 6 written 11 cycles before its read, slice 5: 38, 13: 329"""
    lanes = json.loads((HERE / 'svc/p_read_bench.json').read_text())
    r = dict(lanes=lanes['lanes'], slices={f'{s:02d}': dict(cut_d=s % 2, seam_in=0, seam_out=0, seam_pv=0) for s in range(16)},
             start_offsets=lanes['start_offsets'])
    assert P.slack(r, lanes['PIO'], 0) == {int(s): v for s, v in lanes['slack'].items()}
    assert (lanes['slack']['6'], lanes['slack']['5'], lanes['slack']['13']) == (11, 38, 329)


def test_the_layer_compile_stops_and_writes_nothing(tmp_path):
    """bound_inputs of a placed die with the stage set: the need of the bind passes, one cycle less stops before the boot frame is written"""
    import lower_svc as L
    import test_svc_boot as B
    sets = [f'OT_SVC_{k}={v}' for k, v in L.STAGE_SET.items()]
    kw = B.bound(tmp_path, defines=['OT_SVC_ALLQ', 'OT_SVC_GDX'] + sets)
    n = limit(res())
    tab = json.loads(kw['cycles'].read_text())
    for pio, ok in ((n, True), (n - 1, False)):
        tab['adds']['PIO'] = pio
        kw['cycles'].write_text(json.dumps(tab))
        out = tmp_path / f'out{ok}'
        if ok:
            assert L.bound_inputs(out, **kw)
            assert min(json.loads((out / 'prog/svc_boot_cfg.json').read_text())['p_read_slack'].values()) == P.LEAST
        else:
            with pytest.raises(ValueError, match='SVC_P_READ_EARLY'):
                L.bound_inputs(out, **kw)
            assert not out.exists()

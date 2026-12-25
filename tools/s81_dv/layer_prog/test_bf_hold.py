"""12-25: every BF word is sent on 4 beats, one of them with the matching position (xs_calendar.BF_HOLD)."""
import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parents[k]) for k in (0, 1)] + [str(Path(__file__).resolve().parents[2] / 's81_static_control')]
import xs_calendar as XC  # noqa: E402

REAL = [i for i in range(64) if i % 16 in (2, 5, 10, 13)]             # the measured pattern of a BF phase: 16 words in 64 rows


def rom(fam=1):
    """one phase: K 1024, 64 stream rows, 16 of them words that need units 0..3"""
    word = 1 | 0xF << 4 | sum(k << (8 + 8 * k) for k in range(4))
    stream = [word if i in REAL else 0 for i in range(64)]
    return [fam | 1024 << 1 | 64 << 14, 0] * 3, stream


def pipe(hold):
    P, S = rom()
    return XC.compile_pipeline(P, S, [0, 1, 2], 0, 231, cfg_lead=52, bf_hold=hold)


def reqs(c):
    return [(t, r['stream_pos'], c['rows'][t + XC.ADDR_LEAD]['stream_addr']) for t, r in sorted(c['rows'].items()) if 'stream_req' in r]


def test_each_word_has_two_beats_before_and_one_after_its_match():
    got = reqs(pipe(XC.BF_HOLD))
    one = got[:64]
    assert len(got) == 3 * 64
    for k, i in enumerate(REAL):
        q = one[4 * k:4 * k + 4]
        assert [p for _, p, _ in q] == [2, 2, 0, 2] and {a for _, _, a in q} == {i}
        assert [t - q[0][0] for t, _, _ in q] == [0, 1, 2, 3]


def test_one_more_row_a_phase_and_no_longer_period():
    a, b = pipe(None), pipe(XC.BF_HOLD)
    assert b['cal_rows'] - a['cal_rows'] == 3 and b['period'] == a['period']
    ma, mb = [t for t, p, x in reqs(a) if x in REAL], [t for t, p, _ in reqs(b) if p == 0]
    assert len(ma) == len(mb) == 48 and min(y - x for x, y in zip(ma, mb)) == 3 and max(y - x for x, y in zip(ma, mb)) <= 5
    assert mb[15] - ma[15] <= 4


def test_the_other_family_and_the_default_are_unchanged():
    P, S = rom()
    assert [p for _, p, _ in reqs(pipe(None))] == [0] * 192
    q = [2048 << 1 | 64 << 14, 0]
    s = [1 | (i % 4) << 1 | 3 << 12 for i in range(64)]
    assert XC.compile_phase(q, s, 0, 0)['packed'] == XC.compile_phase(q, s, 0, 0, bf_hold=XC.BF_HOLD)['packed']


def test_a_wider_hold_does_not_fit_the_row_window():
    assert pipe((3, 1))['phases'][0]['stream'][1] > pipe(XC.BF_HOLD)['phases'][0]['stream'][1] + 10
    with pytest.raises(AssertionError):
        XC.compile_pipeline(*rom(), [0, 1], 0, 66, cfg_lead=20, bf_hold=(3, 1))


class _Die:
    inst = dict(u_f_a=dict(master='col_h9_x'), u_f_b=dict(master='col_h9_x'))

    def frames_of(self, sl):
        return sorted(self.inst)


def _schedules(tmp_path, monkeypatch, **bound):
    import json
    import lower_xs as LX
    for fr in _Die.inst:
        (tmp_path / fr).write_text(json.dumps(dict(bound_plan=bound[fr]) if bound.get(fr) is not None else {}))
    monkeypatch.setattr(LX, 'source_frame_schedule', lambda master, fr: tmp_path / fr)
    return LX


@pytest.mark.parametrize('b, stops', [
    (dict(fronts_checked=True, bf_hold=[2, 1]), None), (dict(fronts_checked=False, bf_hold=[2, 1]), 'not checked'), ({}, 'not checked'),
    (None, 'not checked'), (dict(fronts_checked=True, bf_hold=None), 'programme uses'), (dict(fronts_checked=True, bf_hold=[3, 1]), 'programme uses')])
def test_a_bound_die_needs_checked_fronts(tmp_path, monkeypatch, b, stops):
    good = dict(fronts_checked=True, bf_hold=[2, 1])
    LX = _schedules(tmp_path, monkeypatch, u_f_a=good, u_f_b=b)
    if stops is None:
        LX.require_checked_fronts(_Die(), 'u_s', XC.BF_HOLD)
    else:
        with pytest.raises(ValueError, match=stops) as e:
            LX.require_checked_fronts(_Die(), 'u_s', XC.BF_HOLD)
        assert 'u_f_b' in str(e.value) and 'u_f_a' not in str(e.value)


def test_unheld_programme_needs_fronts_checked_without_the_hold(tmp_path, monkeypatch):
    LX = _schedules(tmp_path, monkeypatch, u_f_a=dict(fronts_checked=True), u_f_b=dict(fronts_checked=True, bf_hold=[2, 1]))
    with pytest.raises(ValueError, match='u_f_b.*programme uses None'):
        LX.require_checked_fronts(_Die(), 'u_s', None)


def test_fp8_programme_takes_the_go_lead_of_its_frames(tmp_path, monkeypatch):
    ok = dict(fronts_checked=True, bf_hold=[2, 1], q_word_minus_go=[-1, 2])
    LX = _schedules(tmp_path, monkeypatch, u_f_a=ok, u_f_b=dict(ok, bf_hold=None, q_word_minus_go=[-3, 0]))
    assert LX.q_command_lead(_Die(), 'u_s', 1) == 4 and LX.q_command_lead(_Die(), 'u_s', 0) == 3
    LX.require_checked_fronts(_Die(), 'u_s', LX.FP8_ONLY, dict(q_go_boundary=1, q_go_lead=4))
    for ctx, say in ((dict(q_go_boundary=1, q_go_lead=2), 'need go 4 edges ahead, programme uses 2'), ({}, 'no go lead')):
        with pytest.raises(ValueError, match=say):
            LX.require_checked_fronts(_Die(), 'u_s', LX.FP8_ONLY, ctx)
    LX = _schedules(tmp_path, monkeypatch, u_f_a=ok, u_f_b=dict(fronts_checked=True))                # an older receipt
    with pytest.raises(ValueError, match='u_f_b.*not checked against go'):
        LX.q_command_lead(_Die(), 'u_s', 1)


@pytest.mark.parametrize('f,func', [('lower_xs.py', 'lower'), ('xs_place.py', 'lower_placed'), ('xs_place.py', 'lower_placed_bf')])
def test_every_lowering_asks_for_checked_fronts(f, func):
    """a lowering without the call compiles a bound die against unchecked frames"""
    import ast
    tree = ast.parse((Path(__file__).resolve().parent / f).read_text())
    nodes = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == func]
    calls = [n for d in nodes for n in ast.walk(d) if isinstance(n, ast.Call) and getattr(n.func, 'attr', getattr(n.func, 'id', '')) == 'require_checked_fronts']
    assert calls, (f, func)


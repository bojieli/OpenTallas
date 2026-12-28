"""Phases of one frame against each other (frame_phase_sequence, XS4-RTL 2026-12-26).

Fixture frame_phase_sequence_0R01.json: the traced return tree of u_f_0R01 on frozen plan D2 (4da8ee589b82), three phases as
the compiler plans them on it (ROM 12 elements x 4 segments, BF on e1 / e5 / e10, ROM), and the start rule that S81-LEAF-ROWS
derived for this frame with a calculation of his own."""
import copy
import itertools
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / 'layer_prog'), str(HERE.parents[0])]
import frame_phase_sequence as SQ  # noqa: E402
import xs_field_calendar as XF  # noqa: E402

FX = json.loads((HERE / 'fixtures' / 'frame_phase_sequence_0R01.json').read_text())
TOPO, (ROM, BF, ROM2) = FX['topology'], [p for _, p in FX['plans']]


def shifted(**late):
    """the BF phase with each element started `late` edges after its default (the fixture's plan has e10 one edge late)"""
    p = copy.deepcopy(BF)
    for k in p['emission']['leaves']:
        e = k[1:-3]
        p['emission']['leaves'][k] = [v - BF['start_shift'][e] + late.get('e' + e, 0) for v in p['emission']['leaves'][k]]
    p['start_shift'] = {e: late.get('e' + e, 0) for e in BF['start_shift']}
    return p


def test_the_compiled_phase_obeys_the_start_rule():
    c = FX['start_rule']
    s = BF['start_shift']
    assert s['10'] - s['5'] not in c['forbidden_shift_differences_edges']
    assert SQ.sequence_faults(TOPO, [('bf', 0, BF)]) == []


@pytest.mark.parametrize('e1', [0, 3, 7])
def test_tree_and_start_rule_agree_for_every_shift(e1):
    """each start of e5 and e10 from 0 to 7 edges late: faulty exactly at the differences the rule forbids"""
    c = FX['start_rule']
    assert (c['element'], c['relative_to']) == ('e10', 'e5') and c['forbidden_shift_differences_edges'] == [0, 4]
    for e5, e10 in itertools.product(range(8), repeat=2):
        bad = SQ.sequence_faults(TOPO, [('bf', 0, shifted(e1=e1, e5=e5, e10=e10))])
        assert bool(bad) == (e10 - e5 in c['forbidden_shift_differences_edges']), (e1, e5, e10, bad)


def _first_clash(a, b, distances):
    return next(d for d in distances if SQ.sequence_faults(TOPO, [('a', 0, a), ('b', d, b)]))


@pytest.mark.parametrize('a,b', [(BF, BF), (ROM, ROM2), (BF, ROM), (ROM, BF)])
def test_phases_too_close_are_refused_and_far_apart_pass(a, b):
    d = _first_clash(a, b, range(0, 200))
    with pytest.raises(SQ.PhaseSequenceFault, match='u_f_0R01.*findings between phases'):
        SQ.check(TOPO, [('a', 0, a), ('b', d, b)], 'u_f_0R01')
    assert SQ.check(TOPO, [('a', 0, a), ('b', 2000, b)], 'u_f_0R01') == 0       # nothing overlaps: no group


def test_phase_two_places_on_is_seen_through_the_one_between():
    """a long gap to the middle phase must not hide the first phase from the third"""
    d = _first_clash(ROM, ROM2, range(0, 200))
    empty = dict(calendar='empty_frame')
    with pytest.raises(SQ.PhaseSequenceFault):
        SQ.check(TOPO, [('a', 0, ROM), ('nothing', d // 2, empty), ('b', d, ROM2)], 'f')


def test_wrong_merge_without_a_node_fault_is_seen():
    """at 30 edges words of the two ROM phases merge with each other: no node reports anything, only the results differ"""
    bad = SQ.sequence_faults(TOPO, [('a', 0, ROM), ('b', 30, ROM2)])
    assert len(bad) == 1 and 'return words missing or changed' in bad[0]


@pytest.mark.parametrize('p', [dict(BF, calendar='calendar_unmeasured'), dict(BF, faults=2), dict(ROM, faults=1), dict(ROM, emission=None)])
def test_phase_without_a_clean_calendar_is_refused(p):
    with pytest.raises(SQ.PhaseSequenceFault, match='without a fault-free return calendar'):
        SQ.check(TOPO, [('a', 0, p)], 'f')


def test_late_start_lengthens_the_minimum_distance():
    """simulated 2026-12-26 on the frame RTL (BF phase, then ROM phase): 0R01 with e10 one edge late fails at 231 and passes at
    232; 7L03 without a late start fails at 230 and passes at 231"""
    assert SQ.bf_min_distance(231, BF) == 232
    assert SQ.bf_min_distance(231, {k: v for k, v in BF.items() if k != 'start_shift'}) == 231


# ---- the field calendar uses it
def _cal(op, plan, n=3, frames=('u_f_a',), **kw):
    ph, st = XF._synthetic(op, n)
    return XF.op_calendar(op, ph, st, range(n), frame_plans={f: (TOPO, {k: plan for k in range(n)}) for f in frames}, **kw)


def test_op_period_grows_with_the_late_start_and_the_old_one_is_refused():
    ph, st = XF._synthetic('attn.wo_a', 3)
    before, now = XF.op_calendar('attn.wo_a', ph, st, range(3)), _cal('attn.wo_a', BF)
    assert now['period'] == before['period'] + 1
    assert now['predicted_span'] == before['predicted_span'] + 2 * 1 + 1             # two distances, and the last word itself
    with pytest.raises(XF.CalendarFault, match='period_ge_measured_floor'):
        _cal('attn.wo_a', BF, period=before['period'])


def test_without_as_built_frames_nothing_changes():
    ph, st = XF._synthetic('attn.wo_a', 3)
    a, b = XF.op_calendar('attn.wo_a', ph, st, range(3)), XF.op_calendar('attn.wo_a', ph, st, range(3), frame_plans=None)
    assert a == b and 'frame_plans' not in a


def test_every_frame_of_the_slice_is_checked():
    """the calendar is compiled from the first frame; a phase that is faulty only in the second must still stop it"""
    ph, st = XF._synthetic('attn.wo_b', 3)
    good, bad = {k: ROM for k in range(3)}, {0: ROM, 1: dict(ROM, faults=1), 2: ROM}
    cal = XF.op_calendar('attn.wo_b', ph, st, range(3), frame_plans=dict(u_f_a=(TOPO, good), u_f_b=(TOPO, good)))
    assert set(cal['phase_sequence_groups']) == {'u_f_a', 'u_f_b'}
    with pytest.raises(XF.CalendarFault, match='fault-free'):
        XF.op_calendar('attn.wo_b', ph, st, range(3), frame_plans=dict(u_f_a=(TOPO, good), u_f_b=(TOPO, bad)))
    with pytest.raises(XF.CalendarFault, match='no plan of phase'):
        XF.op_calendar('attn.wo_b', ph, st, range(3), frame_plans=dict(u_f_a=(TOPO, good), u_f_b=(TOPO, {0: ROM})))


def test_phases_of_two_ops_are_checked_at_their_real_starts():
    a, b = _cal('attn.wo_b', ROM), _cal('ffn.down', ROM2)
    assert XF.layer_calendar([a, b])['PASS']
    launch = a['phases'][-1]['launch'] - b['phases'][0]['launch']
    d = _first_clash(ROM, ROM2, range(0, 200))
    with pytest.raises(XF.CalendarFault, match='between phases'):
        XF.check_phase_sequence([(a, 0), (b, launch + d)], 'x')
    del b['frame_plans']
    with pytest.raises(XF.CalendarFault, match='no frame plans'):
        XF.layer_calendar([a, b])


def test_compile_ops_reads_all_frames_of_the_slice(monkeypatch):
    import lower_xs as LX
    import xs_bf as XB
    ph, st = XF._synthetic('attn.wo_b', 3)

    class Die:
        inst = {f: dict(master='ot_s81sl_col_h10_l4_lp_asb_x') for f in ('u_f_a', 'u_f_b')}

        def frames_of(self, sl):
            return sorted(self.inst)
    plans = {'u_f_a': [ROM] * 3, 'u_f_b': [ROM] * 3}
    monkeypatch.setattr(XF, 'frame_field', lambda die, fr, *a: (ph, st, {'attn.wo_b': [0, 1, 2]}, dict(
        phases=[dict(op='attn.wo_b', phase=k, plan=p) for k, p in enumerate(plans[fr])])))
    monkeypatch.setattr(LX, 'slice_index', lambda die, sl: 0)
    monkeypatch.setattr(XB, 'frame_variant', lambda m: 'asb_x')
    seen = []
    monkeypatch.setattr(XB, 'frame_topology', lambda master, var, fr: seen.append((var, fr)) or TOPO)
    r = XF.compile_ops(Die(), 'u_s', 'fx', 'L0')
    assert seen == [('asb_x', 'u_f_a'), ('asb_x', 'u_f_b')]
    assert [c['op'] for c in r['cals']] == ['attn.wo_b'] and set(r['cals'][0]['phase_sequence_groups']) == {'u_f_a', 'u_f_b'}
    plans['u_f_b'] = [ROM, dict(ROM, faults=1), ROM]                    # not the frame the calendar is compiled from
    with pytest.raises(XF.CalendarFault, match='fault-free'):
        XF.compile_ops(Die(), 'u_s', 'fx', 'L0')

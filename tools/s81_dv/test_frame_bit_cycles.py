"""Lanes whose bit groups have different cycle counts (12-25, r2 late word): bit_cycles in frame_schedule_asb and the plan
schema, and the BF front alignment check.  Each rule has a control that must be reported differently."""
import json
import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / 'die_plan')]

import frame_schedule_asb as F  # noqa: E402
import schema as S  # noqa: E402


@pytest.fixture(autouse=True)
def clean():
    F.SEAM_BITS.clear()
    yield
    F.SEAM_BITS.clear()


def plan(*bit_cycles):
    """two instances of one frame master, one r1 -> r2 lane each"""
    out = dict(partitions=[], ports=[], lanes=[])
    for i, bc in enumerate(bit_cycles):
        out['partitions'] += [dict(name=f'f{i}_b{k}', type=f'col_h9_r{k}__t1') for k in (1, 2)]
        out['ports'] += [dict(id=f'o{i}', width=8, src=dict(part=f'f{i}_b1')), dict(id=f'i{i}', width=8, dst=dict(part=f'f{i}_b2'))]
        ln = dict(id=f'fi_{i}_r1r2', ports=[f'o{i}', f'i{i}'])
        out['lanes'].append(dict(ln, bit_cycles=bc) if bc is not None else ln)
    return out


ROW = [dict(bits=[2, 5], cycles=-1)]


def test_plan_without_the_key_has_no_split():
    assert F.seam_bit_cycles(plan(None, None), 'col_h9') == {}


def test_split_is_read_per_seam_and_only_for_this_master():
    assert F.seam_bit_cycles(plan(ROW, ROW), 'col_h9') == {'u_s12': [(2, 5, -1)]}
    assert F.seam_bit_cycles(plan(ROW, ROW), 'col_h10') == {}


def test_instances_that_differ_need_one_frame():
    with pytest.raises(ValueError, match='differ between frame instances'):
        F.seam_bit_cycles(plan(ROW, None), 'col_h9')
    assert F.seam_bit_cycles(plan(ROW, None), 'col_h9', {'f0_b1', 'f0_b2'}) == {'u_s12': [(2, 5, -1)]}
    assert F.seam_bit_cycles(plan(ROW, None), 'col_h9', {'f1_b1', 'f1_b2'}) == {}


@pytest.mark.parametrize('bad', [[dict(bits=[2, 8], cycles=-1)], [dict(bits=[5, 2], cycles=-1)], [dict(bits=[2, 5], cycles=0)],
                                 [dict(bits=[2, 5], cycles=-1), dict(bits=[5, 6], cycles=1)]])
def test_rows_outside_the_port_overlapping_or_empty_raise(bad):
    with pytest.raises(ValueError, match='bit_cycles'):
        F.seam_bit_cycles(plan(bad), 'col_h9')


def test_seam_bits_get_their_own_depth():
    mod = dict(netnames={'u_s12.q': dict(bits=list(range(10, 18)))})
    assert set(F.seam_extra_bits(mod, {'u_s12': 3}).values()) == {3}                   # no split: one depth, as before
    F.SEAM_BITS['u_s12'] = [(2, 5, -1)]
    got = F.seam_extra_bits(mod, {'u_s12': 3})
    assert [got[b] for b in range(10, 18)] == [3, 3, 2, 2, 2, 2, 3, 3]
    with pytest.raises(ValueError, match='below the as-built seam'):
        F.seam_extra_bits(mod, {})


def front(**late):
    return {'e13': {(p, k): {'cf': 20 + late.get(p, 0)} for p in F.FRONT_PINS for k in range(2)}}


def test_front_moved_as_one_passes_and_a_split_word_is_named():
    base = front()
    assert F.front_check(base, front(**{p: 3 for p in F.FRONT_PINS})) == ({'e13': 3}, [])
    moved, bad = F.front_check(base, front(xb_data=1))
    assert moved == {} and len(bad) == 1 and bad[0].startswith('FRONT_TORN e13') and '+1 on xb_data[1:0]' in bad[0]
    one = front()
    one['e13'][('go', 1)] = {'cf': 21}
    assert '+1 on go[1:1]' in F.front_check(base, one)[1][0]


def test_held_words_allow_two_late_to_one_early():
    base, hold = front(), F.bf_hold_range()
    assert hold == (2, 1)
    say = lambda **late: F.front_check(base, front(**late), hold)
    assert say(xb_data=2) == ({'e13': 0}, []) and say(x0=2, x1=1) == ({'e13': 0}, [])          # data after the match
    assert say(xb_meta=1) == ({'e13': 1}, [])                                                  # data one edge before it
    for late in (dict(xb_data=3), dict(x0=3), dict(xb_meta=2), dict(x1=3, xb_data=1)):
        moved, bad = say(**late)
        assert moved == {} and bad[0].startswith('FRONT_RANGE e13'), late
    assert 'controls apart' in say(cfg=1, xb_data=1)[1][0]                                     # cfg and go must stay together
    assert F.front_check(base, front(xb_data=1))[1][0].startswith('FRONT_TORN')                # without the hold: as before


def test_front_with_another_source_is_not_measured_silently():
    other = front()
    other['e13'][('x0', 0)] = {'ret': 20}
    assert F.front_check(front(), other)[1][0].startswith('FRONT_SOURCE e13.x0[0]')


def lane_schema():
    def find(o):
        if isinstance(o, dict):
            if 'bit_cycles' in o:
                return o['bit_cycles']
            return next((r for r in map(find, o.values()) if r), None)
        return next((r for r in map(find, o) if r), None) if isinstance(o, list) else None
    return find


def test_schema_takes_the_key_and_refuses_a_zero_row():
    jsonschema = pytest.importorskip('jsonschema')
    s = lane_schema()(S.SCHEMA)
    jsonschema.validate(ROW, s)
    for bad in ([], [dict(bits=[2, 5], cycles=0)], [dict(bits=[2], cycles=1)], [dict(bits=[2, 5])]):
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(bad, s)
    committed = json.loads((Path(S.__file__).parent / 'die_plan.schema.json').read_text())
    assert lane_schema()(committed) == json.loads(json.dumps(s))


def station(word=0, go=0, src='cf'):
    return {'c0_1': dict(inputs={'xs_v': [(src, 20 + word)], 'xs_q0': [(src, 20 + word)]}, control={'go': [('seq', 9 + go)]})}


@pytest.mark.parametrize('word', [-9, -4, 0, 2])
def test_fp8_word_against_go_is_measured(word):
    assert F.q_bank_check(station(), station(word)) == ([word, word], [])
    assert F.q_bank_check(station(), station(word + 3, 3)) == ([word, word], [])               # word and go together: no change


def test_fp8_words_too_far_apart_for_one_go_lead():
    ab = dict(station(), **{'c0_2': station()['c0_1']})
    say = lambda d: F.q_bank_check(ab, {'c0_1': station(-4)['c0_1'], 'c0_2': station(d)['c0_1']})
    assert say(F.Q_SPREAD - 4) == ([-4, F.Q_SPREAD - 4], [])
    assert say(F.Q_SPREAD - 3)[1][0].startswith('Q_SPREAD')


def test_fp8_word_from_another_source_or_missing_is_a_fault():
    assert F.q_bank_check(station(), station(src='x'))[1][0].startswith('Q_SOURCE c0_1.xs')
    assert F.q_bank_check(station(), {})[1][0].startswith('Q_SOURCE c0_1')
    assert F.q_bank_check({}, station())[1][0] == 'Q_SOURCE c0_1: only in the bound frame'
    assert F.q_bank_check({}, {}) == (None, ['Q_SOURCE: no FP8 element found in the frame'])


def test_fp8_word_whose_halves_are_apart_is_a_fault():
    now = station()
    now['c0_1']['inputs']['xs_q0'] = [('cf', 21)]
    span, bad = F.q_bank_check(station(), now)
    assert span == [0, 1] and len(bad) == 1 and bad[0].startswith('Q_TORN c0_1')
    a, b = station(), station()                                                                # three depths, only the middle one moved
    a['c0_1']['inputs']['xs_q0'] = [('cf', d) for d in (18, 20, 22)]
    b['c0_1']['inputs']['xs_q0'] = [('cf', d) for d in (18, 21, 22)]
    assert F.q_bank_check(a, b)[1][0].startswith('Q_TORN c0_1')


def test_no_front_or_another_kind_of_front_is_a_fault(monkeypatch):
    assert F.front_check({}, {}) == ({}, ['FRONT_SOURCE: no BF front found in the frame'])
    assert F.front_check(front(), dict(front(), e14=front()['e13']))[1] == ['FRONT_SOURCE e14: only in the bound frame']
    monkeypatch.setattr(F, 'trace', lambda *a: ({}, {'c': {}}, {'c': 'dsfd_bf_front_static'}, {}))
    with pytest.raises(ValueError, match='another kind'):
        F.front_ages({}, 'top')


@pytest.mark.parametrize('ctl,ok', [(5, True), (6, False), (-2, True), (-3, False)])
def test_held_word_controls_stay_in_the_simulated_range(ctl, ok):
    moved, bad = F.front_check(front(), front(go=ctl, cfg=ctl, f_prog=ctl), F.bf_hold_range())
    assert (bad == []) == ok and (ok or 'match minus controls' in bad[0])


def test_front_and_word_faults_reach_the_verdict():
    """without this sum a torn frame is written with verdict PASS"""
    src = Path(F.__file__).read_text()
    assert 'fails += pf + front_bad' in src and 'front_bad = front_bad + q_bad' in src

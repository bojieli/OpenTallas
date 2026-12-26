"""controls of xgo_frame_check: rows of three frames of T29.1 candidate e7bdaa0522bf (fixture), RTL of this repository"""
import copy, gzip, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import xgo_frame_check as X
import os
ROOT = Path(os.environ.get('XGO_ROOT') or H.parents[1])
P = json.loads(gzip.decompress((H / 'xgo_frames_fixture.json.gz').read_bytes()))


def one(f, plan=P, add=(), **k):
    b, r = X.run(plan, ROOT, only=[f], add=add)[f]; return X.verdict(r, **k), {x[0]: (x[2], x[1]) for x in r}, b


def test_in_step():
    v, e, _ = one('E2_p4'); assert v == 'PASS' and e['r0.u_e0'] == ('PASS', [0]) and e['r2.u_e14'] == ('PASS', [0])


def test_3L03_as_built_read_in_counted_databases():
    """6015e83c92b2, 100f1462a785, 9a048ecff444: +2,-1,+1,+1 / +1 / +2; dates needed, not equal"""
    v, e, _ = one('W2_p6'); assert v == 'DATES' and one('W2_p6', strict=True)[0] == 'FAIL'
    assert [e[f'r0.u_e{i}'][1] for i in range(4)] == [[2], [-1], [1], [1]]
    assert all(e[f'r1.u_e{i}'][1] == [1] for i in (5, 6, 7, 9)) and all(e[f'r2.u_e{i}'][1] == [2] for i in (10, 11, 12, 14))


def test_unequal_halves_block():
    v, e, b = one('E3_p6'); assert v == 'FAIL' and e['r2.u_e10'] == ('TORN', [1, 2])
    er, s = X.gate(P, ROOT, [b[2]]); assert er and s['errors'] == len(er)
    assert X.gate(P, ROOT, [one('E2_p4')[2][1]])[0] == []


def test_one_register_moved():
    b = one('E2_p4')[2]
    assert one('E2_p4', add=[(b[1], 'u_bs6', 'i_x0', 1)])[1]['r1.u_e6'][0] == 'TORN'
    assert one('E2_p4', add=[(b[1], 'u_s6', 'lc', 1)])[1]['r1.u_e6'] == ('DATED', [-1])
    assert one('E2_p4', add=[(b[0], 'u_t0', 'cci', 1)])[1]['r2.u_e14'] == ('DATED', [-1])          # handed on r0 -> r1 -> r2


def test_unknown_never_passes():
    q = copy.deepcopy(P); b = one('E2_p4')[2]; q['partition_types'][b[1]]['relay_depth'].append(dict(inst='u_bs99', port='i_x0', D=1, side='sink'))
    assert one('E2_p4', q)[0] == 'UNKNOWN'
    q = copy.deepcopy(P); q['partitions'] = [p for p in q['partitions'] if p['name'] != 'fE2_p4_b1']; assert one('E2_p4', q)[0] == 'UNKNOWN'
    q = copy.deepcopy(P); q['lanes'] = [l for l in q['lanes'] if l['id'] != 'fi_E2_p4_r1r2']; assert one('E2_p4', q)[0] == 'UNKNOWN'


def test_bf_element():
    """r0.u_e1 of this frame is in step as built: x2 alone late = torn, x and x2 late = fault, go late (x earlier) = allowed"""
    b = one('E2_p4')[2]; r = [(b[0], 'u_t0', 'xai', 1), (b[0], 'u_t0', 'xbi', 1), (b[0], 'u_t0__payload', 'i', 1)]; e = lambda a: one('E2_p4', add=a)[1]['r0.u_e1']
    assert e([]) == ('PASS', [0]) and e(r[2:])[0] == 'BF-TORN' and e(r) == ('BF-LATE', [1]) and e([(b[0], 'u_t0', 'cci', 1)]) == ('BF-DATED', [-1])
    R = [('r0.u_e1', [1], 'BF-LATE', '', [], True, [], [])]; assert X.verdict(R, bf=True) == 'FAIL' and X.verdict(R) == 'PASS'
    assert one('E2_p4', bf=True)[0] == 'FAIL'          # r2.u_e15 is torn as built


def test_a_whole_x_outside_the_simulated_range_stops():
    """XS4-RTL 2026-12-26: ROM right from -1 to +3; at -2 the first segment of every row is lost and no fault bit is set"""
    b = one('E2_p4')[2]; go = lambda n: [(b[1], 'u_s6', 'lc', n)]; x = lambda n: [(b[1], 'u_bs6', 'i_x0', n), (b[1], 'u_bs6', 'i_x1', n)]
    for add, want in ((go(1), ('DATED', [-1])), (go(2), ('RANGE', [-2])), (x(3), ('DATED', [3])), (x(4), ('RANGE', [4]))):
        v, e, _ = one('E2_p4', add=add); assert e['r1.u_e6'] == want and v == ('DATES' if want[0] == 'DATED' else 'FAIL'), (add, v, e['r1.u_e6'])


def test_bf_element_two_edges_early():
    b = one('E2_p4')[2]; e = one('E2_p4', add=[(b[0], 'u_t0', 'cci', 2)])[1]['r0.u_e1']; assert e == ('BF-EARLY', [-2])
    R = [('r0.u_e1', [-2], 'BF-EARLY', '', [], True, [], [])]; assert X.verdict(R, bf=True) == 'FAIL' and X.verdict(R) == 'PASS'


def test_the_limits_are_those_of_the_programme():
    """the compiler (frame_return_plan.py) and this check must allow the same range; read, not imported: that file loads the whole programme compiler"""
    import ast
    f = ROOT / 'tools/s81_dv/frame_return_plan.py'
    if not f.is_file():
        import pytest
        pytest.skip('no tools/s81_dv in this checkout')
    got = [ast.literal_eval(n.value) for n in ast.parse(f.read_text()).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'X_MINUS_GO']
    assert got == [X.X_MINUS_GO]

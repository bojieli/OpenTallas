"""Differential checks for the clock cap search. Run this file with an old hook
path to compare against a previous revision instead of the exhaustive scan.
"""
from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_clock_taps_cap_recheck as taps  # noqa: E402


# Allow 2-D locations in the existing mock and include every connect in stdout.
TRACE = r"""
proc bbp {xy m} {return [lindex $xy [expr {$m in {yMin yMax}}]]}
rename instp real_instp
proc instp {name m args} {
  if {$m eq "getLocation"} {return $::X($name)}
  real_instp $name $m {*}$args
}
rename itp real_itp
proc itp {id m args} {
  if {$m eq "connect"} {puts "CONNECT $id $args"}
  real_itp $id $m {*}$args
}
"""


def compare(tmp_path, body, env, old=None):
    hook = taps.HOOK
    if old is None:
        old = tmp_path / "full_scan.tcl"
        script = hook.read_text()
        # Disable the shortlist in a copy. No environment keys or policy changes.
        marker = '  if {$ct_tile} {\n    set ct_bound '
        assert script.count(marker) == 1
        old.write_text(script.replace(marker, '  set ct_tile 0\n' + marker))
    with pytest.MonkeyPatch.context() as m:
        m.setattr(taps, 'HOOK', old)
        reference = taps.run(tmp_path, TRACE + body, env)
    actual = taps.run(tmp_path, TRACE + body, env)
    assert actual == reference  # full stdout including event order, all nets, JSON
    return actual


def inputs(points, sinks, cap, reach, spill):
    body = []
    for i, (x, y) in enumerate(points):
        name = f'clk_t{i}' if i else 'clk'
        body.append(f'addtap {name} {{{x} {y}}}')
    for i, (x, y) in enumerate(sinks):
        body.append(f'ff u{i} {{{x} {y}}}')
    env = (f'set ::env(OT_TAP_MAX_SINKS) {cap}\nset ::env(OT_TAP_REASSIGN_UM) {reach}\n'
           f'set ::env(OT_TAP_SPILL_UM) {spill}\nset ::env(OT_TAP_CAP_CASCADE) 1')
    return '\n'.join(body), env


def test_equal_cost_fanout_and_tile_corners(tmp_path, old=None):
    # Exact-boundary ties. Two full neighbours have to eject 100 sinks each.
    points = [(0, 0), (-200, 200), (200, -200), (-400, 400), (400, -400)]
    sinks = [points[0]] * 300 + [points[1]] * 100 + [points[2]] * 100
    out, nets, report = compare(tmp_path, *inputs(points, sinks, 100, 400, 0), old)
    assert 'CAP_CASCADE 200 ejection chains' in out
    assert nets['u0'] == 'n_clk_t1' and nets['u100'] == 'n_clk_t2'
    assert list(report['sinks'].values()) == [100] * 5


def test_spill_extends_beyond_original_tile_radius(tmp_path, old=None):
    points = [(0, 0), (240, -160)]
    out, nets, _ = compare(tmp_path, *inputs(points, [(0, 0)] * 5, 4, 100, 400), old)
    assert 'spill reach 400' in out
    assert nets['u0'] == 'n_clk_t1'


def test_seeded_cascades(tmp_path, old=None):
    rng = random.Random(807)
    for _ in range(48):
        cap = rng.randrange(2, 16)
        points = [(rng.randrange(-5, 6), rng.randrange(-5, 6)) for _ in range(rng.randrange(3, 20))]
        sinks = [rng.choice(points) for _ in range(rng.randrange(1, 2 * cap * len(points)))]
        body, env = inputs(points, sinks, cap, rng.choice([0.5, 1, 2, 3.5, 6]), rng.choice([0, 5]))
        compare(tmp_path, body, env, old)


@pytest.mark.parametrize("span,cascade", [(0, 0), (0, 1), (50, 1)])
def test_full_taps_skip_location_searches_but_keep_warnings(tmp_path, span, cascade):
    # Nearest assignment reads each location once. Both cap passes see full
    # taps, even when the first pass retries with a larger spill radius.
    body, env = inputs([(0, 0), (10, 0), (20, 0)], [(0, 0)] * 5 + [(10, 0)] * 3 + [(20, 0)] * 2,
                       2, 10, 20)
    trace = TRACE.replace('return $::X($name)', 'puts "LOCATION $name"; return $::X($name)')
    env += f'\nset ::env(OT_TAP_SPAN_UM) {span}\nset ::env(OT_TAP_CAP_CASCADE) {cascade}'
    out, _, report = taps.run(tmp_path, trace + body, env)
    assert out.count('LOCATION ') == 10
    assert out.count('spill reach 20') == 2
    assert out.count('no tap with room within 10 um') == 2
    assert out.count('WARN CAP_AFTER_HOP_LATCH') == 2
    assert report['over_cap'] == ['clk', 'clk_t1']


def test_capacity_shortfall_still_fills_last_slot(tmp_path):
    body, env = inputs([(0, 0), (10, 0)], [(0, 0)] * 6 + [(10, 0)], 2, 10, 20)
    out, _, report = compare(tmp_path, body, env)
    assert report['sinks'] == {'clk': 5, 'clk_t1': 2}
    assert '1 sinks re-assigned' in out


if __name__ == '__main__':
    import tempfile

    with tempfile.TemporaryDirectory() as work:
        for test in (test_equal_cost_fanout_and_tile_corners, test_spill_extends_beyond_original_tile_radius,
                     test_seeded_cascades):
            test(Path(work), Path(sys.argv[1]).resolve(strict=True))
    print('Matched previous hook on all 50 cases')

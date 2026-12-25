"""Exercise the actual Tcl hooks, including connection order and final reports."""
from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_tap_cap_tiles as tiles  # noqa: E402

FLAG = '\nset ::env(OT_TAP_PRUNE_EJECTIONS) '


def compare(tmp_path, body, env):
    reference = tiles.taps.run(tmp_path, tiles.TRACE + body, env + FLAG + '0')
    actual = tiles.taps.run(tmp_path, tiles.TRACE + body, env + FLAG + '1')
    assert actual == reference
    return actual


@pytest.mark.parametrize('span,reach,spill,expected', [
    (0, 400, 0, 1), (399, 400, 0, 0), (400, 400, 0, 1),
    (400, 399, 0, 0), (400, 399, 400, 1),
])
def test_reach_span_and_spill(tmp_path, span, reach, spill, expected):
    pts = [(0, 0), (200, -200), (400, -400)]
    body, env = tiles.inputs(pts, [pts[0]] * 3 + [pts[1]] * 2, 2, reach, spill)
    out, _, _ = compare(tmp_path, body, env + f'\nset ::env(OT_TAP_SPAN_UM) {span}')
    assert f'CAP_CASCADE {expected} ejection chains' in out


@pytest.mark.parametrize('x,span', [(420, 0), (390, 100)])
def test_skips_unreachable_full_tap(tmp_path, x, span):
    pts = [(0, 0), (x, 0), (x + 200, 0)]
    body, env = tiles.inputs(pts, [(0, 0)] * 3 + [(x, 0)] * 2, 2, 400, 0)
    env += f'\nset ::env(OT_TAP_SPAN_UM) {span}'
    compare(tmp_path, body, env)
    trace = tiles.TRACE.replace('return $::X($name)', 'puts "LOCATION $name"; return $::X($name)')
    def visits(flag):
        out, _, _ = tiles.taps.run(tmp_path, trace + body, env + FLAG + flag)
        return out.count('LOCATION u3')
    assert visits('1') < visits('0')


def test_seeded_cascades(tmp_path):
    rng = random.Random(214)
    for _ in range(52):
        cap = rng.randrange(2, 16)
        pts = [(rng.randrange(-10, 11), rng.randrange(-10, 11)) for _ in range(rng.randrange(3, 18))]
        sinks = [rng.choice(pts) for _ in range(rng.randrange(3, 2 * cap * len(pts)))]
        body, env = tiles.inputs(pts, sinks, cap, rng.choice([0.5, 1, 3.5, 7, 14]), rng.choice([0, 5, 15]))
        compare(tmp_path, body, env + f'\nset ::env(OT_TAP_SPAN_UM) {rng.choice([0, 2, 5, 8.5, 16])}')


def test_unbounded_mode_preserves_relative_distance(tmp_path):
    # Without absolute reach, the extra-distance rule may accept a neighbour
    # whose absolute distance exceeds the pitch. Never prune in this mode.
    body, env = tiles.inputs([(0, 0), (200, 0), (400, 0)], [(0, 0)] * 3 + [(200, 0)] * 2, 2, 100, 0)
    compare(tmp_path, body, env + '\nunset ::env(OT_TAP_REASSIGN_UM)')


def test_last_incoming_sink_can_reach_full_tap(tmp_path):
    # A helper that tests only the first incoming location misses this chain.
    body, env = tiles.inputs([(0, 0), (410, 0), (800, 0)], [(0, 0)] * 2 + [(10, 0)] + [(410, 0)] * 2,
                             2, 400, 0)
    out, _, _ = compare(tmp_path, body, env)
    assert 'CAP_CASCADE 1 ejection chains' in out

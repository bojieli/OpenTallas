"""Contract and geometry checks for the opt-in Gunit power hook."""
from pathlib import Path
import random
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_gunit as g  # noqa: E402
import pg_macro_reach as reach  # noqa: E402


@pytest.mark.parametrize('phase', [0, 4, 20, 32, 52, 63])
def test_interval_mask_matches_rectangle_scan(phase):
    rng = random.Random(20261221)
    paths = [(x, x + 110) for x in range(200, 1800, 103)]
    obs = [(x, y, x + 200, y + 32) for x, y in
           [(rng.randrange(2000), rng.randrange(2000)) for _ in range(120)]]
    for margin in g.MARGINS:
        masks = g.blocked_rows(obs, paths, phase, margin)
        for k in range(36):
            y = phase + k * 64
            for i, (a, b) in enumerate(paths):
                expected = any(max(x-b, a-X, v-y-16, y-16-V) < margin for x, v, X, V in obs)
                assert bool(masks[k] & (1 << i)) == expected


def trial(obs=(), cuts=(), wires=(), center=1020):
    pins = [('i', 'VDD', center-60, 0, center+60, 14000)]
    return g.solve(pins, {'i': (0, 0)}, {'VDD': [(2976, 0, 210000)]},
                   list(wires), list(obs), list(cuts))


def test_narrow_clearance_and_grid():
    row, = trial([(1080, 0, 2500, 6000)], [(2100, 6000, 2140, 8000)], [(0, 8000, 3100, 9000)])
    net, cx, y, sx, a, b = row
    assert (net, cx, sx, a, b) == ('VDD', 1032, 2976, 1009, 3003)
    assert y % 64 == 32 and y >= 9136


def test_obstruction_prevents_unsafe_fallback():
    with pytest.raises(ValueError, match='no clear jog'):
        trial([(0, 0, 4000, 14000)])
    with pytest.raises(ValueError, match='pin phase'):
        trial(center=1000)


@pytest.mark.parametrize('rows', [['END'], ['END', 'END'], ['BF i 0 0', 'BF i 0 0'],
                                  ['OBS 40 20 10 10'], ['W VCC M6 1 1 2 2'], ['O bad']])
def test_incomplete_or_unknown_dump_rejected(rows):
    with pytest.raises(ValueError):
        g.geometry(rows)


def test_independent_contacts_expose_port_shortcut():
    lines = ['I\ti\tbf\t2', 'W\tVDD\tM5\t0\t0\t100\t100',
             'T\tVDD\tM5\t0\t0\t100\t100',
             'M\tVDD\ti\tbf\tVDD\t0\t0\tM5\t0\t0\t90\t90',
             'M\tVDD\ti\tbf\tVDD\t0\t0\tM5\t200\t0\t290\t90', 'END']
    assert reach.judge(lines)['verdict'] == 'PASS'
    assert reach.judge(reach._independent(lines))['unconnected_pin_shapes'] == 1


def test_opt_in_kit_staging(tmp_path):
    import core_flow
    core_flow.stage_grt183(tmp_path)
    for name in ('pg_gunit.py', 'pg_gunit.tcl'):
        assert (tmp_path / name).read_bytes() == (HERE / name).read_bytes()


def test_conflicting_flags_abort(tmp_path):
    script = tmp_path / 'test.tcl'
    script.write_text(f'source {HERE}/pg_macro_reach.tcl\nset ::env(OT_GUNIT_BF_PG) 1\n'
                      'set ::env(OT_PG_JOG) 0\not_pg_macro_reach floorplan\n')
    run = subprocess.run(['tclsh', script], capture_output=True, text=True)
    assert run.returncode and 'conflicting PG jog settings' in run.stderr


def test_required_judge_rejects_incomplete_dump(tmp_path):
    src = tmp_path / 'incomplete'
    src.write_text('I\ti\tbf\t2\n')
    assert reach.run_judge(src, 'floorplan', tmp_path) == 0
    assert reach.run_judge(src, 'floorplan', tmp_path, gunit=True) != 0


def test_missing_hook_not_silent_when_enabled(tmp_path):
    src = tmp_path / 'pdn.tcl'
    src.write_text('orfs_write_db $::env(RESULTS_DIR)/2_4_floorplan_pdn.odb\n')
    reach.patch(tmp_path, tmp_path)
    wrapper = tmp_path / 'wrapper.tcl'
    wrapper.write_text(f'set ::env(OT_GUNIT_BF_PG) 1\nset ::env(RESULTS_DIR) {tmp_path}\n'
                       'proc orfs_write_db {args} {puts COMMITTED}\n'
                       f'source {src}\n')
    result = subprocess.run(['tclsh', wrapper], capture_output=True, text=True)
    assert result.returncode and 'COMMITTED' not in result.stdout

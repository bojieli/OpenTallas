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


def staged(tmp_path):
    import core_flow
    kit = tmp_path / 'kit'
    scripts = tmp_path / 'scripts'
    kit.mkdir()
    scripts.mkdir()
    core_flow.stage_grt183(kit)
    (kit / 'config.mk').write_text('export OT_GUNIT_BF_PG = 1\n')
    for name, db, _ in reach.HOOKS:
        (scripts / name).write_text(f'  orfs_write_db $::env(RESULTS_DIR)/{db}.odb\n')
    return kit, scripts


def wrapper(kit, scripts):
    import os
    env = dict(os.environ, OT_GRT183_WORK=str(kit), OT_GRT183_SCRIPTS=str(scripts), OT_GRT183_RESUME='0')
    env.pop('OT_GUNIT_BF_PG', None)
    (kit / 'probe.mk').write_text('include config.mk\nall:\n\t@echo "$$OT_GUNIT_BF_PG" >made\n')
    return subprocess.run(['bash', 'grt183_make.sh', 'make', '-s', '-f', 'probe.mk'],
                          cwd=kit, env=env, capture_output=True, text=True)


def test_config_triggers_make_install_and_repeated_run(tmp_path):
    kit, scripts = staged(tmp_path)
    for _ in range(2):
        r = wrapper(kit, scripts)
        assert r.returncode == 0, (r.stdout, r.stderr)
        assert (kit / 'made').read_text() == '1\n'
        assert 'OT_GUNIT_BF_PG installed floorplan place' in r.stdout
        for name, db, stage in reach.HOOKS:
            data = (scripts / name).read_text()
            assert data.count('ot_pg_macro_reach ') == 1
            assert data.index(f'ot_pg_macro_reach {stage} {kit}') < data.index('missing Gunit PG receipt') < data.index('  orfs_write_db')


@pytest.mark.parametrize('issue', ['missing', 'duplicate', 'stale', 'wrong_source', 'no_helper',
                                   'no_judge', 'patch_failure', 'empty_receipt', 'no_export', 'redefined'])
def test_required_hook_cannot_be_skipped(tmp_path, issue):
    kit, scripts = staged(tmp_path)
    if issue == 'missing':
        (scripts / 'pdn.tcl').write_text('other script\n')
    if issue == 'duplicate':
        p = scripts / 'detail_place.tcl'
        p.write_text(p.read_text() * 2)
    if issue in ('stale', 'wrong_source'):
        p = scripts / 'pdn.tcl'
        if issue == 'stale':
            p.write_text('# OT_PG_MACRO_REACH stub\n' + p.read_text())
        else:
            reach.patch(scripts, kit, required=True)
            p.write_text(p.read_text().replace('ot_pg_macro_reach floorplan', '# suppressed'))
    if issue == 'no_helper':
        (kit / 'pg_gunit.py').unlink()
    if issue == 'no_judge':
        (kit / 'pg_macro_reach.py').unlink()
    if issue in ('patch_failure', 'empty_receipt'):
        (kit / 'pg_macro_reach.py').write_text('import sys\nsys.exit(%d)' % int(issue == 'patch_failure'))
    if issue in ('no_export', 'redefined'):
        line = 'OT_GUNIT_BF_PG = 1\n'
        (kit / 'config.mk').write_text(line if issue == 'no_export' else ('export ' + line) * 2)
    assert wrapper(kit, scripts).returncode
    assert not (kit / 'made').exists()

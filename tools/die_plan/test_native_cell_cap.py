import json
from pathlib import Path
import subprocess
import pytest

MOCK = '''namespace eval ord {proc get_db_block {} {return block}}
proc block {m} {return [concat [lrepeat STD stdinst] [lrepeat MAC macros]]}
proc stdinst {m} {return stdmaster}
proc macros {m} {return macromaster}
proc stdmaster {m} {return 0}
proc macromaster {m} {return 1}
'''


def run_cap(tmp_path, std, macros, limit=None, waiver=None):
    out = tmp_path / 'count.json'
    script = Path(__file__).with_name('native_cell_cap.tcl').read_text().replace('/work/native_cell_count.json', str(out)).replace('/work/CELL_WAIVER', str(tmp_path / 'CELL_WAIVER'))
    pre = '' if limit is None else f'set ::ot_native_cell_limit {limit}\n'
    if waiver:
        pre += f'set ::env(OT_CELL_WAIVER) {waiver}\n'
    p = tmp_path / 'run.tcl'
    p.write_text(MOCK.replace('STD', str(std)).replace('MAC', str(macros)) + pre + script)
    return subprocess.run(['tclsh', str(p)], capture_output=True, text=True), (json.loads(out.read_text()) if out.exists() else {})


# FLOW-OPS-0900 11-21 (CELL-CAP, COORD r703 ruling): over the one limit (400000 measured std cells, macros excluded) the kit REPORTS at floorplan and runs on
@pytest.mark.parametrize('std,macros,over', [(0, 1, False), (400000, 3, False), (400001, 0, True)])
def test_actual_top_cell_cap_excludes_blocks(tmp_path, std, macros, over):
    result, count = run_cap(tmp_path, std, macros)
    assert result.returncode == 0, result.stderr
    assert count['stdcells'] == std and count['macros'] == macros and count['limit'] == 400000
    assert ('OT_CELL_CAP REPORT stage=floorplan' in result.stdout) == over
    assert 'OT_CELL_CAP STOP' not in result.stdout


def test_cell_cap_stop_only_when_opted_in(tmp_path):
    result, _ = run_cap(tmp_path, 456000, 0, waiver='r703')
    assert result.returncode == 0 and 'OT_CELL_CAP REPORT' in result.stdout
    out = tmp_path / 'count.json'
    script = Path(__file__).with_name('native_cell_cap.tcl').read_text().replace('/work/native_cell_count.json', str(out)).replace('/work/CELL_WAIVER', str(tmp_path / 'CELL_WAIVER'))
    script = script.replace('/work/CELL_CAP_REPORT.json', str(tmp_path / 'rep.json')).replace('/work/cap_projection.json', str(tmp_path / 'proj.json'))
    p = tmp_path / 'on.tcl'
    p.write_text(MOCK.replace('STD', '456000').replace('MAC', '0') + 'set ::env(OT_CELL_CAP_STOP) 1\n' + script)
    r = subprocess.run(['tclsh', str(p)], capture_output=True, text=True)
    assert r.returncode != 0 and 'OT_CELL_CAP STOP stage=floorplan' in r.stdout
    assert json.loads((tmp_path / 'rep.json').read_text())['stop'] == 1


@pytest.mark.parametrize('std,limit,waiver', [(473289, 517000, None), (517001, 900000, None), (420000, 450000, 'r590'), (473289, 517000, 'nope')])
def test_a_declared_native_limit_never_stops_the_run(tmp_path, std, limit, waiver):
    result, count = run_cap(tmp_path, std, 0, limit, waiver)
    assert result.returncode == 0, result.stderr
    assert count['stdcells'] == std


# FP-METRICS-SIZE 12-25: the floorplan timing report is left out only above the size limit
@pytest.mark.parametrize('std,macros,env,skipped', [(100, 5, '100', False), (101, 0, '100', True), (101, 0, '0', False), (90, 50, '100', False), (5000, 0, None, False), (5000, 0, 'x', False)])
def test_floorplan_metrics_skipped_only_above_the_limit(tmp_path, std, macros, env, skipped):
    script = Path(__file__).with_name('native_cell_cap.tcl').read_text().replace('/work/', str(tmp_path) + '/')
    pre = 'unset -nocomplain ::env(SKIP_REPORT_METRICS) ::env(OT_FP_METRICS_MAX_CELLS)\n' + (f'set ::env(OT_FP_METRICS_MAX_CELLS) {env}\n' if env else '')
    p = tmp_path / 'fm.tcl'
    p.write_text(MOCK.replace('STD', str(std)).replace('MAC', str(macros)) + pre + script + '\nputs "SKIP=[info exists ::env(SKIP_REPORT_METRICS)]"\n')
    r = subprocess.run(['tclsh', str(p)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert f'SKIP={int(skipped)}' in r.stdout and ('OT_FP_METRICS skipped' in r.stdout) == skipped


def test_floorplan_metrics_default_limit():
    text = Path(__file__).with_name('native_cell_cap.tcl').read_text()
    assert 'set ot_cap_fm 2000000\n' in text

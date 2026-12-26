"""The calendar follows the bind's define list; a list that is missing, wrong or names something no source reads stops the compiler."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from layer_prog import slice_source as S, xtier_land as X

HERE = Path(__file__).resolve().parent


@pytest.mark.parametrize('value', [None, '', ' ', ','])
@pytest.mark.parametrize('read', [S.bind_defines, X.selected_defines])
def test_missing_list_stops(monkeypatch, value, read):
    if value is None:
        monkeypatch.delenv('OT_S81_SELECTED_DEFINES', raising=False)
    else:
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', value)
    with pytest.raises(ValueError, match='is not set'):
        read()


def test_none_is_an_explicit_empty_list(monkeypatch):
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'none')
    assert S.bind_defines() == set() and X.selected_defines() == frozenset()
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'none,A')
    with pytest.raises(ValueError, match='none cannot be combined'):
        S.bind_defines()


@pytest.mark.parametrize('value', ['none', 'A'])
def test_list_must_equal_the_manifest(tmp_path, monkeypatch, value):
    """none against a manifest with defines used to pass: only a list that was given AND wrong was refused"""
    (tmp_path / 'm.json').write_text(json.dumps(dict(base='.', files=[], defines=['A', 'B'])))
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', value)
    with pytest.raises(ValueError):
        S.manifest_selection(tmp_path, 'm.json')


def _compile_import(value):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    env.pop('OT_S81_SELECTED_DEFINES', None)
    if value is not None:
        env['OT_S81_SELECTED_DEFINES'] = value
    return subprocess.run([sys.executable, '-c', 'import dv_layer_compile as D; print(D.VP_SR, D.VP_CFX, D.BEAT["go_to_partial"])'],
                          cwd=HERE, env=env, capture_output=True, text=True)


def test_the_compiler_itself_stops():
    assert 'is not set' in _compile_import(None).stderr
    r = _compile_import('OT_S81SL_VP_CFXX')
    assert r.returncode and 'names defines no source reads: OT_S81SL_VP_CFXX' in r.stderr


def test_the_two_vp_stages_reach_the_dates():
    a, b = _compile_import('none'), _compile_import('OT_S81SL_VP_SRAMREG,OT_S81SL_VP_CFX')
    assert a.returncode == b.returncode == 0, a.stderr + b.stderr
    assert a.stdout.split()[:2] == ['0', '0'] and b.stdout.split()[:2] == ['1', '1']
    assert int(b.stdout.split()[2]) == int(a.stdout.split()[2]) + 1


def test_a_comment_or_a_bench_does_not_count_as_read(tmp_path):
    (tmp_path / 'rtl').mkdir()
    (tmp_path / 'rtl/a.sv').write_text('// `ifdef IN_COMMENT\n`ifdef REAL\n`endif\n')
    (tmp_path / 'rtl/tb_a.sv').write_text('`ifdef ONLY_BENCH\n`endif\n')
    S.check_defines_are_read({'REAL'}, tmp_path)
    for name in ('IN_COMMENT', 'ONLY_BENCH'):
        with pytest.raises(ValueError, match=name):
            S.check_defines_are_read({'REAL', name}, tmp_path)


@pytest.mark.parametrize('value', ['OT_SVC_SCANX', '-DOT_SVC_SCANX=1'])
def test_a_define_without_dates_stops(tmp_path, value):
    """the RTL reads OT_SVC_SCANX, so the unread-name check passes it; the calendar has no dates for the later scan"""
    (tmp_path / 'rtl').mkdir()
    (tmp_path / 'rtl' / 'a.sv').write_text('`ifdef OT_SVC_SCANX\n`endif\n')
    with pytest.raises(ValueError, match='no service timing dates yet: OT_SVC_SCANX'):
        S.check_defines_are_read([value], tmp_path)

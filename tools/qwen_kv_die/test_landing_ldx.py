"""LDX (landing delay LD 0..16) is opt-in: the default join and tile files do not change, and the derived tile file is current."""
import copy
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derive_kvs_tiles_ldx as D      # noqa: E402
import kv_static as K                 # noqa: E402

CAL = K.S + 'qkd_kv_landing_cal.sv'
DEFAULT = dict(MUT=0, PH0=0, SAME_CLOCK=1)


def spec():
    return K.source(CAL, 'qkd_kv_landing_cal')


def test_derived_tile_file_is_current():
    base, out = (D.ROOT / D.BASE).read_text(), (D.ROOT / D.OUT).read_text()
    assert D.derive(base) == out
    assert out.replace(D.NOTE, '').replace(', .LDX(1)) u_lcal', ') u_lcal') == base
    assert out.count('.LDX(1)) u_lcal (') == 2 and 'LDX' not in base


def test_derive_refuses_another_calendar_instance():
    base = (D.ROOT / D.BASE).read_text()
    with pytest.raises(SystemExit):
        D.derive(base.replace('.PH0(0)) u_lcal', '.PH0(1)) u_lcal', 1))


def test_join_may_leave_out_ldx_only():
    s = spec()
    assert 'LDX' in s['parameters']
    assert K.ports(s, DEFAULT) == K.ports(s, dict(DEFAULT, LDX=1))
    for bad in (dict(MUT=0, PH0=0), dict(DEFAULT, LDY=1), dict(DEFAULT, LDX=None)):
        with pytest.raises(ValueError):
            K.ports(s, bad)
    other = copy.deepcopy(s)
    other['module'] = 'qkd_kv_front_cal'          # the exception is for the landing calendar only
    with pytest.raises(ValueError):
        K.ports(other, DEFAULT)


@pytest.mark.parametrize('flag', ['0', '1'])
def test_generator_option(flag):
    code = ('import kv_static as K, kv_static_die as S; '
            'print(K.LCAL_LDX, S.RTL_FILE.endswith("_ldx.sv"))')
    env = dict(os.environ, OT_KV_LCAL_LDX=flag, PYTHONPATH=str(HERE), PYTHONDONTWRITEBYTECODE='1')
    r = subprocess.run([sys.executable, '-c', code], env=env, capture_output=True, text=True, check=True)
    assert r.stdout.split() == [str(flag == '1')] * 2


def test_ldx2_file_is_current_and_adds_modules_only():
    out = (D.ROOT / D.OUT2).read_text()
    assert D.derive2((D.ROOT / D.OUT).read_text(), (D.ROOT / D.WRAP).read_text()) == out
    names = [ln.split()[1] for ln in out.splitlines() if ln.startswith('module ')]
    assert names == ['qkd_kvs_grp_l2', 'qkd_kvs_grp_h_l2', 'qkd_kvs_grp_r2c_l2', 'qkd_kvs_grp_h_r2c_l2']
    assert out.count('.LDX(2)) u_lcal (') == 2 and '.LDX(1)' not in out

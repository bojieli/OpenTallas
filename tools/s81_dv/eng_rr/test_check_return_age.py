"""RTL default, kit and compiler use one return time for the Engram core E; every single difference is red."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import adopt_eng_split
import check_return_age as C

BOUND = 'module eng__t1 (input ck);\n    dsdv_eng_rr_e #(.HXL(1), .RETURN_AGE({ra})) u_u_e (\n        .ck(ck));\nendmodule\n'


def files(tmp, kit='RETURN_AGE 4096', bound=4096, defs='-DOT_S81ENG_HXL -DOT_S81ENG_BOOT_CFG'):
    (tmp / 'rtl').mkdir()
    (tmp / 'rtl/eng.sv').write_text(BOUND.replace('{ra}', str(bound)))
    (tmp / 'config.mk').write_text(f'export VERILOG_DEFINES = {defs}\nexport VERILOG_TOP_PARAMS = HXL 1 {kit}\n')
    return tmp / 'config.mk', tmp / 'rtl'


def test_repository():
    ok, got = C.check()
    assert ok, got
    assert set(C.rtl_ages({'OT_S81ENG_BOOT_CFG'}).values()) == {4096} and set(C.rtl_ages(set()).values()) == {1536}


def test_generated_master_is_current():
    boot, split = (C.ROOT / C.MASTERS[i][0] for i in (2, 0))
    assert adopt_eng_split.emit(boot.read_text(), split.read_text()) == (C.ROOT / C.MASTERS[3][0]).read_text()


def test_agree(tmp_path):
    assert C.check(*files(tmp_path)) [0]


@pytest.mark.parametrize('kw', [dict(kit='RETURN_AGE 1536'), dict(bound=1536), dict(defs='-DOT_S81ENG_HXL'), dict(kit='', bound=1536),
                                dict(kit='RETURN_AGE 640', bound=640)])
def test_difference_is_red(tmp_path, kw):
    assert not C.check(*files(tmp_path, **kw))[0]


@pytest.mark.parametrize('n', range(4))
def test_rtl_difference_is_red(tmp_path, n):
    for f, _ in C.MASTERS:
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(C.ROOT / f, tmp_path / f)
    assert C.check(root=tmp_path)[0]
    f, mod = C.MASTERS[n]
    t = (tmp_path / f).read_text()
    i = t.index(f'module {mod} #(')
    (tmp_path / f).write_text(t[:i] + t[i:].replace('RETURN_AGE = 4096', 'RETURN_AGE = 1536', 1))
    assert not C.check(root=tmp_path)[0]


def test_command(tmp_path):
    c, b = files(tmp_path, bound=1536)
    r = subprocess.run([sys.executable, str(HERE / 'check_return_age.py'), '--config', str(c), '--bound-rtl', str(b)], capture_output=True, text=True)
    assert r.returncode == 1 and 'ENG_RETURN_AGE FAIL' in r.stdout

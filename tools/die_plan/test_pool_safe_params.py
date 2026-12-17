"""KV-LEAF-RTL 12-16: every parameter ot_s81sl_kv_leaf overrides on ot_s81sl_cmp_pool must exist on BOTH pool
definitions (rtl ot_s81sl_cmp_pool.sv and the census-safe pool_safe_alternate.sv that kits stage in its place).
yosys "Can't find object for defparam X" (kit ot_s81sl_kv_leaf__t2 gen_lint, 12-16) is a name mismatch of this kind:
HARD on 11-23 (fixed 12-01), TQB on 11-24 (this change)."""
import re
import shutil
import subprocess
from pathlib import Path
import pytest

SL = Path(__file__).resolve().parents[2] / 'rtl' / 'dsrom_sys' / 's81_dv' / 'slice'


def strip(text):
    return re.sub(r'/\*.*?\*/', '', re.sub(r'//[^\n]*', '', text), flags=re.S)


def declared(text, module='ot_s81sl_cmp_pool'):
    m = re.search(r'\bmodule\s+' + module + r'\s*#\s*\((.*?)\)\s*\(', strip(text), re.S)
    assert m, module
    return set(re.findall(r'\b([A-Za-z_]\w*)\s*=', m.group(1)))


def overridden(text):
    m = re.search(r'\bot_s81sl_cmp_pool\s*#\s*\((.*)\)\s*u_pool\b', strip(text))
    assert m, 'u_pool instantiation not found'
    return set(re.findall(r'\.([A-Za-z_]\w*)\s*\(', m.group(1)))


def test_declared_parses_both_pools():
    assert {'LM', 'LA', 'MUT'} <= declared((SL / 'pool_safe_alternate.sv').read_text())
    assert {'TQB', 'HARD'} <= declared((SL / 'ot_s81sl_cmp_pool.sv').read_text())


@pytest.mark.parametrize('pool', ['ot_s81sl_cmp_pool.sv', 'pool_safe_alternate.sv'])
def test_kv_leaf_overrides_exist_on_pool(pool):
    over = overridden((SL / 'ot_s81sl_kv_leaf.sv').read_text())
    assert {'TQB', 'MUT', 'HARD'} <= over   # the instantiation really passes them (guard against a vacuous scan)
    missing = over - declared((SL / pool).read_text())
    assert not missing, (pool, sorted(missing))


def test_safe_pool_rejects_non_default_hard_and_tqb():
    t = (SL / 'pool_safe_alternate.sv').read_text()
    assert re.search(r'TQB\s*!=\s*3.*?\$error', t, re.S) and re.search(r'HARD\s*!=\s*0.*?\$error', t, re.S)


@pytest.mark.skipif(shutil.which('yosys') is None, reason='no yosys')
def test_yosys_resolves_kv_leaf_overrides(tmp_path):
    """Parameter resolution only: a wrapper passing the same overrides must not hit "Can't find object for
    defparam" (the full-kit elaboration is the flow's rtl_lint)."""
    w = tmp_path / 'w.sv'
    w.write_text("module w(input clk, rst_n, start, input [9:0] b0, b1, ob, input x_qv, input [255:0] x_qd, output busy);\n"
                 " ot_s81sl_cmp_pool #(.TQB(3), .MUT(0), .HARD(0)) u_pool(.clk(clk), .rst_n(rst_n), .start(start), .b0(b0), .b1(b1),"
                 " .ob(ob), .busy(busy), .x_qv(x_qv), .x_qd(x_qd));\nendmodule\n")
    r = subprocess.run(['yosys', '-q', '-p', f'read_verilog -defer -sv -noautowire {SL / "pool_safe_alternate.sv"}; '
                        f'read_verilog -defer -sv -noautowire {w}; hierarchy -top w'],
                       capture_output=True, text=True, cwd=tmp_path)
    assert "Can't find object for defparam" not in r.stdout + r.stderr

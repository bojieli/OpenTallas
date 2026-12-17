"""KV-LEAF-RTL 12-16/17: the census-safe pool variants are GENERATED (pool_safe_template.sv -> pool_safe_source.py ->
pool_safe_<main|alternate>.sv; pool_regional_source.py --safe -> pool_regional_safe_<variant>.sv).  Rules held here:
  * every committed variant and manifest equals generator output byte for byte (a hand edit goes red);
  * every parameter ot_s81sl_kv_leaf overrides on ot_s81sl_cmp_pool is declared by every pool definition (yosys
    "Can't find object for defparam X" at kit gen_lint, ot_s81sl_kv_leaf__t2: HARD 11-23, TQB 11-24);
  * with kv_leaf's own defaults (no explicit TQB / HARD, HARD_RQ 0) the safe pool elaborates; TQB != 3 and HARD != 0
    are rejected (real pool: HARD 1 = hard lanes, TQB = tag queue depth, which the soft safe pool does not have)."""
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
SL = ROOT / 'rtl' / 'dsrom_sys' / 's81_dv' / 'slice'
GEN = ROOT / 'tools' / 's81_dv' / 'rtlgap_sukv_1021'
VARIANTS = ('main', 'alternate')


def load(name):
    spec = importlib.util.spec_from_file_location(name, GEN / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


@pytest.fixture(scope='module')
def regenerated(tmp_path_factory):
    """Run both generators into a scratch tree (never the repo) and return it."""
    root = tmp_path_factory.mktemp('gen')
    slice_dir = root / 'rtl' / 'dsrom_sys' / 's81_dv' / 'slice'
    slice_dir.mkdir(parents=True)
    land = root / 'rtl' / 'dsrom_sys' / 's81_dv' / 'land'
    land.mkdir(parents=True)
    shutil.copy(ROOT / 'rtl/dsrom_sys/s81_dv/land/ot_s81_land.sv', land / 'ot_s81_land.sv')
    safe = load('pool_safe_source')
    safe.OUT = slice_dir
    safe.main()
    reg = load('pool_regional_source')
    reg.R = root
    for v in VARIANTS:
        reg.make_safe(v)
    return slice_dir


def names():
    return [f'pool_safe_{v}' for v in VARIANTS] + [f'pool_regional_safe_{v}' for v in VARIANTS]


@pytest.mark.parametrize('name', names())
def test_committed_variant_equals_generator_output(name, regenerated):
    assert (SL / f'{name}.sv').read_bytes() == (regenerated / f'{name}.sv').read_bytes(), \
        f'{name}.sv is not generator output: edit pool_safe_template.sv / the generator, then regenerate'
    # the manifest is generator output too, except that a regional manifest of the scratch tree names the same paths
    assert json.loads((SL / f'{name}.json').read_text()) == json.loads((regenerated / f'{name}.json').read_text())


@pytest.mark.parametrize('name', names())
def test_manifest_shas_match_committed_files(name):
    man = json.loads((SL / f'{name}.json').read_text())
    assert man['generated_sha256'] == sha(SL / f'{name}.sv')
    if name.startswith('pool_safe_'):
        for rel, h in man['inputs_sha256'].items():
            assert h == sha(ROOT / rel), rel
    else:
        assert man['base_sha256'] == sha(ROOT / man['base'])
        assert man['land_sha256'] == sha(ROOT / 'rtl/dsrom_sys/s81_dv/land/ot_s81_land.sv')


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


def test_declared_parses_pools():
    assert {'LM', 'LA', 'MUT', 'HARD', 'TQB'} <= declared((SL / 'pool_safe_alternate.sv').read_text())
    assert {'TQB', 'HARD'} <= declared((SL / 'ot_s81sl_cmp_pool.sv').read_text())


@pytest.mark.parametrize('pool', ['ot_s81sl_cmp_pool.sv'] + [f'{n}.sv' for n in names()])
def test_kv_leaf_overrides_exist_on_pool(pool):
    over = overridden((SL / 'ot_s81sl_kv_leaf.sv').read_text())
    assert {'TQB', 'MUT', 'HARD'} <= over   # the instantiation really passes them (guard against a vacuous scan)
    missing = over - declared((SL / pool).read_text())
    assert not missing, (pool, sorted(missing))


def test_kv_leaf_defaults_are_the_safe_pool_values():
    leaf = strip((SL / 'ot_s81sl_kv_leaf.sv').read_text())
    assert re.search(r'\bKV_CPQ\s*=\s*3\b', leaf) and re.search(r'\bHARD_RQ\s*=\s*0\b', leaf)


WRAP = ("module w(input clk, rst_n, start, input [9:0] b0, b1, ob, input x_qv, input [255:0] x_qd, output busy);\n"
        " ot_s81sl_cmp_pool #({ov}) u_pool(.clk(clk), .rst_n(rst_n), .start(start), .b0(b0), .b1(b1), .ob(ob),"
        " .busy(busy), .x_qv(x_qv), .x_qd(x_qd));\nendmodule\n")


def elaborate(tmp_path, pool, overrides):
    w = tmp_path / 'w.sv'
    w.write_text(WRAP.format(ov=overrides))
    return subprocess.run(['yosys', '-q', '-p', f'read_verilog -defer -sv -noautowire {SL / pool}; '
                           f'read_verilog -defer -sv -noautowire {w}; hierarchy -check -top w'],
                          capture_output=True, text=True, cwd=tmp_path)


@pytest.mark.skipif(shutil.which('yosys') is None, reason='no yosys')
@pytest.mark.parametrize('pool', ['pool_safe_main.sv', 'pool_safe_alternate.sv'])
def test_yosys_kv_leaf_defaults_elaborate_and_wrong_values_fail(tmp_path, pool):
    """No explicit TQB / HARD = the kv_leaf default instantiation (KV_CPQ 3, HARD_RQ 0 -> HARD 0) must elaborate; the
    values the hard-lane variants use must fail.  yosys prints the guard as "Can't resolve task name `$error'" at the
    guard's line (yosys 0.9 and the flow's 0.67 alike); the non-zero exit is the signal."""
    ok = elaborate(tmp_path, pool, '.MUT(0)')
    assert ok.returncode == 0, ok.stderr
    for ov in ('.TQB(4)', '.HARD(1)'):
        bad = elaborate(tmp_path, pool, ov)
        assert bad.returncode != 0 and re.search(r"\$error", bad.stdout + bad.stderr), (ov, bad.stdout, bad.stderr)

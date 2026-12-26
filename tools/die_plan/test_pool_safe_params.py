"""KV-LEAF-RTL 12-16/17: the census-safe pool variants are GENERATED (pool_safe_template.sv -> pool_safe_source.py ->
pool_safe_<main|alternate>.sv; pool_regional_source.py --safe -> pool_regional_safe_<variant>.sv).  Rules held here:
  * every committed variant and manifest equals generator output byte for byte (a hand edit goes red);
  * every parameter ot_s81sl_kv_leaf overrides on ot_s81sl_cmp_pool is declared by every pool definition (yosys
    "Can't find object for defparam X" at kit gen_lint, ot_s81sl_kv_leaf__t2: HARD 11-23, TQB 11-24);
  * with kv_leaf's own defaults (no explicit TQB / HARD, HARD_RQ 0) the safe pool elaborates; TQB is 3, on the ALTERNATE pool 3 or 4 (KVLEAF 12-26), everything else is rejected;
  * HARD 1 (KVLEAF 12-25) exists on the ALTERNATE pool only, with lanes in the block dsfd_sl_t_cplsa (LM 7 / LA 6); it
    is the same function as HARD 0, proven here with planted errors that must be found."""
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


YOSYS = pytest.mark.skipif(shutil.which('yosys') is None, reason='no yosys')


def rtlil_name():
    """Name of yosys' own netlist format: write_rtlil / read_rtlil today, write_ilang / read_ilang up to 0.9 (gone in 0.68)."""
    out = subprocess.run(['yosys', '-Q', '-p', 'help write_rtlil'], capture_output=True, text=True).stdout
    return 'ilang' if 'No such command' in out else 'rtlil'


@YOSYS
@pytest.mark.parametrize('pool,wrong', [
    ('pool_safe_main.sv', ('.TQB(4)', '.HARD(1)')),
    ('pool_safe_alternate.sv', ('.TQB(2)', '.TQB(5)', '.HARD(2)', '.HARD(1), .LM(5), .LA(4)', '.HARD(1), .MUT(3)'))])
def test_yosys_kv_leaf_defaults_elaborate_and_wrong_values_fail(tmp_path, pool, wrong):
    """No explicit TQB / HARD = the kv_leaf default instantiation (KV_CPQ 3, HARD_RQ 0 -> HARD 0) must elaborate; the
    values the pool does not have must fail.  yosys prints the guard as "Can't resolve task name `$error'" at the
    guard's line (yosys 0.9 and the flow's 0.67 alike); the non-zero exit is the signal."""
    ok = elaborate(tmp_path, pool, '.MUT(0)')
    assert ok.returncode == 0, ok.stderr
    for ov in wrong:
        bad = elaborate(tmp_path, pool, ov)
        assert bad.returncode != 0 and re.search(r"\$error", bad.stdout + bad.stderr), (ov, bad.stdout, bad.stderr)


def test_hard_lane_block_has_its_own_name():
    """The two pool files share the names ot_s81sl_cmp_pool and _lane but not the number of cycles; their lane BLOCKS must
    not share a name, or a block of the one is bound into the other unnoticed."""
    blocks = {f: set(re.findall(r'^module (dsfd_\w+)', (SL / f).read_text(), re.M))
              for f in ('ot_s81sl_cmp_pool.sv', 'pool_safe_alternate.sv')}
    assert blocks == {'ot_s81sl_cmp_pool.sv': {'dsfd_sl_t_cpl'}, 'pool_safe_alternate.sv': {'dsfd_sl_t_cplsa'}}


PORTS = ('clk rst_n start b0 b1 ob busy done fault x_rv x_ra x_qv x_qd x_wv x_wa x_wm x_wd dbg_y32 dbg_age').split()


def pool_netlist(tmp_path, name, text, hard):
    """Pool top without its lanes: the lanes (same source text on both sides) become ports, everything else is opened.
    Asynchronous resets are written as synchronous on both sides, yosys 0.9 has no solver model of them."""
    lane = re.search(r'module ot_s81sl_cmp_pool_lane .*?\nendmodule', text, re.S).group(0)
    head = lane[:lane.index(');') + 2].replace('(* keep *)', '').replace('output reg', 'output')
    text = text.replace(lane, '(* blackbox *)\n' + head + '\nendmodule')
    text = text.replace('(* keep_hierarchy = "yes" *)', '')
    text = re.sub(r'@\(posedge clk or negedge \w+(\[[^\]]*\])?\)', '@(posedge clk)', text)
    src = tmp_path / f'{name}.sv'
    src.write_text(text)
    ren = ''.join(f'rename g_lanec[{k}].u_l.u_l g_lane[{k}].u_l; ' for k in range(8)) if hard else ''
    r = subprocess.run(['yosys', '-p', f'read_verilog -sv -DSYNTHESIS {src}; chparam -set HARD {hard} ot_s81sl_cmp_pool; '
                        'hierarchy -check -top ot_s81sl_cmp_pool; proc; flatten; memory_collect; memory_map; opt_clean; '
                        f'cd ot_s81sl_cmp_pool; {ren}cd ..; expose -evert t:*cmp_pool_lane*; opt_clean; '
                        f'rename ot_s81sl_cmp_pool {name}; select {name}; write_{rtlil_name()} -selected {tmp_path}/{name}.il'],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-1500:] + r.stderr
    il = (tmp_path / f'{name}.il').read_text()
    assert len(set(re.findall(r'(?:input|output) \d+ (\\g_lane\[\d\]\S+)', il))) == 72   # 8 lanes x 9 ports: none is lost
    assert all(re.search(r'(?:input|output) \d+ \\' + p + r'\n', il) for p in PORTS)


def proven(tmp_path, gate):
    r = subprocess.run(['yosys', '-p', f'read_{rtlil_name()} {tmp_path}/gold.il; read_{rtlil_name()} {tmp_path}/{gate}.il; '
                        f'equiv_make gold {gate} eq; hierarchy -top eq; equiv_struct; equiv_simple -seq 2; '
                        'equiv_induct -seq 6; equiv_status'], capture_output=True, text=True)
    n = re.findall(r'Of those cells (\d+) are proven and (\d+) are unproven', r.stdout)
    assert r.returncode == 0 and n and int(n[-1][0]) > 1000, r.stdout[-1500:] + r.stderr     # the comparison really ran
    return n[-1][1] == '0'


@YOSYS
def test_hard_lanes_equal_soft_lanes_and_planted_errors_are_found(tmp_path):
    now = (SL / 'pool_safe_alternate.sv').read_text()
    soft = load('pool_safe_source').soft_only(now)
    assert soft != now and 'cplsa' not in soft
    pool_netlist(tmp_path, 'gold', soft, 0)
    role, y = '.i_role(l_role[2*l +: 2]), .i_d(l_d[32 * l +: 32]),\n            .o_v(lo_v[l])', '.o_y(o_y), .o_y32(o_y32)'
    at = now.index('dsfd_sl_t_cplsa u_l (')
    assert now.index(role, at) and now.count(y) == 1
    bad_role = now[:at] + now[at:].replace(role, role.replace('l_role[2*l +: 2]', '{l_role[2*l], l_role[2*l+1]}'), 1)
    bad_y = now.replace(y, '.o_y({o_y[31:1], o_y[1]}), .o_y32(o_y32)')
    for name, text, hard, want in (('soft', now, 0, True), ('hard', now, 1, True),
                                   ('bad_role', bad_role, 1, False), ('bad_y', bad_y, 1, False)):
        pool_netlist(tmp_path, name, text, hard)
        assert proven(tmp_path, name) is want, name


QTB = """module dsfd_sl_t_cplsa(input wire ck,rst,i_v,input wire [1:0] i_role,input wire [31:0] i_d,output wire o_v,output wire [31:0] o_y,o_y32,output wire fault);
 reg [4:0] s; always @(posedge ck or negedge rst) if (!rst) s <= 0; else s <= {s[3:0], i_v && i_role == 3};
 assign o_v = s[4]; assign o_y = 0; assign o_y32 = 0; assign fault = 0;
endmodule
module tb; parameter TQB = 3, LOOP = 7; reg clk = 0, rst_n = 0, start = 0; always #1 clk = ~clk;
 wire rv, bz, dn, fl; reg [31:0] p = 0; always @(posedge clk) p <= {p[30:0], rv};
 reg [1:0] want [0:1023]; integer a = 0, b = 0, bad = 0; reg popped = 0;
 ot_s81sl_cmp_pool #(.TQB(TQB), .HARD(1)) d(.clk(clk), .rst_n(rst_n), .start(start), .b0(10'd0), .b1(10'd256), .ob(10'd512), .busy(bz),
  .done(dn), .fault(fl), .x_rv(rv), .x_ra(), .x_qv(p[LOOP-1]), .x_qd(256'd0), .x_wv(), .x_wa(), .x_wm(), .x_wd(), .dbg_y32(), .dbg_age());
 always @(posedge clk) begin popped <= p[LOOP-1]; if (d.push) begin want[a] <= {d.kv_slot, d.ij[0]}; a <= a + 1; end end
 always @(negedge clk) if (popped) begin if (d.l_role !== {8{want[b]}}) bad = bad + 1; b = b + 1; end
 initial begin repeat (20) @(negedge clk); rst_n = 1; repeat (20) @(negedge clk); start = 1; @(negedge clk) start = 0; repeat (800) @(negedge clk);
  $display("QUEUE bad=%0d reads=%0d fault=%0d", bad, b, fl); $finish; end
endmodule
"""


@pytest.mark.skipif(shutil.which('iverilog') is None, reason='no iverilog')
@pytest.mark.parametrize('tqb,loop,ok', [(3, 7, True), (3, 8, False), (4, 7, True), (4, 8, True), (4, 15, True), (4, 16, False)])
def test_alternate_tag_queue_depth(tmp_path, tqb, loop, ok):
    """loop = POUT + PIN + VM latency (reads open: loop + 1).  t2 is 7 at VM latency 4 and 8 with registered leaf-store pins: TQB 3
    overflows there.  Every answer must get the role of its own read, and an overflow must raise the fault."""
    text = (SL / 'pool_safe_alternate.sv').read_text()
    text = '\n'.join(re.search(r'(?:\(\*[^\n]*\*\)\s*)?\nmodule ' + m + r'\b.*?\nendmodule', text, re.S).group(0)
                     for m in ('ot_psf_rtree', 'ot_psf_go', 'ot_s81sl_cmp_pool'))              # the lanes are not under test here
    src = tmp_path / 'q.sv'
    src.write_text(text + '\n' + QTB)
    out = tmp_path / 'q'
    r = subprocess.run(['iverilog', '-g2012', '-DSYNTHESIS', '-s', 'tb', f'-Ptb.TQB={tqb}', f'-Ptb.LOOP={loop}', '-o', str(out), str(src)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1500:]
    m = re.search(r'QUEUE bad=(\d+) reads=(\d+) fault=(\S+)', subprocess.run([str(out)], capture_output=True, text=True).stdout)
    assert m and m.group(2) == '256'
    assert (m.group(1) == '0' and m.group(3) == '0') is ok and (ok or m.group(3) == '1')

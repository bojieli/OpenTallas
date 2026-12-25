"""Pad cells without an output must hold the registers that drive the pad (kv3_sys_c lost 16 of them with empty models)."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'qwen_kv_die'))
MODELS = ROOT / 'physical/die_plan/qwen_kvsys/bind/inputs/kv_bound_rtl6/kv_hard_models.sv'
KEEP = ROOT / 'tools/die_plan/face_keep.tcl'

# the three groups of kv3_sys_c: reset 6 stages, epoch strobe 5, link reset 5
TOP = '''
module dly #(parameter D = 1) (input wire clk, input wire [0:0] d, output wire [0:0] q);
    reg [D-1:0] r;
    always @(posedge clk) r <= {r, d};
    assign q = r[D-1];
endmodule
module top (input wire clk, input wire [2:0] i);
    wire [0:0] rs, ep, lr;
    dly #(.D(6)) u_d_rs (.clk(clk), .d(i[0]), .q(rs));
    dly #(.D(5)) u_d_ep (.clk(clk), .d(i[1]), .q(ep));
    dly #(.D(5)) u_d_lr (.clk(clk), .d(i[2]), .q(lr));
    qkd_ckbump u_ckb_kv (.pll_ck(clk), .rs(rs[0]));
    qkd_fwdbump u_fwb_ep (.a(ep[0]));
    qkd_fwdbump u_fwb_rs (.a(lr[0]));
endmodule
'''


def pads(text):
    return '\n'.join(re.search(r'(?:\(\*[^\n]*\*\)\n)?module %s \(.*?endmodule' % m, text, re.S).group(0) for m in ('qkd_ckbump', 'qkd_fwdbump'))


def netlist(tmp_path, models, flatten):
    ys = shutil.which('yosys')
    if not ys:
        pytest.skip('needs yosys')
    (tmp_path / 'm.sv').write_text(models + TOP)
    out = tmp_path / 'n.v'
    fl = '-flatten' if flatten else ''
    subprocess.run([ys, '-q', '-p', f'read_verilog -sv {tmp_path}/m.sv; synth -top top {fl}; abc -g AND; opt_clean -purge; '
                    f'write_verilog -noattr {out}; tee -o {tmp_path}/stat.txt stat'], check=True, capture_output=True, text=True)
    s = (tmp_path / 'stat.txt').read_text().split('design hierarchy')[-1]
    count = lambda pat: sum(int(a or b) for a, b in re.findall(r'^\s*(?:(\d+)\s+\S*\s*%s|%s\s+(\d+))\s*$' % (pat, pat), s, re.M))
    return count(r'\$_DFF_P_'), count(r'\$_NOT_')


@pytest.mark.parametrize('flatten', [False, True])
def test_sixteen_registers_survive_synthesis(tmp_path, flatten):
    assert netlist(tmp_path, pads(MODELS.read_text()), flatten) == (16, 3)


@pytest.mark.parametrize('flatten', [False, True])
def test_empty_models_lose_them(tmp_path, flatten):
    """the control: with the old empty bodies the same design keeps none"""
    empty = re.sub(r'\(\*.*?\*\)\s*(?=module)|^ +\(\* keep.*\n|^ +assign .*\n', '', pads(MODELS.read_text()), flags=re.M)
    assert 'padload' not in empty and 'keep' not in empty
    assert netlist(tmp_path, empty, flatten) == (0, 0)


def test_generator_writes_the_committed_models():
    import kv_bound_netlist as K
    text = MODELS.read_text()
    assert K.PAD_NOTE in text
    assert K.hard_model('qkd_ckbump', [('pll_ck', 'input', 1), ('rs', 'input', 1)]) in text
    assert K.hard_model('qkd_fwdbump', [('a', 'input', 1)]) in text
    assert 'keep' not in K.hard_model('qkd_hbm3e_phy_pc', [('clk', 'input', 1), ('fh0', 'output', 4)])
    with pytest.raises(SystemExit, match='not an input'):
        K.hard_model('qkd_fwdbump', [('a', 'output', 1)])


def test_hook_holds_and_releases_the_pad_loads():
    names = {'a': 'u_bound.u_ckb_kv/_0_', 'b': 'u_bound/u_fwb_ep/_1_', 'c': 'u_fwb_rs/_1_', 'no': 'u_bound/u_xfwb_rs/_1_'}
    tcl = 'proc get_cells {args} {return {%s}}\nproc get_full_name {c} {return [dict get {%s} $c]}\n' % (
        ' '.join(names), ' '.join(f'{k} {v}' for k, v in names.items()))
    tcl += 'proc set_dont_touch {c} {puts "HELD $c"}\nproc unset_dont_touch {c} {puts "FREED $c"}\n'
    tcl += f'source {{{KEEP}}}\nsource {{{KEEP.with_name("face_keep_release.tcl")}}}\n'
    r = subprocess.run(['tclsh'], input=tcl, text=True, capture_output=True)
    assert 'HELD a b c\n' in r.stdout and 'FREED a b c\n' in r.stdout, r.stdout + r.stderr

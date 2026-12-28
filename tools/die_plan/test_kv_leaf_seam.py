"""ot_s81sl_kv_leaf KV_SEAM (relay stages between leaf memory, KV control, bank, result store and pool).

Back-to-back jobs of all five kinds run on the real leaf with small models of bank, pool and result memory: the leaf memory with
stages must end up like the one without (KV_SEAM 0), with the same number of reads and writes and no fault.  A second command inside
the window in which busy is still on its way must raise fault.  Red controls: three planted errors in the leaf turn it red."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SL = ROOT / "rtl/dsrom_sys/s81_dv/slice"
LEAF, TB, DLY = SL / "ot_s81sl_kv_leaf.sv", SL / "test/tb_s81sl_kv_leaf_seam.sv", ROOT / "rtl/hdc/ot_hdc_delay.sv"
pytestmark = pytest.mark.skipif(not shutil.which("iverilog"), reason="no iverilog")
T2 = "B2123B88"          # kv_leaf t2 (KVLEAF 12-26)


def run(tmp, seam, plus="", edit=None):
    t = LEAF.read_text()
    if edit:
        assert t.count(edit[0]) == 1, edit
        t = t.replace(*edit)
    (tmp / "leaf.sv").write_text(t)
    (tmp / "ref.sv").write_text(re.sub(r"module ot_s81sl_kv_leaf\b", "module ot_s81sl_kv_leaf_ref", LEAF.read_text()))
    subprocess.run(["iverilog", "-g2012", "-P", f"tb_s81sl_kv_leaf_seam.SEAM=32'h{seam}", "-o", str(tmp / "s"), str(TB), str(DLY), str(tmp / "leaf.sv"), str(tmp / "ref.sv")],
                   check=True, capture_output=True, text=True)
    o = subprocess.run([str(tmp / "s"), *([plus] if plus else [])], capture_output=True, text=True, timeout=120).stdout
    m = re.search(r"jobs (\d+)/(\d+) reads (\d+)/(\d+) writes (\d+)/(\d+) fault (.)/(.) memory rows different (\d+)", o)
    assert m, o[-300:]
    return m.groups()


def same(r):
    return r[0] == r[1] == "12" and r[2] == r[3] and r[4] == r[5] and r[6] == r[7] == "0" and r[8] == "0"


@pytest.mark.parametrize("seam", ["00000000", T2, "00123B88", "00001111", "00000033", "00220000", "00FF1FFF"])
def test_back_to_back_jobs(tmp_path, seam):
    assert same(run(tmp_path, seam))


@pytest.mark.parametrize("plus", ["+DUP", "+2CP", "+CROSS", "+BACK"])
def test_command_before_busy_is_a_fault(tmp_path, plus):
    r = run(tmp_path, T2, plus)
    assert r[6] == r[7] == "1", r


@pytest.mark.parametrize("edit", [
    ("kx_wa<={packet[535:528],2'b00}+(sqd[2]?2:0)", "kx_wa<={packet[535:528],2'b00}+(sqd[1]?2:0)"),
    ("RDL=(RDX==0)?0:2*RDX+1", "RDL=(RDX==0)?0:2*RDX")])
def test_red_planted_error(tmp_path, edit):
    assert not same(run(tmp_path, T2, edit=edit))


def test_red_busy_window_open(tmp_path):
    r = run(tmp_path, T2, "+BACK", ("assign kb_a=o_kbusy || pend;", "assign kb_a=o_kbusy;"))
    assert r[4] != r[5]          # both engines ran: the window was not closed


@pytest.mark.skipif(not shutil.which("yosys"), reason="no yosys")
@pytest.mark.parametrize("seam", ["00000000", T2, "00001000"])
def test_yosys_elaborates(tmp_path, seam):
    """The synthesis frontend must take the leaf in both read paths (a generate name used from outside its loop passed iverilog
    and failed yosys, a3085bed071d).  Bank, pool and store memory are black boxes with the bench models' headers."""
    bb = [re.search(r"module %s\b.*?\);[ \t]*(?=\n)" % m, TB.read_text(), re.S).group(0)
          for m in ("ot_sram_1r1w2c_32x64_m1", "ot_s81sl_kv_bank", "ot_s81sl_cmp_pool")]
    (tmp_path / "bb.v").write_text("".join(f"(* blackbox *) {h}\nendmodule\n" for h in bb))
    r = subprocess.run(["yosys", "-q", "-p", f"read_verilog -sv {tmp_path / 'bb.v'}; read_verilog -sv {DLY}; read_verilog -defer -sv -noautowire {LEAF}; "
                        f"chparam -set CNIK 1 -set CP 1 -set KV_SEAM 32'h{seam} ot_s81sl_kv_leaf; hierarchy -check -top ot_s81sl_kv_leaf; proc"],
                       capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, (r.stdout + r.stderr)[-600:]


# the error flag of the leaf (slice files): with KV_SEAM one register per source, one clock later and none lost; without it the direct OR
SLICES = [SL / "ot_s81sl_slice.sv", ROOT / "physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice.sv"]
FLT_TB = """module t; reg clk=0, rst_n=0; reg [5:0] s=0; wire f; integer i, n=0, bad=0; reg [5:0] p=0;
  dut #(.KV_SEAM(%s)) d(clk,rst_n,s[0],s[1],s[2],s[3],s[4],s[5],f); always #5 clk=~clk;
  initial begin #12 rst_n=1; for(i=0;i<64;i=i+1) begin @(negedge clk); p=s; s=i; #1 if(f!==(%s)) bad=bad+1; n=n+1; end $display("n %%0d bad %%0d",n,bad); $finish; end
endmodule"""


@pytest.mark.parametrize("path", SLICES, ids=["rtl", "portfix178"])
@pytest.mark.parametrize("seam,want,ok", [("32'd0", "|s", True), ("32'hB2123B88", "|p", True), ("32'hB2123B88", "|s", False)])
def test_fault_flag(tmp_path, path, seam, want, ok):
    m = re.findall(r"    generate if \(KV_SEAM != 32'd0\) begin : g_flt\n.*?endgenerate", path.read_text(), re.S)
    assert len(m) == 1
    (tmp_path / "f.sv").write_text("module dut #(parameter [31:0] KV_SEAM=0)(input clk,rst_n,f_vp,f_vn,f_vq,f_vs,kvfault,kv_conflict, output fault);\n"
                                   + m[0] + "\nendmodule\n" + FLT_TB % (seam, want))
    subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "f"), str(tmp_path / "f.sv")], check=True, capture_output=True, text=True)
    o = subprocess.run([str(tmp_path / "f")], capture_output=True, text=True, timeout=60).stdout.split()
    assert o[:2] == ["n", "64"] and (o[3] == "0") == ok, o

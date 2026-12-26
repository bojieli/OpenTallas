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

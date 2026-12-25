"""QC-IDLE-5 12-24 OT_TP8S_FSREP (coll_core fold-slice feed copies): the copy register holds the same value as lo_q/hi_q in every cycle (same D, same
enable, same clock), proven by yosys temporal induction on the REAL ot_coll_rep_en_reg text; the define is off by default (lo_f = lo_q)."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "rtl/rom/ot_coll_tp8_static.sv"
FORMAL = ROOT / "rtl/rom/formal/fsrep_equiv"

if not SRC.is_file() or not FORMAL.is_dir():
    pytest.skip(f"rtl/rom is not in this sparse checkout ({ROOT}): `git -C {ROOT} sparse-checkout add rtl/rom` to run these tests",
                allow_module_level=True)


def module_text():
    s = SRC.read_text()
    return s[s.index("(* keep_hierarchy = 1 *) module ot_coll_rep_en_reg"):]


def test_define_off_keeps_lo_q_feed_and_on_adds_copy_only_for_u_fs():
    s = SRC.read_text()
    assert "`ifdef OT_TP8S_FSREP" in s and "wire [FW-1:0] lo_f = lo_q, hi_f = hi_q;" in s          # off: the old nets
    assert ".src({256'd0, hi_f[gs*128 +: 128], lo_f[gs*128 +: 128]})" in s                           # u_fs reads the copy
    assert s.count("hi_q[gr*128 +: 128] : lo_q[gr*128 +: 128]") >= 1                                 # ring muxes keep lo_q/hi_q
    assert "tbv_r[gr]" in s.split("`else\n        ot_coll_rep_en_reg")[1][:300]                                                  # same enable as lo_q


def yosys_cmd():
    if shutil.which("yosys"):
        return ["yosys"]
    if shutil.which("docker"):
        return "docker"
    return None


def run_proof(tmp_path, mutate=None):
    y = yosys_cmd()
    if y is None:
        pytest.skip("no yosys on PATH (run in the orfs container: rtl/rom/formal/fsrep_equiv/eq.ys)")
    txt = module_text()
    if mutate:
        txt = txt.replace(*mutate)
    (tmp_path / "rep_en_reg.v").write_text(txt)
    for n in ("miter.v", "eq.ys"):
        shutil.copy(FORMAL / n, tmp_path / n)
    cmd = y if y != "docker" else ["docker", "run", "--rm", "-v", f"{tmp_path}:/w", "-w", "/w", "openroad/orfs:asap7lock",
                                    "/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys"]
    r = subprocess.run(cmd + ["-l", "eq.log", "eq.ys"], cwd=tmp_path, capture_output=True, text=True)
    return r.returncode, (tmp_path / "eq.log").read_text() if (tmp_path / "eq.log").exists() else r.stdout


def test_copy_equals_lo_q_by_induction(tmp_path):
    rc, log = run_proof(tmp_path)
    assert rc == 0 and "Induction step proven: SUCCESS!" in log


def test_copy_without_enable_is_caught(tmp_path):
    rc, log = run_proof(tmp_path, ("if (en) q <= d;", "q <= d;"))
    assert rc != 0 and "FAIL" in log


def fsrep_block():
    s = SRC.read_text()
    i = s.index("`ifdef OT_TP8S_FSREP\n    // QC-IDLE-5 12-24")
    b = s[i:s.index("`else\n    wire [FW-1:0] lo_f = lo_q", i)]
    # the OT_TP8S_FSPIPE variant (test_coll_fspipe.py) wraps the instances in an ifdef: this test pins the plain (same-cycle) branch
    j = b.index("`else\n        ot_coll_rep_en_reg")
    return b[:b.index("`ifdef OT_TP8S_FSPIPE")] + b[j + len("`else\n"):b.rindex("`endif\n    end endgenerate")] + "    end endgenerate\n"


def test_instance_wiring_is_exact():
    b = fsrep_block()
    assert ("ot_coll_rep_en_reg #(.W(128), .ID(200 + gr)) u_lo (.clk(clk), .en(tbv_r[gr]), .d(lo[gr*128 +: 128]), "
            ".q(lo_f[gr*128 +: 128]));") in b
    assert ("ot_coll_rep_en_reg #(.W(128), .ID(204 + gr)) u_hi (.clk(clk), .en(tbv_r[gr]), .d(hi[gr*128 +: 128]), "
            ".q(hi_f[gr*128 +: 128]));") in b
    assert b.count("ot_coll_rep_en_reg") == 2 and "for (gr = 0; gr < NS; gr = gr + 1) begin : g_fsrep" in b
    assert "(* keep_hierarchy = 1 *) module ot_coll_rep_en_reg" in SRC.read_text()


def test_only_u_fs_reads_the_copies():
    s = SRC.read_text()
    users = [ln.strip() for ln in s.splitlines() if re.search(r"\b(lo_f|hi_f)\b", ln) and "wire [FW-1:0] lo_f" not in ln
             and ".q(lo_f" not in ln and ".q(hi_f" not in ln]
    assert users == [".src({256'd0, hi_f[gs*128 +: 128], lo_f[gs*128 +: 128]}),"]

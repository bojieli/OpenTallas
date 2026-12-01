"""TOOL-LECGUIDE end to end through lec.py check() (docker + the ORFS image): the stale-gold case (the kit RTL predates
a pipeline stage a later step added to the netlist) proves EQUIVALENT only through its pipeline_stage_added record
(latency-shifted lockup), and a wrong record is GUIDANCE FAIL with exit 1.
    python3 -m pytest -q tools/die_plan/test_lec_guidance_e2e.py"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lec  # noqa: E402

GOLD = """module lgd_t(input wire clk, input wire d, output wire o);
  reg a, c;
  always @(posedge clk) begin a <= d; c <= a; end
  assign o = c;
endmodule
"""


def _gate():
    s = ["module lgd_t(clk, d, o);", "  input clk; input d; output o;", "  wire an, a0, sn, s0, cn;"]
    s += ["  DFFHQNx1_ASAP7_75t_R \\a$_DFF_P_ (.CLK(clk), .D(d), .QN(an));",
          "  INVx1_ASAP7_75t_R u_i0 (.A(an), .Y(a0));",
          "  DFFHQNx1_ASAP7_75t_R \\u_ist_b_0.q[0]$_DFF_P_ (.CLK(clk), .D(a0), .QN(sn));",
          "  INVx1_ASAP7_75t_R u_i1 (.A(sn), .Y(s0));",
          "  DFFHQNx1_ASAP7_75t_R \\c$_DFF_P_ (.CLK(clk), .D(s0), .QN(cn));",
          "  INVx1_ASAP7_75t_R u_i2 (.A(cn), .Y(o));", "endmodule", ""]
    return "\n".join(s)


def _have_image():
    if not shutil.which("docker"):
        return False
    return subprocess.run(["docker", "image", "inspect", lec.IMAGE], capture_output=True).returncode == 0


needs_image = pytest.mark.skipif(not _have_image(), reason="needs docker + the ORFS image")


def _kit(tmp_path, name, recs):
    k = tmp_path / name
    (k / "rtl").mkdir(parents=True)
    (k / "rtl" / "lgd_t.sv").write_text(GOLD)
    n = k / "run" / "results" / "asap7" / "lgd_t" / "base"
    n.mkdir(parents=True)
    (n / "1_2_yosys.v").write_text(_gate())
    (k / "config.mk").write_text(
        "export DESIGN_NAME = lgd_t\nexport PLATFORM = asap7\n"
        "export VERILOG_FILES = /work/rtl/lgd_t.sv\nexport VERILOG_INCLUDE_DIRS = /work/rtl\n"
        "export VERILOG_DEFINES = -DSYNTHESIS\nexport SYNTH_HDL_FRONTEND = slang\n")
    if recs is not None:
        (k / "lec_guidance.jsonl").write_text("".join(json.dumps(dict(schema=lec.GUIDANCE_SCHEMA, step="unit", **r))
                                                      + "\n" for r in recs))
    return k


def _run(kit):
    r = subprocess.run([sys.executable, str(HERE / "lec.py"), str(kit), "--mem", "4"], capture_output=True,
                       text=True, timeout=900)
    return r.returncode, json.loads((kit / "lec" / "lec.json").read_text())


STAGE = dict(kind="pipeline_stage_added", bus="b", n=1, stages=[["u_ist_b_0.q[0]"]], src=["a"])


@needs_image
def test_stale_gold_proves_latency_shifted_with_guidance(tmp_path):
    rc, r = _run(_kit(tmp_path, "ok", [STAGE]))
    assert rc == 0 and r["verdict"] == "EQUIVALENT", r.get("reason")
    assert r["guidance"]["ghosts"][0]["consumer_points"] == ["ff:u_dut.c"] and "latency-shifted" in r["note"]


@needs_image
def test_stale_gold_without_guidance_is_not_proved(tmp_path):
    rc, r = _run(_kit(tmp_path, "none", None))
    assert rc != 0 and r["verdict"] != "EQUIVALENT"


@needs_image
def test_wrong_stage_record_is_guidance_fail(tmp_path):
    # MUTANT: the record declares the stage reaches a different consumer set (the output port only)
    rc, r = _run(_kit(tmp_path, "cons", [dict(STAGE, consumers=["po:o[0]"])]))
    assert rc == 1 and r["verdict"] == "GUIDANCE FAIL" and r["guidance"]["errors"]
    # MUTANT: a wrong reset claim on a register without reset
    rc, r = _run(_kit(tmp_path, "rst", [dict(STAGE, reset=dict(ref="d", active=1, value=1))]))
    assert rc == 1 and r["verdict"] in ("GUIDANCE FAIL", "NOT EQUIVALENT")

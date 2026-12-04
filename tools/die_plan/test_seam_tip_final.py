"""seam_tip_final.tcl: the 1 nm router patch tips beside macro pins (hd_host_e, 30 M5.S.5) are cut after the final route, never before a re-route."""
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G

HERE = Path(__file__).resolve().parent


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_patch_rect_rule(tmp_path):
    cases = [  # parent M5 patch -> expected; pin tip at y=60480 (bottom) and 70000 (top) on track x 437100..437124
        ("437052 60475 437076 60481", "437052 60475 437076 60480"),   # runs 1 nm past the tip
        ("437052 60480 437076 60481", "437052 60479 437076 60480"),   # DRT's separate 1 nm rect, wholly past it
        ("437052 60475 437076 60480", "437052 60475 437076 60480"),
        ("437052 60475 437076 60530", "437052 60475 437076 60530"),   # long run (>= 44 nm class) is not this rule
        ("437004 60480 437028 60481", "437004 60480 437028 60481"),   # not the adjacent track
        ("437100 60480 437124 60481", "437100 60480 437124 60481"),   # on the pin's own track
        ("437052 69999 437076 70010", "437052 70000 437076 70010"),
        ("437052 69999 437076 70000", "437052 70000 437076 70001"),
    ]
    script = ["set ::ot_seam_tip_no_run 1", "proc ot_clk_wire_ops {} {}", "source {%s}" % (HERE / "seam_tip_final.tcl"),
              "set ::ot_tip(M5,lo,60480) {{437100 437124}}", "set ::ot_tip(M5,hi,70000) {{437100 437124}}"]
    script += ["puts [ot_seam_tip_rect M5 {%s} 4]" % a for a, _ in cases]
    (tmp_path / "t.tcl").write_text("\n".join(script) + "\n")
    got = subprocess.check_output(["tclsh", str(tmp_path / "t.tcl")], text=True).split("\n")
    assert got[:len(cases)] == [b for _, b in cases]


def test_hook_is_last(tmp_path):
    assert G.seam_tip_config("A = 1\n", tmp_path).endswith("POST_DETAIL_ROUTE_TCL = /work/seam_tip_final.tcl\n")
    mk = G.seam_tip_config("export POST_DETAIL_ROUTE_TCL = /work/pad_abut_wire.tcl\n", tmp_path)
    assert "/work/post_drt_seam_chain.tcl" in mk
    chain = (tmp_path / "post_drt_seam_chain.tcl").read_text().splitlines()
    assert chain[-2:] == ["source /work/pad_abut_wire.tcl", "source /work/seam_tip_final.tcl"]
    assert G.seam_tip_config(mk, tmp_path) == mk

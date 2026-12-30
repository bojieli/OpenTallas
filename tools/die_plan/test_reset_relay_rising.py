#!/usr/bin/env python3
"""C1X 12-30: reset_relay_full {"min_hop_um": N} (gen_phys.reset_relay_rising): only the falling-edge relays with a next relay N um or
more away become posedge relays; the tree stays cycle exact at every rising edge; an unreadable relay line or a key without effect stops."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402
import gen_phys  # noqa: E402
import test_reset_relay_full_equiv as FE  # noqa: E402

# u_rrl_0 -> 1 short, 1 -> 2 long, 2 -> 3 long and 2 -> 4 short (mixed), 3 / 4 -> leaf relays short
RELAYS = """  ot_dp_rrelay_nl u_rrl_0 (.clk(clk), .d(d), .q(rst_rl_0));  // wire tap None depth 1 @ (0.0, 0.0)
  ot_dp_rrelay_nl u_rrl_1 (.clk(clk), .d(rst_rl_0), .q(rst_rl_1));  // wire tap None depth 2 @ (10.0, 5.0)
  ot_dp_rrelay_nl u_rrl_2 (.clk(clk), .d(rst_rl_1), .q(rst_rl_2));  // pad tap None depth 3 @ (10.0, 280.0)
  ot_dp_rrelay_nl u_rrl_3 (.clk(clk), .d(rst_rl_2), .q(rst_rl_3));  // pad tap None depth 4 @ (85.0, 280.0)
  ot_dp_rrelay_nl u_rrl_4 (.clk(clk), .d(rst_rl_2), .q(rst_rl_4));  // pad tap None depth 4 @ (84.9, 280.0)
  ot_dp_rrelay u_rrl_5 (.clk(clk), .d(rst_rl_3), .q(a));  // tap tap 0 depth 5 @ (85.0, 281.0)
  ot_dp_rrelay u_rrl_6 (.clk(clk), .d(rst_rl_4), .q(b));  // tap tap 1 depth 5 @ (84.9, 281.0)
"""


def top(name, body):
    return (f"module {name} (input wire clk, input wire d, output wire a, output wire b);\n"
            "  wire rst_rl_0, rst_rl_1, rst_rl_2, rst_rl_3, rst_rl_4;\n" + body + "endmodule\n")


def edit(tmp_path, body, um=75):
    d = tmp_path / "rtl"
    d.mkdir(exist_ok=True)
    (d / "bind_cells.sv").write_text(bind.wavefront_cells_text(lockup="negedge"))
    (d / "t_bound.sv").write_text(top("t", body))
    n = gen_phys.reset_relay_rising(d, um)
    return n, (d / "t_bound.sv").read_text()


def cells_of(txt):
    return {ln.split()[1]: ln.split()[0] for ln in txt.split("\n") if " u_rrl_" in ln}


def test_only_relays_with_a_long_hop_change(tmp_path):
    n, txt = edit(tmp_path, RELAYS)
    assert n == (2, 3)
    assert {k for k, v in cells_of(txt).items() if v == "ot_dp_rrelay_nl"} == {"u_rrl_0", "u_rrl_3", "u_rrl_4"}
    assert txt.replace("ot_dp_rrelay_nl", "ot_dp_rrelay") == top("t", RELAYS).replace("ot_dp_rrelay_nl", "ot_dp_rrelay")


def test_limit_is_inclusive(tmp_path):
    body = RELAYS.replace("(10.0, 280.0)", "(10.0, 79.9)").replace("(85.0, 280.0)", "(85.0, 79.9)").replace("(84.9, 280.0)", "(84.9, 79.9)").replace("281.0)", "80.9)")
    assert edit(tmp_path, body)[0] == (1, 4)             # only 2 -> 3 is exactly 75.0


def test_refusals(tmp_path):
    with pytest.raises(ValueError, match="without a planned site"):
        edit(tmp_path, RELAYS.replace("  // pad tap None depth 4 @ (85.0, 280.0)", ""))
    with pytest.raises(ValueError, match="drop the key"):
        edit(tmp_path, RELAYS, 1000)
    for bad in (0, -5, None, True, "75"):
        with pytest.raises(ValueError, match="need a number"):
            edit(tmp_path, RELAYS, bad)


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog not installed")
@pytest.mark.parametrize("mutant", [False, True])
def test_cycle_exact(tmp_path, mutant):
    _, txt = edit(tmp_path, RELAYS)
    if mutant:                                           # one more stage in front of leaf a must be seen
        txt = txt.replace(".d(rst_rl_3), .q(a)", ".d(x), .q(a)").replace("endmodule", "  wire x; ot_dp_rrelay m (.clk(clk), .d(rst_rl_3), .q(x));\nendmodule")
    cells = bind.wavefront_cells_text(lockup="negedge")
    src = [FE.module(cells, "ot_dp_rrelay"), FE.module(cells, "ot_dp_rrelay_nl"), top("tree_h", RELAYS), txt.replace("module t ", "module tree_f "), FE.TB]
    (tmp_path / "tb.sv").write_text("\n".join(src))
    subprocess.run(["iverilog", "-g2012", "-o", "sim", "tb.sv"], cwd=tmp_path, check=True)
    out = subprocess.run(["vvp", "sim"], cwd=tmp_path, check=True, capture_output=True, text=True).stdout.split()
    n, err, ones = int(out[1]), int(out[3]), int(out[5])
    assert n > 3000 and 0 < ones < n and (err > 0) == mutant

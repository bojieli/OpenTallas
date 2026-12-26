"""prects_views.py: the correction of a placed kit's setup before the clock step (numbers only; the OpenROAD part is proven on real kits, see the PR)."""
import pytest

import prects_views as V

SDC = """set_clock_latency \\
    -source -early -clock [get_clocks {clk}] -30.0000 [get_ports {clk_c0}]
set_clock_latency -source -late -clock [get_clocks {clk}] -10.0000 [get_ports {clk_c0}]
set_clock_latency 450.0000  -clock [get_clocks {clk}] [get_ports {clk}]
set_clock_latency -source -clock clk 0.0000 [get_ports clk_c1]
"""


@pytest.fixture
def kit(tmp_path):
    (tmp_path / "config.mk").write_text("export OT_TAP_TARGET_PS = 450\n")
    (tmp_path / "core_taps.txt").write_text("# port inst pin early insertion\nclk_c0 u_a clk 30 480\nclk_c1 u_b ck 0 300\n")
    (tmp_path / "core_latency.txt").write_text("# inst pin ps tap\nu_a clk 480 clk_c0\nu_b ck 300 clk_c1\nu_b ck2 290 clk\n")
    (tmp_path / "3.sdc").write_text(SDC)
    return tmp_path


def windows(kit, tree):
    return V.windows(kit, kit / "3.sdc", lambda m: tree.get(m, {}), {"u_a": "A", "u_b": "B"})


def test_source_wait_and_tree_add_up(kit):
    win, miss = windows(kit, {"A": {"clk": (470.0, 490.0)}, "B": {"ck": (280.0, 320.0)}})
    assert not miss
    assert win == {"clk_c0": (-30 + 0 + 470, -10 + 0 + 490), "clk_c1": (0 + 150 + 280, 0 + 150 + 320)}   # the wait is never negative


def test_a_block_without_tree_in_its_library_is_named(kit):
    win, miss = windows(kit, {"A": {"clk": (470.0, 490.0)}})
    assert set(win) == {"clk_c0"} and len(miss) == 1 and "clk_c1" in miss[0]


def test_kits_that_already_carry_the_estimate_are_recognised(kit):
    assert V.estimated(kit / "3.sdc") == {"clk"}
    (kit / "new.sdc").write_text(SDC + "set_clock_latency 450.0000 \\\n  -clock [get_clocks {clk}] [get_ports {clk_c0}]\n")
    assert V.estimated(kit / "new.sdc") == {"clk", "clk_c0"}

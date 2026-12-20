"""Kit clocks can declare several physical input taps in one port selection."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as ds  # noqa: E402


def test_clock_ports_cover_all_taps_and_forwarded_clocks(tmp_path):
    sdc = tmp_path / "6_final.sdc"
    sdc.write_text(r"""
create_clock -name clk -period 833 [get_ports {clk clk_t1 \
    clk_t2 clk_t3}]
create_clock -period 833 [list [get_ports {clk_c0}] \
                              [get_ports {clk_c1}]]
create_clock -period 833 [get_ports fclk_in]; create_clock -period 833 [get_ports -quiet clk_aux]
create_clock -period 833 [get_ports {pma_rck[0] pma_rck[1]}]
""")
    assert ds.sdc_clock_ports(sdc) == {
        "clk", "clk_t1", "clk_t2", "clk_t3", "clk_c0", "clk_c1",
        "fclk_in", "clk_aux", "pma_rck[0]", "pma_rck[1]"}


def test_clock_ports_exclude_virtual_clocks_and_other_commands(tmp_path):
    sdc = tmp_path / "6_final.sdc"
    sdc.write_text("""
# create_clock -period 833 [get_ports ghost]
create_clock -name vclk -period 833; # [get_ports not_a_clock]
create_clock -name vclk2 -period 833; set_input_delay 1 [get_ports d]
create_clock -period 833 [get_pins clkbuf/Y]
create_clock -period 833 [get_ports $computed]
create_clock -period 833 [get_ports {data*}]
""")
    assert ds.sdc_clock_ports(sdc) is None


def test_only_complete_literal_clock_targets_are_evidence(tmp_path):
    sdc = tmp_path / "6_final.sdc"
    for command in [
        "-name {[get_ports virtual]} -period 2",
        "-period 2 [remove_from_collection [get_ports {clk t1}] [get_ports t1]]",
        "-period 2 [get_ports {clk * t1}]",
        "-period 2 [get_ports {$clock clk_t1}]",
        "-period 2 [list [get_ports clk] [get_ports t*]]",
        r"-period 2 [get_ports {clk \clk_t1}]",
    ]:
        sdc.write_text("create_clock " + command + "\n")
        assert ds.sdc_clock_ports(sdc) is None, command


def test_literal_targets_survive_variable_period_and_quoted_clock_names(tmp_path):
    sdc = tmp_path / "6_final.sdc"
    sdc.write_text("""
create_clock -name {clk} -period $p [get_ports {clk clk_t1}]
create_clock -name "fclk" -period ${p} [get_ports fclk_in]
create_clock -period 833 [get_ports clk_c0]
create_clock -name {[get_ports ghost]} -period $p
""")
    assert ds.sdc_clock_ports(sdc) == {"clk", "clk_t1", "fclk_in", "clk_c0"}

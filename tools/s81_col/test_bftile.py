"""TILES2-BFT 12-06: BFTILE form generators (bftile_cut / bftile_wrap / bftile_plan / bftile_kit / bftile_record).  The proofs themselves are run results on real regions
(recompose proof rc 0 with mutation rejection on the 11 sampled current-bind netlists of h9_r1, h9_r0_p1..p6); these tests pin the pure parts."""
import ast, copy, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bftile_plan as P  # noqa: E402
import bftile_kit as K  # noqa: E402

TILE = """module ot_s81_bftile__t1_bound (
    input  wire clk,
    input  wire [282:0] xai_i,
    input  wire [265:0] xbi_i,
    input  wire [14:0] cc_i,
    input  wire [535:0] pl_i,
    input  wire [197:0] fr_i,
    input  wire rst_i,
    output  wire [282:0] qa_o,
    output  wire [265:0] qb_o,
    output  wire [535:0] qp_o,
    output  wire [14:0] cc_o,
    output  wire [62:0] lane_w_o,
    output  wire [62:0] lane_e_o,
    output  wire [1:0] so_o
);
endmodule
"""
BASE = {"partition_types": {"ot_s81_bftile__t1": {"buses": [], "relay_rank_sites": {"x": 1}, "contents": [{"bind": {}}], "hard_cores": [{"lef": "physical/a.lef", "lib": "physical/a.lib"}]}}, "ports": [], "lanes": [], "latency": {}}


def test_all_generators_parse():
    for f in ("bftile_cut.py", "bftile_wrap.py", "bftile_plan.py", "bftile_kit.py", "bftile_record.py", "bftile_posthook.py"):
        ast.parse((HERE / f).read_text())


def test_tile_ports_exclude_clock_and_reset():
    ports = P.tile_ports(TILE)
    assert "clk" not in ports and "rst_i" not in ports
    assert ports["fr_i"] == ("in", 198) and ports["qp_o"] == ("out", 536) and ports["so_o"] == ("out", 2)
    assert len(ports) == 12


def test_plan_regenerates_boundary_and_keeps_cores():
    ports = P.tile_ports(TILE)
    p = P.make(BASE, ports)
    t = p["partition_types"]["ot_s81_bftile__t1"]
    assert t["relay_rank_sites"] == {}
    assert [b["name"] for b in t["buses"]] == [n for n in P.ORDER if n in ports]
    assert {b["name"] for b in t["buses"]} == set(t["contents"][0]["bind"]) - {"clk"}
    assert t["hard_cores"] == BASE["partition_types"]["ot_s81_bftile__t1"]["hard_cores"]
    assert sum(b["width"] for b in t["buses"]) == sum(w for _, w in ports.values())
    # windows are disjoint, ascending, inside the band
    last = 0
    for b in t["buses"]:
        lo, hi = b["window_um"]
        assert 300 <= lo < hi <= 866.5 and lo >= last
        last = hi
    assert {x["id"] for x in p["ports"]} == {"p_" + n for n in ports} and set(p["latency"]["lanes"]) == {"l_" + n for n in ports}
    assert BASE["partition_types"]["ot_s81_bftile__t1"]["buses"] == []     # base untouched


def test_wrapper_keeps_tap_ports_and_rewrites_data_ports():
    old = "module ot_s81_bftile__t1 (\n    input  wire clk,\n    input  wire clk_t1,\n    input  wire [282:0] xai_i,\n    input  wire [265:0] xbi_i,\n    input  wire [14:0] cc_i,\n    input  wire [535:0] pl_i,\n    input  wire arst_n,\n    output wire [62:0] lane_w_o\n);\nendmodule\n"
    w = K.wrapper(old, P.tile_ports(TILE))
    assert "clk_t1" in w and "arst_n" in w and ".rst_i(arst_n)" in w
    assert "input  wire [197:0] fr_i" in w and ".fr_i(fr_i)" in w and ".qa_o(qa_o)" in w
    assert w.count("module ") == 1 and w.rstrip().endswith("`default_nettype wire")

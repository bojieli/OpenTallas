"""mk_combo_kv + start_clk_anchor: the NOT-REAL clock sinks of the START stage taps enter the die netlist, the tap join and the placement script."""
import json, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent))
import mk_combo_kv as M
import start_clk_anchor as A

ST = {"schema": "ot_start_stages/1", "stages": [
    {"id": "s0", "clock_port": "t_st_s0__clk", "clock_pin_xy_um": [10, 20], "reset_relays": [{"id": "s0_rr1", "rect_um": [12, 20, 13.08, 20.27]}]}]}


def build(tmp, route_extra="", ctree_ports="t_st_s0__clk, t_st_s0_rr1__clk"):
    K, C, O, S = (tmp / n for n in "KCOS")
    for d in (K / "grt", C, O):
        d.mkdir(parents=True)
    (K / "grt/route.v").write_text("module blk_top (rst_n, pa);\n  input rst_n;\n  input pa;\n  wire w;\n"
                                   "  BUFx2_ASAP7_75t_R u1 (.A(pa), .Y(w));\n" + route_extra + "endmodule\n")
    (K / "grt/grt.tcl").write_text("read_lef /x.lef\nread_verilog /work/grt/route.v\nlink_design blk_top\nsource /work/grt/tracks.tcl\nsource /work/grt/obs.tcl\n")
    outs = "".join(f"  output {p.strip()};\n  assign {p.strip()} = root;\n" for p in ctree_ports.split(","))
    (C / "ctree.v").write_text(f"module ctree (root, {ctree_ports});\n  input root;\n{outs}endmodule\n")
    (C / "ctree_ck89.tcl").write_text("place_pin -pin_name root -layer M8 -location {1 1} -pin_size {0.32 0.08}\n")
    A.write(ST, "t", S, "x")
    return K, C, O, S


def run(monkeypatch, K, C, O, S):
    monkeypatch.setenv("ADJ", "0.5")
    monkeypatch.setenv("OT_START_CLK_ANCHORS", str(S))
    return M.main(["mk", str(K), str(C), str(O)])


def test_anchors_enter_netlist_tap_join_lef_and_placement(tmp_path, monkeypatch, capsys):
    K, C, O, S = build(tmp_path)
    assert run(monkeypatch, K, C, O, S) == 0
    v = (O / "combo.v").read_text(); t = (O / "combo.tcl").read_text()
    assert f"{A.MASTER} st_s0 (.clk(t_st_s0__clk));" in v and f"{A.MASTER} st_s0_rr1 (.clk(t_st_s0_rr1__clk));" in v
    assert "read_lef /out/start_clk_anchor.lef" in t and t.index("read_lef /out/start_clk_anchor.lef") < t.index("read_verilog /out/combo.v")
    assert "place_inst -name st_s0 -location {9.800 19.865} -status FIRM" in t
    assert '"connected": 2' in capsys.readouterr().out        # the shared tap join saw both taps
    assert A.MASTER in (O / "start_clk_anchor.lef").read_text()


def test_without_the_env_nothing_changes(tmp_path, monkeypatch):
    K, C, O, S = build(tmp_path)
    monkeypatch.setenv("ADJ", "0.5"); monkeypatch.delenv("OT_START_CLK_ANCHORS", raising=False); monkeypatch.setenv("TAP_ALLOW_MISSING", "1")
    assert M.main(["mk", str(K), str(C), str(O)]) == 0
    assert A.MASTER not in (O / "combo.v").read_text() and "start_clk_anchor" not in (O / "combo.tcl").read_text()


def test_instance_name_clash_is_refused(tmp_path, monkeypatch):
    K, C, O, S = build(tmp_path, route_extra="  BUFx2_ASAP7_75t_R st_s0 (.A(pa), .Y(w));\n")
    with pytest.raises(SystemExit, match="already in the route netlist"):
        run(monkeypatch, K, C, O, S)


def test_tap_port_missing_from_the_clock_tree_is_refused(tmp_path, monkeypatch):
    K, C, O, S = build(tmp_path, ctree_ports="t_st_s0__clk")
    with pytest.raises(SystemExit, match="not in the die clock tree"):
        run(monkeypatch, K, C, O, S)


def test_count_mismatch_between_v_and_tcl_is_refused(tmp_path, monkeypatch):
    K, C, O, S = build(tmp_path)
    (S / "start_clk_anchors.tcl").write_text((S / "start_clk_anchors.tcl").read_text().split("\n")[0] + "\n")
    with pytest.raises(SystemExit, match="place_inst count"):
        run(monkeypatch, K, C, O, S)

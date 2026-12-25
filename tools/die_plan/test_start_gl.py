"""start_gl.py / die_trial --start-gl / mk_combo_kv OT_START_GL: REAL START cells.  A small synthetic real_start directory (one root, one rise stage, one fall stage with a clock bay, a relay)."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import start_gl as G   # noqa: E402

CELLS = """module ot_dp_landing_origin_gl_p0_f1 (input wire clk, input wire rst_raw_n, input wire p_start, output wire start);
    wire rst_h;
    INVx1_ASAP7_75t_R u_rsth (.A(rst_raw_n), .Y(rst_h));
    wire qn_sf;
    DFFLQNx1_ASAP7_75t_R u_sf (.CLK(clk), .D(p_start), .QN(qn_sf));
    wire d_s0, qn_s0;
    NOR2xp33_ASAP7_75t_R u_n_s0 (.A(qn_sf), .B(rst_h), .Y(d_s0));
    DFFHQNx1_ASAP7_75t_R u_s0 (.CLK(clk), .D(d_s0), .QN(qn_s0));
    INVx1_ASAP7_75t_R u_out (.A(qn_s0), .Y(start));
endmodule

module ot_dp_rrelay_gl (input wire clk, input wire d, output wire q);
    wire qn;
    DFFHQNx1_ASAP7_75t_R u_f (.CLK(clk), .D(d), .QN(qn));
    INVx1_ASAP7_75t_R u_o (.A(qn), .Y(q));
endmodule
"""
ROOT = """module ot_dp_landing_root(clk, rst_raw_n, start, start_d);
  input clk; input rst_raw_n; output start; output start_d;
  wire q;
  DFFHQNx1_ASAP7_75t_R _00_ (.CLK(clk), .D(rst_raw_n), .QN(q));
  INVx1_ASAP7_75t_R _01_ (.A(q), .Y(start));
  INVx1_ASAP7_75t_R _02_ (.A(start), .Y(start_d));
endmodule
"""
PROV = """module ot_die_start_stages (
    input  wire wrst_a__rst_start_raw_0,
    input  wire t_st_b0__clk,
    input  wire t_st_r1_1__clk,
    input  wire t_st_b0_rr1__clk,
    output wire pst_x
);
    wire st_b0_start;
    wire st_b0_start_d;
    wire st_r1_1_start;
    wire rrly_b0_rr1;
    ot_dp_landing_root u_st_b0 (.clk(t_st_b0__clk), .rst_raw_n(wrst_a__rst_start_raw_0), .start(st_b0_start), .start_d(st_b0_start_d));
    ot_dp_landing_origin_gl_p0_f1 u_st_r1_1 (.clk(t_st_r1_1__clk), .rst_raw_n(wrst_a__rst_start_raw_0), .p_start(st_b0_start), .start(st_r1_1_start));
    ot_dp_rrelay_gl u_rrly_b0_rr1 (.clk(t_st_b0_rr1__clk), .d(wrst_a__rst_start_raw_0), .q(rrly_b0_rr1));
    assign pst_x = st_r1_1_start;
endmodule
"""
S = 0.054
X0, Y0 = 100.0 * 1.0, 0.27 * 1000          # a row-aligned origin
STAGES = {"root_module": "ot_dp_landing_root", "schema": "ot_start_stages/1", "reset_relays": 1, "stages": [
    {"id": "b0", "root": True, "flops": 1, "flop_rects_um": [[X0, Y0, X0 + 1.296, Y0 + 0.27]], "rect_um": [X0, Y0, X0 + 1.296, Y0 + 0.27]},
    {"id": "r1_1", "root": False, "flops": 2, "rect_um": [X0 + 5, Y0, X0 + 6.296, Y0 + 0.81],
     "flop_rects_um": [[X0 + 5, Y0, X0 + 6.296, Y0 + 0.27], [X0 + 5, Y0 + 0.27, X0 + 6.296, Y0 + 0.54]], "clock_bay_um": [X0 + 3.38, Y0, X0 + 5, Y0 + 0.27],
     "reset_relays": [{"id": "b0_rr1", "rect_um": [X0 + 9, Y0, X0 + 10.296, Y0 + 0.27]}]}]}


def make(tmp, drop_bay=False, drop=None):
    d = tmp / "rs"
    d.mkdir()
    st = json.loads(json.dumps(STAGES))
    if drop_bay:
        del st["stages"][1]["clock_bay_um"]
    files = {"start_cells_gl.v": CELLS, "start_stages_gl_rootfixed.sv": PROV, "root_gl.v": ROOT, "start_stages.json": json.dumps(st),
             "taps.tsv": "tap_port\n", "asap7_sim_models.v": "// m\n"}
    for n, t in files.items():
        (d / n).write_text(t)
    lines = [f"{hashlib.sha256((d / n).read_bytes()).hexdigest()}  {n}" for n in files if n != drop]
    lines.append("0" * 64 + "  MANIFEST.sha256")
    lines.append("1" * 64 + "  arr_gl.txt")                      # a listed bench file that is absent from the copy
    (d / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    return d


ROOT_RECTS = {"_00_": [X0, Y0, X0 + 1.296, Y0 + 0.27], "_01_": [X0 + 1.3, Y0, 0, 0], "_02_": [X0 + 1.5, Y0, 0, 0]}


def test_build_places_every_leaf_inside_its_rows(tmp_path):
    d = make(tmp_path)
    rep = G.build(d, tmp_path / "o", ROOT_RECTS)
    assert rep["leaf_cells"] == 3 + 5 + 2 and rep["stages"] == 2 and rep["real_cells"] is True
    tcl = (tmp_path / "o/start_gl.tcl").read_text().splitlines()
    pos = {l.split("{")[1].split("}")[0]: tuple(map(float, l.split("{")[2].split("}")[0].split())) for l in tcl}
    # fall stage: sf + s0 flops in the two flop rows, NOR in the spare of row 2, both INV in the clock bay (x from the bay)
    assert pos["u_st_r1_1/u_sf"] == (X0 + 5, Y0) and pos["u_st_r1_1/u_s0"] == (X0 + 5, Y0 + 0.27)
    assert pos["u_st_r1_1/u_n_s0"][0] == pytest.approx(X0 + 5 + 20 * S) and pos["u_st_r1_1/u_n_s0"][1] == pytest.approx(Y0)
    assert pos["u_st_r1_1/u_rsth"] == (X0 + 3.38, Y0) and pos["u_st_r1_1/u_out"][0] == pytest.approx(X0 + 3.38 + 3 * S)
    assert pos["u_rrly_b0_rr1/u_o"][0] == pytest.approx(X0 + 9 + 20 * S)                       # relay INV in the spare sites of its own row
    assert " -orient R0 " in tcl[0] + " " and any("-orient MX" in l for l in tcl)                # rows alternate
    gv = (tmp_path / "o/start_gl.v").read_text()
    assert "ot_dp_landing_root u_st_b0" in gv and "module ot_dp_landing_origin_gl_p0_f1" in gv and "module ot_dp_landing_root" in gv
    assert "input" not in gv.split("// ---- modules")[0] and "wire wrst_a__rst_start_raw_0;" in gv and "t_st_b0__clk;" not in gv   # clocks are the die tap ports, resets plain wires
    assert json.loads((tmp_path / "o/start_gl.json").read_text())["countable"] is True


def test_root_cells_without_a_rectangle_refuse_the_build(tmp_path):
    d = make(tmp_path)
    with pytest.raises(G.StartGlError, match="root cells without a rectangle"):
        G.build(d, tmp_path / "o", None)
    with pytest.raises(G.StartGlError, match=r"\(--root-rects\): 1, e.g. u_st_b0/_02_"):
        G.build(d, tmp_path / "o2", {k: v for k, v in ROOT_RECTS.items() if k != "_02_"})


def test_a_stage_without_room_is_named(tmp_path):
    d = make(tmp_path, drop_bay=True)
    with pytest.raises(G.StartGlError, match=r"r1_1: no room for u_st_r1_1/u_(out|rsth)"):
        G.build(d, tmp_path / "o", ROOT_RECTS)


def test_manifest_is_checked(tmp_path):
    d = make(tmp_path)
    (d / "root_gl.v").write_text(ROOT + "// edited\n")
    with pytest.raises(G.StartGlError, match="root_gl.v: sha256 differs"):
        G.verify_dir(d)
    (tmp_path / "y").mkdir()
    d3 = make(tmp_path / "y", drop="taps.tsv")
    with pytest.raises(G.StartGlError, match="required files not in the manifest: taps.tsv"):
        G.verify_dir(d3)
    (tmp_path / "z").mkdir()
    d4 = make(tmp_path / "z")
    (d4 / "MANIFEST.sha256").unlink()
    with pytest.raises(G.StartGlError, match="no MANIFEST.sha256"):
        G.verify_dir(d4)


def test_main_exit_codes(tmp_path, capsys):
    d = make(tmp_path)
    rr = tmp_path / "rr.json"
    rr.write_text(json.dumps(ROOT_RECTS))
    assert G.main([str(d), "--out", str(tmp_path / "o")]) == 1 and "START_GL FAIL" in capsys.readouterr().out
    assert G.main([str(d), "--out", str(tmp_path / "o"), "--root-rects", str(rr)]) == 0


def test_mk_combo_kv_splices_the_cells_and_refuses_both_modes():
    src = (HERE / "mk_combo_kv.py").read_text()
    assert "OT_START_GL" in src and "exclusive" in src and "sgl_mods" in src


def test_die_trial_option_is_wired_and_default_off():
    src = (HERE / "die_trial.py").read_text()
    assert "--start-gl" in src and "--start-root-rects" in src and "START_GL = None" in src
    assert "if START_GL:" in src and 'raise SystemExit(f"die_trial: --start-gl refused: {e}")' in src


REAL = Path("/srv/opentallas-scratch2/claude/hub-coord/files/e3b/real_start")


@pytest.mark.skipif(not (REAL / "MANIFEST.sha256").is_file(), reason="the e3b real_start directory is on the hub only")
def test_real_e3b_directory_reports_the_two_open_gaps(tmp_path, capsys):
    rc = G.main([str(REAL), "--out", str(tmp_path / "o")])
    out = capsys.readouterr().out
    assert rc == 1 and ("no room for" in out or "root cells without a rectangle" in out)


def test_a_flop_rectangle_count_that_differs_from_the_netlist_is_refused(tmp_path):
    d = make(tmp_path)
    st = json.loads((d / "start_stages.json").read_text())
    st["stages"][1]["flop_rects_um"] = st["stages"][1]["flop_rects_um"][:1]
    (d / "start_stages.json").write_text(json.dumps(st))
    lines = [ln for ln in (d / "MANIFEST.sha256").read_text().splitlines() if not ln.endswith("start_stages.json")]
    lines.append(f"{hashlib.sha256((d / 'start_stages.json').read_bytes()).hexdigest()}  start_stages.json")
    (d / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    with pytest.raises(G.StartGlError, match="2 flops in the netlist but 1 flop rectangles"):
        G.build(d, tmp_path / "o", ROOT_RECTS)

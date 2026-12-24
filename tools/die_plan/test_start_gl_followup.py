"""start_gl follow-up tests (PR-REVIEW, after #945): pin the refusals of start_gl.py that no test reached (12 of 20 mutants were green) and RUN the
mk_combo_kv OT_START_GL block and the die_trial --start-gl / --die-cells checks (the #945 wiring tests only grep the source text)."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import start_gl as G   # noqa: E402
import test_start_gl as B   # noqa: E402  (the synthetic real_start directory: make, CELLS, PROV, ROOT, STAGES, ROOT_RECTS)
from test_start_gl import S, X0, Y0   # noqa: E402,F401

ROW = G.ROW


def rebuild(tmp, cells=None, prov=None, root=None, stages=None, manifest_extra=(), name="rs"):
    """a real_start directory like B.make, with any of the files replaced (the manifest is rewritten to match)."""
    d = tmp / name
    d.mkdir()
    files = {"start_cells_gl.v": cells or B.CELLS, "start_stages_gl_rootfixed.sv": prov or B.PROV, "root_gl.v": root or B.ROOT,
             "start_stages.json": json.dumps(stages or B.STAGES), "taps.tsv": "tap_port\n", "asap7_sim_models.v": "// m\n"}
    for n, t in files.items():
        (d / n).write_text(t)
    lines = [f"{hashlib.sha256((d / n).read_bytes()).hexdigest()}  {n}" for n in files] + list(manifest_extra)
    (d / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    return d


def stages_with(**over):
    st = json.loads(json.dumps(B.STAGES))
    st["stages"][1].update(over)
    return st


# ---- place_group refusals -------------------------------------------------------------------------------------------------------------------
FLOP = [("u_f", "DFFHQNx1")]


@pytest.mark.parametrize("rect", [[0.0, 0.0, 1.296, 0.2], [0.0, 0.0, 1.296, 0.4], [0.0, 0.0, 1.3, 0.27]])
def test_a_flop_rectangle_that_is_not_one_row_of_whole_sites_is_refused(rect):
    with pytest.raises(G.StartGlError, match="not one row of whole sites"):
        G.place_group("g", FLOP, [rect], None)
    G.place_group("g", FLOP, [[0.0, 0.0, 1.296, 0.27]], None)               # the good rectangle passes (20 sites x 0.054 = 1.08 <= 1.296)


def test_a_flop_wider_than_its_rectangle_is_refused():
    with pytest.raises(G.StartGlError, match=r"DFFHQNx1 is wider than its rectangle"):
        G.place_group("g", FLOP, [[0.0, 0.0, 19 * S, ROW]], None)
    G.place_group("g", FLOP, [[0.0, 0.0, 20 * S, ROW]], None)               # exactly 20 sites fits


def test_a_cell_with_no_known_width_is_refused():
    with pytest.raises(G.StartGlError, match="cell BUFx2 has no known width"):
        G.place_group("g", FLOP + [("u_b", "BUFx2")], [[0.0, 0.0, 1.296, ROW]], None)


def test_a_cell_with_no_known_width_is_refused_through_build(tmp_path):
    cells = B.CELLS.replace("INVx1_ASAP7_75t_R u_o (", "BUFx2_ASAP7_75t_R u_o (")
    d = rebuild(tmp_path, cells=cells)
    with pytest.raises(G.StartGlError, match="cell BUFx2 has no known width"):
        G.build(d, tmp_path / "o", B.ROOT_RECTS)


# ---- build refusals ---------------------------------------------------------------------------------------------------------------------------
def test_a_provider_instance_without_a_stage_clock_is_refused(tmp_path):
    prov = B.PROV.replace(".clk(t_st_r1_1__clk)", ".clk(some_other_clk)")
    with pytest.raises(G.StartGlError, match=r"u_st_r1_1: no \.clk\(t_st_<id>__clk\) connection"):
        G.build(rebuild(tmp_path, prov=prov), tmp_path / "o", B.ROOT_RECTS)


def test_a_clock_group_that_is_not_in_start_stages_is_refused(tmp_path):
    prov = B.PROV.replace("t_st_r1_1__clk", "t_st_zz__clk")
    with pytest.raises(G.StartGlError, match="zz: not in start_stages.json"):
        G.build(rebuild(tmp_path, prov=prov), tmp_path / "o", B.ROOT_RECTS)


def test_a_module_missing_from_the_twin_netlist_is_refused(tmp_path):
    prov = B.PROV.replace("ot_dp_rrelay_gl u_rrly_b0_rr1", "ot_dp_nosuch u_rrly_b0_rr1")
    with pytest.raises(G.StartGlError, match="module ot_dp_nosuch is not in start_cells_gl.v"):
        G.build(rebuild(tmp_path, prov=prov), tmp_path / "o", B.ROOT_RECTS)


def test_a_root_stage_that_also_holds_other_cells_is_refused(tmp_path):
    extra = "    ot_dp_rrelay_gl u_rrly_on_root (.clk(t_st_b0__clk), .d(wrst_a__rst_start_raw_0), .q(rrly_b0_rr1));\n"
    prov = B.PROV.replace("    assign pst_x", extra + "    assign pst_x")
    with pytest.raises(G.StartGlError, match="b0: the root stage also holds other cells"):
        G.build(rebuild(tmp_path, prov=prov), tmp_path / "o", B.ROOT_RECTS)


def test_the_same_leaf_placed_twice_is_refused(tmp_path):
    """two relays (two clock groups) that both carry an instance named u_rrly_b0_rr1: its leaves would be placed twice."""
    st = stages_with(reset_relays=[{"id": "b0_rr1", "rect_um": [X0 + 9, Y0, X0 + 10.296, Y0 + 0.27]},
                                   {"id": "b0_rr2", "rect_um": [X0 + 12, Y0, X0 + 13.296, Y0 + 0.27]}])
    dup = "    ot_dp_rrelay_gl u_rrly_b0_rr1 (.clk(t_st_b0_rr2__clk), .d(wrst_a__rst_start_raw_0), .q(rrly_b0_rr1));\n"
    prov = B.PROV.replace("    assign pst_x", dup + "    assign pst_x")
    with pytest.raises(G.StartGlError, match="duplicate leaf placement"):
        G.build(rebuild(tmp_path, prov=prov, stages=st), tmp_path / "o", B.ROOT_RECTS)


def test_root_rectangles_are_found_by_the_bare_or_the_qualified_name(tmp_path):
    bare = G.build(rebuild(tmp_path, name="a"), tmp_path / "oa", B.ROOT_RECTS)
    qual = {f"u_st_b0/{k}": v for k, v in B.ROOT_RECTS.items()}
    q = G.build(rebuild(tmp_path, name="b"), tmp_path / "ob", qual)
    assert bare["leaf_cells"] == q["leaf_cells"] == 10
    ta, tb = (tmp_path / "oa/start_gl.tcl").read_text(), (tmp_path / "ob/start_gl.tcl").read_text()
    assert ta == tb and "u_st_b0/_00_" in ta
    with pytest.raises(G.StartGlError, match="root cells without a rectangle"):
        G.build(rebuild(tmp_path, name="c"), tmp_path / "oc", {f"b0/{k}": v for k, v in B.ROOT_RECTS.items()})     # a wrong qualifier finds nothing


def test_a_manifest_line_that_does_not_parse_is_refused_with_its_number(tmp_path):
    d = rebuild(tmp_path, manifest_extra=["not a hash line"])
    n = len((d / "MANIFEST.sha256").read_text().splitlines())
    with pytest.raises(G.StartGlError, match=rf"MANIFEST.sha256:{n}: unparsed line"):
        G.verify_dir(d)


def test_a_manifest_file_that_is_listed_but_missing_is_refused_when_required(tmp_path):
    d = rebuild(tmp_path)
    (d / "taps.tsv").unlink()
    with pytest.raises(G.StartGlError, match="taps.tsv is listed in the manifest but missing"):
        G.verify_dir(d)


def test_every_place_inst_line_is_firm_and_one_per_leaf(tmp_path):
    rep = G.build(rebuild(tmp_path), tmp_path / "o", B.ROOT_RECTS)
    tcl = (tmp_path / "o/start_gl.tcl").read_text().splitlines()
    assert len(tcl) == rep["leaf_cells"] and all(l.startswith("place_inst -name {") and l.endswith(" -status FIRM") for l in tcl)


# ---- mk_combo_kv OT_START_GL: the block is RUN on a tiny kit -----------------------------------------------------------------------------------
PORTS = "t_st_b0__clk, t_st_r1_1__clk, t_st_b0_rr1__clk"


def _kit(tmp, route_extra="", ctree_ports=PORTS):
    import test_mk_combo_start_anchor as T
    K, C, O, S_ = T.build(tmp, route_extra=route_extra, ctree_ports=ctree_ports)
    sgl = tmp / "sgl"
    G.build(rebuild(tmp), sgl, B.ROOT_RECTS)
    return K, C, O, S_, sgl


def _run(monkeypatch, K, C, O, sgl, anchors=None, allow_missing=True):
    import mk_combo_kv as M
    monkeypatch.setenv("ADJ", "0.5")
    monkeypatch.setenv("OT_START_GL", str(sgl))
    if allow_missing:
        monkeypatch.setenv("TAP_ALLOW_MISSING", "1")
    if anchors is None:
        monkeypatch.delenv("OT_START_CLK_ANCHORS", raising=False)
    else:
        monkeypatch.setenv("OT_START_CLK_ANCHORS", str(anchors))
    return M.main(["mk", str(K), str(C), str(O)])


def test_mk_combo_kv_splices_the_real_cells_places_them_and_joins_the_taps(tmp_path, monkeypatch, capsys):
    K, C, O, S_, sgl = _kit(tmp_path)
    assert _run(monkeypatch, K, C, O, sgl) == 0
    v, t = (O / "combo.v").read_text(), (O / "combo.tcl").read_text()
    assert "ot_dp_landing_root u_st_b0 (" in v and "ot_dp_landing_origin_gl_p0_f1 u_st_r1_1 (" in v
    assert v.index("endmodule", v.index("module die_combo")) < v.index("module ot_dp_landing_origin_gl_p0_f1")     # the twin modules follow die_combo
    assert "module ot_dp_rrelay_gl" in v and "module ot_dp_landing_root" in v
    assert t.count("place_inst -name {u_") == 10 and "place_inst -name {u_st_b0/_00_}" in t
    out = capsys.readouterr().out
    assert "OT_START_GL REAL START cells: 10" in out
    assert "start_clk_anchor" not in t


@pytest.mark.xfail(strict=True, raises=Exception, reason="FOUND by these tests: the tap join looks for the instance st_<id> (t_<instance>__<pin>) but the real START cells are "
                   "u_st_<id>, so every START tap is 'no such instance in the die netlist' and mk_combo_kv stops with MissingTerminal unless TAP_ALLOW_MISSING=1; the "
                   "cells' own .clk(t_st_<id>__clk) connection is already on the right net.  Remove the xfail when the join accepts it.")
def test_the_tap_join_accepts_the_real_start_cells_without_allow_missing(tmp_path, monkeypatch):
    K, C, O, S_, sgl = _kit(tmp_path)
    monkeypatch.delenv("TAP_ALLOW_MISSING", raising=False)
    assert _run(monkeypatch, K, C, O, sgl, allow_missing=False) == 0


def test_mk_combo_kv_refuses_real_cells_together_with_the_anchors(tmp_path, monkeypatch):
    K, C, O, S_, sgl = _kit(tmp_path, ctree_ports=PORTS + ", t_st_s0__clk, t_st_s0_rr1__clk")       # the anchors' own taps exist too
    with pytest.raises(SystemExit, match="OT_START_GL and OT_START_CLK_ANCHORS are exclusive"):
        _run(monkeypatch, K, C, O, sgl, anchors=S_)


def test_mk_combo_kv_refuses_an_instance_name_already_in_the_route_netlist(tmp_path, monkeypatch):
    K, C, O, S_, sgl = _kit(tmp_path, route_extra="  BUFx2_ASAP7_75t_R u_st_b0 (.A(pa), .Y(w));\n")
    with pytest.raises(SystemExit, match=r"OT_START_GL: instance name already in the route netlist: \['u_st_b0'\]"):
        _run(monkeypatch, K, C, O, sgl)


def test_mk_combo_kv_refuses_a_tap_port_that_is_not_in_the_clock_tree(tmp_path, monkeypatch):
    K, C, O, S_, sgl = _kit(tmp_path, ctree_ports="t_st_b0__clk, t_st_b0_rr1__clk")
    with pytest.raises(SystemExit, match=r"OT_START_GL: tap port not in the die clock tree: \['t_st_r1_1__clk'\]"):
        _run(monkeypatch, K, C, O, sgl)


def test_mk_combo_kv_refuses_a_start_gl_without_place_inst_lines(tmp_path, monkeypatch):
    K, C, O, S_, sgl = _kit(tmp_path)
    (sgl / "start_gl.tcl").write_text("# nothing placed\n")
    with pytest.raises(SystemExit, match="OT_START_GL: no place_inst line"):
        _run(monkeypatch, K, C, O, sgl)


# ---- die_trial kit --start-gl / --die-cells / --start-root-rects ---------------------------------------------------------------------------------
class _Stop(Exception):
    pass


def _kit_args(tmp, *extra):
    import die_trial as DT
    return DT, ["kit", str(tmp / "plan.json"), "--out", str(tmp / "kit")] + list(extra)


def _real_start(tmp):
    d = rebuild(tmp, name="real_start")
    rr = tmp / "rr.json"
    rr.write_text(json.dumps(B.ROOT_RECTS))
    return d, d / "start_stages.json", rr


def test_die_trial_start_gl_needs_die_cells_and_root_rects_need_start_gl(tmp_path):
    d, dc, rr = _real_start(tmp_path)
    DT, a = _kit_args(tmp_path, "--start-gl", str(d))
    with pytest.raises(SystemExit, match="--start-gl needs --die-cells"):
        DT.main(a)
    DT, a = _kit_args(tmp_path, "--start-root-rects", str(rr))
    with pytest.raises(SystemExit, match="--start-root-rects goes with --start-gl"):
        DT.main(a)


def test_die_trial_refuses_die_cells_that_are_not_the_start_stages_of_the_directory(tmp_path):
    d, dc, rr = _real_start(tmp_path)
    other = tmp_path / "other_stages.json"
    other.write_text(dc.read_text() + "\n")                                 # same content class, different bytes
    DT, a = _kit_args(tmp_path, "--start-gl", str(d), "--start-root-rects", str(rr), "--die-cells", str(other))
    with pytest.raises(SystemExit, match=r"--start-gl refused: --die-cells is not the start_stages.json of the --start-gl directory \(sha256 differs\)"):
        DT.main(a)


def test_die_trial_runs_the_early_start_gl_build_and_refuses_without_root_rects(tmp_path):
    d, dc, rr = _real_start(tmp_path)
    DT, a = _kit_args(tmp_path, "--start-gl", str(d), "--die-cells", str(dc))
    with pytest.raises(SystemExit, match=r"--start-gl refused: root cells without a rectangle"):
        DT.main(a)


def test_die_trial_accepts_matching_die_cells_and_records_the_start_gl_dir(tmp_path, monkeypatch):
    d, dc, rr = _real_start(tmp_path)
    DT, a = _kit_args(tmp_path, "--start-gl", str(d), "--start-root-rects", str(rr), "--die-cells", str(dc))
    for g in ("START_GL", "DIE_CELLS", "DIE_CELLS_FILE"):
        monkeypatch.setattr(DT, g, getattr(DT, g))                             # restored after the test: main sets them as globals

    def stop(_a):
        raise _Stop

    monkeypatch.setattr(DT, "strap_sidecar_gate", stop)                          # the first call after the --start-gl block
    with pytest.raises(_Stop):
        DT.main(a)
    assert DT.START_GL == dict(dir=str(d.resolve()), root_rects=str(rr.resolve()))
    assert DT.DIE_CELLS_FILE["sha256"] == hashlib.sha256(dc.read_bytes()).hexdigest()

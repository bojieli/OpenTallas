import json
from pathlib import Path

import pytest

import leaf_b0gap as B
import gen_phys


def leaf(n=40):
    def core(name, x, y, w, h):
        return dict(inst="u_lf." + name, origin_um=[x, y], outline_um=[w, h], orient="R0")
    banks = [[[0, 0]] * n for _ in range(2)]
    return dict(outline_um=[1494.72, 1226.88], clock={}, hard_cores=[
        core("u_vn.u_a", 613.44, 388.8, 356.4, 164.16),
        core("u_vn.u_b", 622.08, 198.72, 356.4, 172.8),
        core("u_vp.u_b0", 717.12, 126.36, 169.368, 29.16),
        core("u_vp.u_b1", 812.16, 596.16, 169.368, 29.16)],
        buses=[dict(name="leafdn_i0", face="S", window_um=[744.576, 873.564])],
        internal_stations=[dict(conn="bus:leafdn_i0", bits=n, bit_site_cell_um=[1.404, 0.27],
                                bit_sites_um=banks)])


def pins(n=40):
    return [dict(bus="leafdn_i0", bit=i, x=n-i, face="S") for i in range(n-1)]


def test_source_order_and_destination_classes():
    t = leaf()
    moved, tables = B.derive(t, pins(), [0, 4])
    assert moved["u_lf.u_vp.u_b0"] == [799.2, 307.8]
    assert moved["u_lf.u_vn.u_b"] == [622.08, 77.76]
    r, q = tables["bus:leafdn_i0"]
    assert r[38] == [745.2, 30.24] and r[37] == [745.2, 31.05]
    assert q[0] == [594.0, 400.14] and q[4] == [594.0, 400.95]
    assert q[38] == [800.064, 262.44]
    assert q[39] == [808.488, 262.44]  # epoch keeps its own slot
    for h in t["hard_cores"]:
        if h["inst"] in moved:
            h["origin_um"] = moved[h["inst"]]
    t["internal_stations"][0]["bit_sites_um"] = [r, q]
    B.check_face_sites(t)
    q[39] = q[38]
    with pytest.raises(ValueError, match="illegal footprint"):
        B.check_face_sites(t)


def test_bank_role_comes_from_topology():
    t = leaf()
    one, two = t["hard_cores"][2:]
    one["inst"], two["inst"] = two["inst"], one["inst"]
    moves, _ = B.derive(t, pins(), [])
    assert "u_lf.u_vp.u_b1" in moves and "u_lf.u_vp.u_b0" not in moves


@pytest.mark.parametrize("bad", [[0, 0], [-1], [39], [1.5]])
def test_consumer_range(bad):
    with pytest.raises(ValueError, match="VS consumer"):
        B.derive(leaf(), pins(), bad)


def test_geometry_requires_real_width_and_matching_pins():
    with pytest.raises(ValueError, match="missing a payload"):
        B.derive(leaf(), pins()[:-1], [])
    t = leaf()
    t["internal_stations"][0]["bit_sites_um"].pop()
    with pytest.raises(ValueError, match="two packed stages"):
        B.derive(t, pins(), [])


def test_kit_identity_and_width(tmp_path):
    t = leaf(2)
    (tmp_path / "bound_macro_paths.json").write_text(json.dumps(dict(type="A", rows=[
        dict(inst=h["inst"], physical_inst=h["inst"]) for h in t["hard_cores"]])))
    place = "\n".join(f"place_macro -macro_name {{{h['inst']}}} -location {{{h['origin_um'][0]} {h['origin_um'][1]}}} -orientation R0 -exact"
                      for h in t["hard_cores"])
    (tmp_path / "macro_place.tcl").write_text(place)
    (tmp_path / "istations.tcl").write_text("is_packed_exact_banks {u_lpad_leafdn_i0} 1 2 {{{1 2} {3 4}} {{5 6} {7 8}}} 1.404 0.27 ist:leafdn_i0 1")
    assert B.kit_geometry(t, "A", tmp_path)[1] == {"bus:leafdn_i0": [[[1,2],[3,4]],[[5,6],[7,8]]]}
    with pytest.raises(ValueError, match="kit binds"):
        B.kit_geometry(t, "B", tmp_path)
    (tmp_path / "istations.tcl").write_text("is_packed_exact_banks {u_lpad_leafdn_i0} 2 2 {}")
    with pytest.raises(ValueError, match="width or depth"):
        B.kit_geometry(t, "A", tmp_path)


def test_row_preserves_wave_knobs_and_disables_movement(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = t\n")
    assert gen_phys.install_stage_balance(tmp_path, {"OT_KIT_WAVE":"1"}, report_only=True)
    cfg = (tmp_path / "config.mk").read_text()
    assert "export OT_STAGEBAL = report" in cfg
    assert "export OT_STAGEBAL_AUTO = 1" in cfg
    assert "export OT_STAGEBAL_PS_PER_UM = 0.62" in cfg


def test_bound_vs_packed_offsets():
    rtl = """module leaf_bound();
    wire [63:0] y;
    assign y = leafdn_i0_q[99:36];
    ot_s81sl_vs vs (.g_v(y[34]), .g_c(y[33:32]), .g_d(y[31:0]));
    endmodule"""
    bits, paths = B.vs_consumer_bits(rtl, "leaf")
    assert bits == list(range(36, 71))
    assert paths["g_d"]["leafdn_i0_q"] == [67, 36]
    with pytest.raises(ValueError, match="cannot prove packed alias"):
        B.vs_consumer_bits(rtl.replace("= leafdn_i0_q", "= other"), "leaf")


def test_floorplan_permutation_and_escaped_feedthrough_join(tmp_path):
    from leaf_kit_sites import placed_sites
    bank = {"id": "soft", "bit_sites_um": [[1,2],[2,2],[3,2]], "bit_site_cell_um": [1, .27]}
    face = tmp_path / "face"
    face.write_text("b[10]\tsoftcs:soft\t0\t0\t-\nb[2]\tsoftcs:soft\t0\t0\t-\nf[3]\tlst1\t0\t0\tft0_i[3]\n")
    mapped = tmp_path / "final"
    mapped.write_text("b\\[2\\]\tDFF\t5000\t1000\t6000\t1270\nb\\[10\\]\tDFF\t6000\t2000\t7000\t2270\nf\\[3\\]\tDFF\t1000\t2000\t2000\t2270\n")
    initial = tmp_path / "initial"
    initial.write_text("b\\[2\\]\tDFF\t0\t0\t1300\t270\nb\\[10\\]\tDFF\t0\t0\t1000\t270\n")
    soft, ft, missing = placed_sites({"clock":{"soft_reg_banks":[bank]}}, face, mapped, initial)
    assert soft == {("soft",2):(5.,1.), ("soft",1):(6.,2.)}
    assert ft == {("ft0",1,3):(1.,2.)}
    assert missing == 0


def test_matching_measured_clock_pins_preserves_native_halo_and_grid(monkeypatch):
    import copy
    import leaf_kit_sites as S
    import leaf_resite as R
    legal = {"clock":{"tap_mode":"grid+explicit",
                      "taps":[{"kind":"core","name":"block.clk","xy":[10.,20.]}],
                      "added_taps":[{"name":"clk_t2","xy":[15.,25.]}]}}
    t = copy.deepcopy(legal)
    def bad_added(t):
        return [p["name"] for p in t["clock"]["added_taps"] if p["xy"][0]<10]
    monkeypatch.setattr(R.H, "added_tap_errors", bad_added)
    monkeypatch.setattr(R.H, "core_tap_errors", lambda t: [])
    emitted = {"clk_t1":[20.,30.],"clk_t2":[15.,25.],"clk_c0":[10.,20.]}
    expected = {"clk_t1":[24.,30.],"clk_t2":[4.,25.],"clk_c0":[11.,20.]}
    rep = S.restore_clock(t, legal, emitted, expected)
    assert rep["restored_clock_records"] == ["clk_c0"]
    assert rep["retained_native_clock_records"] == ["clk_t1","clk_t2"]
    assert t["clock"]["taps"][0]["xy"] == [11.,20.]
    assert t["clock"]["added_taps"] == legal["clock"]["added_taps"]


def test_collector_and_captured_native_reset_have_independent_identities():
    import copy
    import bound_reset_contract as BRC
    source = {"schema":BRC.SCHEMA, "plan_type":"leaf", "bound_rtl_sha256":"1"*64,
              "tree":{"root":[20,10], "relays":[{"q":"rst_rl_0","xy":[2,5]}]}}
    source["tree_sha256"] = BRC.digest(source["tree"])
    collector = {"root":[2,1], "relays":[{"q":"rst_rl_0","xy":[4,3]}]}
    t = {"clock":{"landing_contract":{"collector_tree":collector}}}
    BRC.pin_native_tree(t, "leaf", source)
    c = t["clock"]["landing_contract"]
    assert c["collector_tree"] == collector
    assert BRC.pinned_native_tree(c, source, "leaf") == source["tree"]
    assert BRC.pinned_native_tree({"collector_tree":collector}, None, "leaf") == collector
    with pytest.raises(ValueError, match="needs a captured RTL"):
        BRC.pinned_native_tree(c, None, "leaf")
    for mutation in ("rtl","coordinate"):
        bad = copy.deepcopy(source)
        if mutation == "rtl":
            bad["bound_rtl_sha256"] = "2"*64
        else:
            bad["tree"]["relays"][0]["xy"] = [1,8]
            bad["tree_sha256"] = BRC.digest(bad["tree"])
        with pytest.raises(ValueError, match="differs from captured"):
            BRC.pinned_native_tree(c, bad, "leaf")

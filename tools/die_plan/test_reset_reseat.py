"""tests for reset_reseat.py (HEAD-RSTREC-R1, class C-RST-RELAY-REACH)"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reset_reseat as RR  # noqa: E402

HDR = "sink\tpin\tsink_x\tsink_y\tsrc\tsrc_master\tsrc_x\tsrc_y\tdirect_um\tvia_um\tnbuf\tlast_net_fanout\tlast_driver\n"
LEAF = "u_rg1.u_lfan.g_leaf\\[10\\].leaf_r$_DFF_PN0_"
ROOT = "u_rg1.u_ltree.g_root\\[0\\].root_r$_DFF_PN0_"
N3 = "u_rg1.u_lfan.g_l3.g_n3\\[0\\].n3_r$_DFF_PN0_"
N2 = "u_rg1.u_lfan.g_l2.g_n2\\[0\\].n2_r$_DFF_PN0_"
DIE = "DIE\t0\t0\t1000\t1400\n"
COPIES = [(500.0, 600.0), (450.0, 700.0), (300.0, 800.0)]


def row(sink, sxy, src, qxy, via=None):
    d = abs(sxy[0] - qxy[0]) + abs(sxy[1] - qxy[1])
    return (f"{sink}\tRESETN\t{sxy[0]}\t{sxy[1]}\t{src}\tDFFASRHQNx1_ASAP7_75t_R\t{qxy[0]}\t{qxy[1]}\t{d:.1f}\t"
            f"{(via if via is not None else d):.1f}\t0\t1\t{src}\n")


def write(tmp, rows, macros="", loads=""):
    p = tmp / "c.tsv"
    p.write_text(HDR + "".join(rows))
    (tmp / "c.tsv.macros").write_text("inst\tx0\ty0\tx1\ty1\n" + macros + DIE)
    (tmp / "c.tsv.loads").write_text("src\tload\tpin\tkind\tx\ty\n" + loads)
    return p


def lep_w(tmp, macros="", loads=""):
    """W13s hd_lep0N_w in miniature: an uncopied lfan leaf at the W edge drives ltree root tap copies spread east (the
    -245.84 ps leg); its driver n3 sits in the middle; each root copy drives one consumer (so the copies stay put)"""
    rows = [row(LEAF, (30.0, 700.0), N3, (300.0, 700.0))]
    rows += [row(f"{ROOT}_rtap_clk_t{i}", xy, LEAF, (30.0, 700.0)) for i, xy in enumerate(COPIES)]
    rows += [row(f"u_rg1.u_x.c{i}$_DFF_PN0_", xy, f"{ROOT}_rtap_clk_t{i}", xy) for i, xy in enumerate(COPIES)]
    return write(tmp, rows, macros, loads)


def run(p, **kw):
    return RR.solve(RR.read_census(p), 405.0, macros=RR.read_macros(p), loads=RR.read_loads(p), **kw)


def test_key_of_drops_escapes_cell_and_copy_suffix():
    assert RR.key_of("u_core.u.g_group\\[32\\].group_r$_DFF_PN0_") == "u_core.u.g_group[32].group_r"
    assert RR.key_of("u_rg1.u_ltree.g_local\\[0\\].local_r") == "u_rg1.u_ltree.g_local[0].local_r"
    assert RR.key_of(ROOT + "_rtap_clk_t52") == "u_rg1.u_ltree.g_root[0].root_r"
    assert RR.key_of(ROOT + "_rtap_clk_t156_rtap_clk_t122") == "u_rg1.u_ltree.g_root[0].root_r"


def test_minimax_is_the_rotated_bbox_centre():
    assert RR.minimax([(0.0, 0.0), (100.0, 0.0), (0.0, 100.0), (100.0, 100.0)]) == ((50.0, 50.0), 100.0)
    assert RR.minimax([(10.0, 20.0)]) == ((10.0, 20.0), 0.0)


def test_leaf_pulled_to_its_copies_and_driver(tmp_path):
    cur, seat, rep, conv = run(lep_w(tmp_path))
    assert conv and LEAF in seat
    leaf = {r["key"]: r for r in rep}["u_rg1.u_lfan.g_leaf[10].leaf_r"]
    assert leaf["max_hop_before"] > 500 and leaf["max_hop_after"] <= 200.0 + 1e-6
    assert RR.hop_um(cur[LEAF], (300.0, 700.0)) <= 200.0 + 1e-6      # the driver counts
    assert not any("_rtap_" in c or ".u_x." in c for c in seat)
    assert all(cur[f"{ROOT}_rtap_clk_t{i}"] == xy for i, xy in enumerate(COPIES))   # copies whose sinks stay, stay


def test_macro_avoidance_keeps_seat_out_and_in_die(tmp_path):
    p = lep_w(tmp_path, macros="u_bank\t370\t670\t410\t710\n")
    cur, _s, _r, _c = run(p)
    x, y = cur[LEAF]
    assert not (365 < x < 415 and 665 < y < 715)
    assert 0 <= x <= 1000 and 0 <= y <= 1400
    cur0, _s, _r, _c = RR.solve(RR.read_census(p), 405.0, macros=((), None), loads=RR.read_loads(p))
    assert 365 < cur0[LEAF][0] < 415 and 665 < cur0[LEAF][1] < 715   # control: without macros it is inside


def test_fixed_non_async_loads_bound_the_seat(tmp_path):
    p = lep_w(tmp_path, loads=f"{LEAF}\tu_pair\tRST\tmacro\t0\t1300\n")
    with_l, _s, _r, _c = run(p)
    wo, _s, _r, _c = RR.solve(RR.read_census(p), 405.0, macros=RR.read_macros(p), loads=None)
    assert with_l[LEAF][1] > wo[LEAF][1]
    p2 = lep_w(tmp_path, loads=f"{LEAF}\tX\tRESETN\tasync\t0\t1300\n")   # async rows are census sinks, not fixed points
    a2, _s, _r, _c = run(p2)
    assert a2[LEAF] == wo[LEAF]


def test_copy_follows_its_seated_sink_and_its_driver_is_seated(tmp_path):
    """Fable B1 (hd_lep0N rfan): n2 -> n3 tap copy -> leaf -> far consumer; the leaf is seated, the n3 copy follows it
    (tap_reset_split puts it at its sinks' centroid), so n2 must be seated too or n2 -> copy grows unseen"""
    LF = "u_core.u.g_rfan.u_rfan.g_leaf\\[46\\].leaf_r$_DFF_PN0_"
    N3C = "u_core.u.g_rfan.u_rfan.g_l3.g_n3\\[3\\].n3_r$_DFF_PN0__rtap_clk_t104"
    N2R = "u_core.u.g_rfan.u_rfan.g_l2.g_n2\\[0\\].n2_r$_DFF_PN0_"
    OTH = "u_core.u.g_rfan.u_rfan.g_l3.g_n3\\[4\\].n3_r$_DFF_PN0_"
    rows = [row(N3C, (230.0, 570.0), N2R, (150.0, 636.0)), row(OTH, (100.0, 700.0), N2R, (150.0, 636.0)),
            row(LF, (232.0, 569.0), N3C, (230.0, 570.0)), row("u_rg3.g_txr.q$_DFF_PN0_", (950.0, 578.0), LF, (232.0, 569.0))]
    p = write(tmp_path, rows)
    cur, seat, _rep, conv = run(p)
    assert conv and LF in seat and N2R in seat and N3C not in seat
    assert cur[N3C] == cur[LF]
    st = RR.leg_stats(RR.read_census(p), cur)
    assert st["over_before"] == 1 and st["over_after"] == 0


def test_tree_and_deny_filters(tmp_path):
    p = lep_w(tmp_path)
    assert not run(p, deny_re=r"u_lfan")[1]
    assert not run(p, tree_re=r"u_ltree")[1]


def test_no_regress_drops_in_reach_registers_that_do_not_improve(tmp_path):
    rows = [row(N3, (300.0, 700.0), N2, (300.0, 650.0)), row(LEAF, (30.0, 700.0), N3, (300.0, 700.0))]
    rows += [row(f"{ROOT}_rtap_clk_t{i}", xy, LEAF, (30.0, 700.0)) for i, xy in enumerate(COPIES)]
    p = write(tmp_path, rows)
    _c, seat, rep, _v = run(p, neighbours_too=True)
    assert LEAF in seat
    for r in rep:
        assert r["max_hop_after"] < r["max_hop_before"] - 0.5 or r["max_hop_before"] > 405


def test_leg_stats_and_eval_in_another_frame(tmp_path):
    p = lep_w(tmp_path)
    cur, seat, _r, _c = run(p)
    st = RR.leg_stats(RR.read_census(p), cur)
    assert st["over_before"] == 2 and st["over_after"] == 0 and st["max_after"] < st["max_before"]
    rs = {RR.key_of(c): list(cur[c]) for c in seat}
    q = tmp_path / "other"
    q.mkdir()
    rows2 = RR.read_census(lep_w(q))
    assert RR.leg_stats(rows2, RR.evaluate(rows2, rs))["over_after"] == 0


def test_cli_solve_needs_tables_and_apply_round_trip(tmp_path):
    p = lep_w(tmp_path)
    plan = {"partition_types": {"hd_lep0N_w": {"relay_sites": {"keep.q": [1, 2]}, "clock": {"taps": []}}}}
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(plan))
    fr = tmp_path / "frag.json"
    assert RR.main(["solve", str(pp), "hd_lep0N_w", str(p), "--out", str(fr), "--clock", "tap_reset_split_repair=true"]) == 0
    f = json.loads(fr.read_text())
    assert f["provenance"]["census_sha"] and f["provenance"]["converged"] is True and f["provenance"]["plan_sha"]
    out = tmp_path / "new.json"
    assert RR.main(["apply", str(pp), str(fr), "--out", str(out)]) == 0
    t = json.loads(out.read_text())["partition_types"]["hd_lep0N_w"]
    assert t["relay_sites"]["keep.q"] == [1, 2] and "u_rg1.u_lfan.g_leaf[10].leaf_r" in t["relay_sites"]
    assert t["clock"]["tap_reset_split_repair"] is True and t["clock"]["taps"] == []
    (tmp_path / "c.tsv.loads").unlink()
    with pytest.raises(SystemExit):
        RR.main(["solve", str(pp), "hd_lep0N_w", str(p), "--out", str(fr)])


def test_apply_refuses_a_changed_replaced_seat_and_denied_keys():
    plan = {"partition_types": {"T": {"relay_sites": {"a.q": [9, 9]}}}}
    with pytest.raises(SystemExit):
        RR.apply_frag(plan, {"type": "T", "relay_sites": {"a.q": [1, 1]}, "replaced": {"a.q": [5, 5]}, "clock": {}})
    with pytest.raises(SystemExit):
        RR.apply_frag({"partition_types": {"T": {}}}, {"type": "T", "relay_sites": {"u_rst_in.q": [1, 1]}, "replaced": {}})

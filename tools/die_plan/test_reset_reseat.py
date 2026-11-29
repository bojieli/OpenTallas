"""tests for reset_reseat.py (HEAD-RSTREC-R1, class C-RST-RELAY-REACH)"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reset_reseat as RR  # noqa: E402

HDR = "sink\tpin\tsink_x\tsink_y\tsrc\tsrc_master\tsrc_x\tsrc_y\tdirect_um\tvia_um\tnbuf\tlast_net_fanout\tlast_driver\n"


def row(sink, sxy, src, qxy, via=None):
    d = abs(sxy[0] - qxy[0]) + abs(sxy[1] - qxy[1])
    return (f"{sink}\tRESETN\t{sxy[0]}\t{sxy[1]}\t{src}\tDFFASRHQNx1_ASAP7_75t_R\t{qxy[0]}\t{qxy[1]}\t{d:.1f}\t"
            f"{(via if via is not None else d):.1f}\t0\t1\t{src}\n")


LEAF = "u_rg1.u_lfan.g_leaf\\[10\\].leaf_r$_DFF_PN0_"
ROOT = "u_rg1.u_ltree.g_root\\[0\\].root_r$_DFF_PN0_"
N3 = "u_rg1.u_lfan.g_l3.g_n3\\[0\\].n3_r$_DFF_PN0_"


def lep_w_census(tmp, with_loads=True):
    """the W13s hd_lep0N_w form in miniature: an uncopied lfan leaf at the west edge drives ltree root tap copies spread
    east (the -245.84 ps leg), its own driver n3 sits in the middle"""
    copies = [(500.0, 600.0), (450.0, 700.0), (300.0, 800.0)]
    rows = [row(LEAF, (30.0, 700.0), N3, (300.0, 700.0))]
    rows += [row(f"{ROOT}_rtap_clk_t{i}", xy, LEAF, (30.0, 700.0)) for i, xy in enumerate(copies)]
    rows += [row(f"u_rg1.u_x.c{i}$_DFF_PN0_", (xy[0] + 5, xy[1]), f"{ROOT}_rtap_clk_t{i}", xy) for i, xy in enumerate(copies)]
    p = tmp / "c.tsv"
    p.write_text(HDR + "".join(rows))
    (tmp / "c.tsv.macros").write_text("inst\tx0\ty0\tx1\ty1\nu_bank\t370\t670\t410\t710\nDIE\t0\t0\t1000\t1400\n")
    if with_loads:
        (tmp / "c.tsv.loads").write_text("src\tload\tpin\tkind\tx\ty\n" + f"{N3}\t{LEAF}\tRESETN\tasync\t30\t700\n")
    return p


def test_key_of_drops_escapes_and_cell_suffix():
    assert RR.key_of("u_core.u.g_group\\[32\\].group_r$_DFF_PN0_") == "u_core.u.g_group[32].group_r"
    assert RR.key_of("u_rg1.u_ltree.g_local\\[0\\].local_r") == "u_rg1.u_ltree.g_local[0].local_r"


def test_minimax_is_the_rotated_bbox_centre():
    xy, r = RR.minimax([(0.0, 0.0), (100.0, 0.0), (0.0, 100.0), (100.0, 100.0)])
    assert xy == (50.0, 50.0) and r == 100.0
    xy, r = RR.minimax([(10.0, 20.0)])
    assert xy == (10.0, 20.0) and r == 0.0


def test_solve_pulls_the_uncopied_leaf_to_its_copies(tmp_path):
    p = lep_w_census(tmp_path)
    rows = RR.read_census([p])
    seats, rep = RR.solve(rows, 405.0, macros=RR.read_macros([p]), loads=RR.read_loads([p]))
    by = {r["key"]: r for r in rep}
    leaf = by["u_rg1.u_lfan.g_leaf[10].leaf_r"]
    assert leaf["max_hop_before"] > 500 and leaf["max_hop_after"] < 300
    # tap copies and consumers are never seated
    assert not any("_rtap_" in c or ".u_x." in c for c in seats)
    # the seat is out of the macro box (+2 um)
    x, y = seats[LEAF]
    assert not (368 < x < 412 and 668 < y < 712)


def test_denied_and_non_tree_keys_are_never_written(tmp_path):
    p = lep_w_census(tmp_path)
    rows = RR.read_census([p])
    seats, _ = RR.solve(rows, 405.0, deny_re=r"u_lfan")
    assert all("u_lfan" not in c for c in seats)


def test_fixed_non_async_loads_bound_the_seat(tmp_path):
    """a reset register that also drives a macro / sync pin keeps that leg in its seat (mutant: loads ignored)"""
    p = lep_w_census(tmp_path, with_loads=False)
    (tmp_path / "c.tsv.loads").write_text("src\tload\tpin\tkind\tx\ty\n" + f"{LEAF}\tu_pair\tRST\tmacro\t0\t1300\n")
    rows = RR.read_census([p])
    s_with, _ = RR.solve(rows, 405.0, loads=RR.read_loads([p]))
    s_wo, _ = RR.solve(rows, 405.0, loads=None)
    assert s_with[LEAF] != s_wo[LEAF]
    assert s_with[LEAF][1] > s_wo[LEAF][1]


def test_report_and_apply_round_trip(tmp_path, capsys):
    p = lep_w_census(tmp_path)
    rep = RR.report(RR.read_census([p]), 405.0)
    assert rep[0]["src"] == "u_rg1.u_lfan.g_leaf[10].leaf_r" and rep[0]["legs"] == 2
    plan = {"partition_types": {"hd_lep0N_w": {"relay_sites": {"keep.q": [1, 2]}, "clock": {"taps": []}}}}
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(plan))
    fr = tmp_path / "frag.json"
    assert RR.main(["solve", str(pp), "hd_lep0N_w", str(p), "--out", str(fr), "--clock", "tap_reset_split_repair=true"]) == 0
    out = tmp_path / "new.json"
    assert RR.main(["apply", str(pp), str(fr), "--out", str(out)]) == 0
    t = json.loads(out.read_text())["partition_types"]["hd_lep0N_w"]
    assert t["relay_sites"]["keep.q"] == [1, 2]
    assert "u_rg1.u_lfan.g_leaf[10].leaf_r" in t["relay_sites"]
    assert t["clock"]["tap_reset_split_repair"] is True and t["clock"]["taps"] == []


def test_leg_stats_count_every_census_leg(tmp_path):
    p = lep_w_census(tmp_path)
    rows = RR.read_census([p])
    seats, _ = RR.solve(rows, 405.0, macros=RR.read_macros([p]), loads=RR.read_loads([p]), neighbours_too=False)
    st = RR.leg_stats(rows, seats, 405.0)
    assert st["legs"] == len(rows) and st["over_before"] == 2 and st["over_after"] == 0
    assert st["max_after"] < st["max_before"]

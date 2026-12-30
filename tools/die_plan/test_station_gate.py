"""RD-GATE 12-27: station gates, with planted red controls."""
import copy
import station_gate_rules as R
import station_plan_gate as S


def plan(bits=1104, regs=((100.0, 100.0), (400.0, 100.0)), **extra):
    t = dict(outline_um=[600.0, 600.0], buses=[dict(name="b", width=bits, dir="in", face="W")],
             internal_stations=[dict(conn="bus:b", regs_um=[list(r) for r in regs], from_um=[0.0, 100.0], to_um=[600.0, 100.0])])
    t.update(extra)
    return dict(partition_types={"t": t}, budgets={"rank_line_types": {"^t$": {"min_bits": 128, "span_um": 180, "inserted": True}}})


def rules(r):
    return {f["rule"] for f in r["fails"]}


def test_line_seated_passes():
    assert S.check_type(plan(), "t")["verdict"] == "PASS"


def test_plant_point_pile_is_red():
    p = plan(); del p["budgets"]["rank_line_types"]
    assert {"POINT", "DENSE"} <= rules(S.check_type(p, "t"))


def test_plant_overlapping_stations_is_red():
    p = plan(bits=552, regs=((100.0, 100.0), (100.5, 100.0), (101.0, 100.0), (101.5, 100.0)))
    assert "OVERLAP" in rules(S.check_type(p, "t"))


def test_plant_station_in_macro_is_red():
    p = plan(); p["partition_types"]["t"]["hard_cores"] = [dict(origin_um=[380.0, 0.0], outline_um=[40.0, 600.0])]
    assert "FIT-LINE" in rules(S.check_type(p, "t"))


def test_db_pile_and_spread():
    pile = {"a": [(i % 40 * 0.3, i // 40 * 0.27) for i in range(1024)]}
    line = {"a": [(0.0, i * 0.17) for i in range(1024)]}
    assert rules(R.decide(R.rank_rows(pile), {}, {}, 1000)) == {"PILE"}
    assert R.decide(R.rank_rows(line), {}, {}, 1000, baseline={})["verdict"] == "PASS"


def test_db_wire_and_ffarea_plants():
    cap = R.BIN * R.BIN * R.CAP_H
    dem = {(i, 0): (cap * 1.2, 0.0) for i in range(200)}
    ff = {(i, 0): 60 for i in range(200)}
    assert rules(R.decide([], dem, ff, 1000)) == {"WIRE", "FFAREA"}
    assert R.decide([], copy.copy({}), {}, 1000)["verdict"] == "PASS"


def test_strip_size():
    assert R.strip_size(512) == (49.68, 7.02) and R.strip_size(1104)[0] == 3 * 49.68


def test_wire_prepends_blocking_hook_once(tmp_path):
    import pytest
    import station_gate_wire as W
    (tmp_path / "pre_cts.tcl").write_text("puts x\n")
    W.wire(tmp_path, "t")
    text = (tmp_path / "pre_cts.tcl").read_text()
    assert text.index("error \"STATION_DB_GATE stops") < text.index("puts x") and (tmp_path / "station_gate_db.py").is_file()
    with pytest.raises(SystemExit):
        W.wire(tmp_path, "t")


def test_ft_exact_sites_are_stages_1_up():
    sites = [[[200.0, 10.0 + 0.27 * i] for i in range(256)], [[400.0, 10.0 + 0.27 * i] for i in range(256)]]
    t = dict(outline_um=[600.0, 600.0], ft_slots=[dict(name="f", width=256, stations=3, regs_um=[[10.0, 40.0], [200.0, 40.0], [400.0, 40.0]],
                                                        bit_sites_um=sites, in_face="W", in_window_um=[0.0, 80.0])])
    r = S.check_type(dict(partition_types={"t": t}), "t")
    assert "POINT" not in rules(r) and r["verdict"] == "PASS"


def die_plan(piled, bits=1104):
    p = plan(bits=bits)
    p["die"] = {"name": "s81"}
    if piled:
        del p["budgets"]["rank_line_types"]
    return p


def base_of(p):
    return {"plan": {"s81/t": R.metrics(S.check_type(p, "t", baseline={}))}}


def test_ratchet_control_regression_stops():
    good = base_of(die_plan(False))
    assert good["plan"]["s81/t"] == {}
    r = S.check_type(die_plan(True), "t", baseline=good)          # passed at release, fails now
    assert r["verdict"] == "FAIL" and "worse than released" in r["ratchet"]
    bad = base_of(die_plan(True, bits=300))                       # failed at release, more bits piled now
    r = S.check_type(die_plan(True), "t", baseline=bad)
    assert r["verdict"] == "FAIL"


def test_ratchet_unchanged_better_or_unknown_warns():
    base = base_of(die_plan(True))
    assert S.check_type(die_plan(True), "t", baseline=base)["verdict"] == "WARN"
    assert S.check_type(die_plan(True, bits=300), "t", baseline=base)["verdict"] == "WARN"
    assert S.check_type(die_plan(True), "t", baseline={})["verdict"] == "WARN"


def test_db_ratchet_planted_pile_stops():
    pile = {"a": [(i % 40 * 0.3, i // 40 * 0.27) for i in range(1024)]}
    r = R.decide(R.rank_rows(pile), {}, {}, 1000, "t", "s81", baseline={"db": {"s81/t": {}}})
    assert r["verdict"] == "FAIL"
    r = R.decide(R.rank_rows(pile), {}, {}, 1000, "t", "s81", baseline={"db": {"s81/t": {"pile": 1}}})
    assert r["verdict"] == "WARN"


def test_point_on_the_edge_is_inside_and_outside_is_red():
    edge = plan(bits=4, regs=((0.0, 0.0), (600.0, 600.0)))
    del edge["budgets"]["rank_line_types"]
    assert "FIT" not in rules(S.check_type(edge, "t"))
    out = plan(bits=4, regs=((100.0, 100.0), (610.0, 100.0)))
    del out["budgets"]["rank_line_types"]
    assert "FIT" in rules(S.check_type(out, "t"))


def test_core_row_seated_by_soft_banks_is_not_a_point_pile():
    import station_plan_gate as G
    row = dict(conn="core:u_lf.u_vn.u_a.hw_d|core:u_lf.u_vp.g_ln[2].u_l", bits=256, regs_um=[[50.0, 50.0]])
    sites = [[20.0 + 1.5 * (i % 32), 20.0 + 1.62 * (i // 32)] for i in range(257)]
    bank = dict(id="g_u_lf4_u_vp_g_ln_2_u_cst_ho_gd_s_0_u", bit_sites_um=sites)
    plan = lambda banks: dict(partition_types=dict(x=dict(outline_um=[200.0, 200.0], internal_stations=[row],
                                                           clock=dict(soft_reg_banks=banks))))
    rules = lambda p: {f["rule"] for f in G.check_type(p, "x")["fails"]}
    assert not rules(plan([bank]))
    assert "POINT" in rules(plan([]))                                                    # control: no bank
    assert "POINT" in rules(plan([dict(bank, id=bank["id"].replace("g_ln_2", "g_ln_3"))]))  # control: another lane's bank
    piled = dict(bank, bit_sites_um=[[20.0, 20.0]] * 257)
    assert "BANK-DENSE" in rules(plan([piled]))                                          # bank sites are judged
    clean = {"plan": {"/x": {}}}                                                          # a type that passed at release
    assert G.check_type(plan([piled]), "x", clean)["verdict"] == "WARN"                  # listed, never a ratchet stop
    assert G.check_type(plan([]), "x", clean)["verdict"] == "FAIL"                       # control: a row pile still stops


# ---- tree-built buses (station_trees): the gate judges what the kit builds ----
def bank(x, y, n=17):
    return [[x + (i % 4) * 1.404, y + (i // 4) * 0.27] for i in range(n)]


def tree_plan(n0=None, n1=None, bits=16):
    n0 = n0 or dict(site_um=[200.0, 100.0])
    n1 = n1 or dict(site_um=[400.0, 100.0])
    t = plan(bits=bits)["partition_types"]["t"]
    t["station_trees"] = [dict(bus="b", nodes=[dict(id="n0", parent=None, **n0), dict(id="n1", parent="n0", **n1)],
                               readers=[dict(node="n1", core="A")])]
    return dict(partition_types={"t": t}, budgets={})


def test_tree_bus_is_judged_from_its_nodes():
    p = tree_plan(bits=1104)
    r = S.check_type(p, "t", baseline={})
    assert "TREE-POINT" not in {f["rule"] for f in r["fails"]}      # rows fail the same way here: tree rules listed apart
    assert {"POINT"} <= rules(dict(fails=r["tree"]["fails"]))


def test_tree_view_only_stricter_than_rows():
    p = plan(bits=1104)                                             # rows seated on rank lines: PASS
    assert S.check_type(p, "t")["verdict"] == "PASS"
    p["partition_types"]["t"]["station_trees"] = tree_plan(bits=1104)["partition_types"]["t"]["station_trees"]
    r = S.check_type(p, "t", baseline={"plan": {"/t": {}}})
    assert r["verdict"] == "FAIL" and "TREE-POINT" in rules(r)
    q = plan(bits=1104); del q["budgets"]["rank_line_types"]        # rows red, tree nodes off the list: rows still judged
    q["partition_types"]["t"]["station_trees"] = [dict(bus="b", nodes=[dict(id="n0", parent=None)], readers=[dict(node="n0")])]
    assert "POINT" in rules(S.check_type(q, "t", baseline={"plan": {"/t": {}}}))


def test_tree_nodes_apart_pass_and_piled_node_is_red():
    assert S.check_type(tree_plan(bits=40), "t", baseline={})["verdict"] == "PASS"
    piled = tree_plan(n1=dict(site_um=[201.0, 100.0]), bits=40)     # red control: n1 on top of n0
    r = S.check_type(piled, "t", baseline={})                       # no baseline: still FAIL
    assert r["verdict"] == "FAIL" and "TREE-PILE" in rules(r)


def test_exact_tree_banks_apart_pass_and_piled_bank_is_red():
    cell = [1.404, 0.27]
    good = tree_plan(dict(bit_sites_um=bank(200, 99), bit_site_cell_um=cell),
                     dict(bit_sites_um=bank(400, 99), bit_site_cell_um=cell))
    assert S.check_type(good, "t", baseline={})["verdict"] == "PASS"
    beside = tree_plan(dict(bit_sites_um=bank(200, 99), bit_site_cell_um=cell),
                       dict(bit_sites_um=bank(205.616, 99), bit_site_cell_um=cell))      # abutting: legal
    assert "TREE-PILE" not in rules(S.check_type(beside, "t", baseline={}))
    bad = tree_plan(dict(bit_sites_um=bank(200, 99), bit_site_cell_um=cell),
                    dict(bit_sites_um=bank(201, 99), bit_site_cell_um=cell))
    r = S.check_type(bad, "t", baseline={})
    assert r["verdict"] == "FAIL" and "TREE-PILE" in rules(r)

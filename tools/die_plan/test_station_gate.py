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
    assert S.check_type(p, "t")["verdict"] == "FAIL"


def test_routed_type_warns(monkeypatch):
    p = plan(); del p["budgets"]["rank_line_types"]
    monkeypatch.setattr(R, "routed_types", lambda path=None: {"t"})
    assert S.check_type(p, "t")["verdict"] == "WARN"


def test_db_pile_and_spread():
    pile = {"a": [(i % 40 * 0.3, i // 40 * 0.27) for i in range(1024)]}
    line = {"a": [(0.0, i * 0.17) for i in range(1024)]}
    assert rules(R.decide(R.rank_rows(pile), {}, {}, 1000)) == {"PILE"}
    assert R.decide(R.rank_rows(line), {}, {}, 1000)["verdict"] == "PASS"


def test_db_wire_and_ffarea_plants():
    cap = R.BIN * R.BIN * R.CAP_H
    dem = {(i, 0): (cap * 1.2, 0.0) for i in range(200)}
    ff = {(i, 0): 60 for i in range(200)}
    assert rules(R.decide([], dem, ff, 1000)) == {"WIRE", "FFAREA"}
    assert R.decide([], copy.copy({}), {}, 1000)["verdict"] == "PASS"


def test_routed_list_has_no_duplicates():
    names = [l.split()[0] for l in (__import__("pathlib").Path(R.__file__).with_name("station_gate_routed.txt")).read_text().splitlines()
             if l.strip() and not l.startswith("#")]
    assert len(names) == len(set(names)) == len(R.routed_types())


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


def test_released_plan_warns_new_row_stops(tmp_path):
    import hashlib
    p = tmp_path / "plan.json"; p.write_text("row1")
    lst = tmp_path / "rel.txt"; lst.write_text(hashlib.sha256(b"row1").hexdigest() + " s81 t291\n")
    assert R.released(p, lst)
    p.write_text("row2")
    assert not R.released(p, lst)
    assert 'OT_STATION_GATE) warn' in R.db_hook("t", warn=True) and 'OT_STATION_GATE) warn' not in R.db_hook("t")


def test_kv_die_warns_s81_new_row_stops(tmp_path):
    p = tmp_path / "plan.json"; p.write_text("new")
    lst = tmp_path / "rel.txt"; lst.write_text("")
    assert R.released(p, lst, die="qwen_kvsys") and not R.released(p, lst, die="s81")


def test_ft_exact_sites_are_stages_1_up():
    sites = [[[200.0, 10.0 + 0.27 * i] for i in range(256)], [[400.0, 10.0 + 0.27 * i] for i in range(256)]]
    t = dict(outline_um=[600.0, 600.0], ft_slots=[dict(name="f", width=256, stations=3, regs_um=[[10.0, 40.0], [200.0, 40.0], [400.0, 40.0]],
                                                        bit_sites_um=sites, in_face="W", in_window_um=[0.0, 80.0])])
    r = S.check_type(dict(partition_types={"t": t}), "t")
    assert "POINT" not in rules(r) and r["verdict"] == "PASS"

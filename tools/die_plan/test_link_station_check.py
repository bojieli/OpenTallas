import copy
import json

import pytest

import link_station_check as L


def tree(tmp_path, stations=None, conns=True, pins=True):
    d = tmp_path / "physical" / "die_plan" / "d"
    (d / "plan_of_record" / "pins").mkdir(parents=True)
    if pins:
        (d / "plan_of_record" / "pins" / "a.json").write_text(json.dumps({"pins": [{"name": "q[0]", "x": 100, "y": 50}, {"name": "q[1]", "x": 100, "y": 50}]}))
        (d / "plan_of_record" / "pins" / "b.json").write_text(json.dumps({"d[0]": [0, 50], "d[1]": [0, 50]}))
    if conns:
        (d / "core_conns.json").write_text(json.dumps({"T": {"a": {"q": ["core:b"]}, "b": {"d": ["core:a"]}}}))
    core = lambda i, f, x: dict(inst=i, module=i, pins_file="pins/%s.json" % f, origin_um=[x, 0], outline_um=[100, 100])
    plan = dict(die=dict(name="d"), partition_types=dict(T=dict(outline_um=[2000, 100], hard_cores=[core("a", "a", 0), core("b", "b", 1000)],
                internal_stations=stations or [])), partitions=[dict(name="t", type="T", origin_um=[0, 0])], ports=[])
    p = tmp_path / "work" / "p.json"
    p.parent.mkdir()
    p.write_text(json.dumps(plan))
    return plan, p


def run(p, tmp_path, *extra):
    return L.main([str(p), "--root", str(tmp_path), *extra])


def test_900um_link_without_station_fails(tmp_path, capsys):
    _, p = tree(tmp_path)
    assert run(p, tmp_path, "--json", str(tmp_path / "r.json")) == 1
    r = json.loads((tmp_path / "r.json").read_text())["rows"]["T|core-core"]
    assert (r["expected"], r["present"], r["missing"], r["worst_um"]) == (2, 0, 2, 900)
    assert "NOT COVERED" in capsys.readouterr().out


def test_stations_present_pass_and_allow_file(tmp_path):
    st = [dict(conn="core:b", launch="core:a.q", capture="b", from_um=[100, 50], to_um=[1000, 50], regs_um=[[400, 50], [700, 50]], bits=2)]
    _, p = tree(tmp_path, st)
    assert run(p, tmp_path) == 0
    plan = json.loads(p.read_text())
    plan["partition_types"]["T"]["internal_stations"][0]["regs_um"] = [[400, 50]]
    p.write_text(json.dumps(plan))
    assert run(p, tmp_path, "--write-allow", str(tmp_path / "allow.json")) == 1
    assert run(p, tmp_path, "--allow", str(tmp_path / "allow.json")) == 0


def test_stations_left_behind_by_a_core_move_are_stale(tmp_path):
    st = [dict(conn="core:b", launch="core:a.q", capture="b", regs_um=[[400, 50], [700, 50]], bits=2)]
    plan, p = tree(tmp_path, st)
    plan["partition_types"]["T"]["hard_cores"][1]["origin_um"] = [1200, 0]
    p.write_text(json.dumps(plan))
    assert run(p, tmp_path, "--json", str(tmp_path / "r.json")) == 1
    r = json.loads((tmp_path / "r.json").read_text())["rows"]["T|core-core"]
    assert r["stale_chains"] == 1 and r["missing"] == 1


def test_declared_depth_counts(tmp_path):
    plan, p = tree(tmp_path)
    plan["partition_types"]["T"]["relay_depth"] = [dict(inst="b", port="d", D=2, side="sink")]
    p.write_text(json.dumps(plan))
    assert run(p, tmp_path) == 0


def test_connectivity_file_not_found_is_refused(tmp_path, capsys):
    _, p = tree(tmp_path, conns=False)
    assert run(p, tmp_path) == 2 and "connectivity file not found" in capsys.readouterr().out
    assert run(p, tmp_path, "--conns", str(tmp_path / "nope.json")) == 2


def test_missing_pin_file_is_refused(tmp_path, capsys):
    _, p = tree(tmp_path, pins=False)
    assert run(p, tmp_path) == 2 and "pins/a.json" in capsys.readouterr().out


def test_type_without_connectivity_is_not_covered_and_coverage_loss_fails(tmp_path, capsys):
    plan, p = tree(tmp_path)
    plan["partition_types"]["U"] = copy.deepcopy(plan["partition_types"]["T"])
    p.write_text(json.dumps(plan))
    assert run(p, tmp_path, "--types", "^U$") == 0
    assert "without a connectivity entry" in capsys.readouterr().out
    (tmp_path / "allow.json").write_text(json.dumps(dict(covered=["U"])))
    assert run(p, tmp_path, "--types", "^U$", "--allow", str(tmp_path / "allow.json")) == 1


def test_destination_in_wrapper_contents_is_measured(tmp_path):
    plan, p = tree(tmp_path)
    t = plan["partition_types"]["T"]
    t["contents"] = [dict(inst="w", physical_parts=[dict(inst="qm", origin_um=[1900, 0], outline_um=[100, 100])])]
    (tmp_path / "physical" / "die_plan" / "d" / "core_conns.json").write_text(json.dumps({"T": {"a": {"q": ["core:qm"]}}}))
    p.write_text(json.dumps(plan))
    assert run(p, tmp_path, "--json", str(tmp_path / "r.json")) == 1
    assert json.loads((tmp_path / "r.json").read_text())["rows"]["T|core-leaf"]["expected"] == 4


def test_rtl_instance_prefix_and_port_list_in_station_conn(tmp_path):
    st = [dict(conn="core:u_a.q,qv|core:u_b.d", regs_um=[[400, 50], [700, 50]], bits=2)]
    _, p = tree(tmp_path, st)
    assert run(p, tmp_path) == 0


def test_empty_entry_does_not_hide_the_real_one(tmp_path, capsys):
    _, p = tree(tmp_path)
    d = tmp_path / "physical" / "die_plan" / "d"
    (d / "plan_of_record" / "core_conns.json").write_text(json.dumps({"T": {"a": {}, "b": {}}}))
    assert run(p, tmp_path) == 1                               # the die-level file's links are still checked
    (d / "core_conns.json").write_text(json.dumps({"T": {"a": {}}}))
    assert run(p, tmp_path) == 0 and "without a connectivity entry" in capsys.readouterr().out

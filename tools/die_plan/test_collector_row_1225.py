"""COLLECTOR-ROW 12-25: the plan's and the landing table's row of a type are the same; the bind's release record travels into the kit."""
import argparse
import copy
import json
import sys
from pathlib import Path

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B
import bind_release as R
import bound_r8_straps as BRS
import collector_row as C


def tree():
    return dict(root=[1623.264, 8.608], depth=11, own_depth=11, n_tree=1, tap_depth={"0": 1, "1": 2}, taps=["clk", "clk_t1", "clk_t2"], max_hop_um=275.0,
                outs=[[13.472, 1218.208]], type="g", core_resets=[{"inst": "u_g.u_l5", "pin": "rst_n", "xy": [1265.76, 200.904], "tap": 2}],
                relays=[{"name": "u_rrl_0", "xy": [1509.216, 8.672], "d": "rst_root_n", "q": "rst_rl_0", "depth": 1, "tap": 0, "kind": "pad"},
                        {"name": "u_rrl_1", "xy": [1300.0, 8.6], "d": "rst_rl_0", "q": "rst_n_t1", "depth": 2, "tap": 1, "kind": "tap"},
                        {"name": "u_rrl_2", "xy": [1300.0, 99.0], "d": "rst_rl_0", "q": "rst_rl_2", "depth": 2, "kind": "wire"}])


def pair():
    band = {"flt_i0": {"area_reserve_um2": 713.94, "band_use": 0.1236, "rect_um": [1, 2, 3, 4]}}
    src = [{"name": "flt_i0", "node": "rst_n_t1", "tap": 1, "xy_um": [2885.76, 13.33], "band": band["flt_i0"]}]
    ch = [{"index": 0, "part": "s_2N_L0", "node": "rst_n_t1", "xy_um": [13.472, 1218.208]}]
    c = dict(collector_tree=tree(), collector_local_sources=src, collector_children=ch, collector_root_node="rst_root_n", bands=band, base_type="g", pins=[])
    r = dict(tree=tree(), local_sources=src, children=ch, collector_root_node="rst_root_n", bands=band, base_type="g__t1", mask={})
    return json.loads(json.dumps(c)), json.loads(json.dumps(r))      # no part shared between the band and the source


def test_the_same_row_passes_with_other_counters_and_rounding():
    c, r = pair()
    r["tree"].update(tap_depth={}, n_tree=9, own_depth=3, resited_crossing=4)
    r["tree"]["relays"][0]["xy"] = [1509.2160004, 8.672]
    r["tree"]["relays"][2]["tap"] = None
    r["tree"]["relays"].reverse()
    r["tree"]["core_resets"][0]["note"] = None           # an empty field is a missing one, also inside a list
    assert C.differences(c, r) == []


EDITS = dict(
    root=lambda r: r["tree"].update(root=[1.0, 8.608]), depth=lambda r: r["tree"].update(depth=12), outs=lambda r: r["tree"].update(outs=[]),
    core_reset=lambda r: r["tree"]["core_resets"][0].update(tap=1), root_node=lambda r: r.update(collector_root_node="rst_rl_0"),
    relay_place=lambda r: r["tree"]["relays"][1].update(xy=[1300.0, 8.7]), relay_source=lambda r: r["tree"]["relays"][1].update(d="rst_root_n"),
    relay_tap=lambda r: r["tree"]["relays"][1].update(tap=2), relay_less=lambda r: r["tree"]["relays"].pop(), relay_kind=lambda r: r["tree"]["relays"][2].update(kind="pad"),
    relay_twice=lambda r: r["tree"]["relays"].append(r["tree"]["relays"][0]), tap_beyond=lambda r: r["tree"]["relays"][1].update(tap=7),
    child=lambda r: r["children"][0].update(node="rst_n_t2"), child_less=lambda r: r["children"].clear(), source=lambda r: r["local_sources"][0].update(xy_um=[1, 2]),
    ring_area=lambda r: r["local_sources"][0]["band"].update(area_reserve_um2=700.0), ring_use=lambda r: r["bands"]["flt_i0"].update(band_use=0.4716))


@pytest.mark.parametrize("name", EDITS)
def test_every_difference_shows(name):
    c, r = pair()
    EDITS[name](r)
    assert len(C.differences(c, r)) == 1
    c, r = pair()                                        # and the other way round
    x = dict(tree=c["collector_tree"], children=c["collector_children"], local_sources=c["collector_local_sources"], bands=c["bands"], collector_root_node="rst_root_n")
    EDITS[name](x)
    assert C.differences({**c, "collector_root_node": x["collector_root_node"], "collector_tree": x["tree"], "collector_children": x["children"],
                          "collector_local_sources": x["local_sources"], "bands": x["bands"]}, r)


def test_a_tap_with_the_same_index_but_another_name_differs():
    c, r = pair()
    r["tree"]["taps"] = ["clk", "clk_t9", "clk_t2"]
    d = " ".join(C.differences(c, r))
    assert "tree field" in d and "relay" in d and "clk_t9" in d


def test_two_indices_that_name_no_tap_differ():
    c, r = pair()
    c["collector_tree"]["relays"][1]["tap"], r["tree"]["relays"][1]["tap"] = 7, 8
    assert "index 7" in " ".join(C.differences(c, r))


def plan_table(edit=None):
    c, r = pair()
    s = copy.deepcopy(c)
    if edit:
        EDITS[edit](r)
    raw = {"die": {"name": "s81"}, "partition_types": {"g__t1": {"split_of": "g", "clock": {"landing_contract": c}}, "same__t1": {"clock": {"landing_contract": s}},
                                                       "street": {}, "none": {"clock": {}}, "pins_only": {"clock": {"landing_contract": {"pins": []}}}}}
    return raw, {"collector": {"types": {"g__t1": r, "same__t1": pair()[1], "street": pair()[1]}}}


def test_check_counts_and_a_missing_row_is_a_finding():
    raw, tab = plan_table("depth")
    found, n = C.check(raw, tab)
    assert list(found) == ["g__t1"] and n == dict(same=1, differ=1, table_only=1, no_row=0)
    assert C.check(raw, tab, {"same__t1"})[0] == {}
    del tab["collector"]["types"]["same__t1"]
    assert C.check(raw, tab, {"same__t1"})[0] == {"same__t1": ["the table has no row"]}
    assert set(C.check(raw, {})[0]) == {"g__t1", "same__t1"}


def test_command_line(tmp_path, capsys):
    raw, tab = plan_table("depth")
    p, t = tmp_path / "p.json", tmp_path / "t.json"
    p.write_text(json.dumps(raw)); t.write_text(json.dumps(tab))
    assert C.main([str(p), str(t)]) == 1 and "plan 11.0, table 12.0" in capsys.readouterr().out
    assert C.main([str(p), str(t), "--types", "same__t*"]) == 0
    assert C.main([str(p), str(t), "--types", "g"]) == 1                 # the base name of a split type
    assert C.main([str(p), str(t), "--types", "typo"]) == 2


@pytest.fixture
def bind(tmp_path, monkeypatch):
    for v in ("OT_PLAN_GATE_PRE", "OT_BIND_TRIAL", "OT_TREE_PRECHECK", "OT_BIND_ONLY_TYPES", "OT_BIND_RELEASE_SHA"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setattr(B.E, "REPO", tmp_path)
    (tmp_path / "tools/die_plan").mkdir(parents=True)
    (tmp_path / "tools/die_plan/schema.py").write_text("x\n")

    def go(types, trial=False, die="s81", edit="ring_use", table=True):
        raw, tab = plan_table(edit)
        raw["die"]["name"] = die
        (tmp_path / "p.json").write_text(json.dumps(raw))
        (tmp_path / "ab.json").write_text(json.dumps({"base": str(tmp_path / "tree"), "clock_landing_table": "l.json"} if table is not None else {}))
        (tmp_path / "tree").mkdir(exist_ok=True)                  # the table lies in the as-built's base, not beside the as-built
        (tmp_path / "tree/l.json").write_text(json.dumps(tab) if table else "{")
        (tmp_path / "p.release.json").write_text(json.dumps({"schema_py": R.sha256(tmp_path / "tools/die_plan/schema.py")}))
        monkeypatch.setenv("OT_BIND_ONLY_TYPES", types)
        return B._bind_release(argparse.Namespace(plan=str(tmp_path / "p.json"), asbuilt=str(tmp_path / "ab.json"), out=str(tmp_path / "out"), trial=trial,
                                                  release_sha=R.sha256(tmp_path / "p.release.json")))
    go.rec = lambda: json.loads((tmp_path / "out" / R.RECORD).read_text())
    return go


def test_a_counting_bind_stops_on_its_own_type_only(bind, capsys):
    assert bind("g__t1") == 2 and "STOP COLLECTOR-ROW g__t1" in capsys.readouterr().out
    assert bind.rec()["verdict"] == "STOP"
    assert bind("same__t1") == 0 and bind.rec()["verdict"] == "RELEASED"
    assert bind("g__t1", edit=None) == 0


def test_a_variant_name_checks_the_row_of_its_plan_type(bind, capsys):
    """bind takes T__v1, a variant it makes itself; the plan and the table only know T"""
    assert bind("g__t1__v1") == 2 and "STOP COLLECTOR-ROW g__t1" in capsys.readouterr().out
    assert bind("same__t1__v2") == 0 and bind.rec()["verdict"] == "RELEASED"


def test_a_full_bind_a_trial_and_other_dies_are_told(bind, capsys):
    for kw in (dict(types=""), dict(types="g__t1", trial=True), dict(types="g__t1", die="qc")):
        assert bind(**kw) == 0
        assert "LIST COLLECTOR-ROW g__t1" in capsys.readouterr().out
        assert any("COLLECTOR-ROW g__t1" in x for x in bind.rec()["notes"])


def test_an_unreadable_table_stops_a_counting_s81_bind(bind, capsys):
    assert bind("g__t1", table=False) == 2 and "COLLECTOR-ROW not checked" in capsys.readouterr().out
    assert bind("g__t1", table=False, trial=True) == 0 and "LIST COLLECTOR-ROW not checked" in capsys.readouterr().out
    assert bind("g__t1", table=None) == 0                # a plan without a landing table


def test_the_record_goes_into_the_kit_and_an_old_one_goes(tmp_path):
    out, kr, kit = tmp_path / "out", tmp_path / "kr", tmp_path / "kit"
    out.mkdir(); kr.mkdir()
    (out / R.RECORD).write_text('{"verdict": "RELEASED"}')
    side = BRS.stage_kit_sidecars(out, kr, newer_than=9e12)               # also in a kit made while the bind still runs
    assert list(side["files"]) == [R.RECORD]
    j = kr / "kit_rtl.json"
    j.write_text(json.dumps({"bind_sidecars": side}))                    # the bind folder is not named: only the kit's own copy counts
    assert R.to_kit(j, kit) == kit / R.RECORD and json.loads((kit / R.RECORD).read_text())["verdict"] == "RELEASED"
    (kr / "bind_sidecars" / R.RECORD).write_text("{}")
    with pytest.raises(ValueError):
        R.to_kit(j, kit)
    j.write_text("{}")
    (kr / "bind_sidecars" / R.RECORD).unlink()
    assert R.to_kit(j, kit) is None and not (kit / R.RECORD).exists()


def test_a_bind_without_a_release_file_removes_the_record_of_an_earlier_one(tmp_path):
    (tmp_path / R.RECORD).write_text("{}")
    R.record(tmp_path, tmp_path / "p.json", None, [], [], False)
    assert not (tmp_path / R.RECORD).exists()


def test_the_kit_generator_calls_it():
    s = (Path(__file__).with_name("gen_phys.py")).read_text()
    assert 'bind_release.to_kit(Path(kit_rtl[tn]).with_name("kit_rtl.json"), kits[-1])' in s

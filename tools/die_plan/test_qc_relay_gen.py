import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qc_relay_gen as G  # noqa: E402


def tree():
    return {"meta": {}, "parent_of": {"c": "p", "p": "g", "d": "c", "e": "c"}, "node_stages": {"g": 1, "p": 2, "c": 3, "d": 4, "e": 4, "z": 9},
            "sites": {"g": [0, 0], "p": [100, 0], "c": [1000, 0], "d": [1100, 0], "e": [1100, 50], "z": [5000, 5000]},
            "taps": [{"port": "t1", "driver": "d", "xy": [1900, 0], "path": ["g", "p", "c", "d"]}, {"port": "t2", "driver": "d", "xy": [1100, 400], "path": ["g", "p", "c", "d"]}]}


def rows():
    return [dict(kind="tree", child="c", parent="p", a=[1000, 0], b=[100, 0], relays=[[700, 0], [400, 0]]),
            dict(kind="tap", child="d", parent=None, a=[1100, 0], b=[1900, 0], relays=[[1500, 0]])]


def test_tree_leg_is_spliced_between_parent_and_child_and_the_subtree_shifts():
    t, out, prob = G.generate(tree(), rows())
    assert prob == []
    assert t["parent_of"]["c"] == "rl_c_0" and t["parent_of"]["rl_c_0"] == "rl_c_1" and t["parent_of"]["rl_c_1"] == "p"
    assert [t["node_stages"][k] for k in ("rl_c_1", "rl_c_0")] == [3, 4]
    assert t["node_stages"]["c"] == 5 and t["node_stages"]["d"] == 6 and t["node_stages"]["e"] == 6 and t["node_stages"]["z"] == 9    # subtree +2, others untouched
    assert t["sites"]["rl_c_0"] == [700, 0] and t["sites"]["rl_c_1"] == [400, 0]
    assert [o["hop_um"] for o in out if o["kind"] == "tree"] == [300, 300]


def test_tap_leg_is_spliced_between_the_driver_and_the_tap_pin():
    t, out, prob = G.generate(tree(), rows())
    t1 = next(x for x in t["taps"] if x["port"] == "t1")
    assert t1["driver"] == "rl_d_0" and t1["path"][-1] == "rl_d_0" and t["parent_of"]["rl_d_0"] == "d"
    assert next(x for x in t["taps"] if x["port"] == "t2")["driver"] == "d"                      # the other tap of the driver is untouched
    assert t["meta"]["relay_gen"]["relays"] == 3 and t["meta"]["relay_gen"]["legs"] == 2


def test_same_bay_point_takes_consecutive_rows_and_overfull_is_a_problem():
    t = tree()
    r = [dict(kind="tree", child="c", parent="p", a=[1000, 0], b=[100, 0], relays=[[700, 0], [700, 0], [700, 0], [700, 0]])]
    t, out, prob = G.generate(t, r, reach=1000, max_per_bay=3)
    ys = sorted(t["sites"]["rl_c_%d" % k][1] for k in range(4))
    assert ys[:3] == [0, 0.27, 0.54] and [p[0] for p in prob] == ["OVERFULL"]


def test_rows_of_a_bay_already_used_by_tree_cells_are_skipped():
    t = tree()
    t["sites"]["z"] = [700.5, 0.27]                               # an existing cell in the second row of the bay at (700, 0)
    r = [dict(kind="tree", child="c", parent="p", a=[1000, 0], b=[100, 0], relays=[[700, 0], [700, 0], [400, 0]])]
    t, out, prob = G.generate(t, r, reach=1000)
    assert prob == [] and t["sites"]["rl_c_0"] == [700, 0] and t["sites"]["rl_c_1"] == [700, 0.54] and t["sites"]["rl_c_2"] == [400, 0]


def test_long_hop_stale_row_missing_child_and_rerun_are_problems_not_guesses():
    t, out, prob = G.generate(tree(), [dict(kind="tree", child="c", parent="p", a=[1000, 0], b=[100, 0], relays=[[600, 0]])])
    assert [p[0] for p in prob] == ["HOP", "HOP"][:len(prob)] and prob
    t, out, prob = G.generate(tree(), [dict(kind="tree", child="c", parent="WRONG", a=[1000, 0], b=[100, 0], relays=[[500, 0]])])
    assert prob[-1][0] == "PARENT" and "rl_c_0" not in t["sites"] and t["parent_of"]["c"] == "p"
    assert G.generate(tree(), [dict(kind="tree", child="nope", parent="p", a=[0, 0], b=[1, 1], relays=[[0, 0]])])[2][0][0] == "NO-CHILD"
    t, _, _ = G.generate(tree(), rows())
    assert G.generate(t, rows())[2][0][0] == "ALREADY"


def test_cli_writes_tree_and_report_and_exit_codes(tmp_path, capsys):
    (tmp_path / "t.json").write_text(json.dumps(tree()))
    (tmp_path / "e.json").write_text(json.dumps({"rows": rows()}))
    rc = G.main(["--tree", str(tmp_path / "t.json"), "--edges", str(tmp_path / "e.json"), "--out", str(tmp_path / "o.json"), "--report", str(tmp_path / "r.tsv")])
    assert rc == 0 and "QC-RELAY-GEN OK relays 3 legs 2" in capsys.readouterr().out
    assert json.loads((tmp_path / "o.json").read_text())["parent_of"]["c"] == "rl_c_0"
    assert (tmp_path / "r.tsv").read_text().splitlines()[0].split("\t")[0] == "cell"
    assert G.main(["--tree", str(tmp_path / "none.json"), "--edges", str(tmp_path / "e.json"), "--out", str(tmp_path / "x.json")]) == 2

"""tree_refresh: stored reset tree and its node names belong to the taps the row has now (S81 T28: 206 of 265 types did not)."""
import copy
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tree_refresh as R


def tree(taps, depth=3, wires=()):
    rel = [dict(q=f"w{i}", d="rst_root_n", depth=1, kind="wire", xy=list(p)) for i, p in enumerate(wires)]
    rel += [dict(q=f"rst_n_t{i}", d="w0" if wires else "rst_root_n", depth=depth, kind="tap", xy=list(p)) for i, p in enumerate(taps)]
    return dict(relays=rel, root=[10, 10], depth=depth, own_depth=depth, n_clock_taps=len(taps))


def row():
    return dict(outline_um=[1000, 1000], internal_stations=[dict(conn="bus:flt_o0", regs_um=[[100, 100], [890, 110]])], ft_slots=[dict(regs_um=[[110, 900]])],
                reset=dict(bank_taps=[dict(tap=0, sinks=["u_ist_flt_o0_0", "u_ist_flt_o0_1"]), dict(tap=1, sinks=["u_ft_ft0_o_0", "u_bout_x"])]),
                clock=dict(landing_contract=dict(collector_tree=tree([(100, 100), (900, 100)]), collector_root_node="rst_n_t1",
                                                 collector_children=[dict(part="c", node="rst_n_t1", tap=1, xy_um=[120, 880])],
                                                 collector_local_sources=[dict(name="s", tap=0, status_pins_xy_um=[[880, 100], [900, 120]])])))


NEW = [(500, 500), (100, 900), (100, 100), (900, 100)]           # one tap more, all renumbered
BUS = {"x": (880, 130)}.get


def test_every_name_follows_its_place():
    t = row()
    ch, bad = R.refresh(t, tree(NEW), 300, 155, BUS)
    lc = t["clock"]["landing_contract"]
    assert not bad and lc["collector_tree"]["n_clock_taps"] == 4
    assert lc["collector_root_node"] == "rst_n_t3"
    assert (lc["collector_children"][0]["node"], lc["collector_children"][0]["tap"]) == ("rst_n_t1", 1)
    assert lc["collector_local_sources"][0]["tap"] == 3 and "node" not in lc["collector_local_sources"][0]
    assert t["reset"]["bank_taps"] == [dict(sinks=["u_ft_ft0_o_0"], tap=1), dict(sinks=["u_ist_flt_o0_0"], tap=2), dict(sinks=["u_bout_x", "u_ist_flt_o0_1"], tap=3)]
    assert R.refresh(t, tree(NEW), 300, 155, BUS)[0] == [["collector_root_node", "rst_n_t3", "rst_n_t3", 0]]


def test_stops_on_far_pin_unknown_sink_and_unequal_taps():
    t = row()
    t["clock"]["landing_contract"]["collector_children"][0]["xy_um"] = [500, 950]
    assert "nearest tap" in R.refresh(t, tree(NEW), 300, 155, BUS)[1][0]
    t = row()
    before = copy.deepcopy(t["reset"])
    t["internal_stations"][0]["regs_um"].pop()
    assert R.refresh(t, tree(NEW), 300, 155, BUS)[1] == ["bank_taps u_ist_flt_o0_1: place unknown"] and t["reset"] == before
    x = tree(NEW)
    x["relays"][-1]["depth"] = 4
    with pytest.raises(ValueError, match="unequal depth"):
        R.refresh(row(), x, 300, 155, BUS)


def test_a_wire_relay_leaves_a_reserved_clock_site_and_a_tap_stops():
    t = row()
    t["clock"]["reserved_sites_um"] = [dict(kind="die_clock_tree", rect_um=[48, 48, 54.48, 51.24]), dict(kind="channel_keepout", rect_um=[0, 0, 1000, 1000])]
    x = tree([(100, 100)], wires=[(50, 50)])
    ch, bad = R.refresh(t, x, 1500, 155, BUS)
    xy = t["reset"]["relay_sites_um"]["w0"]
    assert not bad and xy == x["relays"][0]["xy"] and xy in ([50, 51.78], [50, 47.46])
    assert R.reseat(t, x, 155) == {}
    with pytest.raises(ValueError, match="cannot leave"):
        R.reseat(t, tree([(100, 100)], wires=[(50, 50)]), 40)
    with pytest.raises(ValueError, match="stands in a reserved"):
        R.reseat(t, tree([(50, 50)]), 155)


PINS = [("clk", 100, 100), ("clk_t1", 890, 100)]


def test_taps_are_compared_by_place():
    assert R.tap_moves(row(), PINS, PINS + [("reset_local_0", 1, 1)]) == []
    assert R.tap_moves(row(), [PINS[0], ("clk_t1", 890, 150)], PINS)[0].startswith("TAPS 1 clock pins are not where the reset solver has them, worst 50.0 um at clk_t1")
    old = row()
    old["clock"]["view_taps"] = old.setdefault("reset", {})["consumer_sites_um"] = PINS
    assert "carries clock.view_taps and reset.consumer_sites_um of" in R.tap_moves(old, PINS[:1], [("clk", 500, 500)])[0]
    t = tree(NEW)
    t["relays"][0].update(tap_name="clk", xy=[110, 100])
    assert R.built_taps(t, PINS, 405) == []
    t["relays"][0]["tap_name"] = "clk_t1"
    assert "first rst_n_t" in R.built_taps(t, PINS, 405)[0] and R.built_taps(t, PINS, 900) == []
    t["relays"][0]["tap_xy"] = [890, 101]                                 # the block's own pin place decides, not the distance
    assert R.built_taps(t, PINS, 405) == []
    t["relays"][0]["tap_xy"] = [890, 103]
    assert "are not where the row has them: ['clk_t1']" in R.built_taps(t, PINS, 9000)[0]
    t["relays"][0]["tap_name"] = "clk_t9"
    assert R.built_taps(t, PINS, 9000)


def test_built_trees_in_all_forms(tmp_path):
    for k in "ab":
        (tmp_path / f"{k}.collector_tree.json").write_text(json.dumps(dict(type=k, collector_tree=dict(depth=k))))
    assert R.load_built(tmp_path) == (dict(a=dict(depth="a"), b=dict(depth="b")), {})
    assert R.load_built(tmp_path / "a.collector_tree.json")[0] == dict(a=dict(depth="a"))
    (tmp_path / "all.json").write_text(json.dumps(dict(a=dict(depth=1), b=dict(status="OK", collector_tree=dict(depth=2)), c=dict(status="SOLVE"), e=dict(status="STOP", collector_tree=dict(depth=3)))))
    assert R.load_built(tmp_path / "all.json") == (dict(a=dict(depth=1), b=dict(depth=2)), dict(c="SOLVE", e="STOP"))
    (tmp_path / "c.collector_tree.json").write_text(json.dumps(dict(type="a", collector_tree={})))
    with pytest.raises(SystemExit, match="two built trees for a"):
        R.load_built(tmp_path)


def test_a_built_block_keeps_its_names_and_only_gets_checked():
    t = row()
    ch, bad = R.refresh(t, tree(NEW), 300, 155, BUS, own=True)
    lc = t["clock"]["landing_contract"]
    assert lc["collector_children"][0]["node"] == "rst_n_t1" and lc["collector_root_node"] == "rst_n_t1" and t["reset"] == row()["reset"]
    assert bad == []                                         # rst_n_t0 is far from the pin of s: right, its registers stand at the pin
    t["clock"]["landing_contract"]["collector_local_sources"][0]["node"] = "rst_n_t99"
    assert R.refresh(t, tree(NEW), 300, 155, BUS, own=True)[1] == ["s: rst_n_t99 is no relay in the built tree"]


def test_command_writes_only_named_types_and_nothing_on_a_stop(tmp_path, monkeypatch, capsys):
    d = dict(partition_types={k: row() for k in ("open", "done", "other")}, partitions=[])
    p, o, ty, bu = (tmp_path / n for n in ("p.json", "o.json", "t", "b.json"))
    p.write_text(json.dumps(d)); ty.write_text("open\n"); bu.write_text(json.dumps({"done": tree([(890, 100), (120, 880)], depth=5)}))
    solved = tree(NEW, depth=4)
    for n, m in dict(schema=dict(Plan=lambda raw, path: raw, tap_grid=lambda P, t: PINS), gen_phys=dict(type_pins=lambda P, t: [("x", 0, "M5", 880, 130, "E")]),
                     reset_tree=dict(for_type=lambda P, t: solved, _taps=lambda P, t: PINS, relay_um=lambda P, t: 155)).items():
        monkeypatch.setitem(sys.modules, n, types.SimpleNamespace(**m))
    R.main([str(p), str(o), "--types", str(ty), "--built", str(bu), "--reach", "1200"])
    n = json.loads(o.read_text())
    assert n["partition_types"]["other"] == row() and n["partition_types"]["open"]["clock"]["landing_contract"]["collector_tree"] == solved
    assert n["partition_types"]["done"]["clock"]["landing_contract"]["collector_tree"]["depth"] == 5
    out = capsys.readouterr().out
    assert "DEPTH CHANGED 2" in out and "DEPTH open depth 3->4" in out
    with pytest.raises(SystemExit, match="problems, OUT not written"):
        R.main([str(p), str(tmp_path / "x.json"), "--types", str(ty), "--reach", "1"])
    assert not (tmp_path / "x.json").exists()
    ty.write_text("done\n")                                              # named to be built: solved, the built tree is not used
    R.main([str(p), str(tmp_path / "x.json"), "--types", str(ty), "--built", str(bu), "--reach", "1200"])
    assert json.loads((tmp_path / "x.json").read_text())["partition_types"]["done"]["clock"]["landing_contract"]["collector_tree"] == solved


def test_check_finds_an_old_tree_and_a_wrong_node(tmp_path, monkeypatch, capsys):
    t = row()
    assert R.stale(t, tree(NEW), 300)[0].startswith("STALE 2 of 2")                  # both names mean another place now
    R.refresh(t, tree(NEW), 300, 155, BUS)
    assert R.stale(t, tree(NEW), 300) == []
    t["clock"]["landing_contract"]["collector_children"][0]["node"] = "rst_n_t3"
    assert R.stale(t, tree(NEW), 300) == ["FAR c rst_n_t3 1560 um"]
    for n, m in dict(schema=dict(Plan=lambda raw, path: raw, tap_grid=lambda P, t: PINS), gen_phys=dict(), reset_tree=dict(for_type=lambda P, t: tree(NEW), _taps=lambda P, t: PINS)).items():
        monkeypatch.setitem(sys.modules, n, types.SimpleNamespace(**m))
    p, ty = tmp_path / "p.json", tmp_path / "t"
    p.write_text(json.dumps(dict(partition_types=dict(a=row(), b=t)))); ty.write_text("a\nb\n")
    with pytest.raises(SystemExit) as e:
        R.main([str(p), "--check", "--types", str(ty)])
    assert e.value.code == 1 and "types 2 bad 2" in capsys.readouterr().out
    with pytest.raises(SystemExit, match="give OUT or --check"):
        R.main([str(p), "--types", str(ty)])


@pytest.mark.parametrize("mode", ["check", "solve", "built"])
def test_command_stops_when_the_kits_clock_pins_are_elsewhere(mode, tmp_path, monkeypatch, capsys):
    new, pins = tree(NEW), list(PINS)
    new["relays"][0]["tap_name"] = "clk"
    for n, m in dict(schema=dict(Plan=lambda raw, path: raw, tap_grid=lambda P, t: pins), gen_phys=dict(type_pins=lambda P, t: [("x", 0, "M5", 880, 130, "E")]),
                     reset_tree=dict(for_type=lambda P, t: tree(NEW), relay_um=lambda P, t: 155, _taps=lambda P, t: PINS)).items():
        monkeypatch.setitem(sys.modules, n, types.SimpleNamespace(**m))
    p, ty, bu = tmp_path / "p.json", tmp_path / "t", tmp_path / "b.json"
    p.write_text(json.dumps(dict(partition_types=dict(a=row())))); ty.write_text("" if mode == "built" else "a\n"); bu.write_text(json.dumps(dict(a=new)))
    call = dict(check=["--check"], solve=[str(tmp_path / "o.json")], built=[str(tmp_path / "o.json"), "--built", str(bu)])[mode]
    call = [str(p), *call, "--types", str(ty), "--reach", "2000"]
    pins[:] = [("clk", 100, 700), PINS[1]]
    with pytest.raises(SystemExit):
        R.main(call)
    assert "TAPS 1 " in capsys.readouterr().out and not (tmp_path / "o.json").exists()


def test_old_seats_are_dropped_and_a_fresh_row_keeps_them():
    class RT:
        ResetError = KeyError

        @staticmethod
        def for_type(P, t):
            x, seats = tree([(100, 100)], wires=[(50, 50)]), P["partition_types"][t]["reset"].get("relay_sites_um") or {}
            for q, xy in seats.items():
                {r["q"]: r for r in x["relays"]}[q]["xy"] = xy            # KeyError: a relay the tree does not have
            return x
    schema = types.SimpleNamespace(Plan=lambda raw, path=None: raw)
    P = lambda t: dict(partition_types=dict(a=json.loads(json.dumps(t))))
    t = row()
    t["reset"] = dict(relay_sites_um={"w0": [60, 50]})
    t["clock"]["landing_contract"]["collector_tree"] = RT.for_type(P(t), "a")
    assert R.solve(schema, RT, P(t), t, "a")[1] is None and "relay_sites_um" in t["reset"]
    t["clock"]["landing_contract"]["collector_tree"] = tree([(100, 100), (5, 5)])
    x, seats = R.solve(schema, RT, P(t), t, "a")
    assert seats == {"w0": [60, 50]} and "relay_sites_um" not in t["reset"] and [50, 50] in [list(r["xy"]) for r in x["relays"]]
    t["reset"] = dict(relay_sites_um={"gone": [60, 50]})
    assert R.solve(schema, RT, P(t), t, "a")[1] == {"gone": [60, 50]}


def test_findings_for_the_bind_stale_tree_and_wrong_output_number(tmp_path, monkeypatch):
    asked = {"xy": [880, 460]}

    def solve(P, t):
        x = tree(NEW)
        x["outs"] = [list(asked["xy"])]                      # the solver's form: [x, y]
        return x
    for n, m in dict(schema=dict(Plan=lambda raw, path: raw, tap_grid=lambda P, t: PINS), reset_tree=dict(for_type=solve, _taps=lambda P, t: PINS)).items():
        monkeypatch.setitem(sys.modules, n, types.SimpleNamespace(**m))
    good, old, none = row(), row(), row()
    R.refresh(good, solve(None, None), 300, 155, BUS)
    old["clock"]["landing_contract"]["collector_tree"]["outs"] = solve(None, None)["outs"]
    del none["clock"]["landing_contract"]["collector_tree"]
    p = tmp_path / "p.json"
    p.write_text(json.dumps(dict(partition_types=dict(good=good, old=old, none=none))))
    f = R.findings(p, "tools", ["good", "old", "none"])
    assert f["good"] == [] and f["none"] is None and f["old"][0].startswith("STALE 2 of 2")
    asked["xy"] = [12, 460]                                               # the plan still says site 16, the row was solved with 32
    f = R.findings(p, "tools", ["good"])["good"][0]
    assert f.startswith("RESET-OUTPUT") and all(k in f for k in ("reset.keep_outs", "reset.parent_pins", "reset.die_relays", "die_reset_solve.py", "880", "12"))

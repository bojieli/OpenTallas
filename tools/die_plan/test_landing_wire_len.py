"""landing_wire_len: lengths from the real pin places (inset, turned blocks), over the relays; a missing place is an error."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_wire_len as W  # noqa: E402


def _plan():
    def t(pins, edge=()):
        return dict(outline_um=[100.0, 200.0], clock=dict(landing_contract=dict(pins=[dict(name=n, xy_um=xy) for n, xy in pins.items()]),
                                                          edge_clocks=[dict(port=n, tap_um=xy) for n, xy in edge]))
    e = lambda i, a, b, **k: dict(id=i, src=dict(part="a", bus=a), dst=dict(part="b", bus=b), **k)  # noqa: E731
    return dict(partition_types=dict(S=t({"fclk_out_x": [98, 50], "cland_fstart_out_x": [98, 60]}),
                                     D=t({"fclk_in_y": [2, 150], "cland_fstart_in_y": [2, 140]}, [("fclk_in_y", [40, 150])])),
                partitions=[dict(name="a", type="S", origin_um=[0, 0]), dict(name="b", type="D", origin_um=[110, 0], orient="MX")],
                ports=[dict(id="p", face="E", src=dict(part="a", bus="x"), dst=dict(part="b", bus="y"))],
                clock=dict(landing_network=dict(edges=[e("cland_clk__p", "fclk_out_x", "fclk_in_y"),
                                                       e("cland_start__p", "cland_fstart_out_x", "cland_fstart_in_y")])))


def test_clock_uses_the_inset_tap_and_the_turned_block():
    R, err = W.rows(_plan())
    assert not err and len(R) == 1                      # b is MX: y 150 -> 50; clock pin is the edge_clocks tap at x 40, not 2
    assert (R[0]["clock_um"], R[0]["start_um"], R[0]["data_um"]) == (52.0, 14.0, 10.0)
    assert (R[0]["clock_minus_data_um"], R[0]["clock_minus_start_um"]) == (42.0, 38.0)


def test_relays_are_on_the_way():
    p = _plan()
    p["clock"]["landing_network"]["edges"][0]["relays"] = [dict(xy_um=[100, 90])]
    R, _ = W.rows(p)
    assert R[0]["clock_um"] == (2 + 40) + (50 + 40) and R[0]["clock_relays"] == 1


@pytest.mark.parametrize("orient, xy", [("R0", (40, 150)), ("R180", (60, 50)), ("MX", (40, 50)), ("MY", (60, 150))])
def test_orientations(orient, xy):
    assert W.place(orient, 100, 200, 40, 150) == xy


def test_missing_place_and_unknown_orientation_stop(tmp_path, capsys):
    p = _plan()
    p["partition_types"]["D"]["clock"]["edge_clocks"] = []
    p["partition_types"]["D"]["clock"]["landing_contract"]["pins"].pop(0)
    f = tmp_path / "p.json"
    f.write_text(json.dumps(p))
    assert W.main([str(f), "--out", str(tmp_path / "o")]) == 2 and "fclk_in_y" in capsys.readouterr().out
    p = _plan()
    p["partitions"][1]["orient"] = "R90"
    f.write_text(json.dumps(p))
    assert W.main([str(f), "--out", str(tmp_path / "o")]) == 2


def test_exit_and_spec(tmp_path):
    f, s = tmp_path / "p.json", tmp_path / "s.json"
    f.write_text(json.dumps(_plan()))
    assert W.main([str(f), "--out", str(tmp_path / "o")]) == 0
    assert W.main([str(f), "--out", str(tmp_path / "o"), "--diff-um", "40"]) == 1
    W.main([str(f), "--out", str(tmp_path / "o"), "--spec-out", str(s), "--corner", "TT=0.5,1.0"])
    assert json.loads(s.read_text())["fwd_wires"] == {"a->b": {"TT": [26.0, 52.0]}}
    assert json.loads(s.read_text())["fwd_wire_ports"] == {"p": {"TT": [26.0, 52.0]}}
    with pytest.raises(SystemExit):
        W.main([str(f), "--out", str(tmp_path / "o"), "--spec-out", str(s)])


def test_the_timing_tool_reads_the_spec():
    import die_sta_related as R
    plan = _plan()
    rows, _ = W.rows(plan)
    spec = dict(types=dict(S=dict(TT=dict(fwd_out_ps=[10, 10])), D=dict(TT=dict(fclk_in_ps=[5, 5], reader_ps=[100, 100]))),
                fwd_wires=W.fwd_wires(rows, dict(TT="1.0,1.0")))
    assert R.ca_ring_fn(spec, plan, "TT")(dict(part="a"), dict(part="b")) == (33.0, 33.0)


def test_two_landings_of_a_pair_span_the_range_and_one_missing_place_still_stops(tmp_path):
    p = _plan()
    S, D = p["partition_types"]["S"]["clock"]["landing_contract"]["pins"], p["partition_types"]["D"]["clock"]["landing_contract"]["pins"]
    S += [dict(name="fclk_out_z", xy_um=[98, 50]), dict(name="cland_fstart_out_z", xy_um=[98, 60])]
    D += [dict(name="fclk_in_w", xy_um=[2, 150]), dict(name="cland_fstart_in_w", xy_um=[2, 140])]
    ends = dict(src=dict(part="a", bus="fclk_out_z"), dst=dict(part="b", bus="fclk_in_w"))
    p["clock"]["landing_network"]["edges"] += [dict(id="cland_clk__q", **ends), dict(id="cland_start__q", src=dict(part="a", bus="cland_fstart_out_z"),
                                                                                  dst=dict(part="b", bus="cland_fstart_in_w"))]
    p["ports"].append(dict(p["ports"][0], id="q"))
    R, err = W.rows(p)
    assert not err and W.fwd_wires(R, dict(TT="0.5,1.0")) == {"a->b": {"TT": [7.0, 52.0]}}
    assert W.fwd_wires(R, dict(TT="0.5,1.0"), by_port=True) == {"p": {"TT": [26.0, 52.0]}, "q": {"TT": [7.0, 14.0]}}
    D.pop(-2)
    f = tmp_path / "p.json"
    f.write_text(json.dumps(p))
    assert W.main([str(f), "--out", str(tmp_path / "o")]) == 2 and len((tmp_path / "o").read_text().splitlines()) == 2


@pytest.mark.parametrize("bad", ["TT=0.7,0.6", "TT=-0.1,0.6", "TT=nan,nan", "TT=0.6,nan", "TT=0.6,inf", "TT=0.6", "TT=", "TT", "=0.6,0.7", "TT=0.6,0.7,0.8"])
def test_a_bad_corner_is_refused_before_anything_is_written(tmp_path, bad, capsys):
    f, s, o = tmp_path / "p.json", tmp_path / "s.json", tmp_path / "o"
    f.write_text(json.dumps(_plan()))
    with pytest.raises(SystemExit) as x:
        W.main([str(f), "--out", str(o), "--spec-out", str(s), "--corner", "FF=0.5,0.6", "--corner", bad])
    assert x.value.code == 2 and "0 <= EARLY <= LATE" in capsys.readouterr().err and not s.exists() and not o.exists()


def test_a_corner_given_twice_is_refused_and_equal_or_zero_values_pass(tmp_path):
    f, s = tmp_path / "p.json", tmp_path / "s.json"
    f.write_text(json.dumps(_plan()))
    a = [str(f), "--out", str(tmp_path / "o"), "--spec-out", str(s), "--corner"]
    with pytest.raises(SystemExit):
        W.main([*a, "TT=0.5,0.6", "--corner", "TT=0.6,0.7"])
    assert W.main([*a, "TT=0,0.5", "--corner", "FF=0.5,0.5"]) == 0
    assert json.loads(s.read_text())["fwd_wires"] == {"a->b": {"TT": [0.0, 26.0], "FF": [26.0, 26.0]}}

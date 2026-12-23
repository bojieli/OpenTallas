import copy, json, subprocess, sys
from pathlib import Path
import pytest
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import start_clk_anchor as A
import tapgate

D = {"schema": "ot_start_stages/1", "stages": [
    {"id": "s0", "clock_port": "t_st_s0__clk", "clock_pin_xy_um": [10.0, 20.0],
     "reset_relays": [{"id": "s0_rr1", "rect_um": [12.0, 20.0, 13.08, 20.27]}]},
    {"id": "s0_y1", "clock_port": "t_st_s0_y1__clk", "clock_pin_xy_um": [30.5, 40.5]}]}


def test_one_anchor_per_stage_and_relay_named_by_the_tap(tmp_path):
    rep = A.write(D, "dieX", tmp_path, "abc")
    assert (rep["anchors"], rep["stages"], rep["relays"], rep["countable"], rep["real_cells"]) == (3, 2, 1, False, False)
    v = (tmp_path / "start_clk_anchors.v").read_text().splitlines()
    assert v == [f"  {A.MASTER} st_s0 (.clk(t_st_s0__clk));", f"  {A.MASTER} st_s0_rr1 (.clk(t_st_s0_rr1__clk));",
                 f"  {A.MASTER} st_s0_y1 (.clk(t_st_s0_y1__clk));"]
    t = (tmp_path / "start_clk_anchors.tcl").read_text().splitlines()
    assert t[0] == "place_inst -name st_s0 -location {9.800 19.865} -status FIRM"      # pin centre on the clock pin site
    assert "NOTREAL" in A.MASTER and A.MASTER in (tmp_path / "start_clk_anchor.lef").read_text()


@pytest.mark.parametrize("mut,msg", [
    (lambda d: d.update(schema="x"), "schema"),
    (lambda d: d["stages"][0].update(clock_port="t_st_other__clk"), "clock port"),
    (lambda d: d["stages"][1].update(id="s0", clock_port="t_st_s0__clk"), "duplicate"),
    (lambda d: d["stages"][1].pop("clock_pin_xy_um"), "no clock pin"),
    (lambda d: d["stages"][0]["reset_relays"][0].pop("rect_um"), "no clock pin"),
    (lambda d: d.update(stages=[]), "no stage"),
    (lambda d: d["stages"][0].update(id="a b", clock_port="t_st_a b__clk"), "identifier")])
def test_bad_manifests_are_refused(mut, msg):
    d = copy.deepcopy(D); mut(d)
    with pytest.raises(A.AnchorError, match=msg):
        A.sinks(d)


def test_cli_fails_loudly(tmp_path):
    p = tmp_path / "s.json"; p.write_text(json.dumps(dict(D, schema="no")))
    r = subprocess.run([sys.executable, str(HERE / "start_clk_anchor.py"), str(p), "--die", "d", "--out", str(tmp_path / "o")], capture_output=True, text=True)
    assert r.returncode == 1 and "START_CLK_ANCHOR FAIL" in r.stdout


def test_tapgate_never_counts_a_db_with_the_notreal_anchor(capsys, tmp_path):
    d = {"taps": {A.MASTER: {"taps": 2, "connected_same_net": 2, "geom_overlap": 2}}, "unconnected": {}}
    f = tmp_path / "t.json"; f.write_text(json.dumps(d))
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "2"]) == tapgate.RC_EXCEPTED
    out = capsys.readouterr().out
    assert "TAPGATE PASS_EXCEPTED" in out and "TAPGATE_NOT_COUNTABLE" in out and "\nTAPGATE PASS\n" not in out
    d["taps"] = {"REAL": d["taps"][A.MASTER]}; f.write_text(json.dumps(d))
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "2"]) == 0 and "NOT_COUNTABLE" not in capsys.readouterr().out


def test_notreal_master_only_under_unconnected_or_open_pins_is_still_not_countable(capsys, tmp_path):
    for where in ("unconnected", "open_pins"):
        d = {"taps": {"REAL": {"taps": 2, "connected_same_net": 2, "geom_overlap": 2}}, "unconnected": {}}
        d[where] = {A.MASTER: {}}
        f = tmp_path / f"{where}.json"; f.write_text(json.dumps(d))
        assert tapgate.main(["tapgate", str(f), "--expect-taps", "2"]) == tapgate.RC_EXCEPTED, where
        out = capsys.readouterr().out
        assert "TAPGATE PASS_EXCEPTED" in out and "TAPGATE_NOT_COUNTABLE" in out and f"TAPGATE_NOTREAL_MASTER {A.MASTER}" in out


def test_excepted_exit_code_is_neither_pass_nor_fail():
    assert tapgate.RC_EXCEPTED not in (0, 1)

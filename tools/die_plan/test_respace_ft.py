import copy, json, pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import respace_ft as R


def slot(xs, name="s0"):
    return {"name": name, "in_face": "W", "out_face": "E", "in_window_um": [400, 600], "out_window_um": [400, 600],
            "stations": len(xs), "regs_um": [[x, 500] for x in xs], "bit_sites_um": [[1, 1]]}


def ptype(xs, macro=None):
    t = {"outline_um": [1000.0, 1000.0], "ft_slots": [slot(xs)]}
    if macro:
        t["contents"] = [{"lef": "m.lef", "origin_um": macro[0], "outline_um": macro[1]}]
    return t


def plan(**types):
    return {"partition_types": types}


def write(tmp, d, name="in.json"):
    p = tmp / name
    p.write_text(json.dumps(d))
    return p


def test_removed_station_slot_is_over_the_limit_and_respaced_to_exact_numbers(tmp_path):
    ok = ptype([250, 500, 750])
    assert max(R.legs(ok["ft_slots"][0], 1000, 1000)) == 250.0
    bad = copy.deepcopy(ok)
    del bad["ft_slots"][0]["regs_um"][1]
    bad["ft_slots"][0]["stations"] = 2
    assert max(R.legs(bad["ft_slots"][0], 1000, 1000)) == 500.0          # control: removal makes it red
    d = plan(t=bad)
    rep = R.run(d, 380.0, 360.0, {"t"})
    r = rep["types"]["t"]["slots"]["s0"]
    assert r == {"old_stages": 2, "new_stages": 2, "old_longest": 500.0, "new_longest": 333.3, "added_cycles": 0}
    s = d["partition_types"]["t"]["ft_slots"][0]
    assert s["regs_um"] == [[333.333, 500.0], [666.667, 500.0]] and "bit_sites_um" not in s


def test_a_long_leg_raises_the_station_count_exactly():
    d = plan(t=ptype([500]))                                             # legs 500, 500
    rep = R.run(d, 380.0, 360.0, {"t"})
    assert rep["types"]["t"]["slots"]["s0"]["new_stages"] == 2 and rep["types"]["t"]["slots"]["s0"]["added_cycles"] == 1
    assert d["partition_types"]["t"]["ft_slots"][0]["regs_um"] == [[333.333, 500.0], [666.667, 500.0]]


def test_slot_at_or_below_the_limit_is_not_touched():
    t = ptype([250, 500, 750])
    d = plan(t=copy.deepcopy(t))
    assert R.run(d, 380.0, 360.0, {"t"})["types"] == {} and d["partition_types"]["t"] == t
    d = plan(t=ptype([380]))                                             # legs 380, 620 -> over
    assert R.run(d, 620.0, 360.0, {"t"})["types"] == {}                  # exactly at the limit: untouched


def test_station_on_macro_is_flagged_and_the_respaced_station_is_moved_off_it():
    t = ptype([500], macro=([300, 450], [60, 100]))                      # rect + 10.8 halo = x 289.2..370.8, y 439.2..560.8
    rects = R.macro_rects(t)
    assert rects == [(289.2, 439.2, 370.8, 560.8)] or [round(v, 3) for v in rects[0]] == [289.2, 439.2, 370.8, 560.8]
    on = copy.deepcopy(t["ft_slots"][0])
    on["regs_um"][0] = [333.333, 500]
    assert "station 0 on macro/halo" in R.check_slot(on, 1000, 1000, rects, [], 1e9)       # control: flagged
    d = plan(t=t)
    R.run(d, 380.0, 360.0, {"t"})
    pts = d["partition_types"]["t"]["ft_slots"][0]["regs_um"]
    assert pts == [[372.213, 500.0], [666.667, 500.0]]
    assert not any(R.on_macro(p, rects) for p in pts)


def test_min_separation_between_stations_is_flagged():
    s = slot([500, 505])
    assert "station 0 closer than 8.64 to another" in R.check_slot(s, 1000, 1000, [], [(500, 500)], 1e9)


def test_types_not_named_are_unchanged(tmp_path):
    d = plan(a=ptype([500]), b=ptype([500]))
    before_b = copy.deepcopy(d["partition_types"]["b"])
    R.run(d, 380.0, 360.0, {"a"})
    assert d["partition_types"]["b"] == before_b and d["partition_types"]["a"]["ft_slots"][0]["stations"] == 2


def test_unknown_types_argument_fails_clearly():
    with pytest.raises(SystemExit) as e:
        R.run(plan(a=ptype([500])), 380.0, 360.0, {"nope"})
    assert "names no plan type: ['nope']" in str(e.value)


def test_no_types_argument_changes_nothing_and_writes_nothing(tmp_path, capsys):
    pin = write(tmp_path, plan(a=ptype([500])))
    before = pin.read_bytes()
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    R.main([str(pin), str(out), str(rep)])
    assert pin.read_bytes() == before and not out.exists() and not rep.exists()
    txt = capsys.readouterr().out
    assert "REPORT ONLY, nothing written" in txt and "a slots over 380: 1 max leg 500.0" in txt


def test_types_argument_writes_plan_and_report(tmp_path):
    pin = write(tmp_path, plan(a=ptype([500])))
    before = pin.read_bytes()
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    R.main([str(pin), str(out), str(rep), "--types", "a"])
    assert pin.read_bytes() == before                                    # the input is never modified
    assert json.loads(out.read_text())["partition_types"]["a"]["ft_slots"][0]["stations"] == 2
    r = json.loads(rep.read_text())
    assert r["mode"] == "respace" and r["types"]["a"]["slots"]["s0"]["added_cycles"] == 1


def test_import_runs_nothing_and_needs_no_windows_rederive():
    src = pathlib.Path(R.__file__).read_text()
    assert "windows_rederive" not in src.split('"""')[2] and "/srv/" not in src


def test_report_only_run_leaves_the_plan_object_unchanged():
    d = plan(a=ptype([500]))
    before = copy.deepcopy(d)
    rep = R.run(d, 380.0, 360.0, set())
    assert d == before and rep["mode"] == "report-only" and rep["types"]["a"]["slots"]["s0"] == {"old_stages": 1, "old_longest": 500.0}


def test_station_count_is_never_lowered():
    d = plan(a=ptype([10, 20, 30, 40, 50]))                              # last leg 950 -> over; 5 stations stay 5
    rep = R.run(d, 380.0, 360.0, {"a"})
    r = rep["types"]["a"]["slots"]["s0"]
    assert r["old_stages"] == 5 and r["new_stages"] == 5 and r["added_cycles"] == 0 and r["new_longest"] == 166.7


def test_a_respaced_station_keeps_the_min_separation_from_stations_of_other_slots():
    t = ptype([500])
    t["ft_slots"].append(slot([333.333, 666.667], name="s1"))            # ok slot (legs 333.3/333.3/333.3) sitting on the s0 targets
    d = plan(a=t)
    R.run(d, 380.0, 360.0, {"a"})
    s0 = d["partition_types"]["a"]["ft_slots"][0]["regs_um"]
    others = [(333.333, 500), (666.667, 500)]
    assert all(R.man(tuple(p), o) >= R.MINSEP for p in s0 for o in others)
    assert s0 == [[324.693, 500.0], [679.627, 500.0]]

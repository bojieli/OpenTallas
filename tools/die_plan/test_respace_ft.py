import copy, json, pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import respace_ft as R


def slot(xs, name="s0"):
    return {"name": name, "in_face": "W", "out_face": "E", "in_window_um": [400, 600], "out_window_um": [400, 600],
            "stations": len(xs), "regs_um": [[x, 500] for x in xs], "bit_sites_um": [[1, 1]]}


def ptype(xs, macro=None, w=1000.0):
    t = {"outline_um": [w, 1000.0], "ft_slots": [slot(xs)]}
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


# ---------------------------------------------------------------- PR-REVIEW-4 (exact coordinates, boundaries, refusals)
def dog(in_face, out_face, in_win, out_win, st=1, w=1000.0, h=1000.0):
    return {"outline_um": [w, h], "ft_slots": [{"name": "s0", "in_face": in_face, "out_face": out_face, "in_window_um": in_win,
                                                "out_window_um": out_win, "stations": st,
                                                "regs_um": [[1.0, 1.0]] * st}]}


@pytest.mark.parametrize("fi,fo,iw,ow,want", [
    ("S", "N", [400, 600], [100, 300], [[500, 325], [350, 500], [200, 675]]),
    ("N", "S", [400, 600], [100, 300], [[500, 675], [350, 500], [200, 325]]),
    ("W", "E", [400, 600], [100, 300], [[325, 500], [500, 350], [675, 200]]),
    ("E", "W", [400, 600], [100, 300], [[675, 500], [500, 350], [325, 200]]),
])
def test_dog_leg_route_stations_on_every_face_pair_exact(fi, fo, iw, ow, want):
    d = plan(t=dog(fi, fo, iw, ow))
    R.run(d, 380.0, 360.0, {"t"})
    s = d["partition_types"]["t"]["ft_slots"][0]
    assert s["regs_um"] == [[float(x), float(y)] for x, y in want] and s["stations"] == 3
    assert [round(x, 6) for x in R.legs(s, 1000, 1000)] == [325.0] * 4


def test_mid_lane_is_half_the_outline_for_non_square_types():
    d = plan(t=dog("W", "E", [400, 600], [100, 300], w=1200.0, h=800.0))     # xm = 600
    R.run(d, 380.0, 360.0, {"t"})
    assert d["partition_types"]["t"]["ft_slots"][0]["regs_um"] == [[300.0, 500.0], [600.0, 500.0], [600.0, 200.0], [900.0, 200.0]]


@pytest.mark.parametrize("orient,rect", [
    ("R0", (290, 440, 370, 560)), ("R180", (290, 440, 370, 560)), ("MX", (290, 440, 370, 560)), ("MY", (290, 440, 370, 560)),
    (None, (290, 440, 370, 560)),
    ("R90", (290, 440, 410, 520)), ("R270", (290, 440, 410, 520)), ("MXR90", (290, 440, 410, 520)), ("MYR90", (290, 440, 410, 520)),
])
def test_macro_rect_with_orientation_exact(orient, rect):
    t = ptype([500])
    t["macro_under_ft"] = {"halo_um": 10.0}
    t["contents"] = [{"lef": "m.lef", "origin_um": [300, 450], "outline_um": [60, 100]}]
    if orient:
        t["contents"][0]["orient"] = orient
    assert R.macro_rects(t) == [tuple(float(v) for v in rect)]


def test_macro_without_lef_origin_or_outline_is_ignored():
    t = ptype([500])
    t["contents"] = [{"inst": "x"}, {"lef": "m", "origin_um": [1, 1]}, {"lef": "m", "outline_um": [1, 1]}]
    assert R.macro_rects(t) == []


def test_on_macro_boundary_is_strictly_inside():
    r = [(290.0, 440.0, 370.0, 560.0)]
    assert not R.on_macro((290.0, 500.0), r) and not R.on_macro((370.0, 500.0), r)
    assert not R.on_macro((330.0, 440.0), r) and not R.on_macro((330.0, 560.0), r)
    assert R.on_macro((290.001, 500.0), r) and R.on_macro((369.999, 559.999), r)


def test_min_separation_boundary_in_respace_equal_is_allowed(monkeypatch):
    monkeypatch.setattr(R, "MINSEP", 8.0)
    t = ptype([500], w=1080.0)
    t["ft_slots"].append(slot([368.0], name="s1"))                        # one station exactly 8.0 from the candidate at x=360
    d = plan(t=t)
    R.run(d, 380.0, 360.0, {"t"})
    assert d["partition_types"]["t"]["ft_slots"][0]["regs_um"] == [[360.0, 500.0], [720.0, 500.0]]


def test_check_slot_boundaries_exact():
    s = slot([250.0])                                         # legs 250, 250
    s["in_window_um"] = [400, 600]
    s["out_window_um"] = [400, 600]
    s["regs_um"] = [[250.0, 500.0]]
    s["stations"] = 1
    assert R.check_slot(s, 500, 1000, [], [], 250.0) == []     # leg == limit: ok
    assert R.check_slot(s, 500, 1000, [], [], 249.5) == ["leg 250 > 250"]      # 0.5 over: flagged (tolerance is 1e-6, not 100)
    assert R.check_slot(dict(s, stations=3), 500, 1000, [], [], 250.0) == ["stations != len(regs_um)"]
    p = [0.0, 0.0]
    assert R.check_slot(dict(s, regs_um=[p]), 500, 1000, [], [(8.64, 0.0)], 1e9) == []          # equal to MINSEP: ok
    assert R.check_slot(dict(s, regs_um=[p]), 500, 1000, [], [(8.63, 0.0)], 1e9) == ["station 0 closer than 8.64 to another"]


def test_count_needed_beyond_the_slot_count_is_computed_up_front_and_retry_window_is_20():
    d = plan(t=ptype([5000.0], w=10000.0))                                    # 1 station; 10000/380 -> 27 stations needed
    r = R.run(d, 380.0, 360.0, {"t"})["types"]["t"]["slots"]["s0"]
    assert r["new_stages"] == 27 and r["added_cycles"] == 26 and r["new_longest"] == 357.1
    # the first candidate count (ceil(Lp/target)-1 = 2) is too short for limit 330: the retry loop must go on to 3
    d = plan(t=ptype([500]))
    r = R.run(d, 330.0, 360.0, {"t"})["types"]["t"]["slots"]["s0"]
    assert r["new_stages"] == 3 and r["new_longest"] == 250.0


def test_a_slot_that_cannot_be_respaced_is_listed_as_fail_and_left_unchanged():
    t = ptype([500])
    t["contents"] = [{"lef": "m.lef", "origin_um": [0, 0], "outline_um": [1000, 1000]}]        # the whole lane is under a macro
    before = copy.deepcopy(t)
    d = plan(t=t)
    rep = R.run(d, 380.0, 360.0, {"t"})
    assert rep["types"]["t"] == {"slots": {}, "fail": ["s0"]} and d["partition_types"]["t"] == before


def test_final_leg_check_rejects_a_candidate_whose_legs_exceed_the_limit():
    s = slot([500])
    assert R.respace(s, 1000, 1000, [], [], 330.0, 360.0)["stations"] == 3


def _tiny_with_priced_lane(tmp_path, cycles_ok=False):
    base = json.loads((pathlib.Path(__file__).parent / "examples" / "tiny_plan.json").read_text())
    fx = [s for s in base["partition_types"]["mid"]["ft_slots"] if s["name"] == "fx"][0]
    fx.update(stations=10, regs_um=[[10 * i + 10, 432] for i in range(10)], in_window_um=[400, 500], out_window_um=[400, 500])
    base["latency"]["lanes"]["x"].update(stations=20, cycles=22, natural=22)       # lane x crosses pm1.fx + pm2.fx: 10 + 10
    return base


def test_ten_to_fifteen_stations_with_unchanged_lane_cycles_is_refused_with_the_exact_message_and_no_bytes_change(tmp_path):
    pin = write(tmp_path, _tiny_with_priced_lane(tmp_path))
    before = pin.read_bytes()
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    with pytest.raises(SystemExit) as e:
        R.main([str(pin), str(out), str(rep), "--types", "mid", "--limit", "60", "--target", "54"])
    assert str(e.value) == (
        "respace_ft: REFUSED: lane cycles do not fit the new station count (mid.fx stations 10 -> 15): "
        "lane x: STALE-TABLE stations table 20 != live ft stations 30; "
        "PRICE-SHORT priced cycles 22 < 2 + ft 30 + landing 0 + source stations 0 = 32. "
        "Reprice the lane latency first (plan_gate_pre.py reprice / latency table refresh) and rerun. Nothing was written.")
    assert pin.read_bytes() == before and not out.exists() and not rep.exists()


def test_the_same_respace_passes_when_the_lane_table_already_fits_the_new_counts(tmp_path):
    base = _tiny_with_priced_lane(tmp_path)
    base["latency"]["lanes"]["x"].update(stations=30, cycles=32, natural=32)
    pin = write(tmp_path, base)
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    R.main([str(pin), str(out), str(rep), "--types", "mid", "--limit", "60", "--target", "54"])
    assert json.loads(rep.read_text())["types"]["mid"]["slots"]["fx"]["new_stages"] == 15 and out.exists()


def test_a_preexisting_stale_lane_is_not_blamed_on_the_respace(tmp_path):
    base = _tiny_with_priced_lane(tmp_path)
    base["latency"]["lanes"]["cfg01"]["cycles"] = 1                          # stale before any respacing: PRICE-SHORT 1 < 2
    d = json.loads(json.dumps(base))
    base["latency"]["lanes"]["x"].update(stations=30, cycles=32, natural=32)
    R.run(base, 60.0, 54.0, {"mid"})                                          # no refusal: lane cfg01 was already in that state


def test_lane_cycles_that_cannot_be_verified_refuse(monkeypatch):
    d = plan(t=ptype([500]))
    d["lanes"] = [{"id": "l"}]
    with pytest.raises(R.Refused) as e:
        R.run(d, 380.0, 360.0, {"t"})
    assert str(e.value).startswith("respace_ft: REFUSED: cannot verify the lane cycles of the respaced plan (")

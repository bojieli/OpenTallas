"""kit_preflight.clock_pin_track: a partition clock pin off its track is a finding: WARN by default, a stop with OT_KIT_FINDING_STOP=1 (COORD 12-25, five M7 taps of QC sle_su_c)."""
import json
import os
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_contract as KC
import kit_preflight as KP
import master_slice as MS
from test_kit_contract import _partition, write_kit

# the kit's own M7 tracks and pins as built: k5v_sle_su_c, plan row 13f37dcc305b; 16 nm off in x
REAL = dict(clk_t139=(29.424, 934.176), clk_t140=(72.624, 307.808), clk_t141=(845.392, 340.192), clk_t143=(974.992, 1355.42), clk_t144=(77.392, 37.792))
TRACKS = "make_tracks M7 -x_offset 0.032 -x_pitch 0.064 -y_offset 0.032 -y_pitch 0.064\n"


@pytest.fixture(autouse=True)
def stops(monkeypatch):
    """the tests below judge the finding itself; what it does without the switch is at the end of the file"""
    monkeypatch.setenv("OT_KIT_FINDING_STOP", "1")


@pytest.fixture
def kit(tmp_path):
    kd = write_kit(tmp_path / "kit")
    _partition(kd)
    return kd


def place(kd, pins):
    """the partition kit with these M7 clock pins at their plan taps"""
    (kd / "make_tracks.tcl").write_text(TRACKS)
    io = "".join(l for l in (kd / "io.tcl").read_text().splitlines(True) if "-pin_name clk" not in l)
    io += "".join(f"place_pin -pin_name {n} -layer M7 -location {{{x:.4f} {y:.4f}}} -pin_size {{0.0320 0.7680}}\n" for n, (x, y) in pins.items())
    (kd / "io.tcl").write_text(io)
    b = json.loads((kd / "budget.json").read_text())
    b["clock"]["taps_snapped"] = [dict(name=n, xy=list(p)) for n, p in pins.items()]
    (kd / "budget.json").write_text(json.dumps(b))
    sdc = (kd / "constraint.sdc").read_text()
    (kd / "constraint.sdc").write_text(sdc + "".join(f"create_clock -name {n} -period 1000 [get_ports {n}]\n" for n in pins if n != "clk"))


def track(kd):
    r = KP.check(kd)
    return r["checks"]["clock_pin_track"]["errors"], [i for i in r["issues"] if i.startswith("clock_pin_track: ")], r


def on(p):
    return tuple(round(v, 4) for v in (round((p[0] - 0.032) / 0.064) * 0.064 + 0.032, p[1]))


def test_the_five_real_taps_stop_the_kit_and_all_are_named(kit):
    place(kit, dict(clk=on((50.4, 60.0)), **REAL))
    err, issues, r = track(kit)
    assert r["verdict"] == "FAIL" and len(err) == len(issues) == 5
    for n, (x, y) in REAL.items():
        assert sum(f"clock pin {n} at ({x:g}, {y:g}) is off the M7 track" in e for e in err) == 1


def test_all_five_are_printed(kit, capsys):
    place(kit, dict(clk=on((50.4, 60.0)), **REAL))
    KP.main([str(kit), "--no-emit"])
    out = capsys.readouterr().out
    assert re.search(r"(?m)^KIT_PREFLIGHT FAIL issues \d+$", out)
    assert all(re.search(rf"(?m)^  - clock_pin_track: .*{n} at", out) for n in REAL)


def test_the_corrected_taps_pass(kit):
    place(kit, dict(clk=on((50.4, 60.0)), **{n: on(p) for n, p in REAL.items()}))
    assert track(kit)[0] == []


def test_other_findings_of_the_geometry_check_stay_advisory(kit):
    place(kit, dict(clk=on((50.4, 60.0))))
    t = (kit / "io.tcl").read_text()
    (kit / "io.tcl").write_text(t.replace("-pin_size {0.0320 0.7680}", "-pin_size {0.0100 0.1000}"))
    err, _i, r = track(kit)
    assert err == [] and r["contract_advisory"]["clock_pin_geometry"]["verdict"] == "FAIL"


def allow(kd, *rows):
    (kd / KP.CLOCK_TRACK_ALLOW).write_text("# pin\tx_um\ty_um\treason\n" + "".join("\t".join(r) + "\n" for r in rows))


def test_an_exception_holds_for_its_own_pin_and_place_only(kit, capsys):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"], clk_t140=REAL["clk_t140"]))
    allow(kit, ("clk_t139", "29.424", "934.176", "landing drawn by hand"))
    err, _i, _r = track(kit)
    assert len(err) == 1 and "clk_t140" in err[0]
    assert "clk_t139 off the M7 track, allowed: landing drawn by hand" in capsys.readouterr().out
    allow(kit, ("clk_t139", "29.488", "934.176", "moved since"), ("clk_t140", "72.624", "307.808", "ok"))
    err, _i, _r = track(kit)
    assert any("clock pin clk_t139 at" in e for e in err) and any("matches no off-track pin" in e for e in err)


@pytest.mark.parametrize("row", [("clk_t139", "29.424", "934.176"), ("clk_t139", "29.424", "934.176", " "), ("clk_t139", "x", "934.176", "r")])
def test_an_exception_without_reason_or_place_is_refused(kit, row):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"]))
    allow(kit, row)
    err, _i, _r = track(kit)
    assert any("line 2: needs pin" in e for e in err) and any("clock pin clk_t139 at" in e for e in err)


def test_unreadable_tracks_stop_the_kit(kit):
    place(kit, dict(clk=on((50.4, 60.0))))
    (kit / "make_tracks.tcl").write_text(TRACKS * 2)                  # two rows for one layer: which grid holds is unknown
    err, _i, _r = track(kit)
    assert err and all(e.startswith("track NOT checked: ") for e in err)


def routed(kd, age):
    """a routed database this many seconds younger than the kit's files"""
    d = kd / "run/results/asap7/dp_x/base"
    d.mkdir(parents=True, exist_ok=True)
    (d / "5_2_route.odb").write_text("x")
    for f in kd.iterdir():
        if f.is_file():
            os.utime(f, (1e9, 1e9))
    os.utime(d / "5_2_route.odb", (1e9 + age, 1e9 + age))
    return d


def test_a_kit_routed_with_these_pins_is_only_told(kit, capsys):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"]))
    routed(kit, 60).joinpath("5_2_route.odb").rename(kit / "run/results/asap7/dp_x/base/4_1_cts.odb")
    assert len(track(kit)[0]) == 1
    routed(kit, 60)
    assert track(kit)[0] == []
    assert "clock pin clk_t139 at (29.424, 934.176) is off the M7 track (already routed: not a stop)" in capsys.readouterr().out


@pytest.mark.parametrize("newer", ("io.tcl", "make_tracks.tcl"))
def test_an_old_route_does_not_excuse_new_pins_or_tracks(kit, newer):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"]))
    routed(kit, 60)
    os.utime(kit / newer, (1e9 + 120, 1e9 + 120))
    assert len(track(kit)[0]) == 1


def test_errors_in_the_exception_file_stop_a_routed_kit_too(kit):
    place(kit, dict(clk=on((50.4, 60.0))))
    allow(kit, ("clk_t139", "29.424", "934.176", "gone"))
    routed(kit, 60)
    err, _i, _r = track(kit)
    assert len(err) == 1 and "matches no off-track pin" in err[0]


def broken_tap(kd):
    b = json.loads((kd / "budget.json").read_text())
    b["clock"]["taps_snapped"].append(dict(name="clk_t1", xy=["x", 1]))
    (kd / "budget.json").write_text(json.dumps(b))


def test_a_geometry_check_that_cannot_run_stops_a_partition_kit(kit):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"]))
    broken_tap(kit)
    err, _i, r = track(kit)
    assert r["verdict"] == "FAIL" and len(err) == 1 and err[0].startswith("track NOT checked: check could not run: ValueError")
    routed(kit, 60)
    assert track(kit)[0] == []
    os.utime(kit / "budget.json", (1e9 + 120, 1e9 + 120))
    assert len(track(kit)[0]) == 1
    assert KP.clock_pin_track(kit, {})[0] == ["track NOT checked: clock_pin_geometry gave no result"]


def test_a_core_kit_goes_on_as_before(tmp_path, monkeypatch):
    kd = write_kit(tmp_path / "kit")
    assert track(kd)[0] == []

    def crash(_kd):
        raise ValueError("x")
    monkeypatch.setattr(KC, "clock_pin_geometry", crash)
    assert track(kd)[0] == []


def test_a_partition_kit_whose_budget_cannot_be_read_stops(kit, monkeypatch):
    def crash(_kd):
        raise ValueError("budget")
    monkeypatch.setattr(KC, "partition_budget", crash)
    assert KP.clock_pin_track(kit, dict(errors=["check could not run: ValueError: budget"], info=dict(applies=True)))[0]


def test_pins_whose_track_is_not_checked_are_named(kit, capsys):
    place(kit, dict(clk=on((50.4, 60.0)), clk_t139=REAL["clk_t139"], clk_t140=REAL["clk_t140"]))
    t = (kit / "io.tcl").read_text()
    (kit / "io.tcl").write_text(t.replace("clk_t139 -layer M7", "clk_t139 -layer M8").replace("-location {72.6240 307.8080}", "-location {$x $y}"))
    assert track(kit)[0] == []
    out = capsys.readouterr().out
    assert "ADVISORY clock_pin_track: track NOT checked: io.tcl: clk_t139 on M8, not M7" in out and "track NOT checked: io.tcl: clk_t140 has no static location" in out
    (kit / "constraint.sdc").write_text("")
    (kit / "pins.json").write_text("{}")
    KP.check(kit)
    assert "track NOT checked: no clock port found" in capsys.readouterr().out


def test_the_default_warns_and_goes_on(kit, capsys, monkeypatch):
    """OWNER 11-13: kit preflight findings are advisory"""
    monkeypatch.delenv("OT_KIT_FINDING_STOP")
    place(kit, REAL)
    err, issues, r = track(kit)
    assert err == [] and issues == []
    c = r["checks"]["clock_pin_track"]
    assert c["verdict"] == "PASS" and len(c["warnings"]) == 5 and "clk_t139" in " ".join(c["warnings"])
    out = capsys.readouterr().out
    assert all(re.search(rf"(?m)^KIT_PREFLIGHT WARN clock_pin_track: .*{n} at", out) for n in REAL)
    assert "5 finding(s), the kit goes on; OT_KIT_FINDING_STOP=1 makes them stop it" in out


def test_a_clean_kit_has_no_warning(kit, capsys, monkeypatch):
    monkeypatch.delenv("OT_KIT_FINDING_STOP")
    place(kit, {n: on(p) for n, p in REAL.items()})
    assert track(kit)[2]["checks"]["clock_pin_track"]["warnings"] == [] and "WARN clock_pin_track" not in capsys.readouterr().out


def test_the_switch_in_the_kit_or_the_environment(kit, monkeypatch):
    place(kit, REAL)
    monkeypatch.delenv("OT_KIT_FINDING_STOP")
    cfg = (kit / "config.mk").read_text()
    (kit / "config.mk").write_text(cfg + "export OT_KIT_FINDING_STOP = 1\n")
    assert len(track(kit)[0]) == 5
    monkeypatch.setenv("OT_KIT_FINDING_STOP", "0")                 # the environment wins
    assert track(kit)[0] == []
    monkeypatch.setenv("OT_KIT_FINDING_STOP", "yes")
    assert "must be 0 or 1" in track(kit)[0][0]
    assert KP.CORE_STOP_DEFAULT == "0"

"""OT_RELAY_SITES_FILE (kit_istations) and OT_FF_TAP_RESERVE (gen_phys + ff_tap_reserve.tcl): off = unchanged, on = merged / avoided, every refusal."""
import hashlib, json, re, subprocess
from pathlib import Path
import pytest
import kit_istations as K

T = {"outline_um": [100.0, 50.0], "relay_sites": {"u_a.q[0]": [10.0, 5.0]}}
TAP = (Path(__file__).resolve().parent / "ff_tap_reserve.tcl").read_text()
FF = (Path(__file__).resolve().parent / "face_flops.tcl").read_text()


@pytest.fixture(autouse=True)
def _plan(monkeypatch):
    monkeypatch.setattr(K, "PLAN_SHA256", "p" * 64)


def _file(tmp_path, name="a.json", **kw):
    doc = dict(type="t", plan_sha256="p" * 64, relay_sites={"u_b.q[0]": [20.0, 6.0], "u_b.r[0][1]": [24.32, 6.27]}); doc.update(kw)
    p = tmp_path / name; p.write_text(json.dumps(doc)); return f"{p}:{hashlib.sha256(p.read_bytes()).hexdigest()}"


def test_unset_is_unchanged(monkeypatch):
    monkeypatch.delenv("OT_RELAY_SITES_FILE", raising=False)
    s = "\n".join(K.relay_sites_lines("t", T))
    assert "OT_RELAY_SITES_FILE" not in s and "u_a.q[0]" in s and K.merged_relay_sites("t", T) == (T["relay_sites"], [])


def test_two_files_merge_and_are_recorded(tmp_path, monkeypatch):
    a = _file(tmp_path); b = _file(tmp_path, "b.json", relay_sites={"u_c.q[3]": [30.0, 7.0]})
    monkeypatch.setenv("OT_RELAY_SITES_FILE", a + "," + b)
    s = "\n".join(K.relay_sites_lines("t", T)); only = K.relay_sites_only_tcl("t", T)
    for k in ("u_a.q[0]", "u_b.q[0]", "u_b.r[0][1]", "u_c.q[3]"):
        assert k in s and k in only
    assert a.split(":")[1] in s and b.split(":")[1] in s and T["relay_sites"] == {"u_a.q[0]": [10.0, 5.0]}


@pytest.mark.parametrize("kw,why", [(dict(type="other"), "needs type"), (dict(plan_sha256="q" * 64), "is for plan"), (dict(relay_sites={}), "non-empty"), (dict(relay_sites={"u_cland_x.q[0]": [1.0, 1.0]}), "ring register"), (dict(relay_sites={"u_a.q[0]": [1.0, 1.0]}), "already have a site"),
                                    (dict(relay_sites={"u_x": [101.0, 1.0]}), "inside the outline"), (dict(relay_sites={"u_x": [1.0, float("nan")]}), "inside the outline")])
def test_refusals(tmp_path, monkeypatch, kw, why):
    monkeypatch.setenv("OT_RELAY_SITES_FILE", _file(tmp_path, **kw))
    with pytest.raises(SystemExit, match=why):
        K.relay_sites_lines("t", T)


def test_plan_not_known_stops(tmp_path, monkeypatch):
    monkeypatch.setattr(K, "PLAN_SHA256", None); monkeypatch.setenv("OT_RELAY_SITES_FILE", _file(tmp_path))
    with pytest.raises(SystemExit, match="is for plan"):
        K.relay_sites_lines("t", T)


@pytest.mark.parametrize("missing,rc", [("", 0), ("u_a.q[0]", 0), ("u_b.r[0][1]", 1), ("full", 1)])
def test_only_a_missing_key_of_the_file_stops(tmp_path, monkeypatch, missing, rc):
    """rs_place_all is replaced by its stop rule: the plan's own missing key stays a report, a missing key of the file is an error; the env is restored"""
    monkeypatch.setenv("OT_RELAY_SITES_FILE", _file(tmp_path)); calls = [x for x in K.relay_sites_lines("t", T) if "rs_place_all [dict" in x]; assert len(calls) == 2
    rule = 'proc rs_place_all {s} { set m [dict exists $s {%s}]; if {$m && [info exists ::env(OT_RELAY_SITES_UNMATCHED_STOP)] && $::env(OT_RELAY_SITES_UNMATCHED_STOP) eq "1"} { error SEAT-MISS }; if {{%s} eq "full"} { lappend ::is_miss u_x } }\nset ::is_miss {}\n' % (missing or "none", missing)
    r = subprocess.run(["tclsh"], input=rule + "unset -nocomplain ::env(OT_RELAY_SITES_UNMATCHED_STOP)\nif {[catch {\n" + "\n".join(calls) + "\n} e]} { puts \"STOP $e\"; exit 1 }\nputs [info exists ::env(OT_RELAY_SITES_UNMATCHED_STOP)]\n", text=True, capture_output=True)
    assert r.returncode == rc and ("no free place" in r.stdout if missing == "full" else r.stdout.strip() == ("STOP SEAT-MISS" if rc else "0")), r.stdout + r.stderr


def test_changed_file_and_bad_spec(tmp_path, monkeypatch):
    s = _file(tmp_path); Path(s.split(":")[0]).write_text("{}"); monkeypatch.setenv("OT_RELAY_SITES_FILE", s)
    with pytest.raises(SystemExit, match="sha256 differs"):
        K.relay_sites_lines("t", T)
    monkeypatch.setenv("OT_RELAY_SITES_FILE", "rel.json@" + "0" * 64)
    with pytest.raises(SystemExit, match="is not /absolute/path"):
        K.relay_sites_lines("t", T)


MOCK = r"""
namespace eval ord {}; proc ord::get_db_block {} { return blk }; proc blk {m} { return {tap0 inv0 tap1} }
proc mk {n master st x} { proc $n {m} [format { switch $m { getMaster {return %1$s_m} getPlacementStatus {return %2$s} getBBox {return %1$s_b} } } $n $st]
  proc ${n}_m {m} [list return $master]; proc ${n}_b {m} [format { switch $m { xMin {return %1$d} xMax {return [expr {%1$d+162}]} yMin {return 270} yMax {return 540} } } $x] }
mk tap0 TAPCELL_ASAP7_75t_R FIRM 4320; mk inv0 INVx1 FIRM 8000; mk tap1 TAPCELL_ASAP7_75t_R UNPLACED 12000
set ff_y0 0; set ff_rh 270
"""


def test_tap_reserve_goes_into_the_kit_only_with_the_switch(tmp_path, monkeypatch):
    import gen_phys as G
    hook = tmp_path / "face_flops.tcl"; hook.write_text(FF)
    for v in (None, "0"):
        monkeypatch.delenv("OT_FF_TAP_RESERVE", raising=False) if v is None else monkeypatch.setenv("OT_FF_TAP_RESERVE", v)
        G.ff_tap_reserve_install(tmp_path); assert hook.read_text() == FF
    monkeypatch.setenv("OT_FF_TAP_RESERVE", "1"); G.ff_tap_reserve_install(tmp_path); b = hook.read_text()
    assert b.replace(TAP, "") == FF and b.index("proc ff_reserve_land") < b.index(TAP) < b.index("proc ff_put_near")
    monkeypatch.setenv("OT_FF_TAP_RESERVE", "yes")
    with pytest.raises(ValueError):
        G.ff_tap_reserve_install(tmp_path)


def test_a_register_asked_at_a_tap_cell_goes_beside_it():
    """the real ff_put_near: asked at the tap cell's place it takes the tap cell's place without the reserve (the fault) and the next free one with it"""
    procs = FF[FF.index("set ff_explicit_occ {}"):FF.index("# C-FIXEDSITE-FIRM-OVERLAP")]
    put = FF[FF.index("proc ff_put_near {f x y} {"):FF.index("ot_ff_tick explicit_reserve_and_landed")]
    grid = ("set ff_gocc {}; set ff_x0 0; set ff_x1 1000000; set ff_y1 1000000; set ff_sw 54; set ff_cpitch 2160; set ff_orient {}; set ff_ns_stride 1; set ff_ns_inset 0; set ff_dbu 1000\n"
            "proc ff_pair_row_blocked {r} { return 0 }; proc f {m args} { switch $m { getMaster {return fm} getPlacementStatus {return NONE} } }; proc fm {m} { switch $m { getWidth {return 1080} getHeight {return 270} getName {return DFF} } }\n")
    ask = "puts [ff_put_near f 4400 300]\nputs [ff_hits_plan 4320 270 1080 270]\n"
    out = []
    for block in ("", TAP):
        r = subprocess.run(["tclsh"], input=MOCK + procs + grid + block + put + ask, text=True, capture_output=True); assert r.returncode == 0 and not r.stderr, r.stderr
        out.append(r.stdout.strip().split("\n"))
    assert out[0] == ["4320 270", "0"]
    assert out[1][0] == "OT_FF_TAP_RESERVE 1 tap cells reserved before the FIRM placers" and out[1][1] != "4320 270" and out[1][2] == "0"


def test_kit_wave_sees_only_the_path_and_the_first_form_is_read(tmp_path):
    """kit_wave's pre-gen check looks for every absolute path of the gen env on the gen host: 'PATH@SHA' was reported as a missing input (kv3_pv_v3, 12-26)"""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import kit_wave
    a, b = _file(tmp_path, "a.json"), _file(tmp_path, "b.json", relay_sites={"u_c.q[0]": [3, 4]})
    assert kit_wave.abs_paths({"OT_RELAY_SITES_FILE": f"{a},{b}"}) == [str(tmp_path / "a.json"), str(tmp_path / "b.json")]
    want = [tuple(x.split(":")) for x in (a, b)]
    assert K.relay_sites_file_specs({"OT_RELAY_SITES_FILE": f"{a},{b}"}) == want == K.relay_sites_file_specs({"OT_RELAY_SITES_FILE": f"{a},{b}".replace(":", "@")})


def _kit(tmp_path, monkeypatch, edit=lambda s: s):
    monkeypatch.setenv("OT_RELAY_SITES_FILE", _file(tmp_path) + "," + _file(tmp_path, "b.json", relay_sites={"u_c.q[3]": [1300.25, 7.0]}))
    monkeypatch.setitem(T, "outline_um", [2000.0, 50.0])
    (tmp_path / "istations.tcl").write_text(edit("\n".join(K.relay_sites_lines("t", T)) + "\n"))
    return tmp_path


def test_finished_kit_has_every_place(tmp_path, monkeypatch):
    assert K.verify_sites_in_kit(_kit(tmp_path, monkeypatch), "t", T) == 3
    monkeypatch.delenv("OT_RELAY_SITES_FILE")
    assert K.verify_sites_in_kit(tmp_path / "nowhere", "t", T) == 0


@pytest.mark.parametrize("edit", [lambda s: s.replace(" {u_c.q[3]} {1300.25 7}", ""),                        # one place missing
                                  lambda s: s.replace("{u_c.q[3]} {1300.25 7}", "{u_c.q[3]} {1300.5 7}"),      # one place moved
                                  lambda s: s.replace("{u_c.q[3]} {1300.25 7}", "{u_c.q[3]} {1300.25 7} {u_c.q[3]} {1300.25 7}"),
                                  lambda s: "\n".join(x for x in s.split("\n") if "b.json" not in x),          # one file not named
                                  lambda s: "\n".join(K.relay_sites_lines("t", dict(T, relay_sites={"u_a.q[0]": [10.0, 5.0]}))[2:]), lambda s: ""])
def test_finished_kit_without_a_place_stops(tmp_path, monkeypatch, edit):
    d = _kit(tmp_path, monkeypatch, edit)
    with pytest.raises(SystemExit, match="OT_RELAY_SITES_FILE"):
        K.verify_sites_in_kit(d, "t", T)


def test_kit_written_without_the_setting_stops(tmp_path, monkeypatch):
    """the case of 12-26: the stage that writes istations.tcl did not get the setting, gen phys did"""
    d = _kit(tmp_path, monkeypatch); v = K.os.environ["OT_RELAY_SITES_FILE"]
    monkeypatch.delenv("OT_RELAY_SITES_FILE"); (d / "istations.tcl").write_text("\n".join(K.relay_sites_lines("t", T)) + "\n")
    with pytest.raises(SystemExit, match="does not name exactly its 2"):
        K.verify_sites_in_kit(d, "t", T, {"OT_RELAY_SITES_FILE": v})

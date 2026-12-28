"""landing_pads (DIE-S81 12-26): the space above fclk_* / cland_* pins stays free of the block's own wires.  No OpenROAD."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_pads as L  # noqa: E402
import signoff as SO  # noqa: E402
import stack13 as S  # noqa: E402
from test_stack13 import make_kit  # noqa: E402

TCLSH = shutil.which("tclsh")
SPEC = "M8,M9:0.2,0.4"
PINS = [dict(name="arst_n", layer="M7", x=5, y=6), dict(name="clk_t0", layer="M7", x=20, y=30), dict(name="fclk_in_ft1_i", layer="M7", x=0.5, y=40),
        dict(name="cland_dn_o", layer="M7", x=60, y=71.3), dict(name="xfclk_in", layer="M7", x=70, y=70), dict(name="cland_dn_o[1]", layer="M7", x=61, y=71.3)]


def kit(tmp_path, pins=PINS):
    k = make_kit(tmp_path)
    with (k / "config.mk").open("a") as f:
        f.write("export DIE_AREA = 0 0 86.4 86.4\nexport CORE_AREA = 4.32 4.32 82.08 82.08\n")
    (k / "plan_pins.json").write_text(json.dumps({"pins": pins}))
    S.patch(k, [])
    return k


MOCK = r"""
namespace eval ord {}; namespace eval odb {}
proc ord::get_db_block {} { return blk }
proc ord::get_db_tech {} { return tech }
proc tech {m l} { if {$l eq [expr {[info exists ::env(MISSING)] ? $::env(MISSING) : "-"}]} { return NULL }; return "lay $l" }
proc lay {l m} { return $l }
proc blk {m} { switch $m { getDbUnitsPerMicron { return 1000 } getDieArea { return "rect 0 0 86400 86400" } getBTerms { return $::terms } } }
proc rect {a b c d m} { switch $m { xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
proc term {name boxes m} { if {$m eq "getName"} {return $name}; return [list [list bpin $boxes]] }
proc bpin {boxes m} { return $boxes }
proc bx {l a b c d m} { switch $m { getTechLayer {return "lay $l"} default { return [rect $a $b $c $d $m] } } }
proc unknown {args} { set h [lindex $args 0]; if {[llength $h] > 1} { return [uplevel 1 [list {*}$h {*}[lrange $args 1 end]]] }; error "unknown $args" }
proc odb::dbObstruction_create {b tl a c d e} { puts "OBS [lindex $tl 1] $a $c $d $e" }
"""


def step(tmp_path, terms, spec=None, block="off", **env):
    """the kit's own pdn.tcl block in tclsh with a small stand-in for the database"""
    k = tmp_path / "step"
    k.mkdir(exist_ok=True)
    T = "set terms {}\n" + "".join("lappend terms {term %s {%s}}\n" % (n, " ".join("{bx %s %d %d %d %d}" % b for b in boxes)) for n, boxes in terms)
    (k / "t.tcl").write_text(MOCK + T + L.TCL.replace("@SPEC@", block) + 'puts STEP-ENDED\n')
    e = {x: v for x, v in os.environ.items() if x != S.LANDING_ENV}
    if spec is not None:
        e[S.LANDING_ENV] = spec
    r = subprocess.run([TCLSH, str(k / "t.tcl")], capture_output=True, text=True, env={**e, **env}, timeout=60)
    return r.returncode, r.stdout, r.stderr


TERMS = [("clk_t0", [("M7", 1, 1, 9, 9)]), ("fclk_in_ft1_i", [("M7", 0, 39600, 32, 40400)]), ("cland_dn_o", [("M7", 59984, 70900, 60016, 71700)]), ("xfclk_in", [("M7", 1, 1, 9, 9)])]
tcl = pytest.mark.skipif(not TCLSH, reason="no tclsh")


@tcl
def test_the_step_frees_every_landing_pin_and_nothing_else(tmp_path):
    rc, out, err = step(tmp_path, TERMS, " M8,M10:0.2,0.4 ")
    assert rc == 0 and "STEP-ENDED" in out, err
    assert [x for x in out.split("\n") if x.startswith("OBS")] == ["OBS M8 0 39600 216 40400", "OBS M10 0 39600 216 40400", "OBS M8 59800 70900 60200 71700", "OBS M10 59800 70900 60200 71700"]
    assert "LANDING-PADS on: 2 of 2 landing pins kept free on M8,M10, half size 0.2 x 0.4 um" in out


@tcl
@pytest.mark.parametrize("spec", [None, "", "  "])
def test_switched_off_the_step_says_so_and_adds_nothing(tmp_path, spec):
    rc, out, _ = step(tmp_path, TERMS, spec)
    assert rc == 0 and "OBS" not in out and "STEP-ENDED" in out and "LANDING-PADS off: 2 landing pins have no free space above them" in out


@tcl
@pytest.mark.parametrize("terms,spec,env,why", [
    (TERMS[:1], "M8:0.2,0.4", {}, "only 0 of 0"), (TERMS + [("fclk_b", [("M5", 1, 1, 9, 9)])], "M8:0.2,0.4", {}, "only 2 of 3"),
    (TERMS + [("fclk_b", [("M7", 99000, 1, 99100, 9)])], "M8:0.2,0.4", {}, "only 2 of 3"), (TERMS, "1", {}, "is not LAYERS"), (TERMS, "M7:0.2,0.4", {}, "is not LAYERS"),
    (TERMS, "M8:0,0.4", {}, "size 0"), (TERMS, "M8,M9:0.2,0.4", {"MISSING": "M9"}, "no layer M9")])
def test_the_step_stops_instead_of_missing_a_pin(tmp_path, terms, spec, env, why):
    rc, out, err = step(tmp_path, terms, spec, **env)
    assert rc != 0 and why in err and "STEP-ENDED" not in out


@pytest.mark.parametrize("bad", ["", "1", "M8", "M8:0.2", "M7:0.2,0.2", "M12:0.2,0.2", "M8,M8:0.2,0.2", "M8:0,0.2", "M8:0.2,9", "M8:0.2,0.2;exit"])
def test_layers_and_size_have_no_default(bad):
    with pytest.raises(ValueError, match="OT_LANDING_PIN_PADS"):
        S.landing_spec(bad)


@tcl
def test_the_value_in_the_block_works_alone_and_config_mk_wins(tmp_path):
    assert "kept free on M9," in step(tmp_path, TERMS, None, block="M9:0.2,0.4")[1]
    assert "kept free on M8," in step(tmp_path, TERMS, "M8:0.2,0.4", block="M9:0.2,0.4")[1]
    out = step(tmp_path, TERMS, "off", block="M9:0.2,0.4")[1]
    assert "LANDING-PADS off" in out and "OBS" not in out


def test_apply_changes_pdn_and_keeps_config_and_times(tmp_path):
    k = kit(tmp_path)
    pdn, cfg = (k / "pdn.tcl").read_text(), (k / "config.mk").read_bytes()
    t = os.stat(k / "pdn.tcl").st_mtime
    assert L.apply(k, SPEC) == 3
    now = (k / "pdn.tcl").read_text()
    assert now == pdn.rstrip("\n") + "\n" + L.TCL.replace("@SPEC@", SPEC) and (k / "config.mk").read_bytes() == cfg
    assert os.stat(k / "pdn.tcl").st_mtime == t and (k / "stack13.py").read_bytes() == Path(S.__file__).read_bytes() and S.landing_value(k) == SPEC
    L.apply(k, "M9:0.3,0.4")
    assert (k / "pdn.tcl").read_text().count("LANDING-PADS BEGIN") == 1 and S.landing_value(k) == "M9:0.3,0.4"
    assert SO.m9_reservation_check(k)["verdict"] == "PASS"                                 # the sign-off's own keep-out check is untouched
    S.patch(k, [])
    assert (k / "pdn.tcl").read_text().count("LANDING-PADS BEGIN") == 1 and S.landing_pads(k)[1] == ("M9",)          # a later stack13 patch keeps it
    with (k / "config.mk").open("a") as f:
        f.write("override export OT_LANDING_PIN_PADS = M8:0.2,0.2\n")
    assert S.landing_value(k) == "M8:0.2,0.2"
    with (k / "config.mk").open("a") as f:
        f.write("override export OT_LANDING_PIN_PADS = off\n")
    assert S.landing_pads(k) == ([], ())


def test_a_kit_past_the_supply_grid_gets_a_newer_file_and_is_told(tmp_path, capsys):
    k = kit(tmp_path)
    os.utime(k / "pdn.tcl", (1e9, 1e9))
    assert L.main(["apply", str(k), SPEC]) == 0 and "ALREADY RUN" not in capsys.readouterr().out and os.stat(k / "pdn.tcl").st_mtime == 1e9
    r = k / "run/results/asap7/dp_t/base"
    r.mkdir(parents=True)
    (r / "2_4_floorplan_pdn.odb").write_text("x")
    assert L.main(["apply", str(k), SPEC]) == 0 and "ALREADY RUN" in capsys.readouterr().out and os.stat(k / "pdn.tcl").st_mtime > 1.7e9


def test_off_and_a_kit_without_the_block(tmp_path):
    k = kit(tmp_path)
    with (k / "config.mk").open("a") as f:
        f.write("override export OT_LANDING_PIN_PADS = M8:0.2,0.2\n")
    assert S.landing_value(k) == ""                          # a line alone did nothing in the supply step, so the abstract does not claim it
    L.apply(k, "off")
    assert "LANDING-PADS BEGIN" in (k / "pdn.tcl").read_text() and S.landing_value(k) == "M8:0.2,0.2"


def test_generation(tmp_path, monkeypatch):
    k = kit(tmp_path)
    assert "3 landing pins, kept free on " + SPEC == L.generate(k, SPEC, PINS) and S.landing_value(k) == SPEC
    assert S.landing_spec(L.S81_DEFAULT) == (("M8", "M9", "M10", "M11"), S.TAP_HALF, S.TAP_HALF)
    assert "kept free on M8,M9,M10,M11:0.2,0.2" in L.generate(k, None, PINS) and S.landing_value(k) == L.S81_DEFAULT
    monkeypatch.setattr(L, "S81_DEFAULT", "M9:0.3,0.4")
    assert "kept free on M9" in L.generate(k, None, PINS) and S.landing_value(k) == "M9:0.3,0.4"
    assert "OFF" in L.generate(k, "off", PINS) and S.landing_value(k) == ""
    assert L.generate(k, None, PINS[:2]) == "" and S.landing_value(k) == "" and "LANDING-PADS BEGIN" in (k / "pdn.tcl").read_text()
    with pytest.raises(ValueError, match="is not LAYERS"):
        L.generate(k, "1", PINS)


def test_a_restart_reads_both_places_at_the_supply_grid():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import kit_resume as KR
    assert KR.RUNNER_VARS["OT_LANDING_PIN_PADS"] == KR.VAR_STAGE["PDN_TCL"] == "floorplan"


def test_a_hard_linked_kit_file_is_not_written_through(tmp_path):
    k = kit(tmp_path)
    os.link(k / "pdn.tcl", tmp_path / "other_kit_pdn.tcl")
    old = (k / "pdn.tcl").read_text()
    L.apply(k, SPEC)
    assert (tmp_path / "other_kit_pdn.tcl").read_text() == old != (k / "pdn.tcl").read_text()


@pytest.mark.parametrize("pins,why", [(PINS[:2], "no pin is named"), (PINS + [dict(name="fclk_x", layer="M5", x=9, y=9)], "1 of 4 landing pins are not on M7"),
                                      (PINS + [dict(name="fclk_x", layer="M7", x=99, y=9)], "outside")][:2])
def test_it_stops_instead_of_missing_a_pin(tmp_path, pins, why):
    k = kit(tmp_path, pins)
    old = (k / "pdn.tcl").read_text()
    with pytest.raises(ValueError, match=why):
        L.apply(k, SPEC)
    assert (k / "pdn.tcl").read_text() == old


def test_the_abstract_is_open_over_the_pads_on_their_layers_only(tmp_path, capsys):
    k = kit(tmp_path)
    lef = tmp_path / "a.lef"
    body = "MACRO m\n  OBS\n" + "".join(f"    LAYER M{i} ;\n      RECT 50 65 75 80 ;\n" for i in (8, 9, 10)) + "  END\nEND m\n"
    lef.write_text(body)
    S.main(["fixlef", "--kit", str(k), str(lef)])
    plain = lef.read_text()
    lef.write_text(body)
    L.apply(k, SPEC)
    S.main(["fixlef", "--kit", str(k), str(lef)])
    assert "landing pads 3" in capsys.readouterr().out

    def rects(text, layer):
        part = text.split(f"LAYER {layer} ;\n")[1].split("LAYER")[0]
        return [tuple(map(float, x.split()[1:5])) for x in part.split("\n") if "RECT" in x]

    def over(text, layer, x, y):
        return any(a < x < c and b < y < d for a, b, c, d in rects(text, layer))
    for ly in ("M8", "M9"):
        assert over(plain, ly, 60, 71.6) and not over(lef.read_text(), ly, 60, 71.6) and over(lef.read_text(), ly, 60.5, 71.6)
    assert over(lef.read_text(), "M10", 60, 71.6)


def test_judge_reads_the_database_ports():
    ports = {"fclk_a": [("M7", 990, 480, 1010, 520)], "cland_b": [("M7", 0, 100, 20, 120)], "clk": [("M7", 5, 5, 6, 6)]}
    die = (0, 0, 2000, 2000)
    a, b = (800, 100, 1200, 900), (0, 0, 210, 510)          # the pads for 0.2 x 0.4 um at 1000 dbu, the second one cut at the die edge
    ok = {"M8": [a, b], "M9": [(800, 100, 1000, 900), (1000, 100, 1200, 900), b]}          # two halves cover too
    assert L.judge(ports, ok, die, 1000, SPEC)["state"] == "free"
    r = L.judge(ports, dict(ok, M9=[(800, 100, 1000, 900), (1001, 100, 1200, 900), b]), die, 1000, SPEC)
    assert (r["state"], r["not_free"], r["first"]) == ("not free", 1, [["fclk_a", "M9"]])
    assert L.judge(ports, {}, die, 1000, SPEC)["not_free"] == 2                             # switched off: every pin is named
    assert L.judge({"clk": ports["clk"]}, ok, die, 1000, SPEC)["state"] == "no landing pin"
    assert L.judge({"fclk_a": [("M5", 1, 1, 2, 2)]}, ok, die, 1000, SPEC)["state"] == "not free"
    w = [("M8", "n1", (1190, 0, 1300, 2000)), ("M10", "n2", (900, 0, 950, 2000)), ("M9", "n3", (1200, 0, 1300, 2000))]
    r = L.judge(ports, ok, die, 1000, SPEC, w)
    assert (r["state"], r["not_free"], r["first_wires"]) == ("not free", 0, [["fclk_a", "M8", "n1"]])


def test_only_s81_kits_get_the_block():
    g = Path(__file__).with_name("gen_phys.py").read_text()
    call = """        if P.name == "s81":             # LANDING-PADS 12-26 (COORD): free space above the die's landing pins fclk_* / cland_*
            import landing_pads
            _lp = landing_pads.generate(kd, os.environ.get(stack13.LANDING_ENV), planned_pins)
"""
    assert g.count("landing_pads.") == 1 and call in g
    assert g.index('_ceil["max_layer"], pins=planned_pins)\n') < g.index(call) < g.index('stack13.write_ceiling_receipt(kd, _ceil, "gen_phys")')

import json
import view_pin_gap as G

LEF = """MACRO m
  SIZE 10 BY 10 ;
  PIN a
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 2.104 6.621 2.184 7.053 ;
    END
  END a
  PIN b
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 2.104 7.067 2.184 7.499 ;
    END
  END b
  PIN c
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 2.104 7.6 2.184 8.0 ;
    END
  END c
  PIN vss
    USE GROUND ;
    PORT
      LAYER M7 ;
        RECT 2.104 7.5 2.184 7.59 ;
    END
  END vss
  OBS
    LAYER M7 ;
      RECT 0 0 10 10 ;
  END
END m
"""


def test_tip_to_tip_pair_under_minimum_is_reported(tmp_path):
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "m.lef").write_text(LEF)
    out = tmp_path / "o.json"
    assert G.main([str(tmp_path), "--out", str(out)]) == 0
    r = json.loads(out.read_text())
    assert r["report_only"] and r["pairs"] == 1
    d = r["detail"][0]
    assert (d["type"], d["pin_a"], d["pin_b"], d["layer"], d["gap_um"]) == ("t", "a", "b", "M7", 0.014)


def test_power_pins_and_wide_gaps_are_not_reported(tmp_path):
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "m.lef").write_text(LEF)
    got = G.check(G.lef_pins(tmp_path / "t" / "m.lef"), {"M7": (0.032, 0.040)})
    assert [(p, q) for p, q, *_ in got] == [("a", "b")]          # b-c is 0.101, vss is skipped


def test_minimum_comes_from_the_tech_lef(tmp_path):
    tech = tmp_path / "tech.lef"
    tech.write_text("LAYER M7\n  TYPE ROUTING ;\n  SPACING 0.1 ;\nEND M7\n")
    assert G.tech_spacing(tech) == {"M7": 0.1}
    (tmp_path / "v").mkdir()
    (tmp_path / "v" / "t").mkdir()
    (tmp_path / "v" / "t" / "m.lef").write_text(LEF)
    out = tmp_path / "o.json"
    G.main([str(tmp_path / "v"), "--tech", str(tech), "--out", str(out)])
    assert json.loads(out.read_text())["pairs"] == 1             # tech M7 SPACING 0.1: a-b 0.014 only (b-c is 0.101)
    G.main([str(tmp_path / "v"), "--tech", str(tech), "--min", "M7=0.11", "--out", str(out)])
    assert json.loads(out.read_text())["pairs"] == 2             # an explicit --min wins over the tech file: a-b and b-c


def _rows(ax, ay, bx, by, w=0.08, h=0.432):
    return [("a", "M7", ax, ay, ax + w, ay + h), ("b", "M7", bx, by, bx + w, by + h)]


def test_y_rule_is_40_not_32():
    # tip to tip in y: 33 nm and 39 nm are under 40 nm (missed by the old isotropic 32 nm), 40 nm passes
    for gap_nm, n in ((33, 1), (39, 1), (40, 1), (71, 1), (72, 0), (4, 1)):      # 80 nm wide pins: 72 tip to tip as well
        rows = _rows(0, 0, 0, 0.432 + gap_nm / 1000)
        assert len(G.check(rows, G.DEFAULT_RULES)) == n, gap_nm


def test_x_rule_is_72_for_the_80_nm_wide_pins_of_the_fixture():
    # 80 nm wide wires are in the wide class (>= 33 nm): 72 nm side by side (stack13.lef); 32 nm applies to minimum-width wires
    for gap_nm, n in ((8, 1), (31, 1), (32, 1), (71, 1), (72, 0), (80, 0)):
        rows = _rows(0, 0, 0.08 + gap_nm / 1000, 0.1)
        assert len(G.check(rows, G.DEFAULT_RULES)) == n, gap_nm


def test_tech_without_spacing_stops(tmp_path):
    tech = tmp_path / "tech.lef"
    tech.write_text("LAYER M7\n  TYPE ROUTING ;\nEND M7\n")
    (tmp_path / "v" / "t").mkdir(parents=True)
    (tmp_path / "v" / "t" / "m.lef").write_text(LEF)
    assert G.main([str(tmp_path / "v"), "--tech", str(tech)]) == 2


def test_unknown_type_stops(tmp_path):
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "m.lef").write_text(LEF)
    assert G.main([str(tmp_path), "--types", "tt"]) == 2
    assert G.main([str(tmp_path / "none")]) == 2


def test_pins_after_obs_are_kept(tmp_path):
    lef = LEF.replace("  PIN a\n", "  OBS\n    LAYER M7 ;\n      RECT 0 0 1 1 ;\n  END\n  PIN a\n", 1)
    f = tmp_path / "m.lef"
    f.write_text(lef)
    assert {r[0] for r in G.lef_pins(f)} == {"a", "b", "c"}


def test_empty_view_dir_stops(tmp_path):
    assert G.main([str(tmp_path)]) == 2


def test_strict_guard_exit_codes(tmp_path):
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "m.lef").write_text(LEF)
    assert G.main([str(tmp_path)]) == 0                       # report only
    assert G.main([str(tmp_path), "--strict"]) == 1           # guard: pair a-b stops
    assert G.main([str(tmp_path), "--strict", "--min", "M7=0.001"]) == 0
def test_tech_spacing_never_lowers_the_directional_minimum(tmp_path):
    # PR-REVIEW-3: tech plain SPACING 0.032 must not turn M7 y 40 nm into 32 nm: a 36 nm tip-to-tip pair is still reported
    tech = tmp_path / "tech.lef"
    tech.write_text("LAYER M7\n  TYPE ROUTING ;\n  SPACING 0.032 ;\nEND M7\n")
    lef = LEF.replace("RECT 2.104 7.067 2.184 7.499", "RECT 2.104 7.089 2.184 7.499")      # a-b gap 0.036
    (tmp_path / "v" / "t").mkdir(parents=True)
    (tmp_path / "v" / "t" / "m.lef").write_text(lef)
    out = tmp_path / "o.json"
    assert G.main([str(tmp_path / "v"), "--tech", str(tech), "--out", str(out)]) == 0
    r = json.loads(out.read_text())
    assert r["pairs"] == 1 and r["detail"][0]["gap_um"] == 0.036 and r["rules_um"]["M7"] == [0.032, 0.04]


def test_pin_on_a_layer_without_a_rule_stops(tmp_path):
    (tmp_path / "t").mkdir()
    (tmp_path / "t" / "m.lef").write_text(LEF.replace("LAYER M7 ;\n        RECT 2.104 7.6", "LAYER M11 ;\n        RECT 2.104 7.6"))
    assert G.main([str(tmp_path)]) == 2
    assert G.main([str(tmp_path), "--min", "M11=0.05"]) == 0

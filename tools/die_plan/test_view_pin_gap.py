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
    got = G.check(G.lef_pins(tmp_path / "t" / "m.lef"), {"M7": 0.032})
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

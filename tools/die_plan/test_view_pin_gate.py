"""view_pin_gate: a closed view's M4-M9 signal pin rectangles must equal the database's (kit4n: 24 nm-wide stale boxes)."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import view_pin_gate as G  # noqa: E402

LEF = """MACRO m
  PIN rst_start_raw_5
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 764.048 216.048 764.080 216.480 ;
    END
  END rst_start_raw_5
  PIN d\\[0\\]
    PORT
      LAYER M5 ;
        RECT 1.000 2.000 1.100 3.000 ;
    END
  END d\\[0\\]
  PIN VDD
    USE POWER ;
    PORT
      LAYER M7 ;
        RECT 0.000 0.000 9.000 0.100 ;
    END
  END VDD
  PIN lowpin
    PORT
      LAYER M3 ;
        RECT 5.000 5.000 5.100 5.100 ;
    END
  END lowpin
  OBS
    LAYER M7 ;
      RECT 0.000 0.000 1.000 1.000 ;
END m
"""


def dump(prefix="", pins=None, sha="a" * 64):
    p = pins or [["rst_start_raw_5", "M7", 764048, 216048, 764080, 216480, "SIGNAL"],
                 ["d[0]", "M5", 1000, 2000, 1100, 3000, "SIGNAL"],
                 ["VDD", "M7", 0, 0, 9000, 100, "POWER"],
                 ["lowpin", "M3", 1, 2, 3, 4, "SIGNAL"]]          # M3: not compared
    return dict(schema=G.SCHEMA, odb_sha256=sha, dbu=1000, pins=[[prefix + r[0]] + r[1:] for r in p])


def test_equal_passes_and_pg_obs_low_layers_ignored():
    r = G.compare(LEF, dump())
    assert r["status"] == "PASS" and r["lef_pins"] == 2 == r["db_pins"] and r["diffs"] == []


def test_dbu_scaling():
    d = dump()
    d["dbu"] = 2000
    d["pins"] = [[p[0], p[1], *[v * 2 for v in p[2:6]], p[6]] for p in d["pins"]]
    assert G.compare(LEF, d)["status"] == "PASS"


def test_pin_24nm_wider_fails_naming_the_pin():
    lef = LEF.replace("RECT 764.048", "RECT 764.024")
    r = G.compare(lef, dump())
    assert r["status"] == "FAIL" and [(x["layer"], x["pin"]) for x in r["diffs"]] == [("M7", "rst_start_raw_5")]
    assert r["diffs"][0]["lef"] == [(764024, 216048, 764080, 216480)]
    assert "M7 rst_start_raw_5" in G.diff_text(r)


def test_missing_pin_fails_both_ways():
    d = dump()
    d["pins"] = d["pins"][1:]
    r = G.compare(LEF, d)
    assert r["status"] == "FAIL" and r["diffs"][0]["pin"] == "rst_start_raw_5" and r["diffs"][0]["db"] == []
    r = G.compare(LEF.replace("  PIN d", "  PIN dX").replace("END d", "END dX"), dump())      # db has a pin the view lacks
    assert r["status"] == "FAIL" and {x["pin"] for x in r["diffs"]} == {"d[0]", "dX[0]"}


def test_name_prefix_mapping():
    assert G.compare(LEF, dump(prefix="ot_fwb_n_"))["status"] == "PASS"
    assert G.compare(LEF, dump(prefix="other_"))["status"] == "FAIL"


def test_polygon_on_compared_layer_fails():
    lef = LEF.replace("RECT 1.000 2.000 1.100 3.000 ;", "POLYGON 1 2 1.1 2 1.1 3 ;")
    r = G.compare(lef, dump())
    assert r["status"] == "FAIL" and r["polygons"] == 1


def mk(tmp_path, lef, d, odb_sha="a" * 64):
    (tmp_path / "v.lef").write_text(lef)
    (tmp_path / "t.pins.json").write_text(json.dumps(d))
    return {"t": dict(source="closed view", path=str(tmp_path / "v.lef"), block_metal_obs=dict(odb_sha256=odb_sha))}


def test_gate_pass_records_shas_and_counts(tmp_path):
    ab = mk(tmp_path, LEF, dump())
    r = G.gate(ab, tmp_path)
    t = r["types"]["t"]
    assert r["status"] == "PASS" and t["view_sha256"] == hashlib.sha256(LEF.encode()).hexdigest()
    assert t["odb_sha256"] == "a" * 64 and (t["lef_pins"], t["db_pins"]) == (2, 2)


def test_gate_refuses_with_pin_names_and_waiver_records(tmp_path):
    ab = mk(tmp_path, LEF.replace("RECT 764.048", "RECT 764.024"), dump())
    with pytest.raises(SystemExit) as e:
        G.gate(ab, tmp_path)
    assert "rst_start_raw_5" in str(e.value) and "view pin gate FAIL" in str(e.value)
    r = G.gate(ab, tmp_path, waived=("t",))
    assert r["status"] == "WAIVED" and r["waived"] == ["t"] and r["types"]["t"]["waived"] and r["types"]["t"]["n_diffs"] == 1
    with pytest.raises(SystemExit):                                  # a waiver for a type that has no closed view is a typo
        G.gate(ab, tmp_path, waived=("nope",))


def test_gate_refuses_dump_of_another_database(tmp_path):
    ab = mk(tmp_path, LEF, dump(sha="b" * 64))
    with pytest.raises(SystemExit) as e:
        G.gate(ab, tmp_path)
    assert "block-metal map" in str(e.value)


def test_gate_unverified_without_dir_or_dump_and_require(tmp_path):
    ab = mk(tmp_path, LEF, dump())
    assert G.gate(ab, None)["status"] == "UNVERIFIED"
    (tmp_path / "t.pins.json").unlink()
    assert G.gate(ab, tmp_path)["status"] == "UNVERIFIED"
    with pytest.raises(SystemExit):
        G.gate(ab, tmp_path, require=True)


def test_die_trial_wires_the_gate():
    src = (H / "die_trial.py").read_text()
    assert 'view_pin_gate.gate(ab, view_pins, view_pin_waiver, view_pins_require)' in src
    assert "view_pins=a.view_pins" in src and "--allow-view-pin-mismatch" in src

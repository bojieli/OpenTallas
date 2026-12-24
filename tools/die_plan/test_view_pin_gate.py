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


# ---- PR-REVIEW #1023: every branch of the gate must be able to turn a test red ----
def test_polygon_only_difference_is_fail():
    lef = LEF.replace("  OBS", "  PIN poly\n    PORT\n      LAYER M6 ;\n        POLYGON 1 2 1.1 2 1.1 3 ;\n    END\n  END poly\n  OBS")
    d = dump()
    r = G.compare(lef, d)
    assert r["diffs"] == [] and r["polygons"] == 1 and r["status"] == "FAIL"
    assert "POLYGON" in G.diff_text(r)


def test_m4_and_m9_pins_are_compared_and_m10_is_not():
    lef = LEF.replace("  OBS", "".join(f"  PIN p{L}\n    PORT\n      LAYER {L} ;\n        RECT 1.000 1.000 1.100 1.200 ;\n    END\n  END p{L}\n"
                                        for L in ("M4", "M9", "M10")) + "  OBS")
    d = dump()
    d["pins"] += [[f"p{L}", L, 1000, 1000, 1100, 1200, "SIGNAL"] for L in ("M4", "M9", "M10")]
    assert G.compare(lef, d)["status"] == "PASS" and G.compare(lef, d)["lef_pins"] == 4
    for L in ("M4", "M9"):
        d2 = json.loads(json.dumps(d))
        for p in d2["pins"]:
            if p[0] == f"p{L}":
                p[4] += 24
        r = G.compare(lef, d2)
        assert r["status"] == "FAIL" and [(x["layer"], x["pin"]) for x in r["diffs"]] == [(L, f"p{L}")]
    d3 = json.loads(json.dumps(d))
    d3["pins"][-1][4] += 24                                          # M10: outside M4-M9, not compared
    assert G.compare(lef, d3)["status"] == "PASS"


def test_rounding_lef_and_db_nm():
    lef = LEF.replace("RECT 1.000 2.000 1.100 3.000", "RECT 1.001 2.000 1.100 3.000")      # 1.001 * 1000 = 1000.99999..: round, not truncate
    d = dump()
    d["pins"][1][2] = 1001
    assert G.compare(lef, d)["status"] == "PASS"
    d = dump()
    d["dbu"] = 2000
    d["pins"] = [[p[0], p[1], *[v * 2 for v in p[2:6]], p[6]] for p in d["pins"]]
    d["pins"][1][2] = 2003                                          # 1001.5 nm -> 1002, not 1001
    lef = LEF.replace("RECT 1.000 2.000 1.100 3.000", "RECT 1.002 2.000 1.100 3.000")
    assert G.compare(lef, d)["status"] == "PASS"


def test_gate_schema_check(tmp_path):
    d = dump()
    d["schema"] = "other/1"
    with pytest.raises(SystemExit) as e:
        G.gate(mk(tmp_path, LEF, d), tmp_path)
    assert "not a ot_view_pins/1 dump" in str(e.value)


def test_gate_unused_waiver_is_refused_on_a_passing_kit(tmp_path):
    ab = mk(tmp_path, LEF, dump())
    with pytest.raises(SystemExit) as e:
        G.gate(ab, tmp_path, waived=("nope",))
    assert "no closed view" in str(e.value) and "nope" in str(e.value)


def test_gate_only_closed_views_are_checked(tmp_path):
    ab = mk(tmp_path, LEF, dump())
    ab["plan_type"] = dict(source="plan abstract")                  # no path, no dump: must not be looked at
    ab["other_view"] = dict(source="closed view", path=str(tmp_path / "v.lef"))
    r = G.gate(ab, tmp_path)
    assert sorted(r["types"]) == ["other_view", "t"] and "plan_type" not in r["types"]
    with pytest.raises(SystemExit):
        G.gate(ab, tmp_path, waived=("plan_type",))


def test_gate_view_file_must_be_the_bytes_the_kit_read(tmp_path):
    ab = mk(tmp_path, LEF, dump())
    ab["t"]["source_lef_sha256"] = hashlib.sha256(LEF.encode()).hexdigest()
    assert G.gate(ab, tmp_path)["status"] == "PASS"
    ab["t"]["source_lef_sha256"] = "0" * 64
    with pytest.raises(SystemExit) as e:
        G.gate(ab, tmp_path)
    assert "not the bytes the kit read" in str(e.value)


def test_gate_waived_status_and_mixed_statuses(tmp_path):
    ab = mk(tmp_path, LEF.replace("RECT 764.048", "RECT 764.024"), dump())
    (tmp_path / "u.lef").write_text(LEF)
    ab["u"] = dict(source="closed view", path=str(tmp_path / "u.lef"), block_metal_obs=dict(odb_sha256="a" * 64))
    (tmp_path / "u.pins.json").write_text(json.dumps(dump()))
    r = G.gate(ab, tmp_path, waived=("t",))
    assert r["status"] == "WAIVED" and r["types"]["u"]["status"] == "PASS" and r["types"]["t"]["status"] == "FAIL"
    ab["w"] = dict(source="closed view", path=str(tmp_path / "u.lef"))          # no dump for w: the whole kit is not PASS
    assert G.gate(ab, tmp_path, waived=("t",))["status"] == "UNVERIFIED"


def test_check_cli_exit_codes(tmp_path, capsys):
    (tmp_path / "v.lef").write_text(LEF)
    (tmp_path / "d.json").write_text(json.dumps(dump()))
    assert G.main(["check", "--lef", str(tmp_path / "v.lef"), "--dump", str(tmp_path / "d.json")]) == 0
    assert G.main(["check", "--lef", str(tmp_path / "v.lef"), "--dump", str(tmp_path / "d.json"), "--odb-sha256", "b" * 64]) == 1
    (tmp_path / "v2.lef").write_text(LEF.replace("RECT 764.048", "RECT 764.024"))
    assert G.main(["check", "--lef", str(tmp_path / "v2.lef"), "--dump", str(tmp_path / "d.json")]) == 1
    assert '"FAIL"' in capsys.readouterr().out


# ---- the kit's own path: write_kit runs the gate with the flags main gave it, and records what it returned ----
def test_write_kit_runs_the_gate_and_records_its_result(tmp_path):
    from unittest import mock
    import test_die_trial_die_cells_record as W
    seen = {}

    def fake(ab, directory, waived=(), require=False):
        seen.update(directory=directory, waived=waived, require=require, ab=ab)
        return dict(status="WAIVED", marker="from-gate")
    with mock.patch.object(G, "gate", fake):
        kit = W._run_write_kit(tmp_path / "kit", None, [], view_pins="/pins", view_pins_require=True, view_pin_waiver=("a", "b"))
    assert kit["view_pins"] == dict(status="WAIVED", marker="from-gate")
    assert (seen["directory"], seen["waived"], seen["require"]) == ("/pins", ("a", "b"), True) and seen["ab"] == {}


def test_write_kit_stops_when_the_gate_refuses(tmp_path):
    from unittest import mock
    import test_die_trial_die_cells_record as W
    with mock.patch.object(G, "gate", side_effect=SystemExit("view pin gate FAIL")), pytest.raises(SystemExit, match="view pin gate FAIL"):
        W._run_write_kit(tmp_path / "kit", None, [])
    assert not (tmp_path / "kit" / "kit.json").exists()


def test_write_kit_without_flags_is_unverified(tmp_path):
    import test_die_trial_die_cells_record as W
    kit = W._run_write_kit(tmp_path / "kit", None, [])
    assert kit["view_pins"]["status"] == "UNVERIFIED" and kit["view_pins"]["dir"] is None


def test_main_hands_the_flags_to_write_kit(tmp_path, monkeypatch):
    import die_trial as DT
    got = {}
    meta = {k: {} for k in ("die", "parts", "types", "closed_views", "hard_cores", "clock_tree", "grt", "psm", "sta")}
    monkeypatch.setattr(DT, "write_kit", lambda plan, out, *a, **k: got.update(k) or dict(meta))
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    DT.main(["kit", str(plan), "--out", str(tmp_path / "k"), "--view-pins", "/d", "--view-pins-require",
             "--allow-view-pin-mismatch", "x", "--allow-view-pin-mismatch", "y"])
    assert (got["view_pins"], got["view_pins_require"], got["view_pin_waiver"]) == ("/d", True, ("x", "y"))
    got.clear()
    DT.main(["kit", str(plan), "--out", str(tmp_path / "k2")])
    assert (got["view_pins"], got["view_pins_require"], got["view_pin_waiver"]) == (None, False, ())


def test_prefix_is_stripped_only_onto_a_lef_pin():
    d = dump(prefix="ot_fwb_n_")
    d["pins"].append(["ot_fwb_n_extra", "M6", 1, 2, 3, 4, "SIGNAL"])
    r = G.compare(LEF, d)
    assert r["status"] == "FAIL" and [x["pin"] for x in r["diffs"]] == ["ot_fwb_n_extra"]

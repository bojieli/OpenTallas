import json
import pytest
import clock_pin_access as C

LEF = """MACRO m
  PIN clk[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 15.108 30.000 15.156 30.480 ;
        RECT 4.464 29.365 15.960 30.899 ;
    END
  END clk[0]
  PIN other
    PORT
      LAYER M5 ;
        RECT 1 1 2 2 ;
    END
  END other
END m
"""
REAL = [["M5", 15108, 30000, 15156, 30480]]


def test_extra_port_covering_the_real_pin_is_cut_back():
    new, rep = C.reconcile_pin(LEF, "clk[0]", REAL)
    assert rep == dict(kept=1, cut=1, removed=0)
    assert "4.464" not in new and new.count("RECT 15.108 30.000 15.156 30.480") == 2
    assert "RECT 1 1 2 2" in new                       # other pins untouched


def test_port_touching_no_real_shape_is_removed_and_empty_pin_refused():
    new, rep = C.reconcile_pin(LEF, "clk[0]", [["M5", 15108, 30000, 15156, 30480], ])
    new2, rep2 = C.reconcile_pin(new, "clk[0]", REAL)
    assert rep2 == dict(kept=2, cut=0, removed=0)       # idempotent
    with pytest.raises(ValueError):
        C.reconcile_pin(LEF, "clk[0]", [["M5", 0, 0, 10, 10]])


def test_layers_without_real_shapes_untouched():
    t = LEF.replace("LAYER M5 ;", "LAYER M6 ;")
    new, rep = C.reconcile_pin(t, "clk[0]", REAL)
    assert new == t and rep == dict(kept=0, cut=0, removed=0)


def test_narrow_pin_has_no_entry_plan():
    assert C.plan_entry((0, 0, 48, 480), lambda y: False) is None


def test_wide_pin_entry_reproduces_the_bftile_clk_c6_geometry():
    # sstn_base566 ck at the u_u_t8 site: M5 541.548..541.668 x 101.112..101.592; the M6 tracks inside and above the pin carry PG
    # in this fixture, the free one is the track 24 nm below (the build5 ECO: V5 at (541608, 101088), M5 patch -60..60 x -28..80)
    p = C.plan_entry((541548, 101112, 541668, 101592), lambda y: y >= 101120)
    assert p["via"] == (541608, 101088)
    assert p["patch"] == (541548, 101060, 541668, 101168)


def test_entry_inside_the_pin_needs_no_patch_and_all_blocked_raises():
    p = C.plan_entry((0, 1000, 120, 1480), lambda y: False)
    assert p["patch"] is None and 1000 <= p["track_y"] <= 1480
    with pytest.raises(ValueError):
        C.plan_entry((0, 1000, 120, 1480), lambda y: True)


def test_cli_reconcile(tmp_path):
    a, b, p = tmp_path / "a.lef", tmp_path / "b.lef", tmp_path / "p.json"
    a.write_text(LEF)
    p.write_text(json.dumps({"clk[0]": {"pin": REAL}}))
    assert C.main(["reconcile", "--lef", str(a), "--pins", str(p), "--out", str(b)]) == 0
    assert "4.464" not in b.read_text()
    with pytest.raises(SystemExit):
        C.main(["reconcile", "--lef", str(a), "--pins", str(p), "--out", str(a)])


def test_stage_kit_in_place_idempotent_with_receipt(tmp_path):
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros" / "m.lef").write_text(LEF)
    pins = tmp_path / "pins.json"
    pins.write_text(json.dumps({"clk[0]": {"pin": REAL}}))
    r1 = C.stage_kit(tmp_path, {"m": pins})
    assert r1[0]["lef_sha256_before"] != r1[0]["lef_sha256_after"] and r1[0]["pins"]["clk[0]"]["cut"] == 1
    r2 = C.stage_kit(tmp_path, {"m": pins})
    assert r2[0]["lef_sha256_before"] == r2[0]["lef_sha256_after"] == r1[0]["lef_sha256_after"]
    assert json.loads((tmp_path / "clock_pin_access.json").read_text())["rows"][0]["master"] == "m"
    with pytest.raises(ValueError):
        C.stage_kit(tmp_path, {"nope": pins})

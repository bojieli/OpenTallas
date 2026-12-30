import pdn_obs_overcount as P


def view(obs):
    body = "".join("    LAYER %s ;\n      RECT %s ;\n" % o for o in obs)
    return ("MACRO m\n  SIZE 10 BY 10 ;\n  PIN VSS\n    USE GROUND ;\n    PORT\n      LAYER M5 ;\n"
            "      RECT 1.0 0.0 1.1 10.0 ;\n    END\n  END VSS\n  OBS\n" + body + "  END\nEND m\n")


def test_over_count_is_split_with_coverage_unchanged():
    # M6 and M7 each cover 60 % of the pin, the same 60 %: pdngen sums 120 %, the pin is 40 % open
    text = view([("M6", "0 0 2 6"), ("M7", "0 0 2 6"), ("M7", "3 0 4 1")])
    new, moved, rep = P.split(text)
    assert rep["pins_over"] == 1 and [l for l, _ in moved] == ["M7"]
    P.check(text, new, moved, "M5")


def test_view_pdngen_accepts_is_untouched():
    assert P.split(view([("M6", "0 0 2 3"), ("M7", "0 0 2 3")])) is None


def test_really_covered_pin_is_left_to_pdngen():
    assert P.split(view([("M6", "0 0 2 6"), ("M7", "0 6 2 10")])) is None


def test_lost_coverage_is_caught():
    text = view([("M6", "0 0 2 6"), ("M7", "0 0 2 6")])
    new, moved, _ = P.split(text)
    try:
        P.check(text, new, [], "M5")
    except SystemExit:
        return
    raise AssertionError("dropping the moved obstructions was not noticed")


def test_kit_views_keep_their_bytes_and_database_sidecar(tmp_path):
    import hashlib
    import merged_gds_drc as M
    text = view([("M6", "0 0 2 6"), ("M7", "0 0 2 6")])
    (tmp_path / "macros").mkdir()
    lef = tmp_path / "macros" / "m.lef"
    lef.write_text(text)
    db = "a" * 64
    (tmp_path / "macros" / "m.odb.sha").write_text("%s %s\n" % (db, hashlib.sha256(text.encode()).hexdigest()))
    (tmp_path / "config.mk").write_text("export ADDITIONAL_LEFS = /work/macros/m.lef /work/macros/m.lefx\n")
    (tmp_path / "pdn.tcl").write_text("define_pdn_grid -macro -name g\n")
    P.main(str(tmp_path))
    assert lef.read_text() == text
    assert M.view_source(lef) == (db, None)
    assert "/work/macros_pdn/m.lef /work/macros/m.lefx" in (tmp_path / "config.mk").read_text()
    assert (tmp_path / "macros_pdn" / "m.lef").read_text() != text
    assert (tmp_path / "pdn.tcl").read_text().startswith("source /work/pdn_obs_moved.tcl\n")


def test_layer_rule_on_obstruction_is_left_alone():
    text = view([("M6", "0 0 2 6"), ("M7", "0 0 2 6")]).replace("LAYER M7 ;", "LAYER M7 SPACING 0.1 ;")
    assert P.split(text) is None

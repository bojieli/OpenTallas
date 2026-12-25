import pytest

import cong_stretch_kit as K


def kit(tmp_path, east_pin=False):
    (tmp_path / "config.mk").write_text("export DIE_AREA = 0 0 100.0 50.0\nexport CORE_AREA = 1 1 99.0 49.0\n")
    (tmp_path / "macro_place.tcl").write_text("place_macro -macro_name {a} -location {10.0 5.0} -orientation R0 -exact\n"
                                              "place_macro -macro_name {b} -location {40.0 5.0} -orientation R0 -exact\n")
    (tmp_path / "io.tcl").write_text("place_pin -pin_name {p} -layer M5 -location {%s 49.9} -pin_size {0.02 0.1}\n" % ("99.9" if east_pin else "5.0"))
    (tmp_path / "pdn.tcl").write_text("odb::dbObstruction_create $blk $lay 0 0 [expr {round(100.0000*$dbu)}] 1\n")
    (tmp_path / "m.tsv").write_text("name\tmaster\tx0\ty0\tx1\ty1\na\tm\t10\t5\t30\t15\nb\tm\t40\t5\t60\t15\n")
    return str(tmp_path), str(tmp_path / "m.tsv")


def test_stretch(tmp_path):
    d, m = kit(tmp_path)
    r = K.stretch(d, 35.0, 8.64, m)
    assert r["macros_moved"] == 1 and r["pdn_edges_grown"] == 1 and r["monotone_violations"] == []
    assert "{48.6400 5.0}" in (tmp_path / "macro_place.tcl").read_text()
    assert "export DIE_AREA = 0 0 108.6400 50.0" in (tmp_path / "config.mk").read_text()
    assert "export CORE_AREA = 1 1 107.6400 49.0" in (tmp_path / "config.mk").read_text()


def test_refused_when_east_face_has_pins(tmp_path):
    d, m = kit(tmp_path, True)
    with pytest.raises(SystemExit, match="NEEDS-PLAN-ROW"):
        K.stretch(d, 35.0, 8.64, m)

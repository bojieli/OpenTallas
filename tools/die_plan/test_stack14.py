"""stack14: the "ASAP7 + 5 added layers" definition and the opt-in kit patch.  Local, no OpenROAD.
    python3 -m pytest -q tools/die_plan/test_stack14.py"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stack14 as S  # noqa: E402

F = S.FILES
ST10 = ["M%d" % i for i in range(1, 10)]
ST14 = ["M%d" % i for i in range(1, 15)]


def test_committed_files_match_manifest_and_stack():
    man = json.loads((F / "stack14.json").read_text())
    import hashlib
    for n, sha in man["sha256"].items():
        assert hashlib.sha256((F / n).read_bytes()).hexdigest() == sha, n
    assert man["version"] == S.VERSION and man["signal_top"] == "M12"
    lef = (F / "stack14.lef").read_text()
    routing = re.findall(r"(?m)^LAYER (\S+)\n  TYPE ROUTING ;\n  DIRECTION (\w)", lef)
    assert [n for n, _ in routing] == ["M%d" % i for i in range(1, 15)] + ["Pad"]
    d = dict(routing)
    assert [d["M%d" % i] for i in range(8, 15)] == ["H", "V", "H", "V", "H", "V", "H"]
    for n in ("M10", "M11", "M12"):
        assert " WIDTH 0.04 ;" in re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
    for n in ("M13", "M14"):
        assert " WIDTH 0.36 ;" in re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
    lyt = (F / "stack14.lyt").read_text()
    assert all("'%s : %d/0'" % kv in lyt for kv in S.GDS.items()) and "<connection>M14,V14,Pad</connection>" in lyt
    drc = (F / "stack14.lydrc").read_text()
    assert drc.index("m10 = input(110, 0)") < drc.index("(v9 - m10)") and "m14.width(360.nm)" in drc


PDN = """add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}
set blk [ord::get_db_block]
set dbu [$blk getDbUnitsPerMicron]
# M8 GRANT 88e499c7315c80af (tools/die_plan/m8_grant.py): x
set blk [ord::get_db_block]
set dbu [$blk getDbUnitsPerMicron]
set lay [[ord::get_db_tech] findLayer M8]
odb::dbObstruction_create $blk $lay 0 0 1 1
odb::dbObstruction_create $blk $lay 0 2 1 3

# LAYERS-M10M11: SITED M9 die reservation, y
# M9 GRANT ce91 (tools/die_plan/m8_grant.py): z
set blk [ord::get_db_block]
set lay [[ord::get_db_tech] findLayer M9]
odb::dbObstruction_create $blk $lay 0 0 1 1
puts "LAYERS-M10M11 sited M9 grant applied"
set keep 1
"""


def make_kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M8\n")
    (k / "pdn.tcl").write_text(PDN)
    (k / "make_tracks.tcl").write_text("make_tracks M9 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n")
    (k / "setRC_rcx.tcl").write_text("set_layer_rc -layer M9 -resistance 1 -capacitance 1\n")
    (k / "m8_grant.json").write_text("{}")
    return k


def test_patch_removes_die_reservation_and_is_idempotent(tmp_path):
    k = make_kit(tmp_path)
    r = S.patch(k, [(10.0, 20.0)])
    assert r["die_reservation_removed"] == {"M8": 2, "study": 0, "M9": 1}
    pdn = (k / "pdn.tcl").read_text()
    assert "GRANT" not in pdn and "set keep 1" in pdn and "{M8 M9 M10 M11 M12}" in pdn and "{10.000 20.000}" in pdn
    cfg = (k / "config.mk").read_text()
    assert "MAX_ROUTING_LAYER = M12" in cfg and "TECH_LEF = /work/stack14.lef" in cfg and "override export RCX_RULES = /work/stack14.rcx.rules\n" in cfg
    assert not (k / "m8_grant.json").exists() and (k / "m8_grant.json.pre_stack14").exists()
    snap = [(k / n).read_text() for n in ("config.mk", "pdn.tcl", "make_tracks.tcl", "setRC_rcx.tcl")]
    S.patch(k, [(10.0, 20.0)])
    assert snap == [(k / n).read_text() for n in ("config.mk", "pdn.tcl", "make_tracks.tcl", "setRC_rcx.tcl")]
    assert (k / "make_tracks.tcl").read_text().count("make_tracks M12 ") == 1


def test_block_keeps_its_own_max_layer(tmp_path):
    k = make_kit(tmp_path)
    S.patch(k, [(1.0, 1.0)], max_layer="M9")
    pdn = (k / "pdn.tcl").read_text()
    assert "MAX_ROUTING_LAYER = M9" in (k / "config.mk").read_text() and "{M8 M9}" in pdn and "M10" not in pdn
    # sites follow the pdngen core origin and stay inside the S / N edge margin; clock pads start at M8
    assert "getCoreArea" in pdn and "$s14_cx + 8.448" in pdn and "$y < 4.411" in pdn and "$s14_ym - 4.411" in pdn


def test_drc_deck_and_rcx_cover_the_added_layers():
    drc = (F / "stack14.lydrc").read_text()
    for rule in ("M10.S.1", "M11.A.1", "M12.W.1", "V10.S.1-2", "V11.M12.EN.1", "V9.M10.EN.2", "M14.A.1", "V13.S.1"):
        assert '"%s"' % rule in drc, rule
    assert "(v9 - pad)" not in drc
    rcx = (F / "stack14.rcx.rules").read_text()
    assert "LayerCount 15\n" in rcx and all("Metal %d RESOVER 0\n" % i in rcx for i in range(1, 16))
    assert rcx.count("DIST count") == rcx.count("END DIST\n")


def test_abstract_pads_are_cut_from_obstructions_only():
    pads = S.pad_rects((100.0, 100.0), (0.288, 0.096, 8.64, 8.448), 4.32, [(50.0, 50.0)])
    assert abs(pads[0][0] - (12.768 - 0.144)) < 1e-6 and min(p[1] for p in pads) > 4.411
    lef = "MACRO t\n  PIN a\n      RECT 0 0 100 100 ;\n  END a\n  OBS\n    LAYER M7 ;\n      RECT 0 0 100 100 ;\n    LAYER M8 ;\n      RECT 0 0 100 100 ;\n  END\nEND t\n"
    out, touched = S.fix_abstract_lef(lef, pads)
    assert touched == {"M8": 1} and out.count("RECT 0 0 100 100 ;") == 2
    obs = [tuple(map(float, x.split()[1:5])) for x in out.split("LAYER M8 ;")[1].split("\n") if x.strip().startswith("RECT")]
    area = sum((c - a) * (d - b) for a, b, c, d in obs)
    cut = 10000 - area
    assert 0 < cut < 100
    for a, b, c, d in pads:                              # no obstruction left inside a pad
        assert not any(x0 < c - 1e-6 and x1 > a + 1e-6 and y0 < d - 1e-6 and y1 > b + 1e-6 for x0, y0, x1, y1 in obs)
    assert S.fix_abstract_lef(out, pads)[1] == {}        # idempotent


def test_reset_pins_get_pads_and_gen_hook_exists(tmp_path):
    k = make_kit(tmp_path)
    (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "arst_n", "x": 5.0, "y": 6.0}, {"name": "ri_u_rst_n[0]", "x": 7.0, "y": 8.0},
                                                          {"name": "rst_o_3", "x": 9.0, "y": 9.5}, {"name": "first_i[0]", "x": 1.0, "y": 1.0}]}))
    r = S.patch(k, [(10.0, 20.0)])
    assert r["reset_pin_pads"] == 3 and r["clock_taps"] == 1
    assert "{5.000 6.000}" in (k / "pdn.tcl").read_text() and "{1.000 1.000}" not in (k / "pdn.tcl").read_text()
    assert "OT_GEN_STACK14" in (HERE / "gen_phys.py").read_text()


def test_signoff_session_uses_stack14_rcx_rules(tmp_path):
    import signoff as SO
    k = make_kit(tmp_path)
    od = tmp_path / "od"
    od.mkdir()
    text = "source %s/setRC.tcl\nextract_parasitics -ext_model_file %s/rcx_patterns.rules\nwrite_spef /out/rcx.spef\n" % (SO.PLAT, SO.PLAT)
    assert SO.stack14_session(text, str(k), od, ST10) == text    # 10-layer database, plain kit: unchanged
    S.patch(k, [(1.0, 1.0)])
    out = SO.stack14_session(text, str(k), od, ST14)
    assert "-ext_model_file /out/stack14.rcx.rules" in out and "rcx_patterns" not in out
    assert "set_layer_rc -layer M14" in out and (od / "stack14.rcx.rules").is_file()

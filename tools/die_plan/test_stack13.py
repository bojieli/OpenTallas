"""stack13 ("ASAP7 + 4 added layers", OWNER 12-08): definition, kit patch, and the negative checks.  No OpenROAD.
    python3 -m pytest -q tools/die_plan/test_stack13.py"""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff as SO  # noqa: E402
import stack13 as S  # noqa: E402

F = S.FILES


def test_committed_files():
    man = json.loads((F / "stack13.json").read_text())
    for n, sha in man["sha256"].items():
        assert hashlib.sha256((F / n).read_bytes()).hexdigest() == sha, n
    lef = (F / "stack13.lef").read_text()
    routing = re.findall(r"(?m)^LAYER (\S+)\n  TYPE ROUTING ;\n  DIRECTION (\w)", lef)
    assert [n for n, _ in routing] == ["M%d" % i for i in range(1, 14)] + ["Pad"]
    d = dict(routing)
    assert [d["M%d" % i] for i in range(10, 14)] == ["H", "V", "H", "V"]
    for n in ("M10", "M11"):
        b = re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
        assert " PITCH 0.124 0.124 ;" in b and " WIDTH 0.062 ;" in b and "0.08" not in b and " 0.04 " not in b, b
    for n in ("M12", "M13"):
        assert " PITCH 0.72 0.72 ;" in re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
    rcx = (F / "stack13.rcx.rules").read_text()
    assert "LayerCount 14\n" in rcx and rcx.count("DIST count") == rcx.count("END DIST\n")
    assert "Metal 10 RESOVER\nWIDTH Table 1 entries:  0.062" in rcx
    drc = (F / "stack13.lydrc").read_text()
    assert "m10.width(62.nm)" in drc and '"V10.S.1"' in drc


PDN = "add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}\n"
OLD80 = "make_tracks M12 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\nmake_tracks M10 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n"


def make_kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M12\noverride export TECH_LEF = /work/stack14.lef\n")
    (k / "pdn.tcl").write_text(PDN)
    (k / "make_tracks.tcl").write_text(OLD80 + "make_tracks M9 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n")
    (k / "setRC_rcx.tcl").write_text("set_layer_rc -layer M9 -resistance 1 -capacitance 1\n")
    (k / "stack14_kit.json").write_text("{}")
    (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "arst_n", "x": 5.0, "y": 6.0}]}))
    return k


def test_patch_default_is_m9_and_removes_every_80nm_fine_layer(tmp_path):
    k = make_kit(tmp_path)
    r = S.patch(k, [(10.0, 20.0)])
    cfg, tr = (k / "config.mk").read_text(), (k / "make_tracks.tcl").read_text()
    assert r["max_routing_layer"] == "M9" and "MAX_ROUTING_LAYER = M9" in cfg and "stack14" not in cfg
    assert "TECH_LEF = /work/stack13.lef" in cfg and "make_tracks M10 -x_offset 0.062 -x_pitch 0.124" in tr
    assert not re.search(r"make_tracks M1[01] .*0\.08", tr) and tr.count("make_tracks M12 ") == 1
    assert (k / "stack13_kit.json").is_file() and not (k / "stack14_kit.json").exists()
    pdn = (k / "pdn.tcl").read_text()
    assert "{M8 M9}" in pdn and "M12" not in pdn.split("STACK13 BEGIN")[1]
    S.patch(k, [(10.0, 20.0)], max_layer="M11")
    assert "{M8 M9 M10 M11}" in (k / "pdn.tcl").read_text()


def test_no_block_signal_on_m12(tmp_path):
    with pytest.raises(ValueError, match="M12 or above"):
        S.patch(make_kit(tmp_path), [(1.0, 1.0)], max_layer="M12")


def test_negative_check_catches_80nm_tracks_and_the_old_tech(tmp_path):
    k = make_kit(tmp_path)
    S.patch(k, [(1.0, 1.0)])
    (k / "make_tracks.tcl").write_text((k / "make_tracks.tcl").read_text() + OLD80.split("\n")[1] + "\n")
    with pytest.raises(ValueError, match="superseded M10 / M11"):
        S.check_no_fine_80nm(k)
    S.patch(k, [(1.0, 1.0)])
    (k / "config.mk").write_text((k / "config.mk").read_text() + "override export TECH_LEF = /work/stack14.lef\n")
    with pytest.raises(ValueError, match="TECH_LEF"):
        S.check_no_fine_80nm(k)


def scan(wl, pitch):
    return dict(scanner_version=SO.SHORT_SCAN_SCANNER_VERSION, shapes=10, shorts=0, short_pairs=0, per_layer={}, sites=[], stats=dict(wired=5, wire_layers=wl, tech_pitch_nm=pitch))


def test_record_scan_refuses_m12_signal_and_80nm_wire():
    new, old = {"M10": 124, "M11": 124}, {"M10": 80, "M11": 80}
    assert SO.short_scan_result(scan({"M9": 3, "M11": 2}, new), 0)["verdict"] == "PASS"
    assert SO.short_scan_result(scan({"M12": 1}, new), 0)["verdict"] == "FAIL"
    r = SO.short_scan_result(scan({"M10": 1}, old), 0)
    assert r["verdict"] == "FAIL" and "superseded" in r["reason"]
    assert SO.short_scan_result(scan({"M9": 1}, old), 0)["verdict"] == "PASS"       # an old build using <= M9 stays valid


def routed_kit(tmp_path, log=True):
    k = make_kit(tmp_path)
    S.patch(k, [(10.0, 20.0)])
    d = k / "run/logs/asap7/x/base"
    d.mkdir(parents=True)
    n = len(json.loads((k / "stack13_kit.json").read_text())["taps"])
    if log:
        (d / "2_4_floorplan_pdn.log").write_text("STACK13 keepout: 120 PG stack sites and %d clock tap pads on M8 M9\n" % n)
    (d / "5_2_route.log").write_text("routed\n")
    return k


def test_sign_off_judges_a_stack13_m9_kit_on_the_die_keepouts_not_on_an_m9_grant(tmp_path):
    r = SO.m9_reservation_check(routed_kit(tmp_path))
    assert r["verdict"] == "PASS" and r["pg_stack_sites"] == 120 and "no M9 track reservation" in r["rule"], r


def test_a_superseded_14_layer_kit_is_judged_on_its_keepouts_too(tmp_path):
    k = routed_kit(tmp_path)
    (k / "stack14_kit.json").write_text((k / "stack13_kit.json").read_text())
    (k / "stack13_kit.json").unlink()
    for f in ("pdn.tcl", "config.mk", "run/logs/asap7/x/base/2_4_floorplan_pdn.log"):
        (k / f).write_text((k / f).read_text().replace("STACK13", "STACK14").replace("stack13.lef", "stack14.lef"))
    assert SO.m9_reservation_check(k)["verdict"] == "PASS"
    (k / "pdn.tcl").write_text(PDN)
    assert SO.m9_reservation_check(k)["verdict"] == "FAIL"


@pytest.mark.parametrize("break_it", ["no_block", "m8_only", "no_log_line", "no_log", "tap_dropped"])
def test_a_stack13_kit_without_its_keepouts_still_fails(tmp_path, break_it):
    k = routed_kit(tmp_path, log=break_it != "no_log")
    pdn = (k / "pdn.tcl").read_text()
    if break_it == "no_block":
        (k / "pdn.tcl").write_text(PDN)
    elif break_it == "m8_only":
        (k / "pdn.tcl").write_text(pdn.replace("{M8 M9}", "{M8}"))
    elif break_it == "no_log_line":
        (k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log").write_text("pdngen done\n")
    elif break_it == "tap_dropped":
        (k / "pdn.tcl").write_text(re.sub(r"(?m)^foreach p \{.*\} \{$", "foreach p {} {", pdn))
    assert SO.m9_reservation_check(k)["verdict"] == "FAIL", break_it


def test_the_first_14_layer_record_and_log_format_is_read(tmp_path):
    k = routed_kit(tmp_path)
    rec = json.loads((k / "stack13_kit.json").read_text())
    n = len(rec.pop("taps"))
    rec["clock_taps"] = n
    (k / "stack14_kit.json").write_text(json.dumps(rec))
    (k / "stack13_kit.json").unlink()
    for f in ("pdn.tcl", "config.mk"):
        (k / f).write_text((k / f).read_text().replace("STACK13", "STACK14").replace("stack13.lef", "stack14.lef"))
    log = k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log"
    log.write_text("STACK14 keepout: 120 PG stack sites on M8 M9, %d clock tap pads on M8 M9 (pads)\n" % n)
    assert SO.m9_reservation_check(k)["verdict"] == "PASS"
    log.write_text("STACK14 keepout: 120 PG stack sites on M8 M9, %d clock tap pads on M8 M9\n" % (n - 1))
    assert SO.m9_reservation_check(k)["verdict"] == "FAIL"


def test_every_clock_tap_pin_of_the_kit_gets_a_pad_whatever_list_the_patch_was_given(tmp_path):
    k = make_kit(tmp_path)
    (k / "plan_pins.json").write_text(json.dumps({"pins": [
        {"name": "clk_t3", "layer": "M7", "x": 50.0, "y": 60.0}, {"name": "clk_c0", "layer": "M7", "x": 70.0, "y": 80.0},
        {"name": "clk_t9", "layer": "M4", "x": 0.0, "y": 5.0}]}))
    rec = S.patch(k, [(10.0, 20.0)])
    taps = [tuple(t) for t in rec["taps"]]
    assert (50.0, 60.0) in taps and (70.0, 80.0) in taps and (10.0, 20.0) in taps and (0.0, 5.0) not in taps


def test_a_plan_tap_a_little_off_the_final_pin_does_not_hide_the_pin_pad(tmp_path):
    # cl622: plan tap (78.084, 1192.725), final pin clk_t165 (78.240, 1192.736): 0.156 um apart, the pin pad must exist
    k = make_kit(tmp_path)
    (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "clk_t165", "layer": "M7", "x": 78.24, "y": 1192.736}]}))
    rec = S.patch(k, [(78.084, 1192.725)])
    assert (78.24, 1192.736) in [tuple(t) for t in rec["taps"]]
    # a pin exactly on a plan tap is still one pad
    (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "clk_t165", "layer": "M7", "x": 78.084, "y": 1192.725}]}))
    assert [tuple(t) for t in S.patch(k, [(78.084, 1192.725)])["taps"]].count((78.084, 1192.725)) == 1


def test_the_layer_map_extends_the_one_that_maps_m9_not_an_empty_one():
    lyt = (F / "stack13.lyt").read_text()
    assert "layer_map(;" not in lyt
    full = [m for m in re.findall(r"<layer-map>layer_map\(([^<]*)\)</layer-map>", lyt) if "'M9 : " in m]
    assert len(full) == 1 and "'M10 : 110/0'" in full[0] and "'M13.PIN : 140/251'" in full[0]
    base = "<a><layer-map>layer_map()</layer-map><layer-map>layer_map('M9 : 90/0')</layer-map><connection>M9,V9,Pad</connection></a>"
    out = S.build_lyt(base)
    assert "<layer-map>layer_map()</layer-map>" in out and "'M9 : 90/0';'M10 : 110/0'" in out


def test_pads_come_from_the_pin_records_and_a_kit_without_them_is_refused(tmp_path):
    (tmp_path / "config.mk").write_text("export DIE_AREA = 0 0 100 100\n")
    pins = [dict(name="clk_t0", layer="M7", x=50, y=50), dict(name="rst_n", layer="M7", x=20, y=20), dict(name="clk", layer="M4", x=0, y=5)]
    assert S.clock_pin_points(tmp_path, pins) == [(50.0, 50.0)] and S.reset_pin_points(tmp_path, pins) == [(20.0, 20.0)]
    assert S.clock_pin_points(tmp_path) == []
    with pytest.raises(ValueError, match="no plan_pins.json"):
        S.patch(tmp_path, [(1.0, 1.0)], files=F)
    gen = (Path(S.__file__).with_name("gen_phys.py")).read_text()
    assert "pins=planned_pins)" in gen


def test_stock_m5_pdn_uses_the_nondefault_full_width_v4_bar(tmp_path):
    k = make_kit(tmp_path)
    before = ((k / "pdn.tcl").read_text()
              + "add_pdn_stripe -grid {top} -layer {M5} -width {0.12} -spacing {0.072} -pitch {4.32} -offset {2.064}\n"
              + "add_pdn_connect -grid {top} -layers {M2 M5}\n"
              + "add_pdn_connect -grid {core_pg_M4} -layers {M4 M5}\n"
              + "add_pdn_connect -grid {other} -layers {M4 M5}\n")
    (k / "pdn.tcl").write_text(before)
    receipt = S.patch(k, [])
    assert receipt["pg_v4_bar"]
    after = (k / "pdn.tcl").read_text()
    assert "add_pdn_connect -grid {top} -layers {M2 M5} -fixed_vias {OT_PG_V4_M5_120}" in after
    assert "add_pdn_connect -grid {core_pg_M4} -layers {M4 M5} -fixed_vias {OT_PG_V4_M5_120}" in after
    assert "add_pdn_connect -grid {other} -layers {M4 M5}\n" in after
    assert S.pg_v4_bar(after) == after
    narrow = before.replace("-width {0.12}", "-width {0.048}")
    assert S.pg_v4_bar(narrow) == narrow
    via = (k / "stack13.lef").read_text()
    assert S.PG_V4_BAR_LEF in via
    assert "VIA OT_PG_V4_M5_120 Default" not in via


# LOG-OR-GEOMETRY (EXPORT 12-15, col_h9_r0_p1__pv697f40c9): a kit resumed past floorplan on another kit's floorplan has no 2_4 log.
SHA = "ab" * 32


PORTS = [dict(name="clk_t0", x=20.0, y=30.0, layer="M7"), dict(name="clk_t1", x=40.0, y=50.0, layer="M7"),
         dict(name="arst_n", x=60.0, y=70.0, layer="M7"), dict(name="d_in[3]", x=0.0, y=10.0, layer="M5")]


def ported_kit(tmp_path, log=True):
    """the col_h9_r0_p5 shape (TAP-PORTS 12-16): the plan taps hold a track-snapped copy of clk_t0 (20.00 / 30.02) and a die-edge
    tap at x 17.28 that is no port, so the kit list has 5 entries for 3 tap ports"""
    k = make_kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export DIE_AREA = 0 0 100 100\n")
    (k / "plan_pins.json").write_text(json.dumps({"pins": PORTS}))
    S.patch(k, [(20.0, 30.02), (17.28, 50.0)])
    d = k / "run/logs/asap7/x/base"
    d.mkdir(parents=True)
    n = len(json.loads((k / "stack13_kit.json").read_text())["taps"])
    if log:
        (d / "2_4_floorplan_pdn.log").write_text("STACK13 keepout: 120 PG stack sites and %d clock tap pads on M8 M9\n" % n)
    (d / "5_2_route.log").write_text("routed\n")
    return k


def pad_scan(k, **pads):
    dp = dict(dict(pg_pads=97314, tap_pads=3, tap_terms=["arst_n", "clk_t0", "clk_t1"], tap_unpadded_terms=[], tap_edge_terms=[],
                   shapes_checked=5000, pg_hits=0, tap_hits=0, own_net_excluded=3, first=[]), **pads)
    if dp["tap_terms"] is None:                                        # a scan from before TAP-PORTS: counts only
        for key in ("tap_terms", "tap_unpadded_terms", "tap_edge_terms"):
            dp.pop(key)
    return dict(verdict="PASS", shorts=0, odb_sha256=SHA, tech_top=13, die_pads=dp, wire_layers={"M8": 10, "M9": 4})


def guard(k, scan, sha=SHA):
    return SO.m9_reservation_guard(dict(verdict="SIGNED OFF", inputs=dict(kit=str(k), odb_sha256=sha), short_scan=scan))


def test_missing_floorplan_log_with_a_clean_routed_database_passes(tmp_path):
    k = ported_kit(tmp_path, log=False)
    assert SO.m9_reservation_check(k)["verdict"] == "FAIL"              # the file check alone still refuses: no evidence
    rec = guard(k, pad_scan(k))
    c = rec["checks"]["m9_reservation"]
    assert rec["verdict"] == "SIGNED OFF" and c["verdict"] == "PASS" and "routed database geometry" in c["evidence"], c
    assert "reason" not in c and c["file_check"]["verdict"] == "FAIL" and "no floorplan PDN log" in c["file_check"]["reason"]


def test_preflight_does_not_refuse_a_launch_for_the_missing_floorplan_log_alone(tmp_path):
    import kit_preflight as KP
    assert KP.layer_reservation(ported_kit(tmp_path, log=False)) == []
    (tmp_path / "b").mkdir()
    k = ported_kit(tmp_path / "b")
    (k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log").write_text("pdngen done\n")
    assert KP.layer_reservation(k)                                       # a log that says nothing still refuses


@pytest.mark.parametrize("bad", [dict(pg_hits=1), dict(tap_hits=2)])
def test_missing_floorplan_log_with_wiring_on_a_keepout_fails(tmp_path, bad):
    k = ported_kit(tmp_path, log=False)
    rec = guard(k, pad_scan(k, **bad))
    assert rec["verdict"] == "NOT SIGNED" and "foreign signal metal" in rec["checks"]["m9_reservation"]["reason"]


@pytest.mark.parametrize("how", ["no_scan", "no_pad_map", "other_db", "no_db_sha", "tap_count", "no_tech_top", "plain_tech", "scan_failed"])
def test_missing_floorplan_log_without_geometry_evidence_stays_failed(tmp_path, how):
    k = ported_kit(tmp_path, log=False)
    scan, sha = pad_scan(k), SHA
    if how == "no_scan":
        scan = None
    elif how == "no_pad_map":
        scan["die_pads"] = None
    elif how == "other_db":
        scan["odb_sha256"] = "cd" * 32
    elif how == "no_db_sha":
        sha = None
    elif how == "tap_count":
        scan["die_pads"]["tap_pads"] -= 1
        scan["die_pads"]["tap_terms"] = scan["die_pads"]["tap_terms"][:-1]
    elif how == "no_tech_top":
        scan.pop("tech_top")
    elif how == "plain_tech":
        scan["tech_top"] = 9
    elif how == "scan_failed":
        scan.update(verdict="FAIL", shorts=2)
    rec = guard(k, scan, sha)
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["m9_reservation"]["verdict"] == "FAIL", how


def test_floorplan_log_present_passes_as_before(tmp_path):
    k = ported_kit(tmp_path)
    rec = guard(k, pad_scan(k))
    c = rec["checks"]["m9_reservation"]
    assert rec["verdict"] == "SIGNED OFF" and c["verdict"] == "PASS" and c["evidence"] == "2_4_floorplan_pdn.log", c
    assert guard(k, pad_scan(k, tap_hits=1))["verdict"] == "NOT SIGNED"      # the log never outvotes the database


# TAP-PORTS (EXPORT-NOW 12-16, col_h9_r0_p5__pv5c8f2166): kit list 256 entries = 157 sites; the database has the unit's 130 tap ports.
OLD = dict(tap_terms=None)                                              # a scan from before TAP-PORTS: pad count, no port names


def m9(rec):
    return rec["checks"]["m9_reservation"]


def test_a_double_listed_kit_tap_list_is_judged_on_the_units_tap_ports(tmp_path):
    k = ported_kit(tmp_path, log=False)
    c = SO.m9_reservation_check(k)
    assert c["tap_pads"] == 5 and c["tap_ports"] == dict(names=["arst_n", "clk_t0", "clk_t1"], m7=["arst_n", "clk_t0", "clk_t1"], listed=5,
                                                         listed_distinct=4, listed_not_port=1), c
    rec = guard(k, pad_scan(k))
    assert rec["verdict"] == "SIGNED OFF" and m9(rec)["verdict"] == "PASS", m9(rec)
    assert "of 3 tap ports (3 pad boxes)" in m9(rec)["evidence"]
    rec = guard(k, pad_scan(k, tap_pads=4))                             # one port with two M7 boxes is still one port
    assert rec["verdict"] == "SIGNED OFF" and "of 3 tap ports (4 pad boxes)" in m9(rec)["evidence"], m9(rec)


@pytest.mark.parametrize("scan_kw, why", [
    (dict(tap_terms=["arst_n", "clk_t0"], tap_pads=2), "1 port(s) not in the database ['clk_t1']"),
    (dict(tap_terms=["arst_n", "clk_t0", "clk_t0b"], tap_pads=4), "1 port(s) not in the database ['clk_t1']"),   # a count would hide it
    (dict(tap_terms=["arst_n", "clk_t0", "clk_t1", "clk_t9"]), "1 padded pin(s) not a tap port ['clk_t9']"),
    (dict(tap_pads=3, **OLD), "no tap port names"),                    # a count cannot tell a missing pad from a two-box port
])
def test_a_genuinely_missing_tap_port_still_fails(tmp_path, scan_kw, why):
    k = ported_kit(tmp_path, log=False)
    rec = guard(k, pad_scan(k, **scan_kw))
    assert rec["verdict"] == "NOT SIGNED" and why in m9(rec)["reason"], m9(rec)


def test_an_m7_tap_port_that_lost_its_m7_pin_fails(tmp_path):
    k = ported_kit(tmp_path, log=False)                                 # REVIEW #41: clk_t1 is an M7 tap port of the plan
    rec = guard(k, pad_scan(k, tap_terms=["arst_n", "clk_t0"], tap_unpadded_terms=["clk_t1"], tap_pads=2))   # moved off M7 / no pins
    assert rec["verdict"] == "NOT SIGNED" and "1 M7 tap port(s) with no M7 pin in the database ['clk_t1']" in m9(rec)["reason"], m9(rec)


def test_an_m7_tap_port_in_the_edge_band_or_a_non_m7_port_may_go_unpadded(tmp_path):
    k = ported_kit(tmp_path, log=False)
    # clk_t1's M7 box sits within 1 um of the die edge (e.g. moved by a slice): the database rule gives it no pad
    assert guard(k, pad_scan(k, tap_terms=["arst_n", "clk_t0"], tap_unpadded_terms=["clk_t1"], tap_edge_terms=["clk_t1"],
                             tap_pads=2))["verdict"] == "SIGNED OFF"
    (k / "plan_pins.json").write_text(json.dumps({"pins": PORTS + [dict(name="ck_c0", x=50.0, y=50.0, layer="M5")]}))
    assert SO.m9_reservation_check(k)["tap_ports"]["m7"] == ["arst_n", "clk_t0", "clk_t1"]
    assert guard(k, pad_scan(k, tap_unpadded_terms=["ck_c0"]))["verdict"] == "SIGNED OFF"         # the plan puts ck_c0 on M5
    assert guard(k, pad_scan(k))["verdict"] == "NOT SIGNED"                                       # ...but it must still exist


def test_uncountable_tap_ports_keep_the_fail_and_preflight_refuses_them(tmp_path):
    import kit_preflight as KP
    k = ported_kit(tmp_path, log=False)
    (k / "plan_pins.json").unlink()
    rec = guard(k, pad_scan(k))
    assert rec["verdict"] == "NOT SIGNED" and "cannot be read" in m9(rec)["reason"]
    assert KP.layer_reservation(k) and "cannot be read" in KP.layer_reservation(k)[0]


def test_tap_ports_need_neither_die_area_nor_coordinates(tmp_path):
    k = ported_kit(tmp_path, log=False)
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("export DIE_AREA = 0 0 100 100\n", ""))
    (k / "plan_pins.json").write_text(json.dumps({"pins": [dict(p, x=None) if p["name"] == "clk_t1" else p for p in PORTS]}))
    assert SO.m9_reservation_check(k)["tap_ports"]["names"] == ["arst_n", "clk_t0", "clk_t1"]
    assert guard(k, pad_scan(k))["verdict"] == "SIGNED OFF"


def test_a_reused_scan_without_port_names_is_scanned_again(tmp_path):
    k = ported_kit(tmp_path, log=False)
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed")
    sha = SO._sha_file(odb)
    (k / "stage1").mkdir()
    for named, want in ((False, False), (True, True)):
        ss = dict(pad_scan(k, **({} if named else OLD)), odb_sha256=sha, macro_pin_landing=dict(rule=2), macro_pin_contact=dict(rule=1), scanner_version=SO.SHORT_SCAN_SCANNER_VERSION)
        (k / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), short_scan=ss)))
        assert ("short_scan" in SO.prior_geometry_results(dict(kit=str(k), odb=str(odb)))) is want, named
    (k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log").write_text("STACK13 keepout: 1 PG stack sites and 5 clock tap pads on M8 M9\n")
    ss = dict(pad_scan(k, **OLD), odb_sha256=sha, macro_pin_landing=dict(rule=2), macro_pin_contact=dict(rule=1), scanner_version=SO.SHORT_SCAN_SCANNER_VERSION)      # a kit with its log: old scans stay reusable
    (k / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), short_scan=ss)))
    assert "short_scan" in SO.prior_geometry_results(dict(kit=str(k), odb=str(odb)))


def test_the_port_rule_is_the_database_scan_rule():
    import odb_short_scan as OSS
    assert SO.TAP_PORT_CLOCK_RE.pattern == OSS.CLOCK_TAP_RE.pattern
    assert (SO.TAP_PORT_RESET_RE.pattern, SO.TAP_PORT_RESET_RE.flags) == (OSS.RESET_TAP_RE.pattern, OSS.RESET_TAP_RE.flags)


def test_the_scan_reports_the_padded_port_names_once_each():
    import odb_short_scan as OSS

    class Shapes:
        lay, special, owners = {}, set(), []
    pads = [(0, 0, 10, 10, "pg", None, None), (20, 20, 30, 30, "tap", "n_clk", "clk_t0"), (40, 40, 50, 50, "tap", "n_clk", "clk_t0"),
            (60, 60, 70, 70, "tap", "n_rst", "arst_n")]
    got = OSS.die_pad_hits(Shapes(), pads)
    assert got["tap_pads"] == 3 and got["tap_terms"] == ["arst_n", "clk_t0"] and got["pg_pads"] == 1


def test_the_scan_names_the_ports_its_rule_gives_no_pad():
    import odb_short_scan as OSS

    class Box:
        def __init__(self, layer, x0, y0, x1, y1):
            self.l, self.r = layer, (x0, y0, x1, y1)

        def getTechLayer(self):
            return type("L", (), {"getName": lambda s: self.l})()

        def xMin(self):
            return self.r[0]

        def yMin(self):
            return self.r[1]

        def xMax(self):
            return self.r[2]

        def yMax(self):
            return self.r[3]

    class BTerm:
        def __init__(self, name, *boxes):
            self.n, self.b = name, boxes

        def getName(self):
            return self.n

        def getNet(self):
            return None

        def getBPins(self):
            return [type("P", (), {"getBoxes": lambda s: self.b})()]

    class Block:
        def getDefUnits(self):
            return 1000

        def getDieArea(self):
            return Box("", 0, 0, 100000, 100000)

        def getNets(self):
            return []

        def getBTerms(self):
            return [BTerm("clk_t0", Box("M7", 20000, 20000, 20100, 20100)), BTerm("clk_t1", Box("M7", 500, 40000, 600, 40100)),
                    BTerm("arst_n", Box("M5", 60000, 60000, 60100, 60100)), BTerm("d_in", Box("M7", 30000, 30000, 30100, 30100))]
    unpadded, edge = [], []
    pads = OSS.die_pads_of(Block(), unpadded, edge)
    assert [p[6] for p in pads] == ["clk_t0"] and unpadded == ["clk_t1", "arst_n"] and edge == ["clk_t1"]   # arst_n has no M7 box

    class Wave(Block):
        def getBTerms(self):
            bt = BTerm("start_i", Box("M7", 19984, 19616, 20016, 20384))
            bt.getNet = lambda: type("N", (), {"getName": lambda _: "start_i"})()
            return [bt, BTerm("start_in", Box("M7", 21000, 20000, 21032, 20768))]

    assert OSS.die_pads_of(Wave()) == []
    boxes = {}
    pads = OSS.die_pads_of(Wave(), head_start=boxes)
    assert boxes == {"start_i": [19984, 19616, 20016, 20384]}
    assert [p[:4] for p in pads] == [(19800, 19616, 20200, 20016), (19800, 19984, 20200, 20384)]

    class Wires:
        lay, special, owners = {"M8": [19980, 20320, 20020, 20360, 0]}, set(), ["other"]

    assert OSS.die_pad_hits(Wires(), pads)["tap_hits"] == 1
    Wires.owners = ["start_i"]
    assert OSS.die_pad_hits(Wires(), pads)["own_net_excluded"] == 1


def test_head_start_opt_in_uses_full_height_and_checks_abstract_and_scan(tmp_path):
    k = make_kit(tmp_path)
    with (k / "config.mk").open("a") as f:
        f.write("export DIE_AREA = 0 0 172.8 1036.8\nexport CORE_AREA = 4.32 4.32 168.48 1032.48\n")
    pins = [dict(name="arst_n", layer="M7", x=163.68, y=647.968),
            dict(name="start_i", layer="M7", x=163.68, y=649.632),
            dict(name="rst_o_10", layer="M7", x=25, y=80),
            dict(name="start_o_10", layer="M7", x=25, y=82),
            dict(name="start_index", layer="M7", x=40, y=60)]
    (k / "plan_pins.json").write_text(json.dumps(dict(die="s81_head", pins=pins)))
    old = S.patch(k, [])
    assert "head_start_pads_nm" not in old and len(old["taps"]) == 2
    rec = S.patch(k, [], pins=pins, head_start=True)
    assert rec["clock_taps"] == 0 and rec["reset_pin_pads"] == 2
    assert rec["head_start_pads_nm"] == {"start_i": [163664, 649248, 163696, 650016],
                                         "start_o_10": [24984, 81616, 25016, 82384]}
    assert rec["taps"][-4:] == [(163.68, 649.448), (163.68, 649.816), (25, 81.816), (25, 82.184)]
    assert S.patch(k, [])["taps"] == rec["taps"]
    assert len(S.kit_pads(k)) > 6
    with pytest.raises(ValueError, match="START"):
        S.kit_pads(k, old["taps"])
    check = SO.m9_reservation_check(k)
    assert check["verdict"] == "PASS", check
    assert guard(k, pad_scan(k))["verdict"] == "NOT SIGNED"
    scan = pad_scan(k, tap_terms=["arst_n", "rst_o_10", "start_i", "start_o_10"],
                    tap_pads=6, head_start_pads_nm=rec["head_start_pads_nm"])
    assert guard(k, scan)["verdict"] == "SIGNED OFF"
    scan["die_pads"]["head_start_pads_nm"]["start_i"][1] += 1
    assert guard(k, scan)["verdict"] == "NOT SIGNED"
    pdn = k / "pdn.tcl"
    pdn.write_text(pdn.read_text().replace("649.448", "649.449"))
    assert SO.m9_reservation_check(k)["verdict"] == "FAIL"


def test_head_start_requires_exact_broadcast_ports():
    p = [dict(name="arst_n", layer="M7", x=15, y=20), dict(name="start_i", layer="M7", x=15, y=22)]
    for bad in [p[:1], p + [p[1]], p + [dict(p[1], name="start_o_1")],
                p + [dict(p[0], name="rst_o_1")], [p[0], dict(p[1], layer="M5")]]:
        with pytest.raises(ValueError, match="START"):
            S.head_start_boxes_nm(bad)

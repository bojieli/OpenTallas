"""CONG-CLASS 12-07 (OWNER "classify every congested block by type and apply the matching fix"): the overflow stop names the KIND of
congestion from the kit's own files, the record and the stop line carry it, the NEXT-ITERATION table lists it and the wave launches the
next attempt with the class's gen env.  Local, no OpenROAD.
    python3 -m pytest -q tools/die_plan/test_cong_class.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "physical/common_flow"))
sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
import failfast_rules as R  # noqa: E402

B = R.CONG_BIN_UM
DIE = (1000.0, 1000.0)
MAC = [(100.0, 100.0, 400.0, 900.0, "pair"), (460.0, 100.0, 760.0, 900.0, "pair")]      # two macros, a 60 um channel between them


def bins(x0, y0, x1, y1, v=10):
    return {(int(x // B), int(y // B)): v for x in range(int(x0), int(x1), int(B)) for y in range(int(y0), int(y1), int(B))}


def f(total=50000, **kw):
    return dict(dict(total=total, die=DIE, macros=MAC, blocked={"pair": ["M1", "M2", "M3", "M4", "M5"]}, max_layer="M8", hv={"H": 5, "V": 9}), **kw)


def test_over_macro_is_m9_with_the_die_reservation_env():
    c = R.cong_classify(f(bins=bins(150, 200, 350, 800)))
    assert c["class"] == "OVER-MACRO" and c["fix"] == "m9-grant" and c["gen_env"] == {"OT_GEN_M9_GRANT": "1"}
    assert c["free_layers_over_macro"] == ["M6", "M7", "M8"] and c["shares"]["macro"] == 1.0 and "type_m9_grant" in c["plan_row"]


def test_channel_between_macros_is_widened_on_the_starved_axis():
    c = R.cong_classify(f(bins=bins(410, 200, 450, 800)))
    assert c["class"] == "CHANNEL" and c["fix"] == "widen-channel" and c["widen_axis"] == "x" and c["gap_um"] == 60.0 and c["gen_env"] == {}


def test_hard_core_below_m8_gets_room_not_m9():
    c = R.cong_classify(f(bins=bins(150, 200, 350, 800), max_layer="M5"))        # ectlk_q2: top M5, SRAM blocks M1-M4
    assert c["class"] == "CHANNEL" and c["also"] == "OVER-MACRO" and c["gen_env"] == {}


def test_pin_face_strip():
    pins = [("E", float(y)) for y in range(400, 500)]
    c = R.cong_classify(f(bins=bins(980, 420, 1000, 480), macros=[], pins=pins))
    assert c["class"] == "PIN-FACE" and c["face"] == "E"
    assert R.cong_classify(f(bins=bins(980, 420, 1000, 480), macros=[], pins=[]))["class"] == "OPEN-HOTSPOT"


def test_die_wide_open_area_and_capped_report():
    c = R.cong_classify(f(bins=bins(0, 0, 1000, 600), macros=[]))
    assert c["class"] == "DIE-WIDE" and c["fix"] == "grow-outline" and c["also"] == "M9"
    four = {"wide": ["M1", "M2", "M3", "M4"]}                                       # lepw: SRAM leaves M5-M8, overflow 425196, report capped
    c = R.cong_classify(f(total=425196, bins=bins(150, 200, 350, 800), capped=True, macros=[(100.0, 100.0, 400.0, 900.0, "wide")], blocked=four))
    assert c["class"] == "DIE-WIDE"


def test_packed_cells_under_a_clean_global_route():
    c = R.cong_classify(dict(total=1294, die=DIE, bins=bins(450, 590, 510, 660), pack={"verdict": "PACKED", "hot_bins": 852, "vertical_hot_bins": 308}))
    assert c["class"] == "LOCAL-DENSITY" and c["gen_env"] == {"OT_GPL_SPARSE_UTIL": "0"} and c["config"]["PLACE_DENSITY"] == "0.35"
    assert R.cong_classify(dict(total=0, drt0=482850))["class"] == "LOCAL-DENSITY"
    assert R.cong_classify(dict(total=0, drt0=165140, drt_last=14000, drt_iters=5))["class"] == "LOCAL-DENSITY"
    assert R.cong_classify(dict(total=0, drt0=165140, drt_last=5, drt_iters=49))["class"] == "NOT-CONGESTED"      # col_h9_r1 routed to 5
    assert R.cong_classify(dict(total=0, drt0=33571))["class"] == "NOT-CONGESTED"


def test_flow_setting_and_unlocated():
    assert R.cong_classify(dict(total=0, drt0=25827, drt_end_iter=0))["class"] == "FLOW-SETTING"
    assert R.cong_classify(dict(total=60000, layers={"M3": 30000, "M4": 30000}))["class"] == "UNLOCATED"


def test_one_direction_starved_from_the_layer_table_alone():
    svc = {"M2": 60, "M3": 38409, "M4": 2659, "M5": 58327, "M6": 2354, "M7": 54385, "M8": 841}          # svc t4: M9 on the same outline 617
    c = R.cong_classify(dict(total=157035, layers=svc))
    assert c["class"] == "V-STARVED" and c["fix"] == "m9-grant" and c["gen_env"] == {"OT_GEN_M9_GRANT": "1"} and c["axis_share"] >= 0.95
    ser = {"M2": 1400, "M3": 49, "M4": 1224, "M5": 25, "M6": 386, "M7": 27, "M8": 249}                  # serdes t15
    c = R.cong_classify(dict(total=3360, layers=ser))
    assert c["class"] == "H-STARVED" and c["fix"] == "grow-height" and c["gen_env"] == {}                # M9 is vertical: height, not M9
    assert R.cong_axis({"M2": 5, "M3": 5}) == (None, 0.5)


def test_m9_or_higher_keeps_congestion_class_and_suggests_geometry():
    for top in ("M9", "M11"):
        over = R.cong_classify(f(bins=bins(150, 200, 350, 800), max_layer=top))
        vertical = R.cong_classify(dict(total=1500, layers={"M3": 1500}, max_layer=top))
        assert (over["class"], over["fix"], over["gen_env"]) == ("OVER-MACRO", "widen-channel", {})
        assert (vertical["class"], vertical["fix"], vertical["gen_env"]) == ("V-STARVED", "grow-width", {})
        assert f"routing already reaches {top}" in over["evidence"]
    assert R.cong_classify(dict(total=1500, layers={"M3": 1500}, max_layer="M8"))["fix"] == "m9-grant"


def test_detail_route_far_above_global_overflow_is_packed_cells():
    c = R.cong_classify(dict(total=1294, drt0=496959, die=DIE, bins=bins(450, 590, 510, 660)))           # cl19
    assert c["class"] == "LOCAL-DENSITY"
    assert R.cong_classify(dict(total=30061, drt0=358731, layers={"M5": 15000, "M6": 15061}))["class"] == "UNLOCATED"     # pv v8: 12 times only


def test_edge_strip_before_die_wide_spread():
    pins = [("E", float(y)) for y in range(0, 1000, 2)]
    c = R.cong_classify(f(bins=bins(976, 0, 1000, 1000), macros=[], pins=pins))
    assert c["class"] == "PIN-FACE"


def test_lef_blocked_layers():
    lef = ("MACRO pair\n  SIZE 10 BY 10 ;\n  PIN a\n  END a\n  OBS\n    LAYER M1 ;\n      RECT 0 0 10 10 ;\n    LAYER M5 ;\n      RECT 0 0 10 6 ;\n"
           "    LAYER M6 ;\n      RECT 0 0 1 1 ;\n  END\nEND pair\n")
    assert R.lef_blocked_layers(lef) == {"pair": ["M1", "M5"]}


def rpt(boxes, kind="Vertical"):
    return "".join("violation type: %s congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:30 congestion:10\n"
                   "\tbbox = (%s, %s) - (%s, %s) on Layer -\n" % (kind, i, x, y, x + 0.5, y + 0.5) for i, (x, y) in enumerate(boxes))


def kit(tmp_path, total=50000):
    k = tmp_path / "work"
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    for d in (lg, rp, k / "review", k / "macros"):
        d.mkdir(parents=True)
    (lg / "5_1_grt.log").write_text("[INFO GRT-0096] Final congestion report:\nM6   100  50  50.00%%   3 /  0 / %d\nM7   100  50  50.00%%   0 /  3 / 7\n"
                                    "Total        1000       500           50.00%%             3 /  3 / %d\n" % (total - 7, total))
    (rp / "congestion.rpt").write_text(rpt([(x, y) for x in range(150, 350, 8) for y in range(200, 800, 8)]))
    (k / "config.mk").write_text("export DIE_AREA = 0 0 1000 1000\nexport MAX_ROUTING_LAYER = M8\n")
    (k / "review/macros.tsv").write_text("name\tmaster\tx0\ty0\tx1\ty1\nu0\tpair\t100\t100\t400\t900\nu1\tpair\t460\t100\t760\t900\n")
    (k / "macros/pair.lef").write_text("MACRO pair\n  SIZE 300 BY 800 ;\n  OBS\n" + "".join("    LAYER M%d ;\n      RECT 0 0 300 800 ;\n" % i for i in range(1, 6)) + "  END\nEND pair\n")
    return k


def test_kit_files_to_record_and_stop_line(tmp_path):
    k = kit(tmp_path)
    c = R.cong_work(str(k))
    assert c["class"] == "OVER-MACRO" and c["total"] == 50000 and "M6:49993" in c["evidence"] and c["free_layers_over_macro"] == ["M6", "M7", "M8"]
    line = R.ovf_judge(str(k), 0.0, env={}, route=True)
    assert " cong_class=OVER-MACRO fix=m9-grant; " in line and line.startswith("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=kv3_pv_v9 ")
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["cong_class"] == "OVER-MACRO" and rec["fix"] == "m9-grant" and rec["cong"]["gen_env"] == {"OT_GEN_M9_GRANT": "1"}


def test_signal_iteration_stop_uses_its_report_after_the_clock_final_table(tmp_path):
    k = kit(tmp_path, total=7)
    lg = k / "run/logs/asap7/dp_kv3_pv_v9/base"
    rp = k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    log.write_text(log.read_text().replace("3 / 3 / 7", "0 / 0 / 0").replace("0 /  3 / 7", "0 /  0 / 0") +
                   "OT_GRT_CLOCK_FIRST phase 1: 3904 clock nets routed in 112 s; phase 2: 157727 other nets\n"
                   "[INFO GRT-9130] OT congestion iteration 9/10: 2D overflow 174398 (H 99208 V 75190)\n")
    (rp / "congestion-10.rpt").write_text(rpt([(430, 780)]).replace("congestion:10", "congestion:63020"))
    (rp / "congestion.rpt").write_text("")  # the separate completed-pass report must not override iteration 10

    env = {"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}
    line = R.ovf_judge(str(k), env=env, settle_s=0)
    assert "rule=ITER_OVERFLOW overflow=63020" in line
    assert "cong_class=CHANNEL fix=widen-channel" in line
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["log"] == "congestion-10.rpt"
    assert rec["cong"]["total"] == rec["overflow"] == 63020
    assert rec["hotspot"]["box_um"] == [430.0, 774.0, 473.0, 817.0]
    assert rec["cong"]["evidence"].startswith("H 0 V 63020")


def test_classifier_fault_never_changes_the_stop(tmp_path, monkeypatch):
    k = kit(tmp_path)
    monkeypatch.setattr(R, "cong_features", lambda *a, **kw: 1 / 0)
    line = R.ovf_judge(str(k), 0.0, env={}, route=True)
    assert "rule=FINAL_OVERFLOW overflow=50000" in line and "cong_class=UNLOCATED" in line


def test_next_iteration_table_and_wave_env(tmp_path):
    import autopilot as AP
    import kit_wave as KW
    line = R.ovf_judge(str(kit(tmp_path)), 0.0, env={}, route=True)
    out = tmp_path / "NEXT-ITERATION.tsv"
    assert AP.record_next_iteration(dict(host="epyc8", path="/k", lane="PV-WIDEN", id="j1"), line, out)
    head, row = [x.split("\t") for x in out.read_text().splitlines()]
    assert head[-2:] == ["cong_class", "fix"] and row[-2:] == ["OVER-MACRO", "m9-grant"] and row[1] == "kv3_pv_v9"
    cfg = {"dies": {"kv": {"auto_cong_m9": True}, "s81": {}}}
    assert KW.cong_fix_apply(cfg, "s81", {"reason": line}, {}) == ("OVER-MACRO", [], {})      # no die clock guide in the plan: gen would refuse the grant
    assert KW.cong_fix_env({"reason": line}) == ("OVER-MACRO", {"OT_GEN_M9_GRANT": "1"})
    assert KW.cong_fix_env({"reason": "cong_class=OVER-MACRO"}) == ("OVER-MACRO", {"OT_GEN_M9_GRANT": "1"})
    assert KW.cong_fix_env({"reason": "cong_class=V-STARVED fix=grow-width;"}) == ("V-STARVED", {})
    m9_line = line.replace("fix=m9-grant", "fix=widen-channel")
    assert KW.cong_fix_apply(cfg, "kv", {"reason": m9_line}, {"OT_X": "1"}) == ("OVER-MACRO", [], {"OT_X": "1"})
    assert KW.cong_fix_apply(cfg, "kv", {"q_reason": line}, {"OT_X": "1"}) == ("OVER-MACRO", ["OT_GEN_M9_GRANT"], {"OT_X": "1", "OT_GEN_M9_GRANT": "1"})
    assert KW.cong_fix_apply(cfg, "kv", {"reason": line}, {"OT_GEN_M9_GRANT": "0"})[1:] == ([], {"OT_GEN_M9_GRANT": "0"})        # the row's own env wins
    assert KW.cong_fix_apply({"dies": {"kv": {"auto_cong_fix": False}}}, "kv", {"reason": line}, {}) == (None, [], {})
    assert KW.cong_fix_apply(cfg, "kv", {"reason": "GRT-0116 overflow"}, {}) == (None, [], {})
    assert KW.cong_fix_apply(cfg, "kv", {"reason": "x cong_class=CHANNEL fix=widen-channel; y"}, {}) == ("CHANNEL", [], {})

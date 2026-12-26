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
PACK = {"verdict": "PACKED", "hot_bins": 852, "vertical_hot_bins": 308}                 # cl19's pack_check verdict
KV_DIE = (1494.72, 1520.64)                                                             # the KV pv slot
PV_BLOCKED = {"pv_pair": ["M1", "M2", "M3", "M4", "M5"]}                                # a pv pair blocks M1-M5, leaving M6-M9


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
    # cl19: the overflow IS the interior packed cluster (no macro, channel or pin face holds it), so PACKED still names it.
    c = R.cong_classify(dict(total=1294, die=DIE, bins=bins(450, 590, 510, 660), pack=PACK))
    assert c["class"] == "LOCAL-DENSITY" and c["gen_env"] == {"OT_GPL_SPARSE_UTIL": "0"} and c["config"]["PLACE_DENSITY"] == "0.35"
    assert c["shares"] == {"macro": 0.0, "channel": 0.0, "face": 0.0, "open": 1.0} and c["packed_cells"] is True
    assert R.cong_classify(dict(total=0, drt0=482850))["class"] == "LOCAL-DENSITY"
    assert R.cong_classify(dict(total=0, drt0=165140, drt_last=14000, drt_iters=5))["class"] == "LOCAL-DENSITY"
    assert R.cong_classify(dict(total=0, drt0=165140, drt_last=5, drt_iters=49))["class"] == "NOT-CONGESTED"      # col_h9_r1 routed to 5
    assert R.cong_classify(dict(total=0, drt0=33571))["class"] == "NOT-CONGESTED"


# CONG-CLASS-PACKED 12-15.  pack_check reads the PLACED database and the detail / global ratio reads the router's own violations: both say
# the cells are too tight, neither says WHERE the overflow is, so neither may stand in for the congestion report.  Two measured KV kits,
# re-classified off line with the old PACKED short-circuit bypassed, prove it.
def kv3_pv_v3e():
    """kv3_pv_v3e, PACKED, overflow 67455: shares macro 0.0 channel 0.01 face 0.747 open 0.243.  81 % of the overflow sits in the 30 um WEST
    face strip (x <= 30: 54644; x <= 43: 92.5 %) with the E/S/N strips at 0.0 %, and that face carries 8496 pins against the east face's 1075.
    pack_check's own worst windows -- (627,570), (399,741), (1425,1368) -- are all interior, nowhere near the overflow."""
    b = {}
    b.update(bins(0, 0, 32, 1520, 100))               # the west pin-face strip
    b.update(bins(704, 400, 756, 800, 3))             # the 60 um channel between the pv pairs
    b.update(bins(1200, 400, 1400, 800, 18))          # open area east of the pairs
    return dict(total=67455, die=KV_DIE, max_layer="M9", hv={"H": 40000, "V": 27455}, bins=b, blocked=PV_BLOCKED,
                macros=[(300.0, 200.0, 700.0, 1300.0, "pv_pair"), (760.0, 200.0, 1160.0, 1300.0, "pv_pair")],
                pins=[("W", float(y)) for y in range(0, 1520, 2)] + [("E", float(y)) for y in range(0, 1520, 16)])


def kv3_pv_v4ne():
    """kv3_pv_v4ne, PACKED: shares macro 0.484 channel 0.481 face 0.024 open 0.01 -- 96.5 % over the pv macros and their inter-macro channels.
    Its hot spot, tracked as mid-die, is within 15.6 um of the NORTH die edge (die height 1520.64)."""
    b = {}
    b.update(bins(400, 1200, 600, 1504, 50))          # over the north pv pair body, up to 12.6 um from the north edge
    b.update(bins(704, 1200, 756, 1504, 177))         # the 60 um inter-macro channel
    b.update(bins(0, 300, 32, 500, 24))               # a little on the west pin face
    b.update(bins(1200, 300, 1300, 400, 6))           # a little open area
    return dict(total=97996, die=KV_DIE, max_layer="M9", hv={"H": 50000, "V": 47996}, bins=b, blocked=PV_BLOCKED,
                macros=[(300.0, 900.0, 700.0, 1512.0, "pv_pair"), (760.0, 900.0, 1160.0, 1512.0, "pv_pair")],
                pins=[("W", float(y)) for y in range(0, 1520, 2)])


def test_packed_never_stands_in_for_the_congestion_report():
    """A PACKED verdict must not change where the overflow is: the class is the same with and without it."""
    for build in (kv3_pv_v3e, kv3_pv_v4ne):
        plain, packed = R.cong_classify(build()), R.cong_classify(dict(build(), pack=PACK))
        assert packed["class"] == plain["class"] and packed["shares"] == plain["shares"]
        assert packed["fix"] == plain["fix"] and packed["packed_cells"] is True
        assert "pack_check PACKED" in packed["evidence"]


def test_packed_pin_face_kit_is_classified_on_its_face_not_on_the_pack_verdict():
    c = R.cong_classify(dict(kv3_pv_v3e(), pack=PACK))
    assert c["class"] == "PIN-FACE" and c["fix"] == "spread-face-pins" and c["face"] == "W" and c["gen_env"] == {}
    assert c["shares"]["face"] >= 0.7 and c["shares"]["macro"] == 0.0        # not the interior density the PACKED label claimed
    assert "lengthen the face" in c["plan_row"]


def test_packed_over_macro_kit_widens_its_channels_instead_of_lowering_density():
    c = R.cong_classify(dict(kv3_pv_v4ne(), pack=PACK))
    assert c["class"] == "OVER-MACRO" and c["fix"] == "widen-channel" and c["also"] == "CHANNEL" and c["gen_env"] == {}
    assert c["shares"]["macro"] + c["shares"]["channel"] >= 0.95           # growth and density recipes are both contraindicated here
    assert c["free_layers_over_macro"] == ["M6", "M7", "M8", "M9"]


def test_packed_kit_with_81_percent_over_macros_is_over_macro_at_m11():
    """S81 svc pvso_entry__t2 (12-19): its kit-local classifier copy (12-15, before CONG-CLASS-PACKED) printed `LOCAL-DENSITY fix spread-rows` for 33,372 at
    the stop because pack_check said PACKED; the report classified against the macro boxes is macro 81.6 % / channel 18.4 % / open ~0.  The current
    classifier must say OVER-MACRO (never LOCAL-DENSITY) with the packed flag only as evidence, at M11 too."""
    macro = bins(150, 150, 350, 350, v=100)                                  # 35 x 35 cells inside the first macro
    chan = bins(410, 150, 450, 350, v=100)                                   # the 60 um channel
    scale = len(macro) / 0.816
    n_chan = int(round(scale * 0.184 / 1))
    g = dict(total=33372, die=DIE, macros=MAC, blocked={"pair": ["M1", "M2", "M3", "M4", "M5"]}, max_layer="M11", hv={"H": 16601, "V": 16771},
             bins={**macro, **{k: 100 for k in list(chan)[:n_chan]}}, pack=PACK)
    c = R.cong_classify(g)
    assert 0.78 <= c["shares"]["macro"] <= 0.85 and c["shares"]["open"] <= 0.01, c["shares"]
    assert c["class"] == "OVER-MACRO" and c["packed_cells"] is True
    assert c["class"] != "LOCAL-DENSITY" and c["fix"] != "spread-rows" and "pack_check PACKED" in c["evidence"]


def test_packed_still_names_overflow_left_in_open_standard_cell_area():
    """The genuine LOCAL-DENSITY case survives: nothing structural holds the overflow, so the packed cells explain it."""
    for ev in ({"pack": PACK}, {"drt0": 496959}):                           # pack_check, or the detail / global ratio (cl19: 383 times)
        c = R.cong_classify(dict(total=1294, die=KV_DIE, bins=bins(600, 560, 760, 600), **ev))
        assert c["class"] == "LOCAL-DENSITY" and c["fix"] == "spread-rows" and c["shares"]["open"] == 1.0
    wide = R.cong_classify(dict(total=67455, die=KV_DIE, bins=bins(0, 0, 1494, 800), pack=PACK))
    assert wide["class"] == "LOCAL-DENSITY" and wide["also"] == "DIE-WIDE"  # die-wide AND packed: spread the rows, and the spread is recorded


def test_a_capped_report_never_flips_packed_cells_to_grow_outline():
    """A truncated report says nothing about packing: same hot spot, capped or not, same class (review of PR 16)."""
    spot = dict(total=150000, die=KV_DIE, bins=bins(600, 560, 760, 600), pack=PACK)
    for capped in (False, True):
        c = R.cong_classify(dict(spot, capped=capped))
        assert c["class"] == "LOCAL-DENSITY" and c["fix"] == "spread-rows"
    assert R.cong_classify(dict(spot, capped=True))["also"] == "DIE-WIDE"
    del spot["pack"]
    assert R.cong_classify(dict(spot, capped=True))["class"] == "DIE-WIDE"          # unpacked: unchanged


def test_overflow_over_macros_is_never_called_local_density():
    """over, but free layers to spare on a die-wide spread: OVER-MACRO is skipped and the kit is DIE-WIDE, packed or not."""
    g = dict(total=67455, die=KV_DIE, max_layer="M9", hv={"H": 1, "V": 1}, bins=bins(0, 0, 1494, 1000),
             macros=[(100.0, 100.0, 1400.0, 900.0, "big")], blocked={"big": ["M1"]})
    plain, packed = R.cong_classify(g), R.cong_classify(dict(g, pack=PACK))
    assert plain["shares"]["macro"] >= 0.4 and plain["spread_frac"] >= R.CONG_DIEWIDE_FRAC
    assert plain["class"] == packed["class"] == "DIE-WIDE" and packed["packed_cells"] is True
    assert "no macro, channel or pin face holds the overflow" not in packed["evidence"]


def test_packed_cells_is_always_on_the_record():
    assert R.cong_classify(dict(total=0, pack=PACK))["packed_cells"] is True                       # total < 1000, pack_check
    assert R.cong_classify(dict(total=0, drt0=482850))["packed_cells"] is True                     # total < 1000, mass DRC
    assert R.cong_classify(dict(total=0, drt0=33571))["packed_cells"] is False                     # NOT-CONGESTED
    assert R.cong_classify(f(bins=bins(150, 200, 350, 800)))["packed_cells"] is False              # OVER-MACRO, no evidence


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
                   "[INFO GRT-9130] OT congestion iteration 9/15: 2D overflow 174398 (H 99208 V 75190)\n"
                   "[INFO GRT-9130] OT congestion iteration 10/15: 2D overflow 63020 (H 0 V 63020)\n")
    (rp / "congestion-10.rpt").write_text(rpt([(430, 780)]).replace("congestion:10", "congestion:63020"))
    (rp / "congestion.rpt").write_text("")  # the separate completed-pass report must not override iteration 10

    env = {"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}
    line = R.ovf_judge(str(k), env=env, settle_s=0)
    assert "rule=ITER_OVERFLOW overflow=63020" in line
    assert "cong_class=CHANNEL fix=widen-channel" in line
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["log"] == "5_1_grt.log"                   # the router's own number decides; its report says where (hotspot)
    assert rec["cong"]["total"] == rec["overflow"] == 63020
    assert rec["hotspot"]["box_um"] == [430.0, 774.0, 473.0, 817.0]
    assert rec["cong"]["evidence"].startswith("H 0 V 63020")


def test_a_report_ahead_of_the_routers_line_waits_and_the_final_table_still_stops(tmp_path):
    """OVF-OWN-NUMBER 12-25: report 10 is on disk, the router has printed line 9 only: no stop from the report's own sum.  A route that ends there prints
    its final table (12 of 12 finished logs on the hosts, last lines 3/10 to 11/15), and that stops it."""
    k = kit(tmp_path, total=63020)
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    table = log.read_text()
    line9 = "[INFO GRT-9130] OT congestion iteration 9/15: 2D overflow 174398 (H 99208 V 75190)\n"
    log.write_text(line9)
    (rp / "congestion-10.rpt").write_text(rpt([(430, 780)]).replace("congestion:10", "congestion:63020"))
    (rp / "congestion.rpt").write_text("")
    env = {"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}
    assert R.ovf_judge(str(k), env=env, settle_s=0) is None
    log.write_text(line9 + table)
    assert "rule=FINAL_OVERFLOW overflow=63020" in R.ovf_judge(str(k), env=env, settle_s=0)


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


# ------------------------------------------------------------------------------------------------ CONG-CLASS-MEASURED 12-16
# A classifier that cannot tell "no congestion" from "I could not measure congestion" is a failing check.  Measured on the fleet 12-16:
# 75 of 283 kit records across the 8 build hosts carried cong_class NOT-CONGESTED / fix none (70 of them with cong.total 0) while their own
# evidence field or congestion-N.rpt showed overflow >= 1000; the worst, dsdv_slice_kv512_C__t1, published cong.total 0 and
# evidence "H 70187 V 69810" on one object beside its own stop overflow 139997 (70187 + 69810 = 139997).  So: never NOT-CONGESTED without
# a total, never NOT-CONGESTED against this record's own report, and always say the SIZE of what was examined.
KV512 = dict(hv={"H": 70187, "V": 69810}, die=(1157.76, 2747.52), markers=20000, markers_hv={"H": 10000, "V": 10000},
             capped=True, capped_hv={"H": True, "V": True}, bins=bins(0, 0, 1000, 2000, 7))


def test_a_missing_total_is_unmeasured_not_not_congested():
    """No total read at all: int(None or 0) == 0 used to leave here as NOT-CONGESTED / fix none."""
    c = R.cong_classify(dict(KV512))                                     # no "total" key at all
    assert c["class"] == "UNMEASURED" and c["fix"] == "measure"
    assert c["measured"]["total_read"] is None and "NOT READ" in c["evidence"]
    assert "reclass_next_iteration.py" in c["plan_row"]
    assert R.cong_classify(dict(KV512, total=None))["class"] == "UNMEASURED"      # key present but None (cong_features sets it so)
    # with NO congestion report either, only this guard can fire -- and that is the commonest shape on the fleet (21 of 283 kit records
    # on 12-16 carried no classifier total at all).  Both of these used to be NOT-CONGESTED / fix none.
    assert R.cong_classify({})["class"] == "UNMEASURED"
    assert R.cong_classify(dict(total=None, die=(1000.0, 1000.0), markers=0, markers_hv={}, capped_hv={}))["class"] == "UNMEASURED"
    assert R.cong_classify(dict(total=None, drt0=482850))["class"] == "UNMEASURED"       # not even packed cells may stand in for a total


def test_a_total_that_contradicts_the_records_own_report_gives_no_class():
    """cong.total 0 beside evidence H 70187 V 69810: both may not be published on one object."""
    c = R.cong_classify(dict(KV512, total=0))
    assert c["class"] == "UNMEASURED" and c["fix"] == "measure"
    assert c["measured"]["report_overflow_pergcell"] == 139997 and c["total"] == 0
    assert "contradicts" in c["evidence"] and "139997" in c["evidence"]
    assert R.cong_classify(dict(KV512, total=999))["class"] == "UNMEASURED"
    assert R.cong_classify(dict(KV512, total=139997))["class"] != "UNMEASURED"    # an agreeing total: a real class again
    assert R.cong_classify(dict(KV512, total=0, hv={}))["class"] == "UNMEASURED"  # read from the bins when the report had no H/V header


def test_a_genuinely_clean_kit_is_still_not_congested():
    """A measured zero with nothing in the report stays NOT-CONGESTED: the guards must not swallow the real classes."""
    c = R.cong_classify(dict(total=0, markers=0, markers_hv={}, capped_hv={}))
    assert c["class"] == "NOT-CONGESTED" and c["fix"] == "none"
    # ...and it says what it is NOT a statement about: an under-filled placement also routes clean (t15: overflow 0, auto_geom FAIL,
    # fill 0.019, empty 0.8884).  A low overflow read as "the unit is in good shape" cost four hours of recompute on 12-16.
    assert "says nothing about the PLACEMENT" in c["note"] and "auto_geom.json" in c["note"]
    assert R.cong_classify(dict(total=0, drt0=482850))["class"] == "LOCAL-DENSITY"          # cl19, unchanged
    assert R.cong_classify(dict(total=0, drt0=25827, drt_end_iter=0))["class"] == "FLOW-SETTING"


def test_every_record_reports_the_size_of_what_was_examined():
    """On every path, whatever the class: a zero here is a failed measurement, not a calm kit."""
    for c in (R.cong_classify(dict(total=0)),                                               # NOT-CONGESTED
              R.cong_classify(dict(KV512)),                                                 # UNMEASURED
              R.cong_classify(f(bins=bins(150, 200, 350, 800))),                             # OVER-MACRO
              R.cong_classify(dict(total=50000))):                                           # UNLOCATED
        m = c["measured"]
        for k in ("total_read", "total_source", "report_file", "report_markers", "report_markers_hv", "report_capped",
                  "report_capped_hv", "report_overflow_pergcell", "congested_bins", "layer_rows", "die_known", "macros_read",
                  "placement_read"):
            assert k in m, (c["class"], k)
        assert m["placement_read"] is False      # these rules read routing demand, never the placement verdict
        assert "examined:" in c["evidence"]
    big = R.cong_classify(dict(KV512))["measured"]
    assert big["report_markers"] == 20000 and big["congested_bins"] == 125 * 250 and big["report_capped_hv"] == {"H": True, "V": True}


def test_a_report_truncated_in_one_direction_only_is_still_truncated(tmp_path):
    """svc_hi_dsdv_svc_rs__t3 congestion-10.rpt: 10000 H records + 3003 V = 13003 combined, under REPORT_MARKER_CAP, yet H IS truncated."""
    # 10000 is MEASURED, not a tunable: epyc7 congestion-10.rpt of svc_hi_dsdv_svc_rs__t3 has exactly 10000 H records and 3003 V, and of
    # dsdv_slice_kv512_C__t1 exactly 10000 / 10000.  Pinned as a literal so raising the constant cannot hide the truncation.
    assert R.REPORT_DIR_MARKER_CAP == 10000
    text = (rpt([(float(8 * i % 896), 100.0) for i in range(10000)], kind="Horizontal")
            + rpt([(float(8 * i % 896), 300.0) for i in range(3003)], kind="Vertical"))
    _b, _hv, n, nhv = R.cong_markers(text)
    assert n == 13003 < R.REPORT_MARKER_CAP
    assert nhv == {"H": 10000, "V": 3003}
    k = kit(tmp_path, total=50000)
    (k / "run/reports/asap7/dp_kv3_pv_v9/base/congestion.rpt").write_text(text)
    c = R.cong_work(str(k))
    assert c["measured"]["report_capped_hv"] == {"H": True, "V": False} and c["measured"]["report_capped"] is True
    assert c["measured"]["report_file"] == "congestion.rpt"      # which report was examined, not just how much of it
    assert "AT THE PER-DIRECTION MARKER CAP (H)" in c["evidence"]
    # a capped report's SUMS are lower bounds; its SHARES are not bounds in either direction (both ends truncated)
    assert "its SUMS are lower bounds and its SHARES are not bounds at all" in c["evidence"]
    assert c["shares_of_truncated_report"] is True
    assert "shares OF THE REPORTED, TRUNCATED total" in c["evidence"] and "not bounds in either direction" in c["evidence"]
    clean = R.cong_classify(f(bins=bins(150, 200, 350, 800)))        # uncapped: no truncation caveat on its shares
    assert clean["shares_of_truncated_report"] is False and "TRUNCATED" not in clean["evidence"]


def test_the_kv512_stop_records_unmeasured_instead_of_fix_none(tmp_path):
    """End to end on the real shape: an iteration stop that hands over no overflow, log holding a clock-only 'Total 0 / 0 / 0' table."""
    k = kit(tmp_path, total=7)
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    log.write_text(log.read_text().replace("3 / 3 / 7", "0 / 0 / 0").replace("0 /  3 / 7", "0 /  0 / 0"))
    (rp / "congestion-10.rpt").write_text(rpt([(430.0, 780.0)]).replace("congestion:10", "congestion:139997"))
    (rp / "congestion.rpt").write_text("")
    dec = {"overflow": None, "iteration": 10, "log": "congestion-10.rpt", "report": str(rp / "congestion-10.rpt")}
    rec = R.cong_work(str(k), dec)
    assert rec["class"] == "UNMEASURED" and rec["fix"] == "measure" and rec["total"] == 0
    assert rec["measured"]["report_overflow_pergcell"] == 139997
    good = R.cong_work(str(k), dict(dec, overflow=139997, rule="ITER_OVERFLOW"))
    assert good["class"] not in ("UNMEASURED", "NOT-CONGESTED") and "the stop decision (ITER_OVERFLOW)" in good["evidence"]


def test_a_fresh_stop_can_never_be_unmeasured(tmp_path):
    """SCOPE, measured rather than assumed: ovf_iter_decide / ovf_final_decide ALWAYS put `overflow` in the decision, and ovf_record hands
    that decision to cong_work, so a kit stopping now always has a total and classes normally.  Neither guard can fire on the stop path --
    guard 1 because the total is present, guard 2 because a stop requires a large overflow.  UNMEASURED therefore reaches a record only
    through a RE-READ (reclass_next_iteration, or cong_work with no decision) of a kit an older classifier already mis-recorded, which is
    exactly the 21 + 72 fleet records this change is for.  A reader of the stop line will never see it."""
    k = kit(tmp_path, total=7)
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    log.write_text(log.read_text().replace("3 / 3 / 7", "0 / 0 / 0").replace("0 /  3 / 7", "0 /  0 / 0") +
                   "[INFO GRT-9130] OT congestion iteration 9/15: 2D overflow 150000 (H 75000 V 75000)\n"
                   "[INFO GRT-9130] OT congestion iteration 10/15: 2D overflow 139997 (H 70187 V 69810)\n")
    (rp / "congestion-10.rpt").write_text(rpt([(430.0, 780.0)]).replace("congestion:10", "congestion:139997"))
    (rp / "congestion.rpt").write_text("")
    line = R.ovf_judge(str(k), env={"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}, settle_s=0)
    assert "overflow=139997" in line and "cong_class=UNMEASURED" not in line, line
    assert json.loads((k / R.NEXT_NAME).read_text())["cong"]["total"] == 139997      # the stop's own overflow, never 0


def test_unmeasured_travels_the_whole_publish_path(tmp_path):
    """TEST-NEW-CLASSES-LIVE: a PR adding a class must run the FULL publish path with a row of that class, not just the classifier.
    UNMEASURED has to survive the stop-line form -> autopilot's OVF_CONG_RE -> record_next_iteration -> a NEXT-ITERATION.tsv row ->
    kit_wave's CONG_CLASS_RE, because each of those re-parses the class out of text with its OWN regex and a new class can be dropped by
    any one of them.  The line is built by ovf_line from a re-read record, which is how such a row is actually published."""
    import autopilot as AP
    import kit_wave as KW
    d = {"type": "dsdv_slice_kv512_C__t1", "rule": "ITER_OVERFLOW", "overflow": 139997, "iteration": 10,
         "why": "overflow 139997 at iteration 10 > 20000", "log": "congestion-10.rpt",
         "hotspot": {"box_um": [387.0, 387.0, 430.0, 430.0], "share_pct": 7, "nets": []},
         "cong": R.cong_classify(dict(KV512))}                       # the re-read verdict: no total could be read
    assert d["cong"]["class"] == "UNMEASURED"
    line = R.ovf_line(d, stamp=False)
    assert "cong_class=UNMEASURED fix=measure" in line, line
    m = AP.OVF_CONG_RE.search(line)
    assert m and (m[1], m[2]) == ("UNMEASURED", "measure"), line      # autopilot's regex, not ours
    out = tmp_path / "NEXT-ITERATION.tsv"
    assert AP.record_next_iteration(dict(host="epyc7", path="/k", lane="CONGCLASS", id="j1"), line, out)
    head, rowtxt = [x.split("\t") for x in out.read_text().splitlines()]
    assert head[-2:] == ["cong_class", "fix"] and rowtxt[-2:] == ["UNMEASURED", "measure"], rowtxt
    assert len(rowtxt) == len(head), (len(rowtxt), len(head))        # the published row is not wider than its header
    assert KW.cong_fix_env({"reason": line}) == ("UNMEASURED", {})    # launches nothing off an unmeasured row
    assert KW.cong_fix_apply({"dies": {"s81": {}}}, "s81", {"reason": line}, {}) == ("UNMEASURED", [], {})
    assert R.cong_stale_line(line)[1] is None                         # and a reader does not call it a stale kit copy


def test_unmeasured_never_carries_a_fix_env_and_is_not_called_stale():
    import kit_wave as KW
    assert R.CONG_FIX["UNMEASURED"]["gen_env"] == {}
    line = "OT_GRT_OVERFLOW_ABORT overflow=139997 cong_total=0 cong_class=UNMEASURED fix=measure"
    assert KW.cong_fix_env({"reason": line}) == ("UNMEASURED", {})
    assert KW.cong_fix_env({"reason": line})[0] != "STALE-CLASSIFIER"   # the honest refusal is not a stale kit copy
    assert R.cong_stale(139997, "UNMEASURED", 0) is None            # total 0 beside UNMEASURED IS what these rules give
    assert R.cong_stale(139997, "NOT-CONGESTED", 0) is not None     # the old rows still read as stale
    assert R.cong_stale_line(line)[1] is None and R.cong_stale_line(line.replace("UNMEASURED", "NOT-CONGESTED"))[1] is not None

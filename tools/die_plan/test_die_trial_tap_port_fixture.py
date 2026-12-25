#!/usr/bin/env python3
"""clock_port_lines fixture of the TAPFIX / TAPFIX2 flags of die_trial.py (PR #1140, PR-REVIEW-2: 40 of 107 mutants of the coordinate code stayed green because the tests
reached it only through extracted helpers).  ONE small die, the REAL helpers (no stubbed stub_on_terminal / tap_pin_pg_clear / StubRegistry / m9_* / snap_*): taps whose M9
port misses its pin, taps that hit, a second tap on the same pin, a tap with an M8 obstruction, START-stage taps that miss their anchor, written-port check on the result.
Every expected coordinate below was derived by hand from the track grid (M9 x = 0.04 + 0.08 k, M8 y the same, M8 PG rails every 2.16 um) and then compared with the output."""
import ast, math
from pathlib import Path

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
FUNCS = {"m9_port_box", "m9_overlaps", "m9_port_ok", "pin_die_rects", "m9_port_on_pin", "stage_anchor_rect", "stage_tap_on_pin", "_clock_port_lines_base", "classify_port_box",
         "check_written_ports", "snap_track", "snap_track_y", "stub_box", "tap_pin_pg_clear", "stub_on_terminal", "lef_pin_rects"}
CONSTS = {"M9_PORT_W_UM", "M9_PORT_L_UM", "M9_PORT_GAP_UM", "TAP_PIN_W_UM", "TAP_PIN_LEN_UM", "TAP_STUB_GAP_UM", "TAP_PORT_NEAR_X_UM", "ANCHOR_PIN_HALF_UM", "NDR_TRACKS",
          "TAP_PIN_PG_GAP_UM", "TAP_PIN_PG_GAP_OVERRIDE"}

# LEF of the part types: pin rectangles (layer, x0, y0, x1, y1), type frame = die frame here
LEFS = {
    "blk.lef": {"clk": [("M7", 10.30, 19.50, 10.60, 20.50)],                       # tpA / tpB miss it by 0.3 um in x, tpB shares it
                "clkh": [("M7", 9.90, 28.00, 10.10, 29.00)],                       # tpH hits
                "clkt": [("M7", 50.20, 19.50, 50.60, 20.50)],                      # tpT: the M9 track k = 2 right of the snapped x overlaps
                "clkw": [("M7", 60.30, 19.50, 60.60, 20.50), ("M8", 61.30, 19.50, 61.60, 20.50), ("M9", 62.30, 19.50, 62.60, 20.50)],
                "clkp": [("M7", 40.30, 21.40, 40.60, 21.80)],                      # tpP: stub at x 40.44 that the stage tap s4 sits on
                "clkn": [("M7", 70.30, 19.50, 70.60, 20.50)],
                "clkp2": [("M7", 41.26, 19.50, 41.56, 20.50)],                     # tpP2: stub at (41.40, 20.04)
                "clkq": [("M7", 41.23, 19.00, 41.40, 21.00)],                      # tpQ: the M9 track k = 3 (x 41.24) overlaps it, right on the stub of tpP2
                "clkr": [("M7", 41.20, 19.90, 41.40, 20.60)],                      # tpR hits it (M9 port at x 41.24)
                "clkthin": [("M7", 10.30, 19.99, 10.60, 20.05)],                   # 0.06 tall: ONE M8 track (20.04) inside it
                "clkmid": [("M7", 10.30, 19.94, 10.60, 20.30)]},                   # 0.36 tall: tracks 20.04, 20.12 and 20.20 inside it
}


def ns_for(m9=False, stage=False, try_track=False, ignore_pg=False, obs=None, stripes=()):
    ns = {"math": math, "os": __import__("os"), "TAP_STAGE_PIN_FIX": stage, "TAP_M9_PORT_FIX": m9, "TAP_M9_TRY_TRACK": try_track, "TAP_M9_FIXED": [], "TAP_M9_UNFIXED": [],
          "_PIN_CACHE": {}, "_PIN_NAMES": [], "WRITTEN_PORTS": [], "TAP_PIN_PG_CLEAR": False, "TAP_PIN_SNAP": True, "TAP_STUB_ON_TERMINAL": False, "TAP_M8_PORTS": None,
          "TAP_STUB_OBS": obs, "TAP_TERMINAL_LEF": lambda part: "blk.lef", "die_m8_stripes": lambda P: list(stripes), "TAP_STUB_IGNORE_MODEL_PG": ignore_pg, "TAP_STUB_MOVED": [],
          "_lef_pins_all": lambda path: {k: list(v) for k, v in LEFS[path].items()}}
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(x.id in CONSTS for t in n.targets for x in ast.walk(t) if isinstance(x, ast.Name)) and "environ" not in ast.unparse(n):
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.ClassDef) and n.name == "StubRegistry":
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.FunctionDef) and n.name in FUNCS:
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    ns["_lef_pin_rects"] = lambda lef, names: ({nm: [tuple(r) for r in LEFS[lef].get(nm, [])] for nm in names}, None)
    return ns


class P:
    parts = {"blk": {"type": "T"}, "blkO": {"type": "T"}}
    types = {"T": {"clock": {"view_taps": [("clk", 0, 0), ("clkh", 0, 0), ("clkt", 0, 0), ("clkp", 0, 0)]}}}

    def to_die(self, part, xy):
        return xy

    def to_type(self, part, xy):
        return xy


def lines(ns, taps):
    return ns["_clock_port_lines_base"](P(), (1.0, 1.0), taps)


def loc(out, tp, layer):
    """(x, y) of the place_pin line of tap tp on `layer`; None when it has none on that layer"""
    for l in out:
        if f"-pin_name {tp} -layer {layer} " in l:
            a = l.split("-location {")[1].split("}")[0].split()
            return float(a[0]), float(a[1])
    return None


def close(a, b, e=1.5e-3):
    return a is not None and b is not None and abs(a[0] - b[0]) < e and abs(a[1] - b[1]) < e


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
TAPS_M9 = [("tpA", 10.01, 20.0, "blk", "clk", 0),       # misses its pin (0.3 um right): M8 stub on the pin, x = snap(10.45) = 10.44
           ("tpB", 10.01, 20.04, "blk", "clk", 0),      # same pin, 0.04 above: the stub of tpA is in the way, the next legal M8 track
           ("tpH", 10.01, 28.5, "blk", "clkh", 0)]      # hits its pin: stays an M9 port


def test_fixture_flag_off_all_taps_are_the_snapped_m9_ports():
    ns = ns_for(m9=False)
    out = lines(ns, TAPS_M9)
    assert [loc(out, t, "M9") for t in ("tpA", "tpB", "tpH")] == [(10.04, 20.04), (10.04, 20.04), (10.04, 28.52)]
    assert not any("-layer M8" in l for l in out) and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []


def test_fixture_two_taps_on_one_pin_get_two_spaced_m8_stubs_and_the_hit_stays_m9():
    ns = ns_for(m9=True)
    out = lines(ns, TAPS_M9)
    a, b = loc(out, "tpA", "M8"), loc(out, "tpB", "M8")
    assert close(a, (10.44, 20.04)), a                                         # nearest M8 y track to 20.0 (20.04) on the pin x track 10.44
    assert loc(out, "tpA", "M9") is None and loc(out, "tpB", "M9") is None
    assert close(b, (10.44, 19.88)), b      # 0.08 stub height + 0.04 gap = 0.12 -> the first M8 track below that is 0.16 away; the track above (20.20) is farther from the pin y 20.04
    assert loc(out, "tpH", "M9") is not None and loc(out, "tpH", "M8") is None and close(loc(out, "tpH", "M9"), (10.04, 28.52))
    assert [f[:2] for f in ns["TAP_M9_FIXED"]] == [("tpA", "M8"), ("tpB", "M8")] and ns["TAP_M9_UNFIXED"] == []
    assert ns["TAP_M9_FIXED"][0][2] == (10.04, 20.04) and ns["TAP_M9_FIXED"][0][3] == (10.44, 20.04) and ns["TAP_M9_FIXED"][1][3] == (10.44, 19.88)   # from the snapped M9 point to the stub centre
    # written boxes: the M8 stub is 0.32 x 0.08 around its centre, the M9 port 0.04 x 0.32
    w = {x[0]: x for x in ns["WRITTEN_PORTS"]}
    assert w["tpA"][1] == "M8" and all(abs(p - q) < 1e-9 for p, q in zip(w["tpA"][4:8], (a[0] - 0.16, a[1] - 0.04, a[0] + 0.16, a[1] + 0.04)))
    assert w["tpH"][1] == "M9" and all(abs(p - q) < 1e-9 for p, q in zip(w["tpH"][4:8], (10.02, 28.36, 10.06, 28.68)))
    # the place_pin line carries pin_size (length, width) = (0.32, 0.08) for the M8 stub
    assert any("-pin_name tpA -layer M8" in l and "-pin_size {0.32 0.08}" in l for l in out)


def test_fixture_an_m8_obstruction_leaves_the_port_and_names_the_reason():
    ns = ns_for(m9=True, obs=lambda part, box: part == "blkO")
    out = lines(ns, [("tpO", 10.01, 20.0, "blkO", "clk", 0), ("tpA", 10.01, 20.0, "blk", "clk", 0)])
    assert loc(out, "tpO", "M9") is not None and loc(out, "tpO", "M8") is None
    assert ns["TAP_M9_UNFIXED"] == [("tpO", "--tap-pins-pg-clear: no PG-free M8 track within 20.0 um of (10.44, 20.0); an M8 obstruction of the abstract")]
    assert ns["TAP_M9_FIXED"] == [("tpA", "M8", (10.04, 20.04), (10.44, 20.04))]
    assert loc(out, "tpA", "M8") is not None                                   # the obstruction test is per part: the other part's stub is placed
    # a stub that was refused is not registered: tpA, at the same place, gets the nearest track, not the next one
    assert close(loc(out, "tpA", "M8"), (10.44, 20.04))


def test_fixture_the_stub_search_starts_from_the_unsnapped_tap_point():
    ns = ns_for(m9=True)
    out = lines(ns, [("tpA", 10.01, 20.33, "blk", "clk", 0)])
    assert close(loc(out, "tpA", "M8"), (10.44, 20.36)) and ns["TAP_M9_FIXED"][0][2] == (10.04, 20.36)


def test_fixture_ignore_model_pg_skips_the_die_m8_stripes_of_the_stub():
    stripes = [(19.98, 20.10, 0.0, 100.0)]          # a die M8 PG stripe across the pin at y 19.98 .. 20.10: the PG-clear stub must keep 0.16 away
    on = ns_for(m9=True, stripes=stripes)
    off = ns_for(m9=True, stripes=stripes, ignore_pg=True)
    a = loc(lines(on, [("tpA", 10.01, 20.0, "blk", "clk", 0)]), "tpA", "M8")
    b = loc(lines(off, [("tpA", 10.01, 20.0, "blk", "clk", 0)]), "tpA", "M8")
    assert close(b, (10.44, 20.04)) and close(a, (10.44, 19.72)), (a, b)       # stripes honoured by default, ignored with OT_TAP_STUB_IGNORE_MODEL_PG
    assert off["TAP_M9_FIXED"] == [("tpA", "M8", (10.04, 20.04), (10.44, 20.04), "model-PG-ignored")] and on["TAP_M9_FIXED"] == [("tpA", "M8", (10.04, 20.04), (10.44, 19.72))]


def test_fixture_the_m9_track_retarget_moves_the_port_to_the_overlapping_track():
    taps = [("tpT", 50.01, 20.0, "blk", "clkt", 0)]
    off = ns_for(m9=True, try_track=False)
    out = lines(off, taps)
    assert loc(out, "tpT", "M8") is not None and off["TAP_M9_FIXED"][0][:2] == ("tpT", "M8")           # retarget off: straight to the stub
    on = ns_for(m9=True, try_track=True)
    out = lines(on, taps)
    assert close(loc(out, "tpT", "M9"), (50.20, 20.04)), out                                            # x = snapped 50.04 + 2 tracks, y on the pin's M8 track
    assert loc(out, "tpT", "M8") is None
    f = on["TAP_M9_FIXED"]
    assert len(f) == 1 and f[0][0] == "tpT" and f[0][1] == "M9" and f[0][2] == (50.04, 20.04) and close(f[0][3], (50.20, 20.04))
    w = [x for x in on["WRITTEN_PORTS"] if x[0] == "tpT"][0]
    assert w[1] == "M9" and close((w[2], w[3]), (50.20, 20.04)) and abs(w[4] - 50.18) < 1e-9 and abs(w[6] - 50.22) < 1e-9


def test_fixture_the_pin_layers_are_m7_and_m8_only():
    ns = ns_for(m9=True)
    ns["_PIN_NAMES"].append("clkw")
    rects = ns["pin_die_rects"](P(), "blk", "clkw", "blk.lef")
    assert sorted(rects) == [(60.30, 19.50, 60.60, 20.50), (61.30, 19.50, 61.60, 20.50)]
    # cached per LEF: a second pin name of the same LEF does not re-read it
    n = []
    ns["_lef_pin_rects"] = lambda lef, names: (n.append(1) or {"clk": [("M7", 1, 2, 3, 4)]}, None)
    ns["_PIN_CACHE"].clear()
    ns["pin_die_rects"](P(), "blk", "clk", "blk.lef")
    ns["pin_die_rects"](P(), "blk", "clk", "blk.lef")
    assert len(n) == 1


def test_fixture_the_pin_names_are_collected_for_the_one_pass_read():
    ns = ns_for(m9=True)
    seen = []
    orig = ns["_lef_pin_rects"]
    ns["_lef_pin_rects"] = lambda lef, names: (seen.append(set(names)) or orig(lef, names))
    lines(ns, TAPS_M9)
    assert seen == [{"clk", "clkh"}]


# ---- START-stage taps (part not in the plan): the anchor pin is 0.4 x 0.21 around the unsnapped tap point ------------------------------------------------------------------------------
STAGE = [("s1", 30.01, 21.6, "stage_part", "clk", 0),     # y = 10 x 2.16: on a PG rail, the snapped y moves 0.3 away from the anchor pin -> the unsnapped y 21.6 is used
         ("s2", 30.01, 21.6, "stage_part", "clk", 0),     # same place: no M9 track overlaps the pin and keeps 0.04 from s1 -> an M8 stub over the anchor pin
         ("s3", 30.01, 21.6, "stage_part", "clk", 0),     # same place again: the stub of s2 blocks every M8 track of the pin window -> unfixed
         ("s5", 20.01, 22.0, "stage_part", "clk", 0)]     # snapped (20.04, 22.04) overlaps the anchor 21.895 .. 22.105: left alone


def test_fixture_stage_flag_off_leaves_the_missing_ports():
    ns = ns_for(stage=False)
    out = lines(ns, STAGE)
    assert loc(out, "s1", "M9") == (30.04, 21.96)           # the snapped y is pushed off the PG rail at 21.6 by 0.36 um: it misses the anchor pin (21.495 .. 21.705)
    assert ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == [] and not any("-layer M8" in l for l in out)


def test_fixture_stage_taps_move_to_an_overlapping_y_then_to_an_m8_stub_then_are_unfixed():
    ns = ns_for(stage=True)
    out = lines(ns, STAGE)
    assert close(loc(out, "s1", "M9"), (30.04, 21.60)), out                       # the unsnapped pin y: the cheapest candidate
    s2 = loc(out, "s2", "M8")
    assert s2 == (30.04, 21.64), s2        # x = track nearest the anchor centre, y = the track nearest 21.6 inside the pin window (21.535 .. 21.665)
    assert loc(out, "s2", "M9") is None and loc(out, "s3", "M8") is None and loc(out, "s3", "M9") == (30.04, 21.96)    # s3: left as the snapped M9 port (the gate will stop the kit)
    f = {x[0]: x for x in ns["TAP_M9_FIXED"]}
    assert f["s1"][1] == "M9" and f["s1"][4] == "stage-anchor" and abs(f["s1"][3][1] - 21.6) < 1e-9 and abs(f["s1"][3][0] - 30.04) < 1e-9
    assert f["s2"][1] == "M8" and f["s2"][4] == "stage-anchor" and close(f["s2"][3], s2)
    assert ns["TAP_M9_UNFIXED"] == [("s3", "stage anchor: --tap-pins-pg-clear: no PG-free M8 track within 20.0 um of (30.04, 21.6)")]
    assert "s5" not in f and loc(out, "s5", "M9") == (20.04, 21.96)        # snapped (20.04, 21.96) overlaps its anchor 21.895 .. 22.105: left alone
    # the M8 stub written for s2 is 0.32 x 0.08 around its centre and the stage taps are written in the order of the list
    w = {x[0]: x for x in ns["WRITTEN_PORTS"]}
    assert w["s2"][1] == "M8" and all(abs(p - q) < 1e-9 for p, q in zip(w["s2"][4:8], (s2[0] - 0.16, s2[1] - 0.04, s2[0] + 0.16, s2[1] + 0.04)))
    assert any("-pin_name s2 -layer M8" in l and "-pin_size {0.32 0.08}" in l for l in out)


def test_fixture_a_stage_tap_ignores_the_m8_stubs_for_its_m9_spacing_and_sees_the_m9_ports():
    # tpP (plan part) misses its pin at x 40.30..40.60 and takes the M8 stub at x 40.44; the stage tap s4 stands at x 40.44, y 21.6: the M8 stub is no M9 port, so s4 keeps y 21.6
    taps = [("tpP", 40.01, 21.6, "blk", "clkp", 0), ("s4", 40.44, 21.6, "stage_part", "clk", 0)]
    ns = ns_for(m9=True, stage=True)
    out = lines(ns, taps)
    st = loc(out, "tpP", "M8")
    assert st == (40.44, 21.64)
    assert loc(out, "s4", "M9") == (40.44, 21.60), out            # the M8 stub (40.28 .. 40.60 x 21.60 .. 21.68) would block y 21.6 if it counted as M9


def test_fixture_the_plan_part_fix_and_the_stage_fix_do_not_touch_each_others_taps():
    ns = ns_for(m9=True, stage=False)
    out = lines(ns, STAGE)
    assert ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []             # --tap-m9-port-fix alone: stage taps (no plan part) untouched
    ns = ns_for(m9=False, stage=True)
    out = lines(ns, TAPS_M9)
    assert ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []             # --tap-stage-pin-fix alone: plan-part taps untouched


# ---- the written-port check on the fixture ----------------------------------------------------------------------------------------------------------------------------------------
def view_check(ns, taps, declared=()):
    return ns["check_written_ports"](P(), {"T": "blk.lef"}, taps, ns["WRITTEN_PORTS"], declared=set(declared))


def test_fixture_written_check_passes_the_fixed_ports_and_stops_the_unfixed_one():
    ns = ns_for(m9=True)
    taps = [t for t in TAPS_M9]
    lines(ns, taps)
    counts, near, bad = view_check(ns, taps)
    assert bad == [] and counts["T"]["OVERLAP"] == 3 and near == []
    ns = ns_for(m9=False)                                                       # flag off: the 0.3 um miss is reported, not fixed
    lines(ns, taps)
    counts, near, bad = view_check(ns, taps)
    assert sorted(b[2] for b in bad) == ["tpA", "tpB"] and counts["T"]["OVERLAP"] == 1


def test_fixture_m9_port_one_nanometre_short_of_the_pin_is_no_overlap_but_a_touch_is_the_boundary():
    # an M9 port whose box ends 4 nm before the pin (the snapped neighbour track): NEAR for main (x gap <= 0.01), a MISS with the fix; a 1 nm overlap passes
    pin = (10.30, 19.5, 10.60, 20.5)
    for fix, gap_um, want in ((False, 0.004, "NEAR"), (True, 0.004, None), (True, 0.0, None), (True, -0.001, "OVERLAP"), (False, 0.0, "OVERLAP")):
        ns = ns_for(m9=fix)
        x1 = 10.30 - gap_um
        w = [("tq", "M9", x1 - 0.02, 20.0, x1 - 0.04, 19.84, x1, 20.16)]
        LEFS["blk.lef"]["clk"] = [("M7",) + pin]
        counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, [("tq", 0, 0, "blk", "clk", 0)], w)
        got = "OVERLAP" if counts["T"]["OVERLAP"] else "NEAR" if counts["T"]["NEAR"] else None
        assert got == want, (fix, gap_um, got)
    LEFS["blk.lef"]["clk"] = [("M7", 10.30, 19.50, 10.60, 20.50)]
    # an M8 port keeps the NEAR tolerance even with the flag
    ns = ns_for(m9=True)
    w = [("tq", "M8", 10.30, 20.0, 10.136, 19.96, 10.296, 20.04)]
    counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, [("tq", 0, 0, "blk", "clk", 0)], w)
    assert counts["T"]["NEAR"] == 1 and bad == []


def test_fixture_stage_check_is_strict_on_the_anchor_pin():
    # anchor pin around (30.0, 21.6): x 29.8 .. 30.2, y 21.495 .. 21.705; a stage port written 0.32 tall whose top edge is exactly at the anchor bottom is a MISS, 1 nm inside a hit
    taps = [("s1", 30.01, 21.6, "stage_part", "clk", 0)]
    for top, ok in ((21.495, False), (21.496, True), (21.700, True)):
        ns = ns_for(stage=True)
        w = [("s1", "M9", 30.0, top - 0.16, 29.98, top - 0.32, 30.02, top)]
        counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, taps, w, declared={"stage_part"})
        assert (bad == []) is ok, (top, bad)
        assert counts["stage_anchor"]["OVERLAP"] == (1 if ok else 0)
    ns = ns_for(stage=True)
    w = [("s1", "M9", 30.0, 21.0, 29.98, 20.84, 30.02, 21.16)]
    counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, taps, w, declared={"stage_part"})
    assert bad and bad[0][0] == "stage_anchor" and bad[0][3] == "0.335 um from its anchor pin"
    # near tolerance is zero for the anchor check: a port 0.004 left of the anchor pin is a miss
    ns = ns_for(stage=True)
    w = [("s1", "M9", 0, 0, 30.21 + 0.004, 21.44, 30.21 + 0.044, 21.76)]
    counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, taps, w, declared={"stage_part"})
    assert bad and counts["stage_anchor"]["OVERLAP"] == 0 and near == []
    # judged on the tap point (x, y of the tap), not on the written port
    ns = ns_for(stage=True)
    w = [("s1", "M9", 0, 0, 29.98, 21.44, 30.02, 21.76)]
    assert ns["check_written_ports"](P(), {"T": "blk.lef"}, [("s1", 90.0, 90.0, "stage_part", "clk", 0)], w, declared={"stage_part"})[2]
    ns = ns_for(stage=False)
    w = [("s1", "M9", 0, 0, 29.98, 20.0, 30.02, 20.32)]
    assert ns["check_written_ports"](P(), {"T": "blk.lef"}, taps, w, declared={"stage_part"})[2] == []        # flag off: the stage tap is only skipped


def test_fixture_view_core_taps_names_join_the_pin_names_of_the_check():
    ns = ns_for(m9=True)
    P.types["T"]["clock"]["view_core_taps"] = [("clkn", 0, 0)]
    try:
        LEFS["blk.lef"]["clkn"] = [("M7", 70.30, 19.50, 70.60, 20.50)]
        w = [("tn", "M9", 70.45, 20.0, 70.43, 19.84, 70.47, 20.16)]
        counts, near, bad = ns["check_written_ports"](P(), {"T": "blk.lef"}, [("tn", 0, 0, "blk", "clkn", 0)], w)
        assert bad == [] and counts["T"]["OVERLAP"] == 1
    finally:
        del P.types["T"]["clock"]["view_core_taps"]


# ---- more coordinates (second round of the PR-REVIEW-2 mutants) -----------------------------------------------------------------------------------------------------------
def test_fixture_a_tap_that_hits_the_second_pin_rectangle_is_a_hit():
    taps = [("tpW", 61.41, 20.0, "blk", "clkw", 0)]            # LEF pin clkw: M7 at x 60.3 .. 60.6, M8 at 61.3 .. 61.6 (the M9 shape at 62.3 is no terminal); the tap hits the 2nd rectangle only
    ns = ns_for(m9=True)
    out = lines(ns, taps)
    assert loc(out, "tpW", "M9") == (61.4, 20.04) and loc(out, "tpW", "M8") is None and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []


def test_fixture_the_stub_obstruction_is_tested_at_the_candidate_and_both_reasons_are_listed_sorted():
    def obs(part, b):          # M8 obstruction x 10.2 .. 10.7, y 20.08 .. 20.2 (strict overlap)
        return b[0] < 10.7 and b[2] > 10.2 and b[1] < 20.2 and b[3] > 20.08
    ns = ns_for(m9=True, obs=obs)
    out = lines(ns, [("tpA", 10.01, 20.04, "blk", "clkmid", 0), ("tpB", 10.01, 20.20, "blk", "clkmid", 0)])
    assert close(loc(out, "tpA", "M8"), (10.44, 20.04))        # box y 20.00 .. 20.08 touches the obstruction, no overlap
    assert loc(out, "tpB", "M8") is None and loc(out, "tpB", "M9") == (10.04, 20.2)
    assert ns["TAP_M9_UNFIXED"] == [("tpB", "--tap-pins-pg-clear: no PG-free M8 track within 20.0 um of (10.44, 20.2); an M8 obstruction of the abstract; another tap stub within M8 spacing")]


def test_fixture_a_stub_refused_only_by_the_registry_names_that_reason():
    ns = ns_for(m9=True)
    out = lines(ns, [("tpA", 10.01, 20.0, "blk", "clkthin", 0), ("tpB", 10.01, 20.0, "blk", "clkthin", 0)])
    assert close(loc(out, "tpA", "M8"), (10.44, 20.04)) and loc(out, "tpB", "M8") is None
    assert ns["TAP_M9_UNFIXED"] == [("tpB", "--tap-pins-pg-clear: no PG-free M8 track within 20.0 um of (10.44, 20.0); another tap stub within M8 spacing")]


def test_fixture_the_track_retarget_sees_m9_ports_but_not_m8_stubs():
    # tpP2 takes the M8 stub (41.40, 20.04), whose box (41.24 .. 41.56 x 20.00 .. 20.08) lies on the only overlapping M9 track of tpQ (x 41.24): an M8 stub is no M9 port
    ns = ns_for(m9=True, try_track=True)
    out = lines(ns, [("tpP2", 41.01, 20.0, "blk", "clkp2", 0), ("tpQ", 41.01, 20.0, "blk", "clkq", 0)])
    assert close(loc(out, "tpP2", "M8"), (41.40, 20.04)) and close(loc(out, "tpQ", "M9"), (41.24, 20.04)), out
    assert [f[:2] for f in ns["TAP_M9_FIXED"]] == [("tpP2", "M8"), ("tpQ", "M9")]
    # an M9 port already written there does block it: tpR hits its pin with an M9 port at x 41.24, y 20.2 (box 20.04 .. 20.36): tpQ cannot take (41.24, 20.04) and falls back to a stub
    ns = ns_for(m9=True, try_track=True)
    out = lines(ns, [("tpR", 41.25, 20.2, "blk", "clkr", 0), ("tpQ", 41.01, 20.0, "blk", "clkq", 0)])
    assert close(loc(out, "tpR", "M9"), (41.24, 20.2)) and loc(out, "tpQ", "M9") is None, out
    assert [f[:2] for f in ns["TAP_M9_FIXED"]] == [("tpQ", "M8")] and loc(out, "tpQ", "M8") is not None


def test_fixture_the_track_retarget_is_called_with_the_snapped_point_and_off_by_default():
    ns = ns_for(m9=True, try_track=False)
    out = lines(ns, [("tpT", 50.01, 20.0, "blk", "clkt", 0)])
    assert ns["TAP_M9_FIXED"][0][:2] == ("tpT", "M8") and ns["TAP_M9_FIXED"][0][2] == (50.04, 20.04)


STAGE_PG = [("s1", 30.01, 21.64, "stage_part", "clk", 0), ("s2", 30.01, 21.64, "stage_part", "clk", 0)]


def test_fixture_the_stage_stub_stays_in_the_anchor_window_and_honours_the_die_stripes_unless_told_not_to():
    # s1 takes the M9 y 21.64 (the pin y); s2 finds no M9 y and needs an M8 stub inside the anchor window 21.64 +- 0.065 (the stub half height 0.04 inside the 0.105 pin half height):
    # only the track 21.64 qualifies.  A die M8 stripe at y 21.80 .. 21.90 puts it out of the stub's 0.16 PG clearance, and the tracks 21.56 / 21.72 of the unshrunk pin are not allowed
    stripes = [(21.80, 21.90, 0.0, 100.0)]
    ns = ns_for(stage=True, stripes=stripes)
    out = lines(ns, STAGE_PG)
    assert loc(out, "s1", "M9") == (30.04, 21.64) and loc(out, "s2", "M8") is None and loc(out, "s2", "M9") == (30.04, 21.96)
    assert ns["TAP_M9_UNFIXED"] == [("s2", "stage anchor: --tap-pins-pg-clear: no PG-free M8 track within 20.0 um of (30.04, 21.64)")]
    ns = ns_for(stage=True, stripes=stripes, ignore_pg=True)         # OT_TAP_STUB_IGNORE_MODEL_PG: the die stripes are not looked at
    out = lines(ns, STAGE_PG)
    assert loc(out, "s2", "M8") == (30.04, 21.64) and ns["TAP_M9_UNFIXED"] == []
    ns = ns_for(stage=True)                                          # no stripe: the stub stands on the window's track
    assert loc(lines(ns, STAGE_PG), "s2", "M8") == (30.04, 21.64)


# ---- helpers with unsnapped / off-grid inputs ------------------------------------------------------------------------------------------------------------------------------
def test_m9_port_on_pin_clamps_y_into_the_pin_and_falls_back_to_the_pin_middle_for_a_short_pin():
    f = ns_for(m9=True)["m9_port_on_pin"]
    tall = [(50.20, 26.30, 50.60, 27.70)]
    assert close(f(tall, 50.04, 25.0, []), (50.20, 26.44)) and close(f(tall, 50.04, 29.0, []), (50.20, 27.56))      # y clamped to pin y +- 0.16 (box inside the pin), then onto the M8 track
    assert close(f(tall, 50.04, 27.0, []), (50.20, 27.0))                                                           # inside the pin: only snapped
    short = [(50.20, 20.00, 50.60, 20.20)]                                                                           # 0.2 tall: no y keeps the whole box inside, the pin middle is used
    assert close(f(short, 50.04, 20.1, []), (50.20, 20.12)) and close(f(short, 50.04, 25.0, []), (50.20, 20.12))
    assert close(f(short, 50.04, 20.0, []), (50.20, 20.12))


def test_m9_port_on_pin_snaps_x_looks_left_and_right_and_snaps_y_off_the_pg_rails():
    f = ns_for(m9=True)["m9_port_on_pin"]
    assert close(f([(50.20, 19.5, 50.60, 20.5)], 50.01, 20.0, []), (50.20, 20.04))            # x 50.01 is snapped to the track 50.04 first (k = 2 -> 50.20)
    assert close(f([(49.80, 19.5, 49.88, 20.5)], 50.04, 20.0, []), (49.88, 20.04))            # the track 2 to the LEFT
    assert close(f([(50.20, 21.0, 50.60, 22.2)], 50.04, 21.6, []), (50.20, 21.96))            # the M8 y track off the PG rail at 21.6 (snap_track would give 21.64)


def test_m9_port_on_pin_prefers_fewer_tracks_then_the_nearer_y():
    f = ns_for(m9=True)["m9_port_on_pin"]
    far, near = (50.13, 30.0, 50.30, 31.0), (50.19, 19.5, 50.40, 20.5)          # far: k = 1 (50.12) at y ~ 30; near: k = 2 (50.20) at y ~ 20
    got = f([far, near], 50.04, 20.0, [])
    assert abs(got[0] - 50.12) < 1e-9 and got[1] > 29.0                                                              # fewest tracks first, whatever the y distance
    a, b = (49.93, 30.0, 49.99, 31.0), (50.11, 19.5, 50.15, 20.5)             # both k = +-1: the nearer y wins, not the lower x
    got = f([a, b], 50.04, 20.0, [])
    assert abs(got[0] - 50.12) < 1e-9 and abs(got[1] - 20.04) < 1e-9


def test_stage_tap_on_pin_searches_four_tracks_each_way_from_the_pin_y_and_keeps_the_spacing():
    ns = ns_for(stage=True)
    pr = ns["stage_anchor_rect"](30.01, 21.6)
    assert abs(ns["stage_tap_on_pin"](pr, 30.04, 21.6, []) - 21.6) < 1e-9
    taken = [ns["m9_port_box"](30.04, 21.76)]            # blocks every y above 21.40 + 1e-?: the first legal M8 track below is 3 tracks from the track nearest the pin y (21.64)
    yy = ns["stage_tap_on_pin"](pr, 30.04, 21.6, taken)
    assert yy is not None and abs(yy - 21.40) < 1e-9, yy
    assert ns["stage_tap_on_pin"](pr, 30.04, 21.6, [ns["m9_port_box"](30.04, 21.6)]) is None


# ---- strict classification, the report header, the cuts file --------------------------------------------------------------------------------------------------------------
def test_classify_strict_needs_more_than_a_nanometre_of_overlap_on_every_side():
    c = ns_for(m9=True)["classify_port_box"]
    pin = [(10.0, 10.0, 11.0, 11.0)]
    for box in ((11.0 - 5e-10, 10.2, 11.2, 10.8), (9.8, 10.2, 10.0 + 5e-10, 10.8), (10.2, 11.0 - 5e-10, 10.8, 11.2), (10.2, 9.8, 10.8, 10.0 + 5e-10)):
        assert c(box, pin, near_x=0.0, strict=True)[0] is None, box              # 0.5 nm: rounding of the written 3 decimals, no overlap
    for box in ((11.0 - 2e-9, 10.2, 11.2, 10.8), (9.8, 10.2, 10.0 + 2e-9, 10.8), (10.2, 11.0 - 2e-9, 10.8, 11.2), (10.2, 9.8, 10.8, 10.0 + 2e-9)):
        assert c(box, pin, near_x=0.0, strict=True)[0] == "OVERLAP", box


def test_the_bad_port_report_header_is_the_documented_one(tmp_path):
    import pytest
    from pathlib import Path as _P
    ns = {"PORT_CHECK_VIEWS": {"T": "x.lef"}, "WRITTEN_PORTS": [("tpA", "M9", 1.0, 2.0, 0.98, 1.84, 1.02, 2.16)], "TAP_PORT_REPORT": {}, "TAP_PORT_NEAR_X_UM": 0.01, "Path": _P,
          "check_written_ports": lambda *a: ({"T": {"OVERLAP": 0, "NEAR": 0}}, [], [("T", "p1", "tpA", "x")])}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name == "require_written_ports":
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    with pytest.raises(SystemExit):
        ns["require_written_ports"](object(), [], report_dir=str(tmp_path))
    assert (tmp_path / "tap_port_pin_bad.tsv").read_text().splitlines()[0] == "type\tpart\ttap\tlayer\twritten_box_die_um\tgap_or_reason"


def _cuts(tmp_path, body):
    import json, hashlib
    f = tmp_path / "c.json"
    f.write_text(body)
    ns = {"TAP_STUB_CUTS_FILE": str(f), "_TAP_STUB_CUTS_MEM": {}, "Path": Path, "json": json, "hashlib": hashlib}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in ("tap_stub_cut_windows", "load_tap_stub_cuts"):
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    return ns


def test_a_cut_box_must_be_exactly_four_numbers_with_positive_width_and_height(tmp_path):
    import pytest
    for body in ('[{"type": "T1", "box_nm": [0, 0, 5, 5, 9]}]', '[{"type": "T1", "box_nm": [0, 5, 5, 0]}]', '[{"type": "T1", "box_nm": [0, 5, 5, 5]}]', '[{"type": "T1", "box_nm": [0, 5, 5, 4]}]',
                 '[{"type": "T1", "box_nm": [0, 0, 5, NaN]}]', '[{"type": "T1", "box_nm": [NaN, 0, 5, 5]}]'):
        with pytest.raises(SystemExit, match="cut #0"):
            _cuts(tmp_path, body)["tap_stub_cut_windows"]("T1")
    assert _cuts(tmp_path, '[{"type": "T1", "box_nm": [0, 0, 5, 5]}]')["tap_stub_cut_windows"]("T1") == [(0.0, 0.0, 0.005, 0.005)]


def test_a_missing_cuts_file_is_reported_as_missing(tmp_path):
    import pytest
    ns = _cuts(tmp_path, "[]")
    ns["TAP_STUB_CUTS_FILE"] = str(tmp_path / "nope.json")
    with pytest.raises(SystemExit, match="file not found"):
        ns["tap_stub_cut_windows"]("T1")


def test_m9_port_spacing_holds_on_all_four_sides_and_within_one_nanometre():
    ns = ns_for(m9=True)
    ok = ns["m9_port_ok"]
    box = ns["m9_port_box"](10.0, 20.0)                                       # 9.98 .. 10.02 x 19.84 .. 20.16
    for dx, want in ((0.039, False), (0.04, True), (0.041, True)):
        assert ok(box, [(9.98 - dx - 0.04, 19.84, 9.98 - dx, 20.16)]) is want, ("left", dx)
    for dy, want in ((0.039, False), (0.04, True), (0.041, True)):
        assert ok(box, [(9.98, 19.84 - dy - 0.32, 10.02, 19.84 - dy)]) is want, ("below", dy)
    # the 1 nm tolerance on every side: short by 0.5 nm is still the 0.04 rule, short by 2 nm is a violation
    for taken_ok, taken_bad in (((10.06 - 5e-10, 19.84, 10.1, 20.16), (10.06 - 2e-9, 19.84, 10.1, 20.16)),                         # right
                                ((9.90, 19.84, 9.94 + 5e-10, 20.16), (9.90, 19.84, 9.94 + 2e-9, 20.16)),                           # left
                                ((9.98, 20.20 - 5e-10, 10.02, 20.52), (9.98, 20.20 - 2e-9, 10.02, 20.52)),                         # above
                                ((9.98, 19.48, 10.02, 19.80 + 5e-10), (9.98, 19.48, 10.02, 19.80 + 2e-9))):                        # below
        assert ok(box, [taken_ok]) and not ok(box, [taken_bad]), (taken_ok, taken_bad)

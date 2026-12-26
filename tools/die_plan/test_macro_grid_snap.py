"""KW-FIX-44 11-10 (COORD, DIE-S81-85 bksel vC2 P at y 201.96): static macro origins snap to the kit track grid"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import macro_grid_snap as M

TRACKS = M.tracks_for("make_tracks M5 -x_offset 0.024 -x_pitch 0.048 -y_offset 0.024 -y_pitch 0.048\n"
                      "make_tracks M4 -x_offset 0.024 -x_pitch 0.048 -y_offset 0.024 -y_pitch 0.048\n")


def lef(tmp, pins_m4=(("a", 0.0, 0.012, 0.192, 0.036), ("b", 0.0, 0.108, 0.192, 0.132)), pins_m5=()):
    body = ""
    for n, x0, y0, x1, y1 in pins_m4:
        body += f"  PIN {n}\n    DIRECTION INPUT ;\n    PORT\n      LAYER M4 ;\n        RECT {x0} {y0} {x1} {y1} ;\n    END\n  END {n}\n"
    for n, x0, y0, x1, y1 in pins_m5:
        body += f"  PIN {n}\n    DIRECTION INPUT ;\n    PORT\n      LAYER M5 ;\n        RECT {x0} {y0} {x1} {y1} ;\n    END\n  END {n}\n"
    body += "  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M4 ;\n        RECT 0 0.001 10 0.002 ;\n    END\n  END VDD\n"
    p = Path(tmp) / "pk.lef"
    p.write_text(f"MACRO PK\n  CLASS BLOCK ;\n  SIZE 10 BY 10 ;\n{body}END PK\n")
    return p


def pl(p, x, y, inst="u_q.u_s.u_pk", o="R0"):
    return {"inst": inst, "inst_db": inst, "master": "PK", "lef": p, "x": x, "y": y, "o": o}


def test_bus_pin_names_keep_closing_brackets_and_escapes(tmp_path):
    names = ["rx_flit[1039]", r"tx_flit\[1042\]"]
    p = lef(tmp_path, pins_m4=[(name, 0.0, 0.012, 0.192, 0.036) for name in names])
    assert [row[0] for row in M.lef_master(p, "PK")[2]] == names


def test_off_grid_p_snaps_to_row_grid_preferring_216(tmp_path):
    p = lef(tmp_path)
    assert M.off_track(M.lef_master(p, "PK"), 100.0, 201.96, "R0", TRACKS) == {"x": 0, "y": 2}
    out, rows = M.snap_all([pl(p, 100.0, 201.96)], (400.0, 400.0), TRACKS)
    assert (out[0]["x"], out[0]["y"]) == (100.0, 200.88)          # the die owner's on-grid vC3 site
    assert rows[0]["off_track_pins"] == 2 and rows[0]["snapped_um"] == [100.0, 200.88]
    assert M.off_track(M.lef_master(p, "PK"), 100.0, 200.88, "R0", TRACKS) == {"x": 0, "y": 0}


def test_on_grid_macros_untouched_and_no_receipt(tmp_path):
    p = lef(tmp_path)
    src = [pl(p, 100.0, 200.88), pl(p, 120.0, 203.04, inst="u2")]
    out, rows = M.snap_all(src, (400.0, 400.0), TRACKS)
    assert out == src and rows == []
    M.write_receipt(tmp_path, rows)
    assert not (tmp_path / M.RECEIPT).exists()


def test_overlap_and_outline_pick_the_other_side(tmp_path):
    p = lef(tmp_path)
    blocker2 = pl(p, 100.0, 191.04, inst="u_blk2")                 # on grid; 191.04..201.04 overlaps a P at 200.88
    out, rows = M.snap_all([pl(p, 100.0, 201.96), blocker2], (400.0, 400.0), TRACKS)
    assert out[0]["y"] == 203.04 and out[1] == blocker2
    out, rows = M.snap_all([pl(p, 100.0, 201.96)], (400.0, 212.0), TRACKS)   # 203.04 + 10 leaves a 212 outline
    assert out[0]["y"] == 200.88


def test_unresolved_keeps_plan_origin(tmp_path):
    p = lef(tmp_path)
    out, rows = M.snap_all([pl(p, 100.0, 201.96), pl(p, 100.0, 191.04, inst="lo"), pl(p, 100.0, 205.92, inst="hi")],
                           (400.0, 400.0), TRACKS)
    assert out[0]["y"] == 201.96 and "unresolved" in rows[0]
    M.write_receipt(tmp_path, rows)
    assert json.loads((tmp_path / M.RECEIPT).read_text())["macros"][0]["inst"] == "u_q.u_s.u_pk"


def test_x_axis_on_site_grid(tmp_path):
    p = lef(tmp_path, pins_m4=(), pins_m5=(("c", 0.012, 0.0, 0.036, 0.192),))   # M5 pin centre x 0.024
    out, rows = M.snap_all([pl(p, 100.008, 200.88)], (400.0, 400.0), TRACKS)  # on the 0.054 site grid: site steps
    assert out[0]["x"] == 99.792 and out[0]["y"] == 200.88                      # 4 sites, ties -> lower
    out, rows = M.snap_all([pl(p, 100.061, 200.88)], (400.0, 400.0), TRACKS)  # off the site grid: 1-nm steps
    assert out[0]["x"] == 100.08
    assert M.off_track(M.lef_master(p, "PK"), 100.08, 200.88, "R0", TRACKS)["x"] == 0


def test_opt_out_and_missing_master(tmp_path):
    p = lef(tmp_path)
    src = [pl(p, 100.0, 201.96)]
    assert M.snap_all(src, (400.0, 400.0), TRACKS, env={"OT_MACRO_GRID_SNAP": "0"}) == (src, [])
    q = dict(src[0], master="NOPE")
    assert M.snap_all([q], (400.0, 400.0), TRACKS) == ([q], [])


def test_mirrored_orient_uses_placed_pins(tmp_path):
    p = lef(tmp_path)
    s = M.lef_master(p, "PK")
    # MX mirrors y about the height 10: pin a -> centre 9.976, so the origin needs y = 0.032 mod 0.048, which no 0.27-row
    # origin reaches: the row grid is dropped (receipt off_row) and the nearest 1-nm on-track origin is taken
    out, rows = M.snap_all([pl(p, 100.0, 201.96, o="MX")], (400.0, 400.0), TRACKS)
    assert M.off_track(s, out[0]["x"], out[0]["y"], "MX", TRACKS) == {"x": 0, "y": 0}
    assert out[0]["y"] == 201.968 and rows[0]["off_row"] is True


def test_gen_phys_writes_snapped_macro_place():
    src = (Path(__file__).resolve().parent / "gen_phys.py").read_text()
    assert "_MGS.snap_all(placed, (w, h), _MGS.tracks_for(make_tracks_tcl(P)))" in src
    assert "place_macro -macro_name {{{q['inst_db']}}}" in src


# ---- LEAF-DRT73-1 11-13: orients with no on-track origin at all (S81 hcpost lane MY / R180 -> DRT-0073 at GRT)
KIT_TRACKS = M.tracks_for("make_tracks M5 -x_offset 0.024 -x_pitch 0.048 -y_offset 0.024 -y_pitch 0.048\n"
                          "make_tracks M4 -x_offset 0.024 -x_pitch 0.048 -y_offset 0.024 -y_pitch 0.048\n"
                          "make_tracks M3 -x_offset 0.009 -x_pitch 0.036 -y_offset 0.009 -y_pitch 0.036\n")


def hcpl_lef(tmp):
    """the hcpost lane pin form in small: N face M3 at core phase 0.009 / M5 at 0.012 (platform), W face M4 at 0.012"""
    pins = [("a", "M3", 6.804, 14.362, 6.822, 14.4), ("b", "M5", 13.776, 14.316, 13.8, 14.4),
            ("f", "M4", 0.0, 5.004, 0.084, 5.028)]
    body = "".join(f"  PIN {n}\n    DIRECTION INPUT ;\n    PORT\n      LAYER {ly} ;\n        RECT {x0} {y0} {x1} {y1} ;\n"
                   f"    END\n  END {n}\n" for n, ly, x0, y0, x1, y1 in pins)
    p = Path(tmp) / "hc.lef"
    p.write_text(f"MACRO HC\n  CLASS BLOCK ;\n  SIZE 14.4 BY 14.4 ;\n{body}END HC\n")
    return M.lef_master(p, "HC"), p


def test_x_mirror_of_mixed_m3_m5_face_is_unrealizable(tmp_path):
    s, _ = hcpl_lef(tmp_path)
    assert M.orient_realizable(s, "R0", KIT_TRACKS) == {"x": True, "y": True}
    assert M.orient_realizable(s, "MX", KIT_TRACKS) == {"x": True, "y": True}
    assert M.orient_realizable(s, "MY", KIT_TRACKS)["x"] is False
    assert M.orient_realizable(s, "R180", KIT_TRACKS)["x"] is False
    ph, period = M.axis_phases(s, "R0", KIT_TRACKS, "x")
    assert period == 144 and ph == [108]                      # the plan's R0/MX x track offset 0.108
    assert M.realizable_orients(s, KIT_TRACKS) == ["R0", "MX"]
    assert M.nearest_realizable_orient(s, "R180", KIT_TRACKS) == "MX"
    assert M.nearest_realizable_orient(s, "MY", KIT_TRACKS) == "R0"
    assert M.nearest_realizable_orient(s, "MX", KIT_TRACKS) is None


def test_m4_only_macro_mirrors_stay_realizable(tmp_path):
    s = M.lef_master(lef(tmp_path), "PK")
    assert M.realizable_orients(s, TRACKS) == ["R0", "MX", "MY", "R180"]


def test_unrealizable_orient_is_receipted_and_refused(tmp_path):
    s, p = hcpl_lef(tmp_path)
    src = [{"inst": "u_lf.u_vp.g_ln[5].u_l", "inst_db": "x", "master": "HC", "lef": p, "x": 100.116, "y": 200.016,
            "o": "R180"}]
    out, rows = M.snap_all(src, (400.0, 400.0), KIT_TRACKS)
    assert out == src                                          # nothing is moved: no origin would help
    assert rows[0]["unrealizable"] == {"axes": ["x"], "use_orient": "MX", "realizable_orients": ["R0", "MX"]}
    assert "at any distance" in rows[0]["unresolved"]
    try:
        M.refuse_unrealizable("ot_s81sl_leaf__t13", rows)
        raise AssertionError("not refused")
    except ValueError as e:
        assert "ORIENT-OFF-TRACK" in str(e) and "R180 -> MX" in str(e)
    M.refuse_unrealizable("t", [{"inst": "u", "unresolved": "no on-track origin within 4.32 um", "clock_off_track": []}])   # data pins, distance: no stop
    M.refuse_unrealizable("t", [{"inst": "u", "unrealizable": {"axes": ["x"], "use_orient": None,
                                                                "realizable_orients": []}}])   # core-view defect: no stop


def test_gen_phys_refuses_unrealizable_after_receipt():
    src = (Path(__file__).resolve().parent / "gen_phys.py").read_text()
    i = src.index("_MGS.write_receipt(kd, snap_rows)")
    assert src.index("_MGS.refuse_unrealizable(tn, snap_rows)") > i


def test_signed_hcpost_lane_lef_on_plan_tracks():
    """the real signed view and the plan's kit tracks: R0/MX only (DRT-0073 t13 c0[0] R180, t30 ln_6 MY)"""
    root = Path(__file__).resolve().parents[2]
    lefp = root / "physical/ref_tile/s81sl_hcpl/views/ot_dsrom_su_hcpost_lane_pr/ot_dsrom_su_hcpost_lane_pr.lef"
    import gen_phys
    import schema
    from types import SimpleNamespace
    tr = M.tracks_for(gen_phys.make_tracks_tcl(SimpleNamespace(layers={L["name"]: L for L in schema.ASAP7_LAYERS})))
    s = M.lef_master(lefp, "ot_dsrom_su_hcpost_lane_pr")
    assert M.realizable_orients(s, tr) == ["R0", "MX"]
    assert M.axis_phases(s, "R0", tr, "x")[0] == [108]


def clocked(tmp, width, centre, use="    USE CLOCK ;\n", name="clk", data=5.0, layer="M5"):
    """one data pin on M5 centred at `data`, one clock pin of `width` centred at `centre`"""
    p = Path(tmp) / "pk.lef"
    pin = "  PIN {0}\n    DIRECTION INPUT ;\n{1}    PORT\n      LAYER {2} ;\n        RECT {3:.4f} {4} {5:.4f} {6} ;\n    END\n  END {0}\n"
    p.write_text("MACRO PK\n  CLASS BLOCK ;\n  SIZE 10 BY 10 ;\n" + pin.format("d", "", "M5", data - .012, 0, data + .012, .192)
                 + pin.format(name, use, layer, centre - width / 2, 4, centre + width / 2, 4.48) + "END PK\n")
    return p


def verdict(p, outline=(400.0, 400.0), x=108.0):
    out, rows = M.snap_all([pl(p, x, 100.0)], outline, TRACKS)
    try:
        M.refuse_unrealizable("t", rows)
        return "goes on", out[0], rows
    except ValueError as e:
        assert "CLOCK-PIN-OFF-TRACK" in str(e) and "clk" in str(e), e
        return "stops", out[0], rows


def test_clock_pin_on_the_phase_of_the_data_pins_goes_on(tmp_path):
    how, at, rows = verdict(clocked(tmp_path, .024, 5.004 + 0.048 * 7, data=5.004))
    assert how == "goes on" and "snapped_um" in rows[0]
    spec = M.lef_master(tmp_path / "pk.lef", "PK")
    assert M.off_track(spec, at["x"], at["y"], "R0", TRACKS) == {"x": 0, "y": 0}


def test_clock_pin_with_no_margin_stops(tmp_path):
    for off in (0.006, -0.006, 0.012):                   # 24 nm: one shift must serve the data pins and the clock pin
        how, _, rows = verdict(clocked(tmp_path, .024, 5.004 + 0.048 * 7 + off, data=5.004))
        assert how == "stops" and rows[0]["clock_off_track"] == ["clk"], off


def test_a_48_nm_clock_pin_may_use_its_margin_and_no_more(tmp_path):
    for off, want in ((0.006, "goes on"), (0.012, "goes on"), (0.018, "stops"), (0.024, "stops")):
        assert verdict(clocked(tmp_path, .048, 5.004 + 0.048 * 7 + off, data=5.004))[0] == want, off


def test_clock_pin_found_by_name_when_the_lef_names_no_clock(tmp_path):
    for n in ("clk", "ck", "clk_c0", "g_t_12_u_l8__clk[0]", "ck_rt3"):
        p = clocked(tmp_path, .024, 5.0, use="", name=n)
        assert M.clock_pins(p, "PK") == {n}, n
    assert M.clock_pins(clocked(tmp_path, .024, 5.0, name="phi1"), "PK") == {"phi1"}         # the LEF says so
    for n in ("clken", "block", "ck_en_o", "track"):
        assert M.clock_pins(clocked(tmp_path, .024, 5.0, use="", name=n), "PK") == set(), n


def test_a_clock_pin_needs_one_reachable_shape(tmp_path):
    spec = (10, 10, [("clk", "M5", .012, 0, .036, 1), ("clk", "M5", .020, 2, .044, 3), ("ck2", "M5", .020, 4, .044, 5)])
    assert M.clock_off_track(spec, {"clk", "ck2"}, 0, 0, "R0", TRACKS) == ["ck2"]


def test_data_pins_alone_out_of_reach_stay_a_finding(tmp_path):
    p = clocked(tmp_path, .024, 5.004, data=5.004)           # the clock pin sits like the data pins, there is only no room to move
    out, rows = M.snap_all([pl(p, 0.0, 0.0)], (10.0, 10.0), TRACKS)
    assert rows[0]["clock_off_track"] == ["clk"]             # here the clock pin is off as well: stop
    p = lef(tmp_path, pins_m5=(("d", 1.0, 0, 1.024, 1), ("e", 1.054, 0, 1.078, 1)))
    out, rows = M.snap_all([pl(p, 0.0, 0.0)], (400.0, 400.0), TRACKS)
    assert "unresolved" in rows[0] and rows[0]["clock_off_track"] == []
    M.refuse_unrealizable("t", rows) if not (rows[0].get("unrealizable") or {}).get("use_orient") else None


def test_a_horizontal_clock_pin_without_a_track_stops(tmp_path):
    """M4 and M6 clock pins count like M5 ones: the phase across the wire direction is judged on every layer that has tracks"""
    tracks = M.tracks_for("".join(f"make_tracks {n} -x_offset {o} -x_pitch {p} -y_offset {o} -y_pitch {p}\n"
                                  for n, o, p in (("M4", .024, .048), ("M5", .024, .048), ("M6", .032, .064))))
    for layer, width, pitch in (("M4", .024, .048), ("M6", .032, .064)):
        assert tracks[layer][0] == "H"
        for off, want in ((0.0, []), (pitch / 4, ["clk"])):
            y = 10 * pitch + pitch / 2 + off               # centre of the clock pin across the wire; the core sits at 0, 0
            spec = (10, 10, [("d", "M5", .012, 0, .036, .192), ("clk", layer, 4, y - width / 2, 4.48, y + width / 2)])
            assert M.clock_off_track(spec, {"clk"}, 0, 0, "R0", tracks) == want, (layer, off)
            assert M.clock_blocked(spec, {"clk"}, 0, 0, "R0", tracks) == want, (layer, off)

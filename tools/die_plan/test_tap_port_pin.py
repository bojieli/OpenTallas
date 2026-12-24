import sys, pathlib
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import die_trial as DT

PIN = (17.744, 10.0, 17.776, 10.5)      # pin centre 17.76: exactly between the M9 tracks 17.72 and 17.80


def m9(x, y):
    return (x - 0.02, y - 0.16, x + 0.02, y + 0.16)


def test_pin_centre_between_two_tracks_is_near_and_listed_on_both_sides():
    for x in (17.72, 17.80):
        cls, gap = DT.classify_port_box(m9(x, 10.25), [PIN])
        assert cls == "NEAR" and abs(gap - 0.004) < 1e-6, (x, cls, gap)


def test_a_port_overlapping_the_pin_is_overlap():
    assert DT.classify_port_box(m9(17.76, 10.25), [PIN])[0] == "OVERLAP"
    assert DT.classify_port_box(m9(17.74, 10.25), [PIN])[0] == "OVERLAP"            # touches / overlaps the pin's left edge


def test_a_port_046_um_away_stops():
    assert DT.classify_port_box(m9(17.76 + 0.46, 10.25), [PIN])[0] is None
    assert DT.classify_port_box(m9(17.76 - 0.46, 10.25), [PIN])[0] is None


def test_near_in_x_but_y_outside_the_pin_stops():
    assert DT.classify_port_box(m9(17.72, 10.45), [PIN])[0] is None                  # port y 10.29-10.61 sticks out of 10.0-10.5
    assert DT.classify_port_box(m9(17.72, 10.05), [PIN])[0] is None


def test_the_half_pitch_limit_is_exact():
    assert DT.classify_port_box((17.744 - 0.04 - 0.04, 10.1, 17.744 - 0.04, 10.4), [PIN])[0] == "NEAR"      # gap exactly 0.04
    assert DT.classify_port_box((17.744 - 0.04 - 0.04 - 0.001, 10.1, 17.744 - 0.04 - 0.001, 10.4), [PIN])[0] is None


class FakeP:
    def __init__(self):
        self.parts = {"u0": {"type": "T"}}
        self.types = {"T": {"clock": {"view_taps": [["clk", 17.76, 10.25]]}}}
    def to_type(self, part, pt):
        return pt


def lef(tmp_path):
    f = tmp_path / "T.lef"
    f.write_text("MACRO T\n SIZE 30 BY 30 ;\n PIN clk\n  PORT\n   LAYER M7 ;\n    RECT 17.744 10.0 17.776 10.5 ;\n  END\n END clk\nEND T\n")
    return str(f)


def run(tmp_path, x, y=10.25):
    P = FakeP()
    tap = [("clk_u0", x, y, "u0", "clk", 0)]
    written = [("clk_u0", "M9", x, y, *m9(x, y))]
    return DT.check_written_ports(P, {"T": lef(tmp_path)}, tap, written)


def test_check_written_ports_counts_overlap_near_and_bad(tmp_path):
    counts, near, bad = run(tmp_path, 17.72)
    assert counts == {"T": {"OVERLAP": 0, "NEAR": 1}} and near[0][:3] == ("T", "u0", "clk_u0") and not bad
    counts, near, bad = run(tmp_path, 17.76)
    assert counts == {"T": {"OVERLAP": 1, "NEAR": 0}} and not near and not bad
    counts, near, bad = run(tmp_path, 18.22)
    assert len(bad) == 1 and "um from the pin" in bad[0][3]


def test_require_stops_names_and_lists(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(DT, "PORT_CHECK_VIEWS", {"T": lef(tmp_path)})
    P = FakeP()
    monkeypatch.setattr(DT, "WRITTEN_PORTS", [("clk_u0", "M9", 17.72, 10.25, *m9(17.72, 10.25))])
    DT.require_written_ports(P, [("clk_u0", 17.72, 10.25, "u0", "clk", 0)])
    assert "T checked 1 (OVERLAP 0 NEAR 1)" in capsys.readouterr().out and DT.TAP_PORT_REPORT["near"] and DT.TAP_PORT_REPORT["counts"]["T"]["NEAR"] == 1
    monkeypatch.setattr(DT, "WRITTEN_PORTS", [("clk_u0", "M9", 18.22, 10.25, *m9(18.22, 10.25))])
    with pytest.raises(SystemExit) as e:
        DT.require_written_ports(P, [("clk_u0", 18.22, 10.25, "u0", "clk", 0)])
    assert "TAP_PORT_PIN" in str(e.value) and "T/u0.clk_u0" in str(e.value)
    monkeypatch.setattr(DT, "PORT_CHECK_VIEWS", None)
    DT.require_written_ports(P, [("clk_u0", 18.22, 10.25, "u0", "clk", 0)])      # not armed: no check


def test_clock_port_lines_records_the_snapped_port_it_wrote(monkeypatch):
    class PP: pass
    monkeypatch.setattr(DT, "TAP_PIN_SNAP", True)
    monkeypatch.setattr(DT, "TAP_PIN_PG_CLEAR", False)
    lines = DT.clock_port_lines(PP(), (1.0, 2.0), [("t0", 17.76, 10.25, "u0", "clk", 0)])
    assert len(lines) == 2 and len(DT.WRITTEN_PORTS) == 2
    tp, layer, x, y, x0, y0, x1, y1 = DT.WRITTEN_PORTS[1]
    assert tp == "t0" and layer == "M9" and abs(x - DT.snap_track(17.76)) < 1e-9 and f"{x:.3f}" in lines[1]
    assert abs((x1 - x0) - 0.04) < 1e-9 and abs((y1 - y0) - 0.32) < 1e-9


def test_clock_kit_runs_the_check_after_the_port_lines():
    src = (pathlib.Path(DT.__file__)).read_text()
    i = src.index("tcl += clock_port_lines(P, (root")
    assert "require_written_ports(P, tap_ports, NO_VIEW_TAPS_WAIVER, " in src[i:i + 200]
    assert 'globals()["PORT_CHECK_VIEWS"] = dict(view_ok)' in src


def test_the_recorded_m9_box_sits_on_the_written_point(monkeypatch):
    class PP: pass
    monkeypatch.setattr(DT, "TAP_PIN_SNAP", False)
    monkeypatch.setattr(DT, "TAP_PIN_PG_CLEAR", False)
    DT.clock_port_lines(PP(), (1.0, 2.0), [("t0", 17.72, 10.25, "u0", "clk", 0)])
    assert DT.WRITTEN_PORTS[0] == ("root", "M9", 1.0, 2.0, 0.98, 1.84, 1.02, 2.16)
    assert DT.WRITTEN_PORTS[1] == ("t0", "M9", 17.72, 10.25, 17.70, 10.09, 17.74, 10.41)


def test_the_m8_branch_records_its_stub_box(monkeypatch):
    class PP: pass
    monkeypatch.setattr(DT, "TAP_PIN_PG_CLEAR", True)
    monkeypatch.setattr(DT, "TAP_STUB_ON_TERMINAL", False)
    monkeypatch.setattr(DT, "die_m8_stripes", lambda P: [])
    monkeypatch.setattr(DT, "tap_pin_pg_clear", lambda stripes, x, y, **k: (x, y))
    lines = DT.clock_port_lines(PP(), (1.0, 2.0), [("t0", 17.72, 10.25, "u0", "clk", 0)])
    assert all("-layer M8" in ln for ln in lines)
    got = {w[0]: w for w in DT.WRITTEN_PORTS}
    L, W = DT.TAP_PIN_LEN_UM, DT.TAP_PIN_W_UM
    assert got["t0"][1] == "M8" and got["t0"][4:] == (17.72 - L / 2, 10.25 - W / 2, 17.72 + L / 2, 10.25 + W / 2)
    assert len(got) == 2


def test_a_tap_without_a_written_port_or_without_a_pin_in_view_stops(tmp_path):
    P = FakeP()
    tap = [("clk_u0", 17.76, 10.25, "u0", "clk", 0)]
    _c, _n, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap, [])
    assert bad == [("T", "u0", "clk_u0", "no written port")]
    tap = [("clk_u0", 17.76, 10.25, "u0", "nopin", 0)]
    w = [("clk_u0", "M9", 17.76, 10.25, *m9(17.76, 10.25))]
    _c, _n, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap, w)
    assert bad == [("T", "u0", "clk_u0", "no pin in view")]


def test_a_closed_type_with_no_tap_ports_shows_up_with_zero_checked(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(DT, "PORT_CHECK_VIEWS", {"T": lef(tmp_path)})
    monkeypatch.setattr(DT, "WRITTEN_PORTS", [])
    DT.require_written_ports(FakeP(), [])
    assert "T checked 0 (OVERLAP 0 NEAR 0)" in capsys.readouterr().out


def test_the_report_reaches_the_kit_meta():
    src = pathlib.Path(DT.__file__).read_text()
    i = src.index("if TAP_PORT_REPORT:")
    assert 'meta["tap_port_pin"] = dict(TAP_PORT_REPORT)' in src[i:i + 120]


# DIE-HEAD 12-23: kit4m died on KeyError 'st_b1312': a START stage tap (--extra-taps, kind "stage") names a stage cell, not a plan part
def test_a_stage_tap_is_skipped_and_counted_and_the_real_tap_is_still_classified(tmp_path):
    P = FakeP()
    tap = [("t_st_b1312__clk", 5.0, 5.0, "st_b1312", "clk", 0), ("clk_u0", 17.72, 10.25, "u0", "clk", 1)]
    written = [("clk_u0", "M9", 17.72, 10.25, *m9(17.72, 10.25))]
    skipped = []
    counts, near, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap, written, skipped=skipped, declared={"st_b1312"})
    assert skipped == ["t_st_b1312__clk"] and not bad
    assert counts == {"T": {"OVERLAP": 0, "NEAR": 1}} and near[0][:3] == ("T", "u0", "clk_u0")            # the real tap was classified, not dropped with it
    bad_real = [("clk_u0", 18.22, 10.25, "u0", "clk", 1)]
    _c, _n, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap[:1] + bad_real, [("clk_u0", "M9", 18.22, 10.25, *m9(18.22, 10.25))], declared={"st_b1312"})
    assert len(bad) == 1 and bad[0][2] == "clk_u0"                          # a real tap that is off its pin still stops, with the stage tap beside it


def test_the_report_lists_the_number_of_skipped_stage_taps(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(DT, "PORT_CHECK_VIEWS", {"T": lef(tmp_path)})
    monkeypatch.setattr(DT, "WRITTEN_PORTS", [("clk_u0", "M9", 17.72, 10.25, *m9(17.72, 10.25))])
    DT.require_written_ports(FakeP(), [("t_st_a__clk", 1, 1, "st_a", "clk", 0), ("t_st_b__clk", 1, 1, "st_b", "clk", 1), ("clk_u0", 17.72, 10.25, "u0", "clk", 2)], (), {"st_a", "st_b"})
    assert DT.TAP_PORT_REPORT["skipped_not_plan_part"] == 2 and DT.TAP_PORT_REPORT["skipped_not_plan_part_first"] == ["t_st_a__clk", "t_st_b__clk"]
    assert "T checked 1" in capsys.readouterr().out


# COORD 12-23: only the parts --extra-taps declared are skipped; any other unknown part stops
def test_an_undeclared_unknown_part_stops_and_a_declared_one_is_skipped(tmp_path):
    P = FakeP()
    tap = [("t_st_b1312__clk", 5.0, 5.0, "st_b1312", "clk", 0), ("clk_uo", 17.72, 10.25, "uo", "clk", 1)]       # "uo": a misspelt u0
    w = [("clk_u0", "M9", 17.72, 10.25, *m9(17.72, 10.25))]
    skipped = []
    _c, _n, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap, w, skipped=skipped, declared={"st_b1312"})
    assert skipped == ["t_st_b1312__clk"] and len(bad) == 1 and bad[0][1:3] == ("uo", "clk_uo") and "neither a plan part nor declared" in bad[0][3]
    skipped = []
    _c, _n, bad = DT.check_written_ports(P, {"T": lef(tmp_path)}, tap[:1], [], skipped=skipped)           # nothing declared: the stage tap is unknown too
    assert not skipped and len(bad) == 1 and bad[0][1] == "st_b1312"


def test_require_stops_on_an_undeclared_part_with_a_clear_message(tmp_path, monkeypatch):
    monkeypatch.setattr(DT, "PORT_CHECK_VIEWS", {"T": lef(tmp_path)})
    monkeypatch.setattr(DT, "WRITTEN_PORTS", [])
    with pytest.raises(SystemExit) as e:
        DT.require_written_ports(FakeP(), [("clk_uo", 1, 1, "uo", "clk", 0)], (), {"st_b1312"})
    assert "TAP_PORT_PIN" in str(e.value) and "uo" in str(e.value) and "declared by --extra-taps" in str(e.value)
    DT.require_written_ports(FakeP(), [("t_st_b1312__clk", 1, 1, "st_b1312", "clk", 0)], (), {"st_b1312"})
    assert DT.TAP_PORT_REPORT["skipped_not_plan_part"] == 1


def test_the_clock_kit_hands_the_declared_extra_parts_to_the_check():
    import ast
    src = pathlib.Path(DT.__file__).read_text()
    calls = [c for c in ast.walk(ast.parse(src)) if isinstance(c, ast.Call) and getattr(c.func, "id", "") == "require_written_ports"]
    assert len(calls) == 1 and len(calls[0].args) == 4 and "e['part'] for e in extra" in ast.unparse(calls[0].args[3])

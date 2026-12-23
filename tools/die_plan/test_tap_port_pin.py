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
    assert "NEAR 1" in capsys.readouterr().out and DT.TAP_PORT_REPORT["near"] and DT.TAP_PORT_REPORT["counts"]["T"]["NEAR"] == 1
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
    assert "require_written_ports(P, tap_ports, NO_VIEW_TAPS_WAIVER)" in src[i:i + 200]
    assert 'globals()["PORT_CHECK_VIEWS"] = dict(view_ok)' in src

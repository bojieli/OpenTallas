"""merged_seam_trim: pull a router RECT patch tip back to the macro pin edge (M4.S.5 / M5.S.5 1 nm projection class)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_seam_trim as T


def marker(cat, bbox):
    return dict(category=cat, bbox=[v / 1000 for v in bbox], zone="HARDCORE", master="core")


def run(tmp_path, defline, markers):
    d, m, o, r = (tmp_path / n for n in ("a.def", "m.jsonl", "o.def", "r.json"))
    d.write_text(defline + "\n")
    m.write_text("\n".join(json.dumps(x) for x in markers) + "\n")
    T.main(["--def", str(d), "--markers", str(m), "--out", str(o), "--report", str(r)])
    return o.read_text().strip(), json.loads(r.read_text())


def test_m4_patch_tip_pulled_back_to_pin_edge(tmp_path):
    # patch 717215..717229 on y 1084380..1084404; pin starts at x=717228 on the next track: marker x 717228..717229, y = patch top edge
    line = "      NEW M4 ( 717192 1084392 ) RECT ( 23 -12 37 12 ) "
    out, rep = run(tmp_path, line, [marker("M4.S.5", (717228, 1084404, 717229, 1084404))])
    assert "RECT ( 23 -12 36 12 )" in out and rep["edited_patch_lines"] == {"M4": 1}


def test_far_side_patch_trims_the_left_end(tmp_path):
    line = "      NEW M4 ( 1000 2000 ) RECT ( -37 -12 -23 12 ) "     # tip at 963; pin ends at 964
    out, _ = run(tmp_path, line, [marker("M4.S.5", (963, 2012, 964, 2012))])
    assert "RECT ( -36 -12 -23 12 )" in out


def test_m5_vertical(tmp_path):
    line = "      NEW M5 ( 5000 6000 ) RECT ( -12 23 12 37 ) "
    out, _ = run(tmp_path, line, [marker("M5.S.5", (4988, 6036, 4988, 6037))])
    assert "RECT ( -12 23 12 36 )" in out


def test_unrelated_patch_and_wider_markers_untouched(tmp_path):
    line = "      NEW M4 ( 717192 1084392 ) RECT ( 23 -12 37 12 ) "
    out, rep = run(tmp_path, line, [marker("M4.S.5", (800000, 1084404, 800001, 1084404)),
                                    marker("M4.S.5", (717228, 1084404, 717263, 1084404))])      # 35 nm marker: not the 1 nm class
    assert out == line.strip() and rep["edited_patch_lines"] == {}

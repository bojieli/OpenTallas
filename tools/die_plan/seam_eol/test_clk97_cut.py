"""Regression for the bb62c184 clk_t97 place (M2): emulator vs drt check_drc on the exact cut, 2026-12-24.
drt (3 grid origins): exact cut -> 0 markers; cut with obstruction corner moved strictly inside the left end edge's keep-out box
-> Lef58EolKeepOut red; cut without the patch -> Corner Spacing (not an EOL row, not judged here)."""
import json, os
import pytest
pytest.importorskip("shapely")
import eolvec

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "data", "clk97_cut_rows.json")))
SH = [tuple(r) for r in D["rows"]] + [("clk_t97", "PATCH") + tuple(D["patch"])]
MARK = [156586, 178380, 156586, 178398]       # left end edge of the merged bar
OBS = (156451, 178344, 156587, 178362)


def hits(shapes):
    return [h for r in eolvec.analyse(shapes, "M2", MARK) for h in r["inside"]]


def test_exact_cut_is_clean():
    assert OBS in {tuple(s[2:]) for s in SH}
    assert hits(SH) == []


def test_corner_inside_keepout_is_red():
    sh = [((s[0], s[1]) + (156439, 178352, 156575, 178370)) if tuple(s[2:]) == OBS else s for s in SH]
    assert hits(sh), "control must turn red: obstruction corner (156575,178370) is strictly inside the keep-out box"


def test_boundary_is_legal():
    # corner exactly on the box lateral boundary (side 13 above the edge bottom y=178380 -> y=178367): legal
    sh = [((s[0], s[1]) + (156439, 178349, 156575, 178367)) if tuple(s[2:]) == OBS else s for s in SH]
    assert hits(sh) == []


def test_corner_one_nm_inside_is_red():
    # y=178368 is 1 nm inside the side-13 box (ymin 178367): red; a side of 12 would make it boundary-legal, so this pins the 13
    sh = [((s[0], s[1]) + (156439, 178350, 156575, 178368)) if tuple(s[2:]) == OBS else s for s in SH]
    assert hits(sh)

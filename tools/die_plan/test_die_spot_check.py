import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import die_spot_check as D  # noqa: E402

PIN = (596268, 895992, 596388, 896472)          # col_h9_r2 pvf390b1f5: a wide clock pin, nm
CUT = (446556, 132108, 446580, 132132)          # a V4 cut of the die


def check(*shapes, spots=(PIN, CUT), space=33, layers=("V4",), **kw):
    s = D.Spots(spots, layers, {x: space for x in layers}, **kw)
    for sh in shapes:
        s.feed(sh[0], sh[1], sh[2] if len(sh) > 2 else "n", "SIGNAL")
    s.feed(layers[0], (0, 0, 24, 24), "far", "SIGNAL")
    return s.result()


@pytest.mark.parametrize("shape,kind", [
    ((596316, 896220, 596340, 896244), "overlap"),            # the via the ECO left there, in the middle
    ((596364, 896028, 596388, 896052), "flush"),              # in line with the right edge
    ((596268, 896028, 596292, 896052), "flush"),              # and the left one
    ((596364, 896028, 596412, 896052), "overlap"),            # across the edge
    ((596268, 896028, 596388, 896052), "overlap"),            # as wide as the pin: not one side only
    ((446556, 132108, 446580, 132132), "overlap"),            # exactly the die's cut
    ((446604, 132132, 446628, 132156), "near"),               # corner 24 nm in x, 0 in y
    ((446604, 132156, 446628, 132180), None),                 # corner to corner 33.9 nm: legal
    ((446613, 132108, 446637, 132132), None),                 # exactly 33 nm
    ((446612, 132108, 446636, 132132), "near"),               # 32 nm
])
def test_kinds(shape, kind):
    r = check(("V4", shape, "clk"))
    assert [h["kind"] for h in r["hits"]] == ([kind] if kind else [])
    assert r["clean"] is (kind is None) and D.verdict(r)[0] == (1 if kind else 0)
    assert not kind or (r["hits"][0]["net"], r["hits"][0]["shape"]) == ("clk", list(shape))


def test_a_wire_the_database_already_had_on_a_spot_is_found_on_metal_too():
    r = check(("M5", (100, 0, 124, 5000), "old_wire"), spots=[(90, 1000, 130, 1100)], layers=("M4", "M5"), space=24)
    assert r["overlap"] == 1 and r["hits"][0]["layer"] == "M5" and D.verdict(r)[0] == 1


def test_metal_in_line_with_an_edge_is_not_flush():
    assert check(("M5", (0, 0, 24, 100)), spots=[(0, 0, 120, 480)], layers=("M5",), space=24)["overlap"] >= 1


def test_flush_is_a_hit_unless_the_list_means_that_rule():
    f, o = (596364, 896028, 596388, 896052), (596316, 896220, 596340, 896244)
    assert D.verdict(check(("V4", f)))[0] == 1
    rc, line = D.verdict(check(("V4", f), flush_ok=True))
    assert rc == 0 and "1 in line with its edge (allowed)" in line
    assert D.verdict(check(("V4", f), ("V4", o, "b"), flush_ok=True))[0] == 1


def test_other_layers_do_not_count():
    assert check(("M5", PIN))["clean"] is True


def test_a_long_wire_over_many_bins_is_found():
    assert check(("V4", (446000, 100000, 446570, 140000)))["overlap"] == 1


def test_the_worst_kind_of_one_net_on_one_spot_is_kept_in_any_order():
    f, o = (596364, 896028, 596388, 896052), (596316, 896220, 596340, 896244)
    for pair in ((f, o), (o, f)):
        assert [h["kind"] for h in check(*[("V4", x) for x in pair])["hits"]] == ["overlap"]


def test_unknown_layer_or_none_is_refused():
    with pytest.raises(ValueError, match="no such layer"):
        D.Spots([PIN], ["V44"], {})
    with pytest.raises(ValueError, match="no layer named"):
        D.Spots([PIN], [], {"V4": 33})


def test_spacing():
    assert D.spacing(24, "M5", 1000) == 24 and D.spacing(0, "V4", 1000) == 33 and D.spacing(0, "V4", 4000) == 132
    with pytest.raises(ValueError, match="no minimum spacing"):
        D.spacing(0, "M5", 1000)


def test_spot_list():
    assert D.read_spots("# c\n1 2 3 4\n\n5 6 7 8 V4 # x\n") == [(1, 2, 3, 4), (5, 6, 7, 8)]
    for bad in ("1 2 3", "a b c d", "3 2 1 4", "1 2 1 4"):
        with pytest.raises(ValueError, match="line 1"):
            D.read_spots(bad)


@pytest.mark.parametrize("res", [None, {}, {"schema": D.SCHEMA}, {"schema": D.SCHEMA, "state": "clean"}, D.not_run("x"),
                                 dict(schema=D.SCHEMA, state="RAN", spots=0, shapes={"V4": 5}, layers=["V4"], overlap=0, flush=0, flush_ok=False, near=0, clean=True),
                                 dict(schema=D.SCHEMA, state="RAN", spots=5, shapes={}, layers=["V4"], overlap=0, flush=0, flush_ok=False, near=0, clean=True)])
def test_no_comparison_is_never_a_pass(res):
    assert D.verdict(res)[0] == 3


def run(tmp_path, spots, **env):
    e = dict(os.environ, DSC_OUT=str(tmp_path / "o.json"), DSC_SPOTS=str(tmp_path / "s.tsv"), DSC_ODB=str(tmp_path / "none.odb"), **{"DSC_LAYERS": "V4", **env})
    if spots is not None:
        (tmp_path / "s.tsv").write_text(spots)
    assert subprocess.run([sys.executable, HERE + "/die_spot_check.py"], env=e, capture_output=True, text=True).returncode == 0
    v = subprocess.run([sys.executable, "-I", HERE + "/die_spot_check.py", "verdict", str(tmp_path / "o.json")], capture_output=True, text=True)
    return json.loads((tmp_path / "o.json").read_text())["state"], v.returncode


def test_states_of_a_run(tmp_path):
    assert run(tmp_path, None) == ("NOT RUN", 3)                       # list missing
    assert run(tmp_path, "1 2 x 4\n") == ("NOT RUN", 3)                # list not readable
    assert run(tmp_path, "1 2 3 4\n") == ("NOT RUN", 3)                # no database
    assert run(tmp_path, "# none\n") == ("NOT APPLICABLE", 0)          # an empty list
    v = subprocess.run([sys.executable, "-I", HERE + "/die_spot_check.py", "verdict", str(tmp_path / "gone.json")], capture_output=True)
    assert v.returncode == 3


def test_a_common_edge_is_near_not_overlap():
    r = check(("V4", (446580, 132108, 446604, 132132)))
    assert r["overlap"] == 0 and r["near"] == 1 and r["hits"][0]["gap"] == 0


def test_a_cut_beside_the_spot_in_line_with_one_side_only_is_not_flush():
    assert check(("V4", (596200, 896028, 596388, 896052)))["overlap"] == 1        # its right edge fits, but it sticks out on the left


def test_the_neighbour_over_a_bin_border_is_near():
    assert check(("V4", (446020, 1000, 446044, 1024)), spots=[(445990 - 24, 1000, 445990, 1024)])["near"] == 1         # bin border at 446000
    assert check(("V4", (445966, 1000, 445990, 1024)), spots=[(446010, 1000, 446034, 1024)])["near"] == 1


def test_the_verdict_does_not_trust_clean_alone():
    r = check(("V4", (596364, 896028, 596388, 896052)))
    assert D.verdict(dict(r, clean=True))[0] == 1


def test_no_layer_with_an_empty_list_is_not_run(tmp_path):
    assert run(tmp_path, "# none\n", DSC_LAYERS="") == ("NOT RUN", 3)

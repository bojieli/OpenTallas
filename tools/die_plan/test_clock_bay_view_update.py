import json

import pytest

import clock_bay_view_update as V

F = [(54, "FILLERxp5"), (108, "FILLER"), (216, "DECAPx1"), (1188, "DECAPx10")]


def test_merge_subtract_tile():
    assert V.merge([(10, 20), (0, 5), (5, 12)]) == [[0, 20]]
    assert V.subtract((0, 100), [[10, 20], [90, 200]]) == [(0, 10), (20, 90)]
    got = V.tile(0, 1620, F)
    assert got[0] == (0, "DECAPx10") and sum({m: w for w, m in F}[m] for _, m in got) == 1620
    with pytest.raises(ValueError, match="cannot be tiled"):
        V.tile(0, 100, F)


def test_union_fill_leaves_no_empty_site():
    union = [(0, 0), (810, 0), (5400, 270)]          # two overlapping bays of different instances
    per = {"u0": [(0, 0), (5400, 270)], "u1": [(810, 0)]}
    fill = V.assembly_fill(union, per, F)
    width = {m: w for w, m in F}
    for inst, cells in per.items():
        spans = V.merge([(x, x + 1620) for x, y in cells if y == 0] + [(x, x + width[m]) for x, y, m in fill[inst] if y == 0])
        assert spans == [[0, 2430]]                     # cells + fill cover exactly the union window
        assert sum(width[m] for x, y, m in fill[inst]) + 1620 * len(cells) == 2430 + 1620
    assert V.disjoint_sets(union) == [[[0, 0], [5400, 270]], [[810, 0]]]


def test_m8_signal(tmp_path):
    f = tmp_path / "a.def"
    f.write_text("NETS 1 ;\n - n ( a A ) + USE SIGNAL\n + ROUTED M8 ( 100 200 ) ( 900 * )\n NEW M7 ( 50 60 ) VIA78 ;\n"
                 " NEW M3 ( 1 1 ) ( 1 5 ) ;\nEND NETS\n")
    got = V.m8_signal(f)
    assert [80, 180, 920, 220] in got and [25, 35, 75, 85] in got and len(got) == 2


def test_addendum_verdict(tmp_path):
    rec = dict(type="t", odb="/x.odb", odb_sha256="a", updated_odb_sha256="b", updated_def_sha256="c", abstract=None,
               openroad=dict(filler_removed=3, filler_added=1, unchanged=True), union_bays=2, plan_sha256="p", tree_sha256="q",
               instances=1, cells_all_instances=2, drc_sets=[2])
    (tmp_path / "apply.json").write_text(json.dumps(rec))

    class A:
        dir = str(tmp_path)
    def verdict():
        V.addendum(A)
        return json.loads((tmp_path / "addendum.json").read_text())["verdict"]

    def put(n, r):
        (tmp_path / "drc" / n).mkdir(parents=True, exist_ok=True)
        (tmp_path / "drc" / n / "result.json").write_text(json.dumps(r))
    clean_set = dict(cells=2, drc_total=5, drc_naming_die_nets=0, unrouted=[], original_nets_changed=0)
    assert verdict() == "INCOMPLETE"
    put("check_signed", dict(drc_total=0))
    put("check_updated", dict(drc_total=0))
    put("control", dict(drc_total=5))
    put("set0", clean_set)
    assert verdict() == "CLEAN" and V.addendum(A) == 0
    put("set0", dict(clean_set, drc_total=6, drc_naming_die_nets=1))
    assert verdict() == "VIOLATIONS" and V.addendum(A) == 1
    put("set0", dict(clean_set, original_nets_changed=302))              # a repair that rewires the block is not a pass
    assert verdict() == "VIOLATIONS"
    put("set0", clean_set)
    put("check_updated", dict(drc_total=2))
    assert verdict() == "VIOLATIONS"

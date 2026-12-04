import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drc_abort as D  # noqa: E402

LOG = """    Completing 40% with 61553 violations.
Failed to find a path between pin  and source aps:
( 387 426 7 ) (Idx) / ( 896610 1833160 ) (coords)
[ERROR DRT-0255] Maze Route cannot find path of net u_bound.u_cland_nb_i00/net282040 in worker of routeBox ( 892620 1830270 ) ( 896610 1834260 ).
Error: detail_route.tcl, 83 DRT-0255
"""


def test_parse_real_abort():
    a = D.parse_abort(LOG)
    assert a["code"] == "DRT-0255"
    assert a["net"] == "u_bound.u_cland_nb_i00/net282040"
    assert a["box_dbu"] == [892620, 1830270, 896610, 1834260]
    assert a["src_ap"] == [7, 896610, 1833160]
    assert D.outcome(LOG)["outcome"] == "ABORT"


def test_outcome_classes():
    assert D.outcome("DRCABORT 9s DRT violations 0\n")["outcome"] == "CLEAN"
    assert D.outcome("DRCABORT 9s DRT violations 7\n")["outcome"] == "RESIDUAL"
    assert D.outcome("DRCABORT 9s DRT violations 10558\n")["outcome"] == "MASS"
    assert D.outcome("    Completing 10% with 5 violations.\n")["outcome"] == "RUNNING"


def test_ladder_walks_and_ends():
    r = D.outcome(LOG)
    assert D.next_step({"tried": []}, r)[0] == "apply:keepout"
    assert D.next_step({"tried": ["keepout"]}, r)[0] == "apply:router"
    assert D.next_step({"tried": list(D.RUNGS)}, r)[0] == "stuck"
    assert D.next_step({}, {"outcome": "RESIDUAL", "violations": 3})[0] == "handoff:DRC-RESIDUAL"
    assert D.next_step({}, {"outcome": "MASS", "violations": 20000})[0] == "handoff:DRC-MASS"


def test_arm_mounts_input_read_only(tmp_path):
    cmd = D.arm_command("router", "/x/5_1_grt.odb", str(tmp_path / "o"), [1, 2, 3, 4], clip_um=25)
    assert "/x/5_1_grt.odb:/db.odb:ro" in cmd
    assert "OT_DRT_TOP_WRONGWAY=1" in cmd and "DA_CLIP_HALF=25000" in cmd
    assert "openroad/orfs:asap7lock-ot6" in cmd
    assert not any(c.startswith("OT_DRT") for c in D.arm_command("control", "/x/a.odb", str(tmp_path / "c"), [1, 2, 3, 4]))


def test_mass_overlap_counts_only_near_markers():
    import drc_mass_overlap as M
    cong = [(10.26, 10.26, 10.83, 10.83)]  # on the 0.57 um gcell grid
    marks = [(10.3, 10.3, 10.4, 10.4), (100.0, 100.0, 100.1, 100.1)]
    r = M.overlap(cong, marks)
    assert r["within"]["0um"]["markers"] == 1 and r["within"]["10um"]["markers"] == 1


def test_walk_advances_stops_and_resumes(tmp_path):
    abort = dict(D.parse_abort(LOG), outcome="ABORT")
    seen = []
    res = {"keepout": abort, "router": {"outcome": "CLEAN", "violations": 0}}
    assert D.walk(lambda r: seen.append(r) or res[r], {}, str(tmp_path / "a")) == "done"
    assert seen == ["keepout", "router"]
    assert D.walk(lambda r: abort, {}, str(tmp_path / "b")) == "stuck:NEEDS-PLAN-ROW"
    assert D.walk(lambda r: {"outcome": "FAILED-NO-VERDICT"}, {}, str(tmp_path / "d")) == "stuck"
    assert D.walk(lambda r: 1 / 0, {"tried": ["keepout", "router"]}, str(tmp_path / "c")) == "stuck:NEEDS-PLAN-ROW"

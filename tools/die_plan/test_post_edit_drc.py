import json

import post_edit_drc as P

A = "violation type: Metal Spacing\n\tsrcs: net:a\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n"
B = "violation type: Lef58EolKeepOut\n\tsrcs: net:o[38] net:o[18]\n\tbbox = (32.2380, 0.4320) - (32.2810, 0.4560) on Layer M4\n"


def test_only_added_markers_are_recorded_and_the_count_only_rises(tmp_path):
    added = P.drc_markers(A + B) - P.drc_markers(A)
    assert sum(added.values()) == 1
    entries = P.raw_entries(A + B, added)
    assert entries == [B]
    rpt = tmp_path / "reports/asap7/x/base/5_route_drc.rpt"
    log = tmp_path / "logs/asap7/x/base/5_2_route.json"
    rpt.parent.mkdir(parents=True)
    log.parent.mkdir(parents=True)
    rpt.write_text("")
    log.write_text(json.dumps({"detailedroute__route__drc_errors": 0}))
    P.record(tmp_path, entries)
    assert rpt.read_text() == B
    assert json.loads(log.read_text())["detailedroute__route__drc_errors"] == 1


def test_a_pre_existing_marker_is_not_added():
    assert not P.drc_markers(A) - P.drc_markers(A)


def test_the_absolute_count_is_recorded_beside_the_router_count(tmp_path):
    import json
    import post_edit_drc as P
    run = tmp_path / "run"
    j = run / "logs/asap7/x/base/5_2_route.json"
    j.parent.mkdir(parents=True)
    j.write_text(json.dumps({"detailedroute__route__drc_errors": 0}))
    P.record_truth(str(run), dict(odb_sha256="a" * 64, report_markers=25, class_a=19, class_b=6, real_candidates=0, real_first=[]))
    m = json.loads(j.read_text())
    assert m["detailedroute__route__drc_errors"] == 0
    assert (m["drc_truth"]["class_a"], m["drc_truth"]["class_b"], m["drc_truth"]["real_candidates"]) == (19, 6, 0)


def test_signoff_reuses_an_absolute_count_of_the_same_database_and_never_of_another(tmp_path):
    import json
    import signoff as S
    base = tmp_path / "run/results/asap7/d/base"
    base.mkdir(parents=True)
    j = tmp_path / "run/logs/asap7/d/base/5_2_route.json"
    j.parent.mkdir(parents=True)
    j.write_text(json.dumps({"drc_truth": dict(odb_sha256="a" * 64, real_candidates=0, class_a=1, class_b=0, report_markers=1)}))
    disc = dict(base=str(base), odb=None)
    assert S.drc_truth_check(disc, "a" * 64)["real_candidates"] == 0
    assert S.drc_truth_check(disc, "b" * 64) is None               # another database: nothing recorded, so no rule is applied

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

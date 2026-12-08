"""R22 12-08: a non-zero short row sticks, the pin sweep removes a short, identity holds fail closed"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merged_drc_gate as MG
import routed_tier as RT

A, B, C = "a" * 64, "b" * 64, "c" * 64


def test_nonzero_sticks_and_pin_sweep_adds(tmp_path):
    lanes = tmp_path / "lanes"
    (lanes / RT.PIN_SWEEP).mkdir(parents=True)
    (lanes / "SHORT-SCAN.tsv").write_text("%s\t1\tx\n%s\t0\ty\n%s\t0\ty\n" % (A, A, B))
    (lanes / RT.PIN_SWEEP / (B + ".json")).write_text(json.dumps({"pin_shapes": 4, "shorts": 2}))
    scans, _ = RT.load_sidecars(tmp_path)
    assert scans[A][1] == "1" and scans[B][1] == "2"


def test_holds_fail_closed(tmp_path):
    f = tmp_path / "dnc.tsv"
    assert MG.check_holds(f, {A})                                         # unreadable
    f.write_text("db:%s/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: x ODB %s\n" % (A[:12], A))
    assert MG.check_holds(f, {A}) == []
    assert MG.check_holds(f, {C})                                         # names nothing known
    f.write_text("db:x/\tHOLD\tsome text with no id\n")
    assert MG.check_holds(f, {A})

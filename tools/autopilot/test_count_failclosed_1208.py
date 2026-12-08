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


def test_a_db_or_record_key_holds_that_identity_for_any_class(tmp_path):          # 12-08: glue db: hold of C-FUNC-PERIOD
    import merged_drc_gate as MG
    odb, rec = "7a297790741f", "0123456789ab"
    dnc = tmp_path / "COUNT-DO-NOT-COUNT.tsv"
    dnc.write_text("db:%s/\tHOLD\tKNOWN-DEFECT[C-FUNC-PERIOD]: wrong period\td\nRECORD:%s/\tHOLD\tKNOWN-DEFECT[C-X]: y\td\n" % (odb, rec))
    assert MG.check_holds(dnc, {odb + "0" * 52, rec + "0" * 52}) == []
    assert MG.check_holds(dnc, {rec + "0" * 52}) == ["hold matches nothing: db:%s/" % odb]
    assert MG.hold_identities(dnc) == ({rec}, {odb})


def test_a_held_lock_is_retried_not_skipped(tmp_path):
    import fcntl
    import threading
    import count_hourly as CH
    path = tmp_path / "l"
    holder, other = open(path, "w"), open(path, "w")
    fcntl.flock(holder, fcntl.LOCK_EX)
    assert CH._take_lock(other, wait_s=0.2, step_s=0.05) is False
    threading.Timer(0.2, fcntl.flock, (holder, fcntl.LOCK_UN)).start()
    assert CH._take_lock(other, wait_s=5, step_s=0.05) is True


def test_an_unmatched_hold_is_reported_and_does_not_block(tmp_path):                  # COORD 12-08: S81 t11 rows
    import count_hourly as CH
    block, warn = CH.split_hold_problems(["hold matches nothing: db:abc/", "hold file unreadable: x"])
    assert block == ["hold file unreadable: x"] and warn == ["hold matches nothing: db:abc/"]
    (tmp_path / "lanes").mkdir()
    CH.report_unmatched_holds(tmp_path, warn)
    assert "db:abc/" in (tmp_path / "lanes" / "HOLD-PROBLEMS.tsv").read_text()

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_proto  # noqa: E402


def rec(overall, checks, complete=True, fin=0):
    return {"schema": kit_proto.SCHEMA, "complete": complete, "meta": {"kit": "/k", "started": "2026-11-29T0%d:00" % fin,
                                                                       "src_odb_mtime": 100 + fin}, "overall": overall, "thresholds_rev": "r1",
            "checks": checks, "_t": fin}


def put(root, run, r):
    d = root / "s81" / "t1" / run
    d.mkdir(parents=True)
    (d / "proto.json").write_text(json.dumps(r))
    os.utime(d / "proto.json", (1e9 + r["_t"], 1e9 + r["_t"]))


def test_latest_complete_and_typed_only(tmp_path):
    put(tmp_path, "a", rec("GOOD", {"setup": {"verdict": "GOOD", "value": 10.0}}, fin=1))
    put(tmp_path, "b", rec("BAD", {"setup": {"verdict": "BAD", "value": -200.0}, "street": {"verdict": "BAD", "advisory": True,
                                                                                            "class": "PILEUP-OVF"}}, fin=2))
    put(tmp_path, "c", rec("GOOD", {}, complete=False, fin=3))
    (tmp_path / "s81" / "t1" / "d").mkdir()
    (tmp_path / "s81" / "t1" / "d" / "proto.json").write_text('{"verdict": "GOOD: looks fine"}')   # hand text: ignored
    r = kit_proto.latest("s81", "t1", root=str(tmp_path))
    s = kit_proto.summary(r)
    assert s["overall"] == "BAD" and s["setup_value"] == -200.0 and s["street_class"] == "PILEUP-OVF"
    assert s["blocking_bad"] == ["setup"]            # advisory street BAD never blocks
    assert kit_proto.advisory(r) == "PROTO-BAD(setup)"


def test_missing_is_not_run(tmp_path):
    assert kit_proto.latest("s81", "x", root=str(tmp_path)) is None
    assert kit_proto.advisory(None) == "PROTO-NOT-RUN"


def test_latest_orders_by_started_and_filters_kit(tmp_path):
    put(tmp_path, "new", rec("GOOD", {}, fin=2))
    put(tmp_path, "old", rec("BAD", {}, fin=1))
    os.utime(tmp_path / "s81" / "t1" / "old" / "proto.json", (2e9, 2e9))    # a recompute touched the old one
    assert kit_proto.latest("s81", "t1", root=str(tmp_path))["overall"] == "GOOD"
    assert kit_proto.latest("s81", "t1", root=str(tmp_path), kit="/other") is None
    assert kit_proto.latest("s81", "t1", root=str(tmp_path), src_mtime=101)["overall"] == "BAD"

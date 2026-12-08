"""COORD 12-07 kv3_sys_c: one database accepted with its die obligation, one superseded record dropped, nothing else"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "explorer", "tools"))
import auto_export as AE
import record_meta as RM
import routed_tier as RT

SYSC = "f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a"


def rec(sha):
    return dict(checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha),
                            pg_connectivity=dict(verdict="PASS-WITH-DIE-OBLIGATION")))


def test_only_the_ruled_database_passes():
    assert AE.routed_tier_pass(rec(SYSC)) and RM.tier_evidence(rec(SYSC))["power"] == "POWERED"
    other = "0" * 64
    assert not AE.routed_tier_pass(rec(other)) and RM.tier_evidence(rec(other))["power"] != "POWERED"


def test_superseded_record_is_not_routed():
    (rid, why), = RT.SUPERSEDED_RECORDS.items()
    assert RT._routed_reason({}, {}, {}, rid, "", {}, {}, {}, None) == why

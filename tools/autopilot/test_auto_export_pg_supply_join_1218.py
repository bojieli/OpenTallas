"""PG-SUPPLY-JOIN 12-18: routed_tier_pass accepts PASS-WITH-DIE-OBLIGATION when the PG result carries the die evidence it was
accepted with (pg_connectivity.apply_obligation embeds die_obligation_evidence = dict(file, sha256, content)); the kv3_sys_c
per-record ruling stays."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import auto_export as AE

SYSC = "f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a"
DB = "c" * 64
EV = dict(file="/kit/pg_die_obligation.json", sha256="d" * 64, content=dict(schema="opentallas.pg_die_obligation.v1"))


def rec(sha=DB, evidence=EV, verdict="PASS-WITH-DIE-OBLIGATION", **pg):
    p = dict(dict(macros_without_supply_pin=0, open_macro_supply_iterms=0), verdict=verdict, **pg)
    if evidence is not None:
        p["die_obligation_evidence"] = evidence
    return dict(inputs=dict(odb_sha256=sha), pg_connectivity=p,
                checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha)))


def test_evidence_backed_die_obligation_passes():
    assert AE.routed_tier_pass(rec())


def test_missing_or_bad_evidence_is_rejected():
    assert not AE.routed_tier_pass(rec(evidence=None))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, sha256=None)))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, sha256="d" * 63)))
    assert not AE.routed_tier_pass(rec(evidence="d" * 64))


def test_evidence_does_not_lift_other_pg_conditions():
    assert not AE.routed_tier_pass(rec(verdict="FAIL"))
    assert not AE.routed_tier_pass(rec(macros_without_supply_pin=1))
    assert not AE.routed_tier_pass(rec(open_macro_supply_iterms=2))


def test_kv3_sys_c_ruling_still_passes():
    assert AE.routed_tier_pass(rec(sha=SYSC, evidence=None))
    assert not AE.routed_tier_pass(rec(sha="0" * 64, evidence=None))

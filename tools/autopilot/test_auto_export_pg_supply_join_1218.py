"""PG-SUPPLY-JOIN 12-18: routed_tier_pass accepts PASS-WITH-DIE-OBLIGATION when the PG result carries the die evidence it was
accepted with (pg_connectivity.apply_obligation embeds die_obligation_evidence = dict(file, sha256, content)) AND that evidence is
bound to this database: content schema opentallas.pg_die_obligation.v1 with a die_plan_sha256, the PG result's odb_sha256 equal
to the short-scan sha, and any database the content names equal to it too.  The kv3_sys_c per-record ruling stays.

The real case is the lepw_mus_base record and its die evidence in tools/die_plan/testdata/pg_supply_join/."""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import auto_export as AE

SYSC = "f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a"
DATA = os.path.join(HERE, "..", "die_plan", "testdata", "pg_supply_join")


def _load(name):
    with open(os.path.join(DATA, name)) as fh:
        return json.load(fh)


PG = _load("lepw_mus_base_pg_connectivity.json")
CONTENT = _load("lepw_mus_base_pg_die_obligation.json")
DB = PG["odb_sha256"]
EV = dict(file="/kit/pg_die_obligation.json", sha256="d" * 64, content=CONTENT)


def rec(sha=DB, evidence=EV, verdict="PASS-WITH-DIE-OBLIGATION", pg_odb=DB, **pg):
    p = dict(dict(macros_without_supply_pin=0, open_macro_supply_iterms=0), verdict=verdict, **pg)
    if pg_odb is not None:
        p["odb_sha256"] = pg_odb
    if evidence is not None:
        p["die_obligation_evidence"] = copy.deepcopy(evidence)
    return dict(inputs=dict(odb_sha256=sha), pg_connectivity=p,
                checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha)))


def content(**over):
    c = copy.deepcopy(CONTENT)
    for k, v in over.items():
        if v is None:
            c.pop(k, None)
        else:
            c[k] = v
    return c


def test_real_evidence_bound_to_this_database_passes():
    assert CONTENT["record_odb_sha256"] == DB
    assert AE.routed_tier_pass(rec())


def test_forged_sha_only_evidence_is_refused():
    assert not AE.routed_tier_pass(rec(evidence={"sha256": "f" * 64}))
    assert not AE.routed_tier_pass(rec(sha="0" * 64, pg_odb="0" * 64, evidence={"sha256": "f" * 64}))


def test_missing_or_bad_evidence_is_rejected():
    assert not AE.routed_tier_pass(rec(evidence=None))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, sha256=None)))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, sha256="d" * 63)))
    assert not AE.routed_tier_pass(rec(evidence="d" * 64))


def test_content_must_be_die_obligation_evidence_with_a_plan():
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content=content(schema="opentallas.pg_die_obligation.v0"))))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content=content(die_plan_sha256=None))))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content=content(die_plan_sha256=""))))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content="not a dict")))


def test_evidence_for_another_database_is_refused():
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content=content(record_odb_sha256="e" * 64))))
    assert not AE.routed_tier_pass(rec(evidence=dict(EV, content=content(odb_sha256="e" * 64))))
    assert AE.routed_tier_pass(rec(evidence=dict(EV, content=content(record_odb_sha256=None))))   # names no database: pg sha binds


def test_pg_result_for_another_database_is_refused():
    assert not AE.routed_tier_pass(rec(pg_odb="e" * 64))
    assert not AE.routed_tier_pass(rec(pg_odb=None))
    assert not AE.routed_tier_pass(rec(pg_odb=DB.upper()))


def test_evidence_does_not_lift_other_pg_conditions():
    assert not AE.routed_tier_pass(rec(verdict="FAIL"))
    assert not AE.routed_tier_pass(rec(macros_without_supply_pin=1))
    assert not AE.routed_tier_pass(rec(open_macro_supply_iterms=2))


def test_kv3_sys_c_ruling_still_passes():
    assert AE.routed_tier_pass(rec(sha=SYSC, evidence=None, pg_odb=None))
    assert not AE.routed_tier_pass(rec(sha="0" * 64, evidence=None, pg_odb=None))

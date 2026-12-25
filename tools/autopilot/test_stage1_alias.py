"""Stage-1 alias credit for TYPE-TEMPLATE members (OWNER 11-19 build-once)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage1_tally as S

CACHE = {"plans": {"p": {"die": "s81", "wave_plan_sha": "abc123" + "0" * 58,
                         "plan_types": {"rep": None, "m1": None, "m2": None, "other": None}, "signed_types": {}, "designs": {}, "signed_designs": {}}}}
CFG = {"dies": {"s81": {"event": "ev"}}}


def state(**kw):
    return {"plans": {"h:/p.json|ev": dict(dict(plan_sha="abc123" + "0" * 58, templates={"m1": "rep", "m2": "rep"}), **kw)}}


def rec(el, **kw):
    return dict(dict(die="s81", element=el, source="INDEX", routed_evidence=True, record="r" + el, odb_sha256="o" + el), **kw)


def run(items, cfg=CFG, st=None):
    return {r["unit"]: r for r in S.apply_aliases(S.tally(items, CACHE), S.template_aliases(cfg, st or state(), CACHE))}


def test_members_are_credited_from_a_recorded_representative_and_labelled():
    rows = run([rec("rep")])
    for m in ("m1", "m2"):
        assert (rows[m]["stage1"], rows[m]["basis"], rows[m]["alias_of"], rows[m]["record"], rows[m]["signed"]) == ("yes", S.ALIAS, "rep", "rrep", "no")
    assert rows["other"]["stage1"] == "no" and rows["rep"]["alias_of"] == ""
    assert "ALIAS credit (inside stage1: same layout and bound RTL as a recorded representative): S81 2" in S.summary_text(list(rows.values()), "s")


def test_no_credit_without_a_hash_bound_record_or_verification():
    assert run([])["m1"]["stage1"] == "no"                                          # representative has no record
    assert run([rec("rep", odb_sha256="")])["m1"]["stage1"] == "no"                 # record not hash-bound
    assert run([rec("rep")], st=state(plan_sha="fff"))["m1"]["stage1"] == "no"      # probe read another plan
    assert run([rec("rep")], st=state(templates_error="x"))["m1"]["stage1"] == "no"
    assert run([rec("rep")], cfg={"dies": {"s81": {"event": "ev", "type_template": False}}})["m1"]["stage1"] == "no"
    assert run([rec("rep")], cfg={"dies": {"s81": {"event": "ev", "type_template_build": ["m1"]}}})["m1"]["stage1"] == "no"
    assert run([rec("m1")])["rep"]["stage1"] == "no"                                # a member never credits its representative


def test_an_alias_member_carries_its_representatives_record_drc_mark():
    """COUNT-AUDIT (#178 review F5): the member is credited with the representative's record, so it carries that record's own DRC-rule mark"""
    mark = "record DRC rule FAIL: 14 real DRC candidate(s) (class A 576, class B 0) of 691 markers (router 0)"
    rows = run([rec("rep", record_drc=mark)])
    assert rows["rep"]["record_drc"] == rows["m1"]["record_drc"] == rows["m2"]["record_drc"] == mark and rows["m1"]["basis"] == S.ALIAS
    assert run([rec("rep")])["m1"]["record_drc"] == ""

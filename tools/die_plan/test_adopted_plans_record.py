"""Unit tests for the adopted_plans record form and its fail-closed validator (KV-BAND-CENSUS 12-16).

The first test is the regression: it feeds the validator the exact bare-string mapping adopted_plans.json carried before
2026-12-16 -- four paths that exist on no host -- and asserts every one of them is now rejected.  Under the old gate all
four skipped silently on every host.
"""
import gzip
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adopted_plans as AP  # noqa: E402
import adopted_plans_record as APR  # noqa: E402

# adopted_plans.json exactly as it stood on main before this change.  Every path is stale: none of the four files
# exists on epyc7, epyc8, epyc9, epyc10, epyc13 or intel2.
MAIN_BEFORE = {
    "s81": "/srv/opentallas-scratch2/claude/s81-b3-clk/ev/B6gG3b.json",
    "qwen_compute": "/srv/opentallas-scratch2/claude/die-qc-103/treeA/physical/die_plan/qwen_compute/plan_of_record/"
                    "zz_s29_qc103_s4q6d.json",
    "s81_head": "/srv/opentallas-scratch2/claude/head-99/prep21z20NF13a/prep/source_plan.json",
    "qwen_kvsys": "/srv/opentallas-scratch2/claude/kw45/src_kv_pin_0d0eec1e3a01/physical/die_plan/qwen_kvsys/"
                  "plan_of_record/plan_c.json",
}

GOOD = dict(path="/srv/x/plan.json", sha256="a" * 64, canonical_sha256="b" * 64, hosts=["epyc8", "outgoing-giraffe"])


def test_the_form_that_went_stale_is_now_rejected():
    for die, path in MAIN_BEFORE.items():
        errs = AP.check_record(die, path)
        assert errs, f"{die}: a bare path string must be rejected, it carries nothing to verify"
        assert "bare path string" in errs[0]
        v, msg = AP.check_presence(die, path)
        assert v == AP.FAIL, f"{die}: {msg}"
    s = AP.summarise(MAIN_BEFORE)
    assert len(s["record_errors"]) == 4
    assert s["n_verifiable_somewhere"] == 0, "no entry could be verified on any host -- the vacuous state"


def test_a_well_formed_entry_passes():
    assert AP.check_record("s81", GOOD) == []


@pytest.mark.parametrize("bad, expect", [
    ({**GOOD, "path": "relative/plan.json"}, "not absolute"),
    ({**GOOD, "path": ""}, "no path"),
    ({k: v for k, v in GOOD.items() if k != "sha256"}, "no sha256"),
    ({**GOOD, "sha256": "A" * 64}, "64 lowercase hex"),
    ({**GOOD, "sha256": "ab"}, "64 lowercase hex"),
    ({**GOOD, "canonical_sha256": "zz"}, "64 lowercase hex"),
    ({**GOOD, "hosts": "epyc8"}, "list of hostnames"),
    ({**GOOD, "hosts": []}, "no hosts recorded"),
    ({**GOOD, "lost": "yes"}, "must be true or false"),
    ({**GOOD, "lost": True}, "lists no hosts"),
    ({**GOOD, "committed": "/abs/plan.json.gz"}, "repo-relative"),
    ({**GOOD, "committed": "physical/die_plan/s81/plan.def"}, ".json or .json.gz"),
    ({**GOOD, "sha256_prefix": "c9ac33ae"}, "only for a lost plan"),
])
def test_malformed_entries_fail(bad, expect):
    errs = AP.check_record("s81", bad)
    assert errs and any(expect in e for e in errs), f"expected {expect!r}, got {errs}"


def test_a_lost_plan_may_carry_a_prefix_instead_of_a_full_sha():
    lost = dict(path="/srv/gone/die_plan.json", hosts=[], lost=True, sha256_prefix="c9ac33ae", note="gone")
    assert AP.check_record("hbm", lost) == []
    v, msg = AP.check_presence("hbm", lost, host_names={"epyc8"}, exists=False)
    assert v == AP.SKIP and "LOST" in msg


def test_a_lost_plan_may_not_carry_an_invented_sha():
    assert any("4-63 lowercase hex" in e for e in
               AP.check_record("hbm", dict(path="/srv/gone/p.json", hosts=[], lost=True, sha256_prefix="NOPE")))


def test_absent_where_the_record_claims_this_host_fails():
    v, msg = AP.check_presence("s81", GOOD, host_names={"outgoing-giraffe"}, exists=False)
    assert v == AP.FAIL
    assert "lists this host" in msg and "used to skip" in msg


def test_absent_on_a_host_the_record_does_not_claim_skips():
    v, msg = AP.check_presence("s81", GOOD, host_names={"some-other-box"}, exists=False)
    assert v == AP.SKIP and "not on this host" in msg


def test_present_is_checked():
    v, _ = AP.check_presence("s81", GOOD, host_names={"some-other-box"}, exists=True)
    assert v == AP.OK


def test_summary_counts_are_the_size_of_what_was_examined():
    plans = {"a": GOOD, "b": {**GOOD, "hosts": ["other"]},
             "c": dict(path="/srv/gone/p.json", hosts=[], lost=True, sha256_prefix="c9ac33ae")}
    s = AP.summarise(plans, host_names={"epyc8"}, exists={"a": True, "b": False, "c": False})
    assert (s["n_entries"], s["n_here"], s["n_skipped"], s["n_failed"], s["n_lost"]) == (3, 1, 2, 0, 1)
    assert s["n_verifiable_somewhere"] == 2
    assert s["record_errors"] == {}


def _all_lost_summary():
    lost = {d: dict(path=f"/srv/gone/{d}.json", hosts=[], lost=True, sha256_prefix="c9ac33ae")
            for d in ("s81", "qwen_compute", "qwen_kvsys", "s81_head", "hbm")}
    return AP.summarise(lost, host_names={"epyc8"}, exists={d: False for d in lost})


def test_an_all_lost_file_is_vacuous_and_must_not_pass():
    """Every entry lost => live == 0, so the `n_verifiable_somewhere == live` leg is satisfied by 0 == 0 and the gate
    would report success having examined nothing -- the shape it exists to reject.

    This calls AP.vacuous_errors, the predicate the GATE asserts on, not a re-derivation of it from the counters:
    an earlier version of this test asserted the arithmetic instead, and the reviewer showed that relaxing the gate's
    own threshold to >= 0 left the suite green, so it guarded nothing. See test_the_threshold_is_load_bearing."""
    s = _all_lost_summary()
    assert s["record_errors"] == {}, "each entry is individually well-formed; the file as a whole is what is wrong"
    assert (s["n_entries"], s["n_lost"], s["n_verifiable_somewhere"]) == (5, 5, 0)
    errs = AP.vacuous_errors(s)
    assert errs, "an all-lost file must be rejected as vacuous"
    assert any("no plan of record left" in e for e in errs), errs


def test_the_threshold_is_load_bearing():
    """Mutation test for the guard itself: with MIN_VERIFIABLE dropped to 0 the all-lost file must stop being
    rejected. If this passes while test_an_all_lost_file_is_vacuous_and_must_not_pass also passes, the threshold is
    doing real work; if the gate's bound is ever relaxed in place, that test goes red instead of silently passing."""
    s = _all_lost_summary()
    assert AP.vacuous_errors(s), "sanity: rejected at the shipped threshold"
    saved = AP.MIN_VERIFIABLE
    try:
        AP.MIN_VERIFIABLE = 0
        assert AP.vacuous_errors(s) == [], (
            "lowering the threshold did not change the verdict, so the assertion in the gate is inert and a broken "
            "gate would still test green -- the defect this whole PR is about")
    finally:
        AP.MIN_VERIFIABLE = saved
    assert AP.MIN_VERIFIABLE == 1 and AP.vacuous_errors(s), "threshold restored"


def test_the_shipped_threshold_is_one():
    """MIN_VERIFIABLE's shipped value, asserted on its own and not as a side effect.

    test_the_threshold_is_load_bearing already ends with this assertion, and mutating the constant on main does
    fail it in both directions (2 -> 1 failure, 0 -> 2 failures). But there it reads as the restore check after
    that test's own monkeypatch, so a future reader tidying up is liable to delete it as redundant -- and a guard
    that survives only by being misread is one refactor from gone.

    The 12-16 fleet mutation sweep found this exact pattern in five PRs: a threshold tested at an injected value
    and never at its shipped one (HOP_MAX 405, a 24 h window cuttable to 36 seconds, a 48 h cap cuttable to 6 h,
    a 4 h delete hold cuttable to 0 whose own conftest forced it to 0 for the whole session). This file's constant
    was the only one already covered. Two lines to keep it that way on purpose rather than by accident.
    """
    assert AP.MIN_VERIFIABLE == 1


def _write_plan(p, obj):
    data = json.dumps(obj).encode()
    if str(p).endswith(".gz"):
        with gzip.open(p, "wb") as f:
            f.write(data)
    else:
        p.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def test_read_plan_and_file_sha_agree_on_json_and_gz(tmp_path):
    obj = {"die": {"name": "t"}, "partition_types": {}}
    for name in ("p.json", "p.json.gz"):
        p = tmp_path / name
        want = _write_plan(p, obj)
        raw, sha = AP.read_plan(p)
        assert raw == obj
        assert sha == want == AP.file_sha(p), name


def test_canonical_sha_ignores_formatting(tmp_path):
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text('{"x": 1, "y": 2}')
    b.write_text('{"y":2,"x":1}')
    ra, sa = AP.read_plan(a)
    rb, sb = AP.read_plan(b)
    assert sa != sb, "file shas differ on formatting"
    assert AP.canonical_sha(ra) == AP.canonical_sha(rb), "canonical sha must not"


def test_record_tool_writes_a_valid_entry(tmp_path):
    plan = tmp_path / "plan_of_record.json"
    sha = _write_plan(plan, {"die": {"name": "t"}, "partition_types": {}})
    out = tmp_path / "adopted_plans.json"
    out.write_text(json.dumps({"_doc": "x", "s81": {**GOOD}}))
    APR.main(["--die", "qwen_compute", "--plan", str(plan), "--host", "epyc8", "--host", "outgoing-giraffe",
              "--file", str(out)])
    got = json.loads(out.read_text())
    assert got["_doc"] == "x", "documentation keys are preserved"
    e = got["qwen_compute"]
    assert e["sha256"] == sha and len(e["canonical_sha256"]) == 64
    assert e["hosts"] == ["epyc8", "outgoing-giraffe"]
    assert AP.check_record("qwen_compute", e) == []
    assert list(k for k in got if not k.startswith("_")) == ["qwen_compute", "s81"], "die keys stay sorted"


def test_record_tool_refuses_to_write_an_entry_its_own_validator_rejects(tmp_path):
    plan = tmp_path / "p.json"
    _write_plan(plan, {})
    out = tmp_path / "adopted_plans.json"
    out.write_text("{}")
    with pytest.raises(SystemExit):
        APR.main(["--die", "s81", "--plan", str(plan), "--file", str(out)])   # no --host
    assert json.loads(out.read_text()) == {}, "a refused write leaves the file untouched"

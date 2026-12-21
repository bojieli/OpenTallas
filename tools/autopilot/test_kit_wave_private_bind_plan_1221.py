"""TOOLFIX-H 12-21 (S81-SVC-PLAN, CODEX-HANDOFF 2669): `kit_wave.py private-spec --plan P --bind-out B` refuses a bind made from another plan than P at spec creation (it
used to be caught hours later at run-item, bind_toolskew / BIND-PLAN-MISMATCH), and warns when the bind's generator stamp differs from the spec's rt."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW                       # noqa: E402
from test_flow_privspec_r1 import D, I, _no_plan_probe     # noqa: E402,F401  (autouse-style fixture of the private-spec tests)
from test_kit_wave_bindout_landing import private_plan, cfg_with_landing   # noqa: E402,F401  (fixture: a plan, its as-built and a strict bind of it)

OTHER = "33aebeb712b43bdd" + "0" * 48           # the plan of record the T7 bind-out was made on


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write_prov(pp, **prov):
    f = Path(pp["bind"]) / "provenance_bind.json"
    base = json.loads(f.read_text())["provenance"]
    f.write_text(json.dumps({"provenance": dict(base, **prov)}))


def make(pp):
    return KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=pp["plan"], bind_out=pp["bind"], host="epyc11")


def test_a_bind_out_made_on_the_spec_plan_is_accepted(private_plan):
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    assert make(private_plan)["kit_rtl"]["bind_out"] == private_plan["bind"]


def test_a_bind_out_made_on_another_plan_is_refused_naming_both_shas(private_plan):
    write_prov(private_plan, plan_sha256=OTHER)
    with pytest.raises(ValueError) as e:
        make(private_plan)
    msg = str(e.value)
    assert "private-spec --bind-out refused" in msg and "BIND-PLAN-MISMATCH" in msg
    assert OTHER[:12] in msg and sha(private_plan["plan"])[:12] in msg and private_plan["bind"] in msg


def test_a_bind_out_without_a_recorded_sha_is_accepted_as_at_run_item(private_plan):
    """provenance names the spec plan itself and records no sha: bind_plan_probe cannot tell, which is not a refusal (run-item's rule, unchanged)"""
    assert "plan_sha256" not in json.loads((Path(private_plan["bind"]) / "provenance_bind.json").read_text())["provenance"]
    assert make(private_plan)["kit_rtl"]["bind_out"] == private_plan["bind"]


def test_a_recorded_plan_path_that_is_another_file_is_refused_without_a_sha(private_plan, tmp_path):
    other = tmp_path / "other_plan.json"
    other.write_text(json.dumps({"partition_types": {"x": {}}}))
    write_prov(private_plan, plan=str(other))
    with pytest.raises(ValueError) as e:
        make(private_plan)
    assert "BIND-PLAN-MISMATCH" in str(e.value) and sha(other)[:12] in str(e.value)


def test_an_unreadable_bind_is_not_a_refusal(private_plan, monkeypatch):
    (Path(private_plan["bind"]) / "provenance_bind.json").unlink()
    monkeypatch.setattr(KW, "BIND_PLAN_REMOTE", lambda host, hub, bind_out, src, plan: {})
    monkeypatch.setattr(KW, "apply_bind_landing", lambda sp, bo, host=None, hub=None: {"bind_out": bo})
    assert make(private_plan)["kit_rtl"]["bind_out"] == private_plan["bind"]


def test_no_bind_out_no_check(private_plan, monkeypatch):
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: pytest.fail("the check is for an explicit --bind-out"))
    KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=private_plan["plan"], host="epyc11")


# ---- the rt skew warning
def spec_with_rt(tmp_path, bind_tool=None):
    bo = tmp_path / "bind"
    bo.mkdir()
    if bind_tool is not None:
        (bo / "bind_tool.json").write_text(json.dumps(bind_tool))
    return dict(tools_rt="/rt/x", kit_rtl={"bind_out": str(bo)}), str(bo)


def test_a_bind_stamp_that_differs_from_the_spec_rt_warns_and_records(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: None)
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: {"reset_tree.py": "new", "relay_branch.py": "same"})
    sp, bo = spec_with_rt(tmp_path, {"generators": {"reset_tree.py": "old", "relay_branch.py": "same"}})
    KW._bind_out_checks(sp, bo)
    assert "WARNING" in capsys.readouterr().err and sp["private"]["bind_toolskew_warn"] == ["reset_tree.py"]


def test_a_matching_stamp_or_no_stamp_or_no_rt_stays_quiet(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: None)
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: {"reset_tree.py": "same"})
    for i, (stamp, rt) in enumerate((({"generators": {"reset_tree.py": "same"}}, "/rt/x"), (None, "/rt/x"), ({"generators": {"reset_tree.py": "old"}}, ""))):
        d = tmp_path / ("c%d" % i)
        d.mkdir()
        sp, bo = spec_with_rt(d, stamp)
        sp["tools_rt"] = rt
        KW._bind_out_checks(sp, bo)
        assert "WARNING" not in capsys.readouterr().err and "bind_toolskew_warn" not in (sp.get("private") or {})

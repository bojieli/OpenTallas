"""TOOLFIX-H 12-21 (S81-SVC-PLAN, CODEX-HANDOFF 2669; S81-OVFSTOP-10; COORD): `kit_wave.py private-spec --plan P --bind-out B [--rt R]` refuses at spec creation what run-item
would stop at hours later: a bind made from another plan (waivable by a COORD reference), a bind that does not fit the spec's tools rt (never waivable, run-item's own
bind_toolskew comparison), and a bind whose provenance_bind.json / bind_tool.json is missing or unreadable (fail closed)."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_wave as KW                       # noqa: E402
from test_flow_privspec_r1 import D, I, _no_plan_probe     # noqa: E402,F401  (fixture of the private-spec tests)
from test_kit_wave_bindout_landing import private_plan, cfg_with_landing   # noqa: E402,F401  (fixture: a plan, its as-built and a strict bind of it)

OTHER = "33aebeb712b43bdd" + "0" * 48           # the plan of record the T7 bind-out was made on
DIE_PLAN = HERE.parent / "die_plan"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write_prov(pp, **prov):
    f = Path(pp["bind"]) / "provenance_bind.json"
    base = json.loads(f.read_text())["provenance"]
    f.write_text(json.dumps({"provenance": dict(base, **prov)}))


def make(pp, **kw):
    return KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=pp["plan"], bind_out=pp["bind"], host="epyc11", **kw)


# ---- the plan check
def test_a_bind_out_made_on_the_spec_plan_is_accepted(private_plan):
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    assert make(private_plan)["kit_rtl"]["bind_out"] == private_plan["bind"]


def test_a_bind_out_made_on_another_plan_is_refused_naming_both_shas(private_plan):
    write_prov(private_plan, plan_sha256=OTHER)
    with pytest.raises(ValueError) as e:
        make(private_plan)
    msg = str(e.value)
    assert "private-spec --bind-out refused" in msg and "BIND-PLAN-MISMATCH" in msg and "--bind-out-plan-waiver" in msg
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


def test_the_waiver_overrides_the_plan_check_only_and_is_recorded(private_plan):
    write_prov(private_plan, plan_sha256=OTHER)
    sp = make(private_plan, bind_out_plan_waiver="COORD 12-21 T7 rebind pending")
    w = sp["private"]["bind_out_plan_waiver"]
    assert w["ref"] == "COORD 12-21 T7 rebind pending" and OTHER[:12] in w["refused"]
    for blank in ("", "   "):
        with pytest.raises(ValueError):
            make(private_plan, bind_out_plan_waiver=blank)


def test_a_waiver_without_a_bind_out_is_refused(private_plan):
    with pytest.raises(ValueError, match="needs --bind-out"):
        KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=private_plan["plan"], host="epyc11", bind_out_plan_waiver="COORD x")


def test_no_bind_out_no_check(private_plan, monkeypatch):
    monkeypatch.setattr(KW, "_bind_out_checks", lambda *a, **k: pytest.fail("the checks are for an explicit --bind-out"))
    KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=private_plan["plan"], host="epyc11")


# ---- fail closed
@pytest.mark.parametrize("name", ["provenance_bind.json", "bind_tool.json"])
def test_a_missing_bind_file_fails_closed_naming_it(private_plan, monkeypatch, name):
    (Path(private_plan["bind"]) / name).unlink()
    monkeypatch.setattr(KW, "apply_bind_landing", lambda sp, bo, host=None, hub=None: {"bind_out": bo})
    with pytest.raises(ValueError) as e:
        make(private_plan)
    assert name in str(e.value) and "fail closed" in str(e.value)


@pytest.mark.parametrize("name", ["provenance_bind.json", "bind_tool.json"])
def test_an_unreadable_bind_file_fails_closed(private_plan, name):
    (Path(private_plan["bind"]) / name).write_text("{not json")
    with pytest.raises(ValueError, match="fail closed"):
        make(private_plan)


def test_the_waiver_never_waives_a_missing_file(private_plan, monkeypatch):
    (Path(private_plan["bind"]) / "bind_tool.json").unlink()
    monkeypatch.setattr(KW, "apply_bind_landing", lambda sp, bo, host=None, hub=None: {"bind_out": bo})
    with pytest.raises(ValueError, match="fail closed"):
        make(private_plan, bind_out_plan_waiver="COORD x")


def test_a_bind_only_on_the_gen_host_is_readable_there(tmp_path):
    calls = []
    run = lambda argv, **k: calls.append(argv) or type("R", (), {"returncode": 0})()
    assert KW._bind_file_readable(str(tmp_path / "nowhere"), "bind_tool.json", "epyc11", "intel2", run) is True
    assert calls and calls[0][0] == "ssh" and "test -r" in calls[0][-1]
    assert KW._bind_file_readable(str(tmp_path / "nowhere"), "bind_tool.json", "intel2", "intel2", run) is False     # the hub itself: nowhere else to look


# ---- the rt check: the real bind_tool_stamp comparison of two rt trees
def rt_tree(tmp_path, name, reset_tree="v1", extra_generator=None):
    """rt/<name> with the real checker and the reset / relay generator files (name = the rt sha, as tools_sha reads it)"""
    root = tmp_path / "rt" / name
    dp = root / "tools" / "die_plan"
    dp.mkdir(parents=True)
    shutil.copy(DIE_PLAN / "bind_tool_stamp.py", dp / "bind_tool_stamp.py")
    for g in ("reset_tree.py", "relay_branch.py", "relay_depth.py"):
        (dp / g).write_text(f"# {g}\n" + (reset_tree if g == "reset_tree.py" else "same") + "\n")
    return root


def stamp_bind(bind, rt):
    sys.path.insert(0, str(DIE_PLAN))
    import bind_tool_stamp as BTS
    BTS.stamp(str(bind), str(rt))


def spec_for(rt, bind, plan="/p.json"):
    return dict(tools_rt=str(rt), plan=plan, kit_rtl={"bind_out": str(bind)}, gen_host=None)


@pytest.fixture
def two_rts(tmp_path):
    bind = tmp_path / "bind"
    bind.mkdir()
    (bind / "provenance_bind.json").write_text(json.dumps({"provenance": {}}))
    a = rt_tree(tmp_path, "a" * 12)
    stamp_bind(bind, a)
    return tmp_path, bind, a


def test_the_same_rt_as_the_bind_stamp_is_accepted(two_rts, monkeypatch):
    tmp, bind, a = two_rts
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: None)
    KW._bind_out_checks(spec_for(a, bind), str(bind), item="t")


def test_another_rt_with_identical_bind_generators_is_accepted(two_rts, monkeypatch):
    tmp, bind, a = two_rts
    b = rt_tree(tmp, "b" * 12)                                  # other tools_sha, the same generator bytes
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: None)
    KW._bind_out_checks(spec_for(b, bind), str(bind), item="t")


def test_another_rt_with_a_differing_bind_generator_is_refused(two_rts, monkeypatch):
    tmp, bind, a = two_rts
    c = rt_tree(tmp, "c" * 12, reset_tree="v2")                 # reset_tree.py differs: the bound reset identity would change
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: None)
    with pytest.raises(ValueError) as e:
        KW._bind_out_checks(spec_for(c, bind), str(bind), item="t")
    assert "BIND-GEN-TOOLSKEW" in str(e.value) and "reset_tree.py" in str(e.value) and str(c) in str(e.value)


def test_the_plan_waiver_never_waives_the_rt_check(two_rts, monkeypatch):
    tmp, bind, a = two_rts
    c = rt_tree(tmp, "c" * 12, reset_tree="v2")
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: "BIND-PLAN-MISMATCH: x")
    sp = spec_for(c, bind)
    with pytest.raises(ValueError, match="BIND-GEN-TOOLSKEW"):
        KW._bind_out_checks(sp, str(bind), item="t", waiver="COORD x")
    assert sp["private"]["bind_out_plan_waiver"]["ref"] == "COORD x"         # the plan part was waived and recorded; the rt part still refused


def test_the_rt_check_runs_the_comparison_run_item_runs(two_rts, monkeypatch):
    """the argv is bind_tool_stamp.py check --bind-out B --tools RT [--plan P --type T]: the checker of the spec's own rt, with run-item's arguments"""
    tmp, bind, a = two_rts
    seen = []

    def run(argv, **k):
        seen.append(argv)
        return type("R", (), {"returncode": 0, "stdout": "BIND-GEN-TOOLSKEW ok", "stderr": ""})()
    assert KW._bind_rt_refusal(spec_for(a, bind, "/the/plan.json"), str(bind), "typeX", run) is None
    argv = seen[0]
    assert argv[-9:] == ["check", "--bind-out", str(bind), "--tools", str(a), "--plan", "/the/plan.json", "--type", "typeX"] and argv[2].endswith("tools/die_plan/bind_tool_stamp.py")


def test_no_declared_rt_or_no_checker_in_the_rt_is_nothing_to_compare(two_rts):
    tmp, bind, a = two_rts
    assert KW._bind_rt_refusal(dict(plan="/p", kit_rtl={}), str(bind), "t") is None
    bare = tmp / "rt" / ("d" * 12)
    bare.mkdir(parents=True)
    assert KW._bind_rt_refusal(spec_for(bare, bind), str(bind), "t") is None            # run-item: "skipped: no checker in this rt"


def test_a_checker_that_cannot_run_fails_closed(two_rts):
    tmp, bind, a = two_rts

    def boom(argv, **k):
        raise OSError("no python")
    assert "fail closed" in KW._bind_rt_refusal(spec_for(a, bind), str(bind), "t", boom)

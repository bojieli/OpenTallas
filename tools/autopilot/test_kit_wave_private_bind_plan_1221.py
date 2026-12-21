"""TOOLFIX-H 12-21 (S81-SVC-PLAN, CODEX-HANDOFF 2669): `kit_wave.py private-spec --plan P --bind-out B` refuses a bind made from another plan than P when the spec is made (it
used to be caught hours later by run-item's BIND-PLAN stage).  The refusal is run-item's own function (bind_plan_refusal) with the skips private-spec already has for the
KIT-TOPO-STALE check (--allow-bind-stale, reviewed station); a LOCAL bind with an unreadable provenance_bind.json is refused (fail closed); an rt skew is a WARNING only.
No waiver flag: run-item does not honour one, so it would only move the failure to later."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_wave as KW                       # noqa: E402
from test_flow_privspec_r1 import D, I, wave_cfg, _no_plan_probe     # noqa: E402,F401  (fixture of the private-spec tests)
from test_kit_wave_bindout_landing import private_plan, cfg_with_landing   # noqa: E402,F401  (fixture: a plan, its as-built and a strict bind of it)

OTHER = "33aebeb712b43bdd" + "0" * 48           # the plan of record the T7 bind-out was made on


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write_prov(pp, **prov):
    f = Path(pp["bind"]) / "provenance_bind.json"
    base = json.loads(f.read_text())["provenance"]
    f.write_text(json.dumps({"provenance": dict(base, **prov)}))


def sp_of(pp, **extra):
    return dict(plan=pp["plan"], src="", gen_host=None, hub="intel2", kit_rtl={"bind_out": pp["bind"]}, tools_sha="a" * 12, **extra)


# ---- the plan check: run-item's function
def test_a_bind_made_on_the_spec_plan_is_accepted(private_plan):
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"]) == ("", [])


def test_a_bind_made_on_another_plan_is_refused_naming_both_shas_and_the_bind(private_plan):
    write_prov(private_plan, plan_sha256=OTHER)
    why, _ = KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])
    assert "BIND-PLAN-MISMATCH" in why and OTHER[:12] in why and sha(private_plan["plan"])[:12] in why and private_plan["bind"] in why


def test_no_recorded_sha_is_accepted_as_at_run_item(private_plan):
    assert "plan_sha256" not in json.loads((Path(private_plan["bind"]) / "provenance_bind.json").read_text())["provenance"]
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])[0] == ""


def test_a_recorded_plan_path_that_is_another_file_is_refused(private_plan, tmp_path):
    other = tmp_path / "other_plan.json"
    other.write_text(json.dumps({"partition_types": {"x": {}}}))
    write_prov(private_plan, plan=str(other))
    why, _ = KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])
    assert "BIND-PLAN-MISMATCH" in why and sha(other)[:12] in why


def test_it_is_exactly_the_function_run_item_calls(private_plan, monkeypatch):
    seen = []
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: seen.append(sp) or "BIND-PLAN-MISMATCH: sentinel")
    sp = sp_of(private_plan)
    assert KW.bind_out_spec_check(sp, private_plan["bind"])[0] == "BIND-PLAN-MISMATCH: sentinel" and seen == [sp]


def test_a_bind_that_is_not_a_local_dir_is_left_to_run_items_function(tmp_path, monkeypatch):
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: "")
    assert KW.bind_out_spec_check(dict(plan="/p"), str(tmp_path / "only-on-the-gen-host")) == ("", [])           # no fail-closed, no gen-host call of ours


# ---- fail closed: the file the plan check reads, local dir only
@pytest.mark.parametrize("content", [None, "", "{}", "[]", "null", "0", "{not json", '{"provenance": {}}', '{"provenance": []}', '{"other": 1}'])
def test_an_unreadable_or_empty_provenance_file_is_refused(private_plan, content):
    f = Path(private_plan["bind"]) / "provenance_bind.json"
    f.unlink() if content is None else f.write_text(content)
    why, _ = KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])
    assert "provenance_bind.json" in why and "fail closed" in why


def test_a_missing_bind_tool_json_is_not_a_refusal(private_plan):
    """a bind written before the stamp: run-item's checker accepts it, so private-spec does too"""
    assert not (Path(private_plan["bind"]) / "bind_tool.json").exists()
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])[0] == ""


# ---- rt skew: a warning, never a refusal
def stamp(pp, tools_sha):
    (Path(pp["bind"]) / "bind_tool.json").write_text(json.dumps({"tools_sha": tools_sha, "generators": {}}))


def test_an_rt_skew_warns_naming_both_tools_shas_and_never_refuses(private_plan):
    stamp(private_plan, "b" * 40)
    why, warns = KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])
    assert why == "" and len(warns) == 1 and "b" * 12 in warns[0] and "a" * 12 in warns[0] and "not refused" in warns[0]


def test_the_same_rt_a_bind_pin_spec_or_no_rt_stay_quiet(private_plan):
    stamp(private_plan, "a" * 40)
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"]) == ("", [])
    stamp(private_plan, "b" * 40)
    assert KW.bind_out_spec_check(sp_of(private_plan, gen_pins={"x": 1}), private_plan["bind"])[1] == []         # BIND-PIN: the bind's generators by construction
    assert KW.bind_out_spec_check(dict(sp_of(private_plan), tools_sha=""), private_plan["bind"])[1] == []


def test_the_check_makes_no_gen_host_call_for_the_rt(private_plan):
    stamp(private_plan, "b" * 40)
    def no_run(*a, **k):
        raise AssertionError("no process, no ssh")
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"], no_run)[1]          # bind_plan_refusal reads a local provenance_bind.json: no run either


# ---- through the CLI (private_spec_cmd): the flags run-item's callers and the rt promotion smoke use
def cli(tmp_path, monkeypatch, *argv):
    cfg = tmp_path / "wave.json"
    cfg.write_text(json.dumps(wave_cfg()))
    monkeypatch.setattr(KW, "private_bind_stale", lambda sp, item, rpy: ("OK", ""))      # the KIT-TOPO-STALE check has its own tests; it runs before ours
    monkeypatch.setattr(KW, "OT_RUN", "/bin/true")                                      # `ot-run --status` of the host-headroom read: nothing to start
    out = tmp_path / "out"
    rc = KW.main(["private-spec", D, I, "--config", str(cfg), "--lane", "TF", "--out", str(out), "--host", "epyc11", "--rt-floor-exempt", "toolfix-h test fixture (no schema.py in the fake wave tree)", *argv])
    return rc, out / "spec.json"


def test_cli_refuses_a_bind_of_another_plan(private_plan, tmp_path, monkeypatch, capsys):
    write_prov(private_plan, plan_sha256=OTHER)
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 3 and not spec.exists() and "REFUSED" in err and OTHER[:12] in err and sha(private_plan["plan"])[:12] in err


def test_cli_writes_the_spec_for_a_matching_bind(private_plan, tmp_path, monkeypatch):
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    assert rc == 0 and json.loads(spec.read_text())["kit_rtl"]["bind_out"] == private_plan["bind"]


def test_cli_allow_bind_stale_skips_the_check_as_the_rt_promotion_smoke_needs(private_plan, tmp_path, monkeypatch):
    """ot-tools-sync spec_smoke: `private-spec DIE ITEM --config C --lane RT-SPEC-SMOKE --allow-bind-stale --out T --bind-out <wave bind>`: a wave bind that is of another plan,
    or has no provenance at all, must still write the spec (that is what the flag is for)"""
    write_prov(private_plan, plan_sha256=OTHER)
    rc, spec = cli(tmp_path, monkeypatch, "--allow-bind-stale", "--bind-out", private_plan["bind"])
    assert rc == 0 and spec.is_file()
    (Path(private_plan["bind"]) / "provenance_bind.json").unlink()
    rc, spec = cli(tmp_path / "again", monkeypatch, "--allow-bind-stale", "--bind-out", private_plan["bind"]) if (tmp_path / "again").mkdir() is None else (None, None)
    assert rc == 0 and spec.is_file()


def test_cli_the_smoke_command_shape_is_the_one_ot_tools_sync_runs(tmp_path):
    src = (HERE.parent / "fleet" / "ot-tools-sync").read_text()
    assert '"private-spec", SPEC_SMOKE_DIE, item, "--config", str(cfg_path),' in src and '"--lane", "RT-SPEC-SMOKE", "--allow-bind-stale", "--out", str(out)' in src
    assert '(["--bind-out", bind] if bind else [])' in src




# ---- the two autoloop callers: their argv shapes through the CLI (the spec builder replaced by a prebuilt spec: --tree needs a probed gen host)
def prebuilt(private_plan, monkeypatch):
    import copy
    real = KW.private_spec
    sp0 = real(cfg_with_landing(), D, I, "intel2", plan=private_plan["plan"], bind_out=private_plan["bind"], host="epyc11")
    monkeypatch.setattr(KW, "private_spec", lambda *a, **k: copy.deepcopy(sp0))


def run_argv(tmp_path, monkeypatch, argv):
    cfg = tmp_path / "wave.json"
    cfg.write_text(json.dumps(wave_cfg()))
    monkeypatch.setattr(KW, "private_bind_stale", lambda sp, item, rpy: ("OK", ""))
    monkeypatch.setattr(KW, "OT_RUN", "/bin/true")
    i = argv.index("private-spec")
    return KW.main(["private-spec", *argv[i + 1:i + 3], "--config", str(cfg), "--rt-floor-exempt", "toolfix-h fixture", *argv[i + 3:]])


def test_autoloop_adopt_argv_shape(private_plan, tmp_path, monkeypatch, capsys):
    """tools/autoloop/adopt.py rebuild_argv: private-spec DIE T --lane L --goal route --tree TREE --plan P --src-manifest seal --out O --bind-out B --host H (no --rt)"""
    sys.path.insert(0, str(HERE.parent / "autoloop"))
    import adopt
    prebuilt(private_plan, monkeypatch)
    argv = adopt.rebuild_argv("/rt/x", "qwen_kvsys", I, "/srv/tree", private_plan["plan"], str(tmp_path / "o"), bind_out=private_plan["bind"], host="epyc11")[0]
    assert "--allow-bind-stale" not in argv and "--rt" not in argv and "--bind-out" in argv
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    assert run_argv(tmp_path, monkeypatch, argv) == 0 and (tmp_path / "o" / "spec.json").is_file()
    write_prov(private_plan, plan_sha256=OTHER)
    assert run_argv(tmp_path, monkeypatch, argv) == 3 and "REFUSED" in capsys.readouterr().err


def test_autoloop_dieplan_rebuild_argv_shape(private_plan, tmp_path, monkeypatch):
    """tools/autoloop/adapters/dieplan_rebuild.py:235-238: private-spec DIE T --plan GATE_PLAN --tree W/gate/tree --bind-out W/gate/bind --host H --lane L --goal route --work W --out SD"""
    src = (HERE.parent / "autoloop" / "adapters" / "dieplan_rebuild.py").read_text()
    assert "'--plan', '@GATE_PLAN@', '--tree', work + '/gate/tree', '--bind-out', work + '/gate/bind', '--host', host," in src
    prebuilt(private_plan, monkeypatch)
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    out = tmp_path / "sd"
    argv = ["/usr/bin/python3", "-I", "/rt/x/tools/autopilot/kit_wave.py", "private-spec", "qwen_kvsys", I, "--plan", private_plan["plan"], "--tree", "/srv/w/gate/tree",
            "--bind-out", private_plan["bind"], "--host", "epyc11", "--lane", "AUTOLOOP", "--goal", "route", "--work", str(tmp_path / "w"), "--out", str(out)]
    assert run_argv(tmp_path, monkeypatch, argv) == 0 and (out / "spec.json").is_file()

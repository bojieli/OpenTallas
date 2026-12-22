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
    return dict(plan=pp["plan"], src="", gen_host=None, hub="intel2", kit_rtl={"bind_out": pp["bind"]}, tools_sha="a" * 40, **extra)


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


# ---- fail closed: the file the plan check reads, when it is there (local dir)
@pytest.mark.parametrize("content", ["", "{}", "[]", "null", "0", "{not json", '{"provenance": {}}', '{"provenance": []}', '{"other": 1}'])
def test_an_unreadable_or_empty_provenance_file_is_refused(private_plan, content):
    (Path(private_plan["bind"]) / "provenance_bind.json").write_text(content)
    why, _ = KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])
    assert "provenance_bind.json" in why and "fail closed" in why


def test_a_local_dir_without_the_provenance_file_is_left_to_run_items_function(private_plan, monkeypatch):
    """the hub can hold the bind path as a dir while the real bind is on the gen host: bind_plan_refusal probes it there, as run-item does"""
    (Path(private_plan["bind"]) / "provenance_bind.json").unlink()
    seen = []
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: seen.append(1) or "")
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"]) == ("", []) and seen == [1]
    monkeypatch.setattr(KW, "bind_plan_refusal", lambda sp, run=None: "BIND-PLAN-MISMATCH: on the gen host")
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])[0].startswith("BIND-PLAN-MISMATCH")


def test_a_missing_bind_tool_json_is_not_a_refusal(private_plan):
    """a bind written before the stamp: run-item's checker accepts it, so private-spec does too"""
    assert not (Path(private_plan["bind"]) / "bind_tool.json").exists()
    assert KW.bind_out_spec_check(sp_of(private_plan), private_plan["bind"])[0] == ""


# ---- rt skew: information only, never a refusal
def stamp(pp, tools_sha, generators=None):
    (Path(pp["bind"]) / "bind_tool.json").write_text(json.dumps({"tools_sha": tools_sha, "generators": generators or {}}))


@pytest.fixture
def rt_gens(monkeypatch):
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: {"reset_tree.py": "new", "relay_branch.py": "same"})


def test_an_rt_skew_with_differing_generators_is_information_naming_both_shas_and_the_files(private_plan, rt_gens):
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old", "relay_branch.py": "same"})
    why, warns = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])
    assert why == "" and len(warns) == 1 and "b" * 12 in warns[0] and "a" * 12 in warns[0] and "reset_tree.py" in warns[0] and "relay_branch" not in warns[0]
    assert "not refused" in warns[0] and "pass --rt" not in warns[0]


def test_other_tools_sha_with_identical_generators_says_nothing(private_plan, rt_gens):
    """run-item accepts it, so no advice here"""
    stamp(private_plan, "b" * 40, {"reset_tree.py": "new", "relay_branch.py": "same"})
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"]) == ("", [])


def test_a_kit_applied_generator_alone_says_nothing(private_plan, monkeypatch):
    """relay_bay.py is applied on the generated kit, never captured in the bind: bind_tool_stamp.check does not count it, nor do we"""
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: {"relay_bay.py": "new", "reset_tree.py": "same"})
    stamp(private_plan, "b" * 40, {"relay_bay.py": "old", "reset_tree.py": "same"})
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"]) == ("", [])


def test_the_same_tools_sha_or_a_bind_pin_spec_stays_quiet(private_plan, rt_gens):
    stamp(private_plan, "a" * 40, {"reset_tree.py": "old"})                                       # the checker's short cut: an equal, non-empty tools_sha
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"]) == ("", [])
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x", gen_pins={"x": 1}), private_plan["bind"])[1] == []     # BIND-PIN: the bind's generators by construction


def test_an_empty_tools_sha_on_either_side_does_not_short_cut_the_comparison(private_plan, rt_gens):
    """bind_tool_stamp.check skips the generator comparison only for an EQUAL non-empty tools_sha: an empty stamp sha (a lane tree that is no rt) or an empty spec sha with differing generators is refused there"""
    stamp(private_plan, "", {"reset_tree.py": "old"})
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])[1]
    assert len(w) == 1 and "tools ?," in w[0] and "reset_tree.py" in w[0]
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    w = KW.bind_out_spec_check(dict(sp_of(private_plan, tools_rt="/rt/x"), tools_sha=""), private_plan["bind"])[1]
    assert len(w) == 1 and "the spec rt is ?" in w[0] and "reset_tree.py" in w[0]


def test_no_rt_tree_to_hash_says_generators_not_compared(private_plan, monkeypatch):
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: {})
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    for sp in (sp_of(private_plan, tools_rt="/rt/not/here"), sp_of(private_plan)):
        w = KW.bind_out_spec_check(sp, private_plan["bind"])[1]
        assert len(w) == 1 and "generators not compared" in w[0] and "b" * 12 in w[0] and "a" * 12 in w[0]


@pytest.mark.parametrize("body", ["{not json", "[]", '"x"', '{"tools_sha": "b", "generators": ["x"]}'])
def test_a_malformed_stamp_says_generators_not_compared(private_plan, rt_gens, body):
    (Path(private_plan["bind"]) / "bind_tool.json").write_text(body)
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])
    assert w[0] == "" and len(w[1]) == 1 and "generators not compared" in w[1][0] and "malformed" in w[1][0]


# ---- a REAL rt tree on disk: the tree that is hashed is the spec's rt, and KIT_APPLIED is the checker's own
def real_rt(tmp_path, name, **files):
    d = tmp_path / "rt" / name / "tools" / "die_plan"
    d.mkdir(parents=True)
    for n in ("reset_tree.py", "relay_branch.py", "relay_bay.py"):
        (d / n).write_text(files.get(n, "same"))
    return str(tmp_path / "rt" / name)


def real_stamp(pp, rt, tools_sha):
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    import bind_tool_stamp as BTS
    (Path(pp["bind"]) / "bind_tool.json").write_text(json.dumps({"tools_sha": tools_sha, "generators": BTS.generator_hashes(Path(rt))}))


def test_a_real_rt_tree_names_the_generator_that_differs_in_the_spec_rt_and_not_another_tree(private_plan, tmp_path):
    bound_on = real_rt(tmp_path, "b" * 12)
    other_tree = real_rt(tmp_path, "c" * 12, **{"reset_tree.py": "changed"})            # a decoy: if THIS were hashed the note would name reset_tree.py
    spec_rt = real_rt(tmp_path, "a" * 12, **{"relay_branch.py": "changed"})
    real_stamp(private_plan, bound_on, "b" * 12)
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt=spec_rt), private_plan["bind"])[1]
    assert len(w) == 1 and "relay_branch.py" in w[0] and "reset_tree.py" not in w[0]
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt=other_tree), private_plan["bind"])[1]
    assert len(w) == 1 and "reset_tree.py" in w[0] and "relay_branch.py" not in w[0]


def test_a_real_rt_tree_differing_only_in_the_kit_applied_generator_says_nothing(private_plan, tmp_path):
    bound_on = real_rt(tmp_path, "b" * 12)
    spec_rt = real_rt(tmp_path, "a" * 12, **{"relay_bay.py": "kit time only"})
    real_stamp(private_plan, bound_on, "b" * 12)
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt=spec_rt), private_plan["bind"]) == ("", [])


def test_the_check_makes_no_gen_host_call_for_the_rt(private_plan, rt_gens):
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    def no_run(*a, **k):
        raise AssertionError("no process, no ssh")
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"], no_run)[1]      # bind_plan_refusal reads a local provenance_bind.json: no run either


# ---- through the CLI (private_spec_cmd): the flags run-item's callers and the rt promotion smoke use
def cli(tmp_path, monkeypatch, *argv, sub=""):
    """one private-spec run through the CLI; sub = a fresh directory below tmp_path for a second run in the same test"""
    tmp_path = tmp_path / sub if sub else tmp_path
    tmp_path.mkdir(parents=True, exist_ok=True)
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
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"], sub="plain")
    assert rc == 3 and not spec.exists()                                                       # control: without the flag this bind is refused
    rc, spec = cli(tmp_path, monkeypatch, "--allow-bind-stale", "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    assert rc == 0 and spec.is_file()
    (Path(private_plan["bind"]) / "provenance_bind.json").unlink()
    rc, spec = cli(tmp_path, monkeypatch, "--allow-bind-stale", "--bind-out", private_plan["bind"], sub="again")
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


# ---- the CLI around the check: warning output and exit, no --bind-out, the refusal text
def prebuilt_spec(private_plan, monkeypatch, **fields):
    import copy
    sp0 = KW.private_spec(cfg_with_landing(), D, I, "intel2", plan=private_plan["plan"], bind_out=private_plan["bind"], host="epyc11")
    sp0.update(fields)
    monkeypatch.setattr(KW, "private_spec", lambda *a, **k: copy.deepcopy(sp0))


def test_cli_prints_the_rt_information_and_still_writes_the_spec(private_plan, tmp_path, monkeypatch, capsys, rt_gens):
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    prebuilt_spec(private_plan, monkeypatch, tools_sha="a" * 40, tools_rt="/rt/x")
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 0 and spec.is_file()                                                           # information never changes the exit code
    assert "INFO rt skew" in err and "b" * 12 in err and "a" * 12 in err and "reset_tree.py" in err and f"private-spec: {D}/{I}: INFO rt skew" in err


def test_cli_without_bind_out_makes_no_bind_check(private_plan, tmp_path, monkeypatch):
    monkeypatch.setattr(KW, "bind_out_spec_check", lambda *a, **k: pytest.fail("the check is for an explicit --bind-out"))
    (Path(private_plan["bind"]) / "provenance_bind.json").write_text("{not json")                 # the wave bind of the config would be refused if it were checked
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"])
    assert rc == 0 and spec.is_file()


def test_cli_unreadable_provenance_refusal_has_no_plan_advice_but_a_mismatch_has(private_plan, tmp_path, monkeypatch, capsys):
    (Path(private_plan["bind"]) / "provenance_bind.json").write_text("{}")
    rc, _ = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 3 and "fail closed" in err and "--plan <the plan this bind was made from>" not in err
    (Path(private_plan["bind"]) / "provenance_bind.json").write_text(json.dumps({"provenance": {"plan_sha256": OTHER, "plan": private_plan["plan"]}}))
    rc, _ = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"], sub="b")
    assert rc == 3 and "--plan <the plan this bind was made from>" in capsys.readouterr().err


def test_the_tools_sha_short_cut_is_a_full_equality_not_a_prefix(private_plan, rt_gens):
    """bind_tool_stamp.check compares the whole sha: the same 12-hex prefix with another full sha and differing generators is still compared (and refused there)"""
    stamp(private_plan, "a" * 12 + "b" * 28, {"reset_tree.py": "old"})
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])[1]
    assert len(w) == 1 and "reset_tree.py" in w[0]


# ---- the note can never raise or change an exit code
def test_an_unreadable_generator_file_becomes_one_not_compared_line(private_plan, tmp_path):
    import os
    bound_on = real_rt(tmp_path, "b" * 12)
    spec_rt = real_rt(tmp_path, "a" * 12)
    real_stamp(private_plan, bound_on, "b" * 12)
    gen = Path(spec_rt) / "tools" / "die_plan" / "reset_tree.py"
    gen.chmod(0)
    try:
        if os.access(gen, os.R_OK):
            pytest.skip("this user reads mode 000 files")
        why, warns = KW.bind_out_spec_check(sp_of(private_plan, tools_rt=spec_rt), private_plan["bind"])
    finally:
        gen.chmod(0o644)
    assert why == "" and len(warns) == 1 and "generators not compared" in warns[0] and "PermissionError" in warns[0]


@pytest.mark.parametrize("raiser", ["rt_generator_hashes", "stamp_diff", "_bts"])
def test_whatever_raises_inside_the_note_is_one_not_compared_line_and_the_cli_is_unchanged(private_plan, tmp_path, monkeypatch, capsys, raiser, rt_gens):
    def boom(*a, **k):
        raise RuntimeError("boom")
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    prebuilt_spec(private_plan, monkeypatch, tools_sha="a" * 40, tools_rt="/rt/x")
    monkeypatch.setattr(KW, raiser, boom)
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 0 and spec.is_file()                                                          # exit code and spec as without the note
    assert err.count("INFO rt skew") == 1 and "generators not compared" in err and "RuntimeError" in err
    assert "Traceback" not in err


def test_a_raising_note_never_hides_the_plan_refusal(private_plan, monkeypatch):
    write_prov(private_plan, plan_sha256=OTHER)
    stamp(private_plan, "b" * 40, {"reset_tree.py": "old"})
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda rt: (_ for _ in ()).throw(RuntimeError("boom")))
    why, warns = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])
    assert "BIND-PLAN-MISMATCH" in why and len(warns) == 1


def test_both_tools_sha_empty_is_compared_not_short_cut(private_plan, rt_gens):
    """kills `bsha != rsha`: two empty shas are not 'equal and non-empty'"""
    stamp(private_plan, "", {"reset_tree.py": "old"})
    w = KW.bind_out_spec_check(dict(sp_of(private_plan, tools_rt="/rt/x"), tools_sha=""), private_plan["bind"])[1]
    assert len(w) == 1 and "tools ?, the spec rt is ?" in w[0] and "reset_tree.py" in w[0]


def test_generators_null_is_not_malformed_and_a_null_stamp_is_silent(private_plan, rt_gens):
    (Path(private_plan["bind"]) / "bind_tool.json").write_text(json.dumps({"tools_sha": "b" * 40, "generators": None}))
    w = KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])[1]
    assert len(w) == 1 and "malformed" not in w[0] and "reset_tree.py" in w[0]              # stamp_diff reads null as {}: every generator of the rt differs
    (Path(private_plan["bind"]) / "bind_tool.json").write_text("null")
    assert KW.bind_out_spec_check(sp_of(private_plan, tools_rt="/rt/x"), private_plan["bind"])[1] == []

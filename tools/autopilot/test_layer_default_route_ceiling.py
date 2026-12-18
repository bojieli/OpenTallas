"""LAYER-DEFAULT review 2 (12-17): a kit that sits below M9 (a cons row that asked M9 and whose conversion is still owed) may be generated, but is REFUSED where
the run would route: private_chain's routing goals (grt / route / finish) read config.mk + stack_ceiling.json on the kit host.  m9apply.py (the leaf recipe's
post-gen step) or stack13_postgen --cons-request lifts the cap; the override reason lets a deliberate low stack through.
    python3 -m pytest -q tools/autopilot/test_layer_default_route_ceiling.py"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW                                  # noqa: E402
from test_stack13_postgen import m8_kit, plan, rt, runner, step   # noqa: E402

REPO = Path(__file__).resolve().parents[2]


def kit(tmp_path, cfg, rec=None):
    k = tmp_path / "kit"
    k.mkdir(exist_ok=True)
    (k / "config.mk").write_text(cfg)
    if rec is not None:
        (k / "stack_ceiling.json").write_text(json.dumps(rec))
    return k


def check(k, low=""):
    p = subprocess.run(["bash", "-c", KW.stack13_ceiling_check_cmd(str(k), low)], capture_output=True, text=True)
    return p.returncode, p.stdout, KW.stack13_ceiling_verdict(p.returncode, p.stdout)


def test_no_receipt_is_not_judged_here(tmp_path):
    rc, out, why = check(kit(tmp_path, "export MAX_ROUTING_LAYER = M7\n"))
    assert rc == 3 and "effective signal ceiling M7" in why and "OT_ALLOW_LOW_STACK" in why, (rc, out)
    rc, out, why = check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n"))
    assert rc == 3 and "effective signal ceiling M7" in why                         # M9 on paper, M7 routing
    rc, out, why = check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\n"))
    assert rc == 0 and "no stack_ceiling.json: config.mk judged" in out and why == ""
    assert check(kit(tmp_path, "export MAX_ROUTING_LAYER = M7\n"), low="spec env reason")[0] == 0


def test_effective_ceiling_m9_routes(tmp_path):
    rc, out, why = check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M9\n", {"pending_m9apply": False}))
    assert rc == 0 and "OK" in out and why == ""


@pytest.mark.parametrize("cfg", ["export MAX_ROUTING_LAYER = M8\n", "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n",
                                 "override export MAX_ROUTING_LAYER = M7\n"])
def test_a_kit_below_m9_is_refused_at_route(tmp_path, cfg):
    rc, out, why = check(kit(tmp_path, cfg, {"pending_m9apply": False, "low_stack_reason": None}))
    assert rc == 3 and why.startswith("the kit would route with effective signal ceiling") and "OT_ALLOW_LOW_STACK" in why, (rc, out)


def test_a_pending_m9apply_kit_is_refused_and_names_the_conversion(tmp_path):
    rc, out, why = check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n", {"pending_m9apply": True}))
    assert rc == 3 and "pending_m9apply" in why and "m9apply.py" in why and "effective signal ceiling M7" in why


def test_the_documented_override_lets_a_low_kit_route(tmp_path):
    cfg = "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n"
    rc, out, why = check(kit(tmp_path, cfg, {"low_stack_reason": "cons re-kit of a congested row"}))
    assert rc == 0 and "OVERRIDE" in out and "cons re-kit" in out and why == ""
    k = kit(tmp_path, cfg, {"low_stack_reason": None})
    assert check(k)[0] == 3
    rc, out, why = check(k, low="spec env reason")                                  # the spec's own OT_ALLOW_LOW_STACK + reason at route time
    assert rc == 0 and "spec env reason" in out


def test_unreadable_inputs_and_no_answer_refuse(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\n")
    (k / "stack_ceiling.json").write_text("{not json")
    assert check(k)[0] == 3 and "unreadable" in check(k)[1]
    assert check(tmp_path / "gone")[0] == 3
    assert KW.stack13_ceiling_verdict(255, "ssh: connect timed out") .startswith("the routing ceiling of the kit could not be read")
    assert KW.stack13_ceiling_verdict(0, "") != ""


def test_m9apply_on_a_stack13_cons_kit_turns_a_refused_kit_into_a_routable_one(tmp_path):
    """the leaf recipe end to end: refused before m9apply, OK after (the real m9apply.py, the real check)"""
    sys.path.insert(0, str(REPO / "tools" / "die_plan"))
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n", {"pending_m9apply": True, "effective_signal_max": "M7"})
    (k / "stack13_kit.json").write_text("{}")
    assert check(k)[0] == 3
    subprocess.run([sys.executable, "-I", str(REPO / "tools" / "die_plan" / "m9apply.py"), str(k)], check=True, capture_output=True)
    rc, out, why = check(k)
    assert rc == 0 and "OK" in out, out
    assert json.loads((k / "stack_ceiling.json").read_text())["pending_m9apply"] is False


class FakeRun:
    def __init__(self, k, probe):
        self.k, self.probe, self.calls = k, probe, []

    def __call__(self, name, argv, **kw):
        cmd = argv[-1] if isinstance(argv, (list, tuple)) else str(argv)
        self.calls.append(name)
        if name == "chain_probe":
            return 0, "AP_JSON " + json.dumps(self.probe)
        if name == "stack13_ceiling":
            p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
            return p.returncode, p.stdout + p.stderr
        raise _Stop(name)


class _Stop(Exception):
    pass


@pytest.mark.parametrize("goal,refused,env", [("route", True, {}), ("grt", True, {}), ("finish", True, {}), ("cts", False, {}),
                                              ("route", False, {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "spec override"}),
                                              ("route", True, {"OT_ALLOW_LOW_STACK_REASON": "no flag"})])
def test_private_chain_refuses_a_routing_goal_on_a_low_kit(tmp_path, goal, refused, env):
    """KW.private_chain itself: the routing goals read the ceiling and fail the stage, cts does not"""
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n", {"pending_m9apply": True})
    probe = {"exists": True, "config": True, "runner": "run_kit.sh", "routed": [], "signoff_dirs": [], "fail_marks": [], "signoff_goals": []}
    run = FakeRun(k, probe)
    failed = []

    def fail(stage, txt, evidence=""):
        failed.append((stage, txt))
        return 1

    sp = {"hub": "intel2", "work": str(tmp_path / "work"), "gen_env": env, "private": True}
    res = {"kit": f"intel1:{k}"}
    try:
        KW.private_chain(sp, res, tmp_path, goal, run, fail, set())
    except Exception:
        pass                                                                          # the chain went on past the gate (the fake probe is thin): not refused
    refused_here = bool(failed) and failed[-1][0] == "stack13_ceiling"
    assert refused_here == refused, (failed, run.calls)
    if refused:
        assert "pending_m9apply" in failed[-1][1] and "LAYER-DEFAULT" in failed[-1][1]


def test_postgen_is_told_the_cons_request_and_old_rt_drops_it(tmp_path):
    cmd = KW.stack13_postgen_cmd("/rt", "/k", "/p.json", "t", "M9", default_stack=True, cons_request="M9")
    assert "--cons-request M9" in cmd and cmd.count("--cons-request") == 1
    assert "--cons-request" not in cmd.split("else ", 1)[1]                       # the old-rt form has none of the new flags
    assert "--cons-request" not in KW.stack13_postgen_cmd("/rt", "/k", "/p.json", "t", "M9")


def test_the_postgen_step_passes_the_cons_request_from_the_spec_env(tmp_path):
    calls = []
    sp = {"gen_env": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9", "OT_GEN_M8_GRANT": "1"}}
    k = m8_kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M7\n")
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path), calls, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED"), line
    assert "--cons-request M9" in calls[0]
    assert "export OT_CONS_SIGNAL_MAX = M9" in (k / "config.mk").read_text()                # lifted by the tool
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["effective_signal_max"] == "M9" and rec["pending_m9apply"] is False and rec["cons_kit"] is True
    assert check(k)[0] == 0


def _compat(k, mx="M9", req="", low=""):
    return subprocess.run(["python3", "-I", "-c", KW.STACK13_COMPAT_PY, str(k), mx, req, low], capture_output=True, text=True)


def test_the_old_rt_fallback_lifts_the_cons_cap_and_writes_the_receipt(tmp_path):
    """round 3: the fallback raised MAX_ROUTING_LAYER but left OT_CONS_SIGNAL_MAX at M7 with no receipt"""
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n")
    (k / "cons_kit.json").write_text(json.dumps({"signal_max_layer": {"signal_max": "M7"}}))
    assert check(k)[0] == 3
    p = _compat(k, req="M9")
    assert p.returncode == 0 and "OT_CONS_SIGNAL_MAX M7 -> M9" in p.stdout, p
    assert "export OT_CONS_SIGNAL_MAX = M9" in (k / "config.mk").read_text()
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["effective_signal_max"] == "M9" and rec["pending_m9apply"] is False and rec["cons_kit"] is True and rec["stack13"] is True
    assert json.loads((k / "cons_kit.json").read_text())["signal_max_layer"]["signal_max"] == "M9"
    assert check(k)[0] == 0


def test_the_old_rt_fallback_for_a_non_cons_kit_writes_the_receipt_only(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\n")
    before = (k / "config.mk").read_bytes()
    assert _compat(k, low="owner reason").returncode == 0
    assert (k / "config.mk").read_bytes() == before
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["effective_signal_max"] == "M9" and rec["cons_kit"] is False and rec["low_stack_reason"] == "owner reason"


def test_the_old_rt_fallback_keeps_a_deliberately_low_cons_cap_and_says_so(tmp_path):
    """the row asked M6 (no M9 request): the cap is not lifted; the receipt carries the reason it was allowed"""
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M6\n")
    assert _compat(k, req="M6", low="owner accepted M6").returncode == 0
    assert "OT_CONS_SIGNAL_MAX = M6" in (k / "config.mk").read_text()
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["effective_signal_max"] == "M6" and rec["low_stack_reason"] == "owner accepted M6"
    assert check(k)[0] == 0                                                         # allowed through the receipt's reason


def test_the_fallback_postgen_command_runs_the_compat_step_after_an_old_tool(tmp_path):
    """end to end on the real 12-16 tool: the wave command patches the kit, lifts the cons cap and leaves a receipt that lets it route"""
    r = rt(tmp_path)
    dp = r / "tools" / "die_plan"
    for n in ("stack13.py", "stack13_postgen.py"):
        (dp / n).write_text(subprocess.run(["git", "-C", str(REPO), "show", f"54470e3aba9:tools/die_plan/{n}"], capture_output=True, text=True, check=True).stdout)
    sp = {"gen_env": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9", "OT_GEN_M8_GRANT": "1"}}
    k = m8_kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M7\n")
    ok, line = step(sp, k, plan(tmp_path), r, [], run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED"), line
    cfg = (k / "config.mk").read_text()
    assert "export MAX_ROUTING_LAYER = M9" in cfg and "export OT_CONS_SIGNAL_MAX = M9" in cfg
    assert json.loads((k / "stack_ceiling.json").read_text())["effective_signal_max"] == "M9"
    assert check(k)[0] == 0


def test_a_failing_compat_step_fails_the_fallback(tmp_path):
    """an old tool that exits 0 but a kit the compat step cannot read: the command fails closed (never a kit that is M9 on paper)"""
    root = tmp_path / "rt"
    (root / "tools" / "die_plan").mkdir(parents=True)
    (root / "tools" / "die_plan" / "stack13_postgen.py").write_text(
        "import sys\nif '--help' in sys.argv:\n    print('usage: no new flags')\nelse:\n    print('STACK13_POSTGEN PATCHED k: fixture')\n")
    kitdir = tmp_path / "nokit"
    kitdir.mkdir()                                                                  # no config.mk
    cmd = KW.stack13_postgen_cmd(str(root), str(kitdir), "/p.json", "t", "M9", default_stack=True)
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert p.returncode == 3 and "could not lift the cons cap" in p.stdout and not KW.stack13_postgen_verdict(p.returncode, p.stdout)[0], p
    (kitdir / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n")
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert p.returncode == 0 and KW.stack13_postgen_verdict(p.returncode, p.stdout)[0], p
    assert (kitdir / "stack_ceiling.json").is_file()


def test_a_postgen_cons_kit_that_asked_a_low_cap_is_refused(tmp_path):
    sp = {"gen_env": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M6"}}
    k = m8_kit(tmp_path)
    ok, line = step(sp, k, plan(tmp_path), rt(tmp_path), [], run_sh=runner(tmp_path))
    assert not ok and "OT_CONS_KIT" in line and "OT_ALLOW_LOW_STACK" in line, line

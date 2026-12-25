"""RESETID 12-21 (COORD, PR #611 round 2; S81 t9 D3): the D3 failure was `kit_wave private-spec --plan X --bind-out Y` given a plan and an OLDER bind (771 relays captured, 764 solved on the
plan; first changed relay u_rrl_580).  row_gate makes its own bind from the plan, so the RESETID class there never sees that pair; private-spec is where a plan meets a bind that was not made
from it.  bind_resetid_refusal runs the gate's own check (plan_gate_pre.check_resetid -> gen_phys.bound_reset_identity) on a LOCAL bind dir with bind_report.json and refuses a mismatch."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import kit_wave as KW                       # noqa: E402
import bound_reset_contract as BRC          # noqa: E402
import plan_gate_pre as G                   # noqa: E402
from test_flow_privspec_r1 import D, I, wave_cfg, _no_plan_probe     # noqa: E402,F401
from test_kit_wave_bindout_landing import private_plan, cfg_with_landing   # noqa: E402,F401
from test_kit_wave_private_bind_plan_1221 import cli, write_prov, sha, sp_of as _sp_of      # noqa: E402,F401

TN = I


def sp_of(pp, **extra):
    """the spec of ONE type item (private-spec scopes the check to it)"""
    return _sp_of(pp, item=TN, kind="type", **extra)


def relay(name, kind, xy):
    return {"name": name, "kind": kind, "tap": 54, "depth": 4, "xy": xy}


CAPTURED = {"type": TN, "entry": "sync", "sync_stages": 2, "depth": 4, "n_pad": 3, "n_tree": 9,
            "relays": [relay("u_rrl_579", "tap", [1.0, 2.0]), relay("u_rrl_580", "tap", [490.976, 307.68]), relay("u_rrl_581", "tap", [3.0, 4.0])]}
SOLVED = copy.deepcopy(CAPTURED)                                      # the D3 shape: ONE relay changed
SOLVED["relays"][1] = relay("u_rrl_580", "pad", [490.976, 307.68])
SOLVED["n_pad"], SOLVED["n_tree"] = 4, 8


def with_bind_report(pp, plan_tree):
    """the bind dir gets bind_report.json + the RTL, and the plan a published tree that differs from the captured one (so the generator would solve)"""
    out = Path(pp["bind"])
    (out / "rtl").mkdir(exist_ok=True)
    (out / "bind_report.json").write_text(json.dumps({"types": {TN: {"module": "w_t"}}}))
    (out / "rtl" / "w_t.sv").write_text("module w_t; endmodule\n")
    Path(pp["plan"]).write_text(json.dumps({"partition_types": {TN: {"clock": {"landing_contract": {"collector_tree": plan_tree}}}}}))


def real_check(captured, solved, monkeypatch):
    """plan_gate_pre.check_resetid itself, with the captured-tree read and the solve stubbed (the solve needs a whole plan)"""
    monkeypatch.setattr(BRC, "source", lambda bfile, tn, out, repo: {"tree": copy.deepcopy(CAPTURED), "reach_cap_um": None})
    return lambda tree, plan, elab, only_types=None: G.check_resetid(tree, plan, elab, only_types=only_types, solve_fn=lambda tn, src: (copy.deepcopy(captured), copy.deepcopy(solved), None))


def test_the_d3_shape_one_changed_relay_is_refused_naming_it(private_plan, monkeypatch):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    why, _ = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], real_check(CAPTURED, SOLVED, monkeypatch))
    assert why.startswith("RESETID: ") and TN in why and "u_rrl_580" in why and "captured 3 relays" in why and "solved 3 relays" in why


def test_an_identical_solve_is_accepted(private_plan, monkeypatch):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    assert KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], real_check(CAPTURED, CAPTURED, monkeypatch))[0] == ""


def test_a_solve_that_could_not_run_is_a_warning_never_a_refusal(private_plan):
    with_bind_report(private_plan, CAPTURED)
    why, warns = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], lambda t, p, e, only_types=None: [f"FAIL RESETID-UNCHECKED {TN}: reset identity not solved (X)", "WARN RESETID bind OUT has errors"])
    assert why == "" and len(warns) == 2


def test_more_than_one_failing_type_is_counted_in_the_refusal(private_plan):
    with_bind_report(private_plan, CAPTURED)
    why, _ = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], lambda t, p, e, only_types=None: ["FAIL RESETID a: x", "FAIL RESETID b: y", "LIST RESETID n"])
    assert why.startswith("RESETID: a: x") and "+1 more" in why


def test_the_check_gets_the_spec_tree_the_plan_and_the_bind_dir(private_plan):
    with_bind_report(private_plan, CAPTURED)
    seen = []
    KW.bind_resetid_refusal(dict(sp_of(private_plan), src="/the/tree"), private_plan["bind"], lambda t, p, e, only_types=None: seen.append((t, p, e)) or [])
    assert seen == [("/the/tree", private_plan["plan"], private_plan["bind"])]


def test_a_relative_plan_is_read_from_the_spec_tree(tmp_path, private_plan):
    with_bind_report(private_plan, CAPTURED)
    seen = []
    KW.bind_resetid_refusal(dict(sp_of(private_plan), plan="p/plan.json", src=str(tmp_path)), private_plan["bind"], lambda t, p, e, only_types=None: seen.append(p) or [])
    assert seen == [str(tmp_path / "p" / "plan.json")]


def test_a_bind_that_is_not_a_local_dir_with_a_report_says_not_checked(private_plan, tmp_path):
    for b in (str(tmp_path / "only-on-the-gen-host"), private_plan["bind"]):          # not a dir / a dir without bind_report.json
        why, warns = KW.bind_resetid_refusal(sp_of(private_plan), b, lambda t, p, e, only_types=None: pytest.fail("must not run"))
        assert why == "" and len(warns) == 1 and warns[0].startswith("WARN RESETID not checked")


def test_a_checker_fault_is_a_warning_the_generator_still_decides(private_plan):
    with_bind = Path(private_plan["bind"])
    (with_bind / "bind_report.json").write_text("{}")

    def boom(t, p, e, only_types=None):
        raise ValueError("plan unreadable")
    why, warns = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], boom)
    assert why == "" and warns and "ValueError" in warns[0]


# ---- through the CLI: the real private-spec, no spec written on a mismatch
def test_cli_refuses_the_d3_pair_and_writes_no_spec(private_plan, tmp_path, monkeypatch, capsys):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))                       # the bind PASSES the plan-sha check: only the reset tree differs
    monkeypatch.setattr(KW, "RESETID_CHECK", real_check(CAPTURED, SOLVED, monkeypatch))
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 3 and not spec.exists() and "REFUSED" in err and "u_rrl_580" in err and "--plan <the plan this bind was made from>" in err


def test_cli_writes_the_spec_when_the_trees_agree(private_plan, tmp_path, monkeypatch):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    monkeypatch.setattr(KW, "RESETID_CHECK", real_check(CAPTURED, CAPTURED, monkeypatch))
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    assert rc == 0 and spec.is_file()


def test_cli_allow_bind_stale_skips_the_check_as_for_the_plan_check(private_plan, tmp_path, monkeypatch):
    with_bind_report(private_plan, CAPTURED)
    monkeypatch.setattr(KW, "RESETID_CHECK", lambda t, p, e, only_types=None: ["FAIL RESETID x: stub"])
    rc, spec = cli(tmp_path, monkeypatch, "--allow-bind-stale", "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    assert rc == 0 and spec.is_file()
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"], sub="plain")
    assert rc == 3 and not spec.exists()                                                 # control: without the flag the same stub refuses


def test_cli_the_plan_sha_refusal_comes_first_and_the_resetid_check_does_not_run(private_plan, tmp_path, monkeypatch):
    with_bind_report(private_plan, CAPTURED)                                              # a real bind report: the check COULD run and fail the test
    write_prov(private_plan, plan_sha256="33aebeb712b43bdd" + "0" * 48)
    monkeypatch.setattr(KW, "RESETID_CHECK", lambda t, p, e, only_types=None: pytest.fail("the plan-sha refusal returns first"))
    rc, _ = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    assert rc == 3


# ---- round 3 (REVIEW-611-619-620-R3): scope, solve errors, production loader, pinned warnings
def test_the_check_is_scoped_to_the_specs_own_type(private_plan):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    seen = []
    KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], lambda t, p, e, only_types=None: seen.append(only_types) or [])
    assert seen == [{TN}]                                                              # one item = one type, not the 229 of the die


def test_a_spec_whose_item_is_not_a_type_is_not_checked(private_plan):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    for sp in (dict(sp_of(private_plan), kind="tile"), dict(sp_of(private_plan), item="")):
        why, warns = KW.bind_resetid_refusal(sp, private_plan["bind"], lambda *a, **k: pytest.fail("must not run"))
        assert why == "" and len(warns) == 1 and "not a type" in warns[0]


def test_a_solve_error_finding_is_a_warning_in_private_spec_and_a_fail_in_the_gate(private_plan):
    err = f"FAIL RESETID {TN}: the captured bound reset tree is not the tree solved on this plan (solve error ResetError: cannot uniquely resolve hard-core pin table)"
    why, warns = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], lambda t, p, e, only_types=None: [err]) if (with_bind_report(private_plan, CAPTURED) or True) else None
    assert why == "" and len(warns) == 1 and warns[0].startswith("WARN RESETID not checked: ") and "cannot uniquely resolve" in warns[0]
    both = KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"], lambda t, p, e, only_types=None: [err, f"FAIL RESETID {TN}: ... changed ['relays']"])
    assert both[0].startswith("RESETID: ") and "changed" in both[0] and len(both[1]) == 1       # a real mismatch beside it still refuses


def test_the_production_loader_runs_the_real_check_and_a_non_local_tree_warns_not_refuses(private_plan, monkeypatch):
    """no injected checker: the module is loaded from tools/die_plan and run.  The spec tree is not a local dir and the plan is a bare fixture: the solve cannot run, so
    private-spec says 'not checked' (warnings only), it never refuses a valid pair"""
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    monkeypatch.setattr(BRC, "source", lambda bfile, tn, out, repo: {"tree": copy.deepcopy(CAPTURED), "reach_cap_um": None})
    assert KW.RESETID_CHECK is None
    why, warns = KW.bind_resetid_refusal(dict(sp_of(private_plan), src="/not/a/local/tree"), private_plan["bind"])
    assert why == "" and warns and all(w.startswith("WARN RESETID") or w.startswith("FAIL RESETID-UNCHECKED") for w in warns), (why, warns)
    assert any("not checked" in w or "UNCHECKED" in w for w in warns)


def test_the_production_loader_scopes_and_returns_clean_for_a_type_the_bind_holds_no_rtl_for(private_plan):
    with_bind_report(private_plan, dict(CAPTURED, depth=5))
    (Path(private_plan["bind"]) / "rtl" / "w_t.sv").unlink()
    assert KW.bind_resetid_refusal(sp_of(private_plan), private_plan["bind"]) == ("", [])        # the real module loaded and ran: no RTL = nothing to compare, no warning


def test_cli_prints_the_not_checked_warning(private_plan, tmp_path, monkeypatch, capsys):
    with_bind_report(private_plan, CAPTURED)
    write_prov(private_plan, plan_sha256=sha(private_plan["plan"]))
    monkeypatch.setattr(KW, "RESETID_CHECK", lambda t, p, e, only_types=None: [f"FAIL RESETID {TN}: x (solve error boom)", "WARN RESETID bind OUT has errors"])
    rc, spec = cli(tmp_path, monkeypatch, "--plan", private_plan["plan"], "--bind-out", private_plan["bind"])
    err = capsys.readouterr().err
    assert rc == 0 and spec.is_file()
    assert f"private-spec: {D}/{I}: WARN RESETID bind OUT has errors" in err and f"private-spec: {D}/{I}: WARN RESETID not checked: {TN}: x (solve error boom)" in err

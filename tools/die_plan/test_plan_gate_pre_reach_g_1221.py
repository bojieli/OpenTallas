"""MUTATION-CHECK-1221 follow-up (PR G): #414 reader-hop gate in plan_gate_pre: the implicit-base failure and the --types scope reach the gate."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402


def fixture(distance):
    return {"rev": 0, "clock": {"landing_reader_start": {"branches": {"branch": {"stages": [{"xy_um": [0, 0]}, {"xy_um": [200, distance - 200]}]}}}}}


def run(tmp_path, monkeypatch, types, *extra, remap_env=None):
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    monkeypatch.delenv("OT_PLAN_REMAP_BASE", raising=False)
    if remap_env is not None:
        monkeypatch.setenv("OT_PLAN_REMAP_BASE", remap_env)
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {n: fixture(d) for n, d in types.items()}}))
    args = ["check", "--tree", str(tmp_path), "--plan", str(plan), "--tier", "block"]
    for c in G.CLASSES:
        args.extend(["--skip", c])
    return G.main(args + list(extra))


def test_a_failing_implicit_base_resolution_is_unchecked_fail_not_a_clean_pass(tmp_path, monkeypatch, capsys):
    """no --remap-base / --baseline-plan / env: remap_base answers FAIL (receipt chain root missing).  Without the raise the plan would be judged on its own, here clean (405 um)"""
    monkeypatch.setattr(G, "remap_base", lambda *a, **k: (None, "FAIL REMAP-BASE-CHAIN plan: root missing"))
    rc = run(tmp_path, monkeypatch, {"a": 405})
    log = capsys.readouterr().out
    assert "FAIL ADV-C2-REACH-UNCHECKED ValueError: FAIL REMAP-BASE-CHAIN" in log and rc == 1, log


def test_an_implicit_base_that_resolves_nothing_judges_the_plan_alone(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(G, "remap_base", lambda *a, **k: (None, "no base (pass --remap-base)"))
    assert run(tmp_path, monkeypatch, {"a": 405}) == 0
    assert "UNCHECKED" not in capsys.readouterr().out


def test_the_types_scope_reaches_the_reader_gate(tmp_path, monkeypatch, capsys):
    """two new types, only `a` in scope: the gate checks one type (the unscoped gate says 2)"""
    monkeypatch.setattr(G, "remap_base", lambda *a, **k: (None, "no base (pass --remap-base)"))
    assert run(tmp_path, monkeypatch, {"a": 405, "b": 405}, "--types", "a") == 0
    assert "ADV-C2-REACH checked 1 changed types" in capsys.readouterr().out
    assert run(tmp_path, monkeypatch, {"a": 405, "b": 405}) == 0
    assert "ADV-C2-REACH checked 2 changed types" in capsys.readouterr().out


def test_an_unreadable_remap_base_in_the_environment_is_unchecked_fail_not_a_pass(tmp_path, monkeypatch, capsys):
    """$OT_PLAN_REMAP_BASE names a missing path: the or-chain hands it to the reader gate, which fails closed.  Without it in the chain, remap_base skips a non-file
    candidate and the clean 405 um plan would be judged alone: rc 0 (review of PR G: this is NOT an equivalent mutant)"""
    rc = run(tmp_path, monkeypatch, {"a": 405}, remap_env=str(tmp_path / "no-such-base.json"))
    log = capsys.readouterr().out
    assert "FAIL ADV-C2-REACH-UNCHECKED" in log and rc == 1, log
    assert run(tmp_path, monkeypatch, {"a": 405}) == 0                              # control: no variable, nothing to compare with, clean

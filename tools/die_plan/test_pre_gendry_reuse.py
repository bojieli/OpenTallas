"""GENDRY-REUSE: a dry generator step becomes a cached action (opt-in); only the cache wrapper changes, never the command or its verdict."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as P  # noqa: E402


def _run(tmp_path, env, runner):
    types = {"a": {"x": 1}, "b": {"x": 2}}
    plan, base = tmp_path / "plan.json", tmp_path / "base.json"
    plan.write_text(json.dumps({"partition_types": types}))
    base.write_text(json.dumps({"partition_types": {}}))
    env = dict({"OT_PRE_KIT_RTL_MODE": "plan", "OT_PRE_GENDRY_J": "1"}, **env)
    return P.check_gendry(str(tmp_path), str(plan), str(base), env=env, runner=runner)


def test_off_runs_the_plain_generator(tmp_path):
    seen = []
    out = _run(tmp_path, {}, lambda cmd, cwd, t: seen.append(cmd) or (0, ""))
    assert len(seen) == 2 and all("gen.py" in " ".join(map(str, c)) and "ot_action.py" not in " ".join(map(str, c)) for c in seen)
    assert not [x for x in out if "GENDRY-REUSE" in x]


def test_on_wraps_the_same_command_and_counts_replays(tmp_path):
    seen = []

    def runner(cmd, cwd, t):
        c = [str(x) for x in cmd]
        seen.append(c)
        w = Path(c[c.index("--work") + 1])
        (w / ".ot-action").mkdir(parents=True, exist_ok=True)
        name = c[c.index("--types") + 1]
        (w / ".ot-action/pre_gendry_gen.json").write_text(json.dumps({"event": "hit" if name == "a" else "stored"}))
        return 0, ""
    out = _run(tmp_path, {"OT_PRE_GENDRY_REUSE": "1"}, runner)
    for c in seen:
        i = c.index("--")
        assert "ot_action.py" in c[3] and "gen.py" in " ".join(c[i + 1:]) and f"T={tmp_path}" in c[:i]
    assert "WARN GENDRY-REUSE 1 generator step(s) replayed from an unchanged passing run, 1 run now" in out


def test_a_failed_step_still_fails_and_a_broken_wrapper_runs_the_plain_command(tmp_path):
    def judged(cmd, cwd, t):
        c = [str(x) for x in cmd]
        w = Path(c[c.index("--work") + 1])
        (w / ".ot-action").mkdir(parents=True, exist_ok=True)
        (w / ".ot-action/pre_gendry_gen.json").write_text(json.dumps({"event": "failed"}))
        return 1, "ERROR bad type"
    out = _run(tmp_path, {"OT_PRE_GENDRY_REUSE": "1"}, judged)
    assert len([x for x in out if x.startswith("FAIL GENDRY ")]) == 2
    plain = []

    def broken(cmd, cwd, t):
        if "ot_action.py" in str(cmd[3]):
            return 2, "ot_action: usage"
        plain.append(cmd)
        return 0, ""
    out = _run(tmp_path, {"OT_PRE_GENDRY_REUSE": "1"}, broken)
    assert len(plain) == 2 and not [x for x in out if x.startswith("FAIL")]

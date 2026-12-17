"""LAYER-DEFAULT 12-17 (round 4): the generated run_kit.sh carries the ceiling guard itself, so a run OUTSIDE ot-run is judged too.  The block is executed as the kit's
runner would run it (GOAL=${2:-route}, case-insensitive goal, env + receipt overrides), and the real generated runner is shown to carry it before any physical step.
    python3 -m pytest -q tools/die_plan/test_run_kit_ceiling_guard.py"""
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

import gen_phys

HERE = Path(__file__).resolve().parent
RUNNER = gen_phys.RUN_KIT
START = 'case "$(printf %s "$GOAL" | tr \'A-Z\' \'a-z\')" in synth|floorplan|place|geom|cts) ;; *)'
BLOCK = RUNNER[RUNNER.index(START):RUNNER.index("# KWRS-END", RUNNER.index(START)) + len("# KWRS-END")]
REASON = "owner-accepted: fixture"


def guard(tmp_path, cfg, goal_arg=None, rec=None, env=None):
    k = tmp_path / "kit"
    k.mkdir(exist_ok=True)
    if cfg is not None:
        (k / "config.mk").write_text(cfg)
    if rec is not None:
        (k / "stack_ceiling.json").write_text(json.dumps(rec))
    script = tmp_path / "g.sh"
    # the runner's own first line semantics: GOAL=${2:-route}
    script.write_text('K=$1; GOAL=${2:-route}\n' + BLOCK + '\necho PASSED-GUARD\n')
    e = {k_: v for k_, v in os.environ.items() if not k_.startswith("OT_ALLOW_LOW")}
    e.update(env or {})
    args = ["bash", str(script), str(k)] + ([goal_arg] if goal_arg is not None else [])
    return subprocess.run(args, capture_output=True, text=True, env=e)


M8, M9 = "export MAX_ROUTING_LAYER = M8\n", "export MAX_ROUTING_LAYER = M9\n"


def test_the_guard_is_in_the_generated_runner_before_any_physical_step():
    i = RUNNER.index(START)
    assert RUNNER.index('K=$(cd "$1" && pwd); GOAL=${2:-route}') < i < RUNNER.index("seal_gate.py") < RUNNER.index("kit_resume.py")
    assert "# KWRS-BEGIN" in RUNNER[i - 400:i + 400] and "exit 17" in BLOCK and "LSG_EOF" in BLOCK
    assert "OT_LOW_STACK_GUARD" not in RUNNER                                             # no opt-out switch


@pytest.mark.parametrize("goal", [None, "route", "Route", "ROUTE", "grt", "finish", "FINISH", "anything", "do-route", ""])
def test_an_m8_kit_is_stopped_for_every_routing_goal(tmp_path, goal):
    p = guard(tmp_path, M8, goal)
    assert p.returncode == 17 and "PASSED-GUARD" not in p.stdout and "CEILING-GUARD" in p.stderr, (goal, p.stdout, p.stderr)


@pytest.mark.parametrize("goal", ["place", "Place", "PLACE", "cts", "geom", "synth", "floorplan"])
def test_place_class_goals_pass(tmp_path, goal):
    p = guard(tmp_path, M8, goal)
    assert p.returncode == 0 and "PASSED-GUARD" in p.stdout, p.stderr


@pytest.mark.parametrize("cfg", [M9, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M9\n", "override export MAX_ROUTING_LAYER = M11\n"])
def test_an_m9_kit_passes(tmp_path, cfg):
    assert "PASSED-GUARD" in guard(tmp_path, cfg).stdout


@pytest.mark.parametrize("cfg", ["export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n", "export DIE_AREA = 0 0 1 1\n", "export MAX_ROUTING_LAYER = M5\n"])
def test_a_cons_cap_or_an_unset_ceiling_stops(tmp_path, cfg):
    p = guard(tmp_path, cfg)
    assert p.returncode == 17 and "below the default stack" in p.stderr, p.stderr


def test_an_unreadable_config_stops(tmp_path):
    p = guard(tmp_path, None)
    assert p.returncode == 17 and "config.mk unreadable" in p.stderr


def test_a_recorded_reason_passes_and_a_blank_one_does_not(tmp_path):
    (tmp_path / "a").mkdir()
    assert "PASSED-GUARD" in guard(tmp_path / "a", M8, rec={"low_stack_reason": REASON}).stdout
    (tmp_path / "b").mkdir()
    assert guard(tmp_path / "b", M8, rec={"low_stack_reason": "  "}).returncode == 17
    (tmp_path / "c").mkdir()
    assert "PASSED-GUARD" in guard(tmp_path / "c", M8, env={"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON}).stdout
    (tmp_path / "d").mkdir()
    assert guard(tmp_path / "d", M8, env={"OT_ALLOW_LOW_STACK": "1"}).returncode == 17
    (tmp_path / "e").mkdir()
    assert guard(tmp_path / "e", M8, env={"OT_ALLOW_LOW_STACK_REASON": REASON}).returncode == 17


def test_a_real_generated_default_kit_passes_its_own_guard(tmp_path, monkeypatch):
    """gen_phys with no flags writes an M9 stack13 kit: its own run_kit.sh guard lets it route"""
    import json as _j
    import schema
    for k in ("OT_GEN_STACK13", "OT_GEN_STACK13_MAX", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_CONS_KIT"):
        monkeypatch.delenv(k, raising=False)
    plan = HERE / "examples" / "tiny_plan.json"
    kit = gen_phys.write_type_kit(schema.Plan(_j.loads(plan.read_text())), "mid", str(tmp_path), [])
    assert not (kit / "run_kit.sh").exists() or "CEILING-GUARD" in (kit / "run_kit.sh").read_text()
    script = tmp_path / "g2.sh"
    script.write_text('K=$1; GOAL=${2:-route}\n' + BLOCK + '\necho PASSED-GUARD\n')
    p = subprocess.run(["bash", str(script), str(kit), "route"], capture_output=True, text=True)
    assert "PASSED-GUARD" in p.stdout, p.stderr


def test_a_stage2_scoped_receipt_is_honoured_under_ot_stage_2_on_its_own_path_only(tmp_path):
    k = tmp_path / "kit"
    scoped = {"low_stack_reason": REASON, "low_stack_scope": {"scope": "stage2", "path": str(k)}}
    assert guard(tmp_path, M8, rec=scoped).returncode == 17                                          # no OT_STAGE: a plain route of the fork
    assert guard(tmp_path, M8, rec=scoped, env={"OT_STAGE": "1"}).returncode == 17
    p = guard(tmp_path, M8, rec=scoped, env={"OT_STAGE": "2"})
    assert p.returncode == 0 and "PASSED-GUARD" in p.stdout
    other = dict(scoped, low_stack_scope={"scope": "stage2", "path": str(tmp_path / "elsewhere")})   # a copy of the fork directory carries this receipt
    assert guard(tmp_path, M8, rec=other, env={"OT_STAGE": "2"}).returncode == 17
    assert guard(tmp_path, M8, rec=dict(scoped, low_stack_scope="stage2"), env={"OT_STAGE": "2"}).returncode == 17
    assert guard(tmp_path, M8, rec={"low_stack_reason": REASON}).returncode == 0                      # an unscoped receipt is the documented override, as before

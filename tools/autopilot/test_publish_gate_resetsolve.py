"""RESETPUB-SOLVE-DEFAULT-1125: publish_gate mirrors the PRE default and forwards only an explicit caller value."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_gate as PG  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))
import plan_gate_pre as PGP  # noqa: E402

QC = "/t/physical/die_plan/qwen_compute/plan_of_record/p.json"
S81 = "/t/physical/die_plan/s81/plan_of_record/p.json"


def test_mirror_matches_pre():
    for plan in (QC, S81):
        for env in ({}, {"OT_RESETPUB_SOLVE": "0"}, {"OT_RESETPUB_SOLVE": "1"}):
            assert PG.resetpub_solve_default(plan, env) == PGP.resetpub_solve(plan, env)
    assert PG.RESETPUB_SOLVE_DIES == PGP.RESETPUB_SOLVE_DIES


def _cmd(monkeypatch, env):
    for k in ("OT_RESETPUB_SOLVE", "OT_PRE_GENDRY_SAMPLE"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OT_PUBGATE_FAST", "0")          # the knob under test here is the reset solve; fast mode is tested below
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    seen = {}

    class R:
        returncode, stdout, stderr = 0, "", ""

    def runner(argv, **kw):
        seen["cmd"] = argv[-1]
        return R()
    PG.static_remote("localhost", "/tmp/w", "/t", QC, "", "0" * 64, runner=runner)
    return seen["cmd"]


def test_forward_explicit_only(monkeypatch):
    assert _cmd(monkeypatch, {}).startswith("python3 -I -c ")
    assert _cmd(monkeypatch, {"OT_RESETPUB_SOLVE": "1"}).startswith("OT_RESETPUB_SOLVE=1 python3 -I -c ")
    assert _cmd(monkeypatch, {"OT_RESETPUB_SOLVE": "0"}).startswith("OT_RESETPUB_SOLVE=0 python3 -I -c ")


def test_fast_mode_samples_gendry(monkeypatch):
    monkeypatch.delenv("OT_RESETPUB_SOLVE", raising=False)
    monkeypatch.delenv("OT_PRE_GENDRY_SAMPLE", raising=False)
    monkeypatch.delenv("OT_PUBGATE_FAST", raising=False)
    seen = []

    class R:
        returncode, stdout, stderr = 0, "", ""
    for full in (False, True):
        PG.static_remote("localhost", "/tmp/w", "/t", QC, "", "0" * 64, runner=lambda argv, **kw: seen.append(argv[-1]) or R(), full=full)
    assert seen[0].startswith("OT_PRE_GENDRY_SAMPLE=family python3 -I -c ")      # blocking gate: one type per family
    assert seen[1].startswith("python3 -I -c ")                                  # --full: every type

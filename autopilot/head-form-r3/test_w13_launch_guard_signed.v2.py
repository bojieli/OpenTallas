"""Test for w13_launch_guard.py: P-APPLY-GUARD-SIGNED-TYPE (HEAD-INT-R3 11-29).
Runs the guard with subprocess.run patched to return a fake projection + fake `kit_wave.py plan --probe` output.
Cases: signed-off only_item passes; in-flight allowed passes; in-flight not allowed refuses; other skip refuses;
WAIT-PLAN-VISUAL refuses."""
import json, runpy, subprocess, sys, tempfile, types
from pathlib import Path

GUARD = Path(__file__).resolve().parent / "w13_launch_guard.v2.py"


def run_guard(plan_out, only, allowed):
    with tempfile.TemporaryDirectory() as td:
        cand = Path(td) / "cand.json"
        cand.write_text(json.dumps({"marker": {"config": {"only_items": only}}}))
        real = subprocess.run

        def fake(cmd, **kw):
            if any(str(c).endswith("w13_permit.py") for c in cmd):
                return types.SimpleNamespace(returncode=0, stdout="", stderr="")
            return types.SimpleNamespace(returncode=0, stdout=plan_out, stderr="")
        subprocess.run = fake
        argv = sys.argv
        sys.argv = [str(GUARD), str(cand), "holds.json", ",".join(allowed)]
        try:
            runpy.run_path(str(GUARD), run_name="__main__")
            return 0
        except SystemExit as e:
            return e.code or 0
        finally:
            subprocess.run = real
            sys.argv = argv


def plan(lines):
    return "\n".join(["s81_head: ON event x"] + lines + ["other_die: ON"]) + "\n"


SIGNED = "  skip 2 [signed off on this plan block (terminal; a missing flow tag is bookkeeping, never a build)]: hd_st_k5 hd_st_turn"
EQUIV = "  skip 1 [signed off on an equivalent plan block (same path-normalized block; a tree rename only moved the raw sha)]: hd_st_k5"
ELIG = "  eligible 1: hd_ctl(route)"
FLIGHT = "  skip 1 [wave item in flight]: hd_ctl_n"


def test_signed_passes():
    assert run_guard(plan([ELIG, FLIGHT, SIGNED]), ["hd_ctl", "hd_ctl_n", "hd_st_k5", "hd_st_turn"], ["hd_ctl_n"]) == 0


def test_equivalent_signed_passes():
    assert run_guard(plan([ELIG, EQUIV]), ["hd_ctl", "hd_st_k5"], []) == 0


def test_flight_not_allowed_refuses():
    assert run_guard(plan([ELIG, FLIGHT]), ["hd_ctl", "hd_ctl_n"], []) == 3


def test_other_skip_refuses():
    assert run_guard(plan([ELIG, "  skip 1 [die clock not PASS: cores only (core_kit, 12.22 item 4)]: hd_st_k5"]),
                     ["hd_ctl", "hd_st_k5"], []) == 3


def test_missing_refuses():
    assert run_guard(plan([ELIG]), ["hd_ctl", "hd_st_k5"], []) == 3


def test_wait_plan_visual_refuses():
    assert run_guard(plan([ELIG, SIGNED, "  note WAIT-PLAN-VISUAL s81_head hd_ctl"]), ["hd_ctl", "hd_st_k5", "hd_st_turn"], []) == 3


if __name__ == "__main__":
    fails = 0
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            try:
                f(); print("PASS", n)
            except AssertionError as e:
                fails += 1; print("FAIL", n, e)
    sys.exit(1 if fails else 0)

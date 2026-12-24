"""HOLD-MISSING 12-24 (COORD, QC-PIPE-RTL): a kit whose config.mk switches the hold-after-TT step on (OT_HOLD_AFTER_TT = 1, tt_setup_repair.on grt|both) but that lacks
hold_after_tt.sh (or its keep script) must refuse (FAIL_POSTCTS, rc 9), not skip the step in silence.  The real RUN_KIT lines run in bash on a temp kit."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402

RK = gen_phys.RUN_KIT.splitlines()


def lines():
    got = [l for l in RK if "hold_after_tt.sh or hold_after_tt_keep.py is missing" in l]
    ran = [l for l in RK if "bash /work/hold_after_tt.sh; fi;" in l]
    assert len(got) == 1 and len(ran) == 1
    return got[0], ran[0]


def unesc(t, w):
    return t.replace("/work", str(w)).replace("\\$", "$").replace('\\"', '"').rstrip("\\").strip().replace("$GOAL", "route")


def go(tmp_path, on=True, tt="grt", sh=True, keep=True, hm="0.05"):
    w = tmp_path / "work"
    w.mkdir()
    (w / "config.mk").write_text("export OT_HOLD_AFTER_TT = 1\n" if on else "")
    (w / "tt_setup_repair.on").write_text(tt + "\n")
    if sh:
        (w / "hold_after_tt.sh").write_text("echo RAN > %s/ran.txt\n" % w)
    if keep:
        (w / "hold_after_tt_keep.py").write_text("")
    refuse, ran = lines()
    script = "rc=0; HM=%s; M=true; %s\n%s\necho rc=$rc\n" % (hm, unesc(refuse, w), unesc(ran, w))
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30)
    rc = int([l for l in r.stdout.splitlines() if l.startswith("rc=")][-1][3:])
    return rc, (w / "FAIL_POSTCTS").exists(), (w / "ran.txt").exists(), r.stdout


def test_a_switched_on_step_with_a_missing_script_refuses(tmp_path):
    rc, failed, ran, out = go(tmp_path, sh=False)
    assert (rc, failed, ran) == (9, True, False), out
    assert "missing" in out


def test_a_missing_keep_script_refuses_too(tmp_path):
    rc, failed, ran, out = go(tmp_path, keep=False)
    assert (rc, failed) == (9, True), out


def test_a_complete_kit_runs_the_step(tmp_path):
    rc, failed, ran, out = go(tmp_path)
    assert (rc, failed, ran) == (0, False, True), out


def test_a_step_that_is_not_switched_on_is_not_refused(tmp_path):
    for kw in (dict(on=False, sh=False), dict(tt="cts", sh=False), dict(tt="off", sh=False, keep=False)):
        d = tmp_path / ("c%d" % len(list(tmp_path.iterdir())))
        d.mkdir()
        rc, failed, ran, out = go(d, **kw)
        assert (rc, failed, ran) == (0, False, False), (kw, out)


def test_the_refusal_comes_before_the_step_and_after_the_hold_margin_read():
    refuse, ran = lines()
    assert RK.index(refuse) + 1 == RK.index(ran)
    assert RK.index(refuse) > [k for k, l in enumerate(RK) if l.startswith("  HM=; if ")][0]

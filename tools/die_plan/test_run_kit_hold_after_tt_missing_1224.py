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
    assert RK.index(refuse) < RK.index(ran) <= RK.index(refuse) + 2
    assert RK.index(refuse) > [k for k, l in enumerate(RK) if l.startswith("  HM=; if ")][0]


def pick(tok):
    got = [l for l in RK if tok in l]
    assert len(got) == 1, (tok, len(got))
    return got[0]


def tt(tmp_path, tok, on, tcl=True, s1="", hm="0.05"):
    w = tmp_path / "work"
    w.mkdir()
    (w / "config.mk").write_text("export OT_HOLD_AFTER_TT = 1\n")
    (w / "tt_setup_repair.on").write_text(on + "\n")
    if tcl:
        (w / "tt_setup_repair.tcl").write_text("")
    script = "rc=0; HM=%s; OT_S1=%s; G5X=; M=true; %s\necho rc=$rc\n" % (hm, s1, unesc(pick(tok), w))
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30)
    return int([l for l in r.stdout.splitlines() if l.startswith("rc=")][-1][3:]), r.stdout


def test_the_grt_tt_setup_repair_switched_on_with_its_script_missing_refuses(tmp_path):
    for on, rc in (("grt", 9), ("both", 9), ("cts", 0), ("off", 0)):
        d = tmp_path / ("g" + on)
        d.mkdir()
        got, out = tt(d, "the GRT TT setup repair is switched on", on, tcl=False)
        assert got == rc, (on, out)
    d = tmp_path / "gok"
    d.mkdir()
    assert tt(d, "the GRT TT setup repair is switched on", "grt")[0] == 0


def test_the_cts_tt_setup_repair_switched_on_with_its_script_missing_refuses(tmp_path):
    for on, rc in (("cts", 9), ("both", 9), ("grt", 0)):
        d = tmp_path / ("c" + on)
        d.mkdir()
        got, out = tt(d, "the CTS TT setup repair is switched on", on, tcl=False)
        assert got == rc, (on, out)
    d = tmp_path / "cs1"
    d.mkdir()
    assert tt(d, "the CTS TT setup repair is switched on", "cts", tcl=False, s1="1")[0] == 0         # stage 1 skips the step by design


def test_steps_that_are_on_but_skipped_by_stage_1_say_so(tmp_path):
    got, out = tt(tmp_path, "STEP-SKIPPED tt_setup_repair(grt)", "both", s1="1", hm="")
    assert got == 0
    for name in ("tt_setup_repair(grt)", "hold_after_tt", "tt_setup_repair(cts)"):
        assert "STEP-SKIPPED %s stage 1" % name in out, out
    d = tmp_path / "s2"
    d.mkdir()
    assert "STEP-SKIPPED" not in tt(d, "STEP-SKIPPED tt_setup_repair(grt)", "both", s1="")[1]

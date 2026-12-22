"""PLATEAU-ALLOW 12-21 (COORD, FLEET-FIX request): a registered per-arm allowance for DRT-PLATEAU ONLY.
Live case: S81-OVFSTOP-10's t6 route 337,337,337 (iterations 14-16), 1,801 at 17, 1,180 at 18 was cancelled on the router's late-phase rip-up."""
import json
import os
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw
from test_noprog_design_fail import coord, NOW
from test_noprog_plateau import prow

PAD = [90000, 30000, 12000, 6000, 3000, 1500, 900, 700, 600, 500, 450, 400, 380, 350]      # iterations 0-13: falling, never a plateau
CURVE = PAD + [337, 337, 337, 1801, 1180]                                                     # 14-16 held, 17 rise, 18 = 3.5x the best for 2 iterations
UNIT = "oth-ubuntu-1478060-1797865723"
GOLDEN = "DRT-PLATEAU rise: 1801 -> 1180 violations at iteration 18 = 3.5x the best 337 for 2 iterations (> 3x)"


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def allow(kitdir, **over):
    now = time.time()
    a = dict(unit=UNIT, kit=str(kitdir), registered_by="FLEET-FIX", coord_ref="COORD 12-21 plateau allow", reason="changed input, router late-phase rip-up",
             rise_factor=8.0, iter_from=14, iter_to=24, expires=utc(now + 6 * 3600))
    a.update(over)
    a = {k: v for k, v in a.items() if v is not None}
    (kitdir / nw.PLATEAU_ALLOW).write_text(json.dumps(a))
    return a


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    return k


def judge(kit, vals=CURVE, unit=UNIT):
    return nw.drt_plateau_judge(vals, str(kit), unit, time.time())


def test_the_t6_curve_without_the_file_cancels_exactly_as_today(kit):
    assert nw.drt_plateau_evidence(CURVE) == GOLDEN
    assert judge(kit) == (GOLDEN, None)


def test_the_t6_curve_with_a_matching_allowance_is_allowed_and_logged(kit, tmp_path, monkeypatch):
    allow(kit)
    ev, pal = judge(kit)
    assert ev == "" and pal["iters"] == [18] and pal["best"] == 337 and pal["factor"] == 8.0 and pal["curve"][-5:] == [337.0, 337.0, 337.0, 1801.0, 1180.0]
    coord(tmp_path, monkeypatch)
    row = prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)
    seen = {}
    out = nw.plateau_allowed_pass([row], seen, NOW)
    assert len(out) == 1 and out[0]["cancel_method"] == "none" and out[0]["class"] == "DESIGN-FAIL DRT-PLATEAU"
    tsv = (tmp_path / "lanes/CANCEL-DESIGN-FAIL.tsv").read_text().splitlines()
    assert len(tsv) == 2 and tsv[1].split("\t")[7].startswith("ALLOWED DRT-PLATEAU") and "337,337,337,1801,1180" in tsv[1] and pal["sha"] in tsv[1] and "FLEET-FIX" in tsv[1]
    assert nw.plateau_allowed_pass([row], seen, NOW + 900) == []                       # once per file sha and iteration
    assert len((tmp_path / "lanes/CANCEL-DESIGN-FAIL.tsv").read_text().splitlines()) == 2


def test_an_allowed_row_does_not_cancel_through_the_hub(kit, tmp_path, monkeypatch):
    allow(kit)
    coord(tmp_path, monkeypatch)
    row = {}
    nw.apply_drt_plateau(row, "".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE), str(tmp_path / "x.log"), time.time()) if False else None
    ev, pal = judge(kit)
    calls = []
    done = nw.design_fail_pass([prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)], {}, NOW, cancel=lambda u: (calls.append(u), (0, "ok"))[1])
    assert done == [] and calls == []
    assert (tmp_path / "lanes/CANCEL-DESIGN-FAIL.tsv").read_text().count("ALLOWED") == 1


def test_apply_drt_plateau_is_the_scan_half_and_reads_the_rows_own_unit_and_kit(kit, tmp_path):
    log = tmp_path / "5_2_route.log"
    text = "".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE)
    log.write_text(text)
    row = {"unit": UNIT, "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert row["plateau"] == GOLDEN                                                    # no file: today
    allow(kit)
    row = {"unit": UNIT, "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert "plateau" not in row and row["plateau_allowed"]["iters"] == [18]
    row = {"unit": "oth-other-1-2", "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert row["plateau"] == GOLDEN and "plateau_allowed" not in row


def test_the_scan_calls_apply_drt_plateau():
    src = open(nw.__file__).read()
    assert "apply_drt_plateau(row, log_text, log, now)" in src and "pev = drt_plateau_evidence(drt_totals(log_text))" not in src


IGNORED = {
    "expired": dict(expires=lambda: utc(time.time() - 60)),
    "wrong unit": dict(unit="oth-ubuntu-9-9"),
    "wrong kit": dict(kit="/srv/some/other/kit"),
    "missing coord_ref": dict(coord_ref=None),
    "empty coord_ref": dict(coord_ref=""),
    "missing registered_by": dict(registered_by=None),
    "window not yet reached": dict(iter_from=19, iter_to=24),
    "window already passed": dict(iter_from=10, iter_to=17),
    "expiry more than 24 h after the file": dict(expires=lambda: utc(time.time() + 30 * 3600)),
    "bad expiry text": dict(expires="tomorrow"),
    "factor 1": dict(rise_factor=1.0),
    "reversed window": dict(iter_from=24, iter_to=14),
}


@pytest.mark.parametrize("name", sorted(IGNORED))
def test_an_invalid_or_foreign_allowance_is_ignored_and_the_cancel_is_as_today(kit, name):
    over = {k: (v() if callable(v) else v) for k, v in IGNORED[name].items()}
    allow(kit, **over)
    assert judge(kit) == (GOLDEN, None)


def test_malformed_and_non_object_files_are_ignored(kit):
    p = kit / nw.PLATEAU_ALLOW
    for text in ("{not json", "[]", "null", '"x"', ""):
        p.write_text(text)
        assert judge(kit) == (GOLDEN, None)


def test_window_edges_are_exact(kit):
    allow(kit, iter_from=18, iter_to=18)
    assert judge(kit)[0] == ""                                                         # the rise matches at iteration 18: inside
    allow(kit, iter_from=14, iter_to=17)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration short on the high side
    allow(kit, iter_from=19, iter_to=30)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration late on the low side


def test_a_rise_beyond_the_factor_cancels_inside_the_window(kit):
    allow(kit, rise_factor=5.0)                                                        # 5 x 337 = 1,685 < 1,801
    assert judge(kit) == (GOLDEN, None)
    allow(kit, rise_factor=5.4)                                                        # 1,819.8 >= 1,801
    assert judge(kit)[0] == ""
    allow(kit, rise_factor=8.0, best_ref=100)                                          # the floor the factor applies to: 8 x 100 = 800 < 1,801
    assert judge(kit) == (GOLDEN, None)


def test_a_later_rise_past_the_window_cancels_even_after_an_allowed_one(kit):
    allow(kit, iter_to=19)
    later = CURVE + [1170, 4000, 4100]                                                 # iterations 19 (still falling guard), 20, 21: 12x the best, outside the window
    ev, pal = judge(kit, later)
    assert ev.startswith("DRT-PLATEAU rise") and "iteration 20" in ev and pal is None


def test_the_allowance_of_unit_a_does_not_protect_unit_b(kit):
    allow(kit)
    assert judge(kit, CURVE, UNIT)[0] == ""
    assert judge(kit, CURVE, "oth-ubuntu-2-2") == (GOLDEN, None)
    assert judge(kit, CURVE, None) == (GOLDEN, None) and nw.drt_plateau_judge(CURVE, None, UNIT, time.time()) == (GOLDEN, None)


def test_a_curve_that_never_matched_stays_empty_and_logs_nothing(kit):
    allow(kit)
    assert judge(kit, PAD + [337, 337, 337]) == ("", None)


def test_only_the_rise_rule_is_allowed_a_flat_or_high_plateau_still_cancels(kit):
    stuck = [400194, 123176, 102681, 59441, 55677, 54030, 53466, 53197]                # slw_sc_v2: high, stuck: not a rise
    allow(kit, iter_from=0, iter_to=40, rise_factor=1000.0)
    assert judge(kit, stuck)[0].startswith("DRT-PLATEAU high") and judge(kit, stuck)[1] is None
    allow(kit, iter_from=14, iter_to=20)                                               # the count stays high past the window: the rise rule keeps matching, outside it
    ev, pal = judge(kit, CURVE + [1170, 1150, 1130])
    assert ev.startswith("DRT-PLATEAU rise") and "iteration 21" in ev and pal is None


def test_other_classes_never_read_the_file(kit, tmp_path, monkeypatch):
    allow(kit)
    coord(tmp_path, monkeypatch)
    calls = []
    c = lambda u: (calls.append(u), (0, "ok"))[1]                                      # noqa: E731
    r = prow(unit=UNIT, kit=str(kit), kind="other", stage="pregrt_ff_hold", plateau="HOLD-STALL pregrt_ff_hold: x", plateau_class=nw.HOLD_STALL, drc_summary="")
    done = nw.design_fail_pass([r], {}, NOW, cancel=c)
    assert calls == [UNIT] and done[0]["class"] == nw.HOLD_STALL
    from test_noprog_design_fail import grow
    calls.clear()
    seen = {}
    g = grow(unit=UNIT, kit=str(kit), work=str(kit))
    nw.design_fail_pass([g], seen, NOW - 7300, cancel=c)
    nw.design_fail_pass([g], seen, NOW, cancel=c)
    assert calls == [UNIT]                                                             # LAUNCH-GUARD / GRT-LABEL DESIGN-FAIL still cancels with the file present


def test_the_replay_tool_gives_the_same_verdict_as_the_live_judge(tmp_path):
    here = os.path.dirname(os.path.abspath(__file__))
    work = tmp_path / "ws" / UNIT / "logs"
    work.mkdir(parents=True)
    log = work / "5_2_route.log"
    log.write_text("".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE))
    kitdir = tmp_path / "ws" / UNIT
    now = time.time()
    state = {"jobs": {f"abc123|{log}": {"samples": [[now - 7200, 5], [now - 60, len(CURVE)]]}}}
    st = tmp_path / "state.json"
    st.write_text(json.dumps(state))

    def replay():
        p = subprocess.run([sys.executable, os.path.join(here, "noprog_plateau_replay.py"), "--hours", "24", "--state", str(st)],
                           capture_output=True, text=True, env=dict(os.environ, NOPROG_HOST="h1"))
        return [json.loads(x) for x in p.stdout.splitlines() if x.startswith("{")], p.stderr
    out, err = replay()
    assert len(out) == 1 and out[0]["rule"] == "DRT-PLATEAU" and out[0]["evidence"] == GOLDEN, err
    allow(kitdir, kit=str(kitdir))
    out, err = replay()
    assert out == [], err                                                              # allowed: the dry run, like the live scan, would not stop it
    allow(kitdir, kit=str(kitdir), expires=utc(time.time() - 60))
    out, err = replay()
    assert len(out) == 1 and out[0]["evidence"] == GOLDEN
    allow(kitdir, kit=str(kitdir), unit="oth-ubuntu-7-7")                              # another unit's allowance in this kit dir: the log path does not name it
    out, err = replay()
    assert len(out) == 1 and out[0]["evidence"] == GOLDEN

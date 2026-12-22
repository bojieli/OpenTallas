"""PLATEAU-ALLOW 12-21 (COORD, FLEET-FIX request, REVIEW-PR612): a COORD-issued per-arm allowance for the DRT-PLATEAU RISE rule only.
Live case: S81-OVFSTOP-10's t6 route 337,337,337 (iterations 14-16), 1,801 at 17, 1,180 at 18 was cancelled on the router's late-phase rip-up."""
import json
import os
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw
from test_noprog_design_fail import coord, NOW, grow
from test_noprog_plateau import prow

PAD = [90000, 30000, 12000, 6000, 3000, 1500, 900, 700, 600, 500, 450, 400, 380, 350]      # iterations 0-13: falling, never a plateau
CURVE = PAD + [337, 337, 337, 1801, 1180]                                                     # 14-16 held, 17 rise, 18 = 3.5x the best for 2 iterations
UNIT = "oth-ubuntu-1478060-1797865723"
GOLDEN = "DRT-PLATEAU rise: 1801 -> 1180 violations at iteration 18 = 3.5x the best 337 for 2 iterations (> 3x)"
REF = "COORD 12-21 plateau allow t6"
LANE = "FLEET-FIX"


def utc(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


@pytest.fixture
def hub(tmp_path, monkeypatch):
    """a coord dir (lanes/, bin/post.sh) the watchdog reads COORD-issued lines from"""
    coord(tmp_path, monkeypatch)
    return tmp_path


def issue(hub, unit=UNIT, ref=REF, lane=LANE, exp=None, sha=None, raw=None):
    line = raw if raw is not None else "\t".join([ref, unit, lane, exp or utc(time.time() + 6 * 3600)] + ([sha] if sha else []))
    p = hub / nw.PLATEAU_ALLOW_REFS
    p.write_text((p.read_text() if p.exists() else "# ref\tunit\tlane\texpires\tsha12\n") + line + "\n")


def allow(kitdir, issue_to=None, **over):
    now = time.time()
    a = dict(unit=UNIT, kit=str(kitdir), registered_by=LANE, coord_ref=REF, reason="changed input, router late-phase rip-up",
             rise_factor=8.0, iter_from=14, iter_to=24, written_at=utc(now - 60), expires=utc(now + 6 * 3600))
    a.update(over)
    a = {k: v for k, v in a.items() if v is not None}
    (kitdir / nw.PLATEAU_ALLOW).write_text(json.dumps(a))
    if issue_to is not None:
        issue(issue_to)
    return a


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    return k


def judge(kit, vals=CURVE, unit=UNIT):
    return nw.drt_plateau_judge(vals, str(kit), unit, time.time())


def test_the_t6_curve_without_the_file_cancels_exactly_as_today(kit, hub):
    assert nw.drt_plateau_evidence(CURVE) == GOLDEN
    assert judge(kit) == (GOLDEN, None)


def test_the_rules_function_keeps_the_first_match_order_of_drt_plateau_at():
    r = nw.drt_plateau_rules(CURVE)
    assert set(r) == {"rise"} and nw.drt_plateau_at(CURVE) == r["rise"] == GOLDEN
    stuck = [400194, 123176, 102681, 59441, 55677, 54030, 53466, 53197]
    assert set(nw.drt_plateau_rules(stuck)) == {"high", "flat"} and nw.drt_plateau_at(stuck).startswith("DRT-PLATEAU high")


def test_the_t6_curve_with_an_issued_allowance_is_allowed(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    assert ev == "" and pal["iters"] == [18] and pal["best"] == 337 and pal["factor"] == 8.0 and pal["curve"][-5:] == [337.0, 337.0, 337.0, 1801.0, 1180.0]


def test_a_rise_that_then_sits_flat_or_high_is_still_cancelled(kit, hub):
    allow(kit, issue_to=hub, iter_to=60)
    flat = CURVE + [1786] * 8                                                          # B2: a rise, then dead flat at 1,786 for 8 iterations
    ev, pal = judge(kit, flat)
    assert ev.startswith("DRT-PLATEAU") and "iteration 21" in ev and pal is None            # cancelled where the flat rule starts to match (the rise rule's text leads, as without the file)
    assert "flat" in nw.drt_plateau_rules(CURVE + [1786, 1786, 1786])
    allow(kit, iter_to=60, rise_factor=10.0, best_ref=100000)                          # the factor alone would let 60,000 through: the high rule must not
    big = PAD + [5000, 6000, 60000, 60000, 59000, 59000, 58500, 58000]
    ev, pal = judge(kit, big)
    assert ev.startswith("DRT-PLATEAU") and pal is None and "high" in nw.drt_plateau_rules(big[:18])
    stuck = [400194, 123176, 102681, 59441, 55677, 54030, 53466, 53197]
    allow(kit, iter_from=0, iter_to=40, rise_factor=10.0)
    ev, pal = judge(kit, stuck)
    assert ev.startswith("DRT-PLATEAU high") and pal is None
    allow(kit, iter_to=60)
    ev, pal = judge(kit, CURVE + [1170, 1165])                                          # a slow recovery right after the rise is not a plateau yet (its 3-back reference is the pre-rise level) ...
    assert ev == "" and pal["iters"][-1] == 20
    ev, pal = judge(kit, CURVE + [1170, 1165, 1160])                                    # ... but once 3 iterations since the rise have passed, still above 1k and not falling 5 %, it is
    assert ev.startswith("DRT-PLATEAU") and pal is None


def test_the_ledger_row_is_in_its_own_file_with_the_curve_once_per_file_and_iteration(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    row = prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)
    seen = {}
    out = nw.plateau_allowed_pass([row, dict(row, container="dpkit-b-2")], seen, NOW)           # a unit with two DRT containers: one row
    assert len(out) == 1
    tsv = (hub / nw.PLATEAU_ALLOW_LEDGER).read_text().splitlines()
    assert len(tsv) == 2 and tsv[1].split("\t")[7].startswith("ALLOWED DRT-PLATEAU rise") and "337,337,337,1801,1180" in tsv[1] and pal["sha"] in tsv[1] and LANE in tsv[1] and REF in tsv[1]
    assert not (hub / "lanes/CANCEL-DESIGN-FAIL.tsv").exists()                          # the cancel ledger (its readers take every row as a stop) is not touched
    assert nw.plateau_allowed_pass([row], seen, NOW + 900) == []                         # the same file at the same iteration: not again
    later = dict(pal, iters=[18, 19])
    assert len(nw.plateau_allowed_pass([dict(row, plateau_allowed=later)], seen, NOW + 1800)) == 1       # a later iteration: a row
    again = dict(pal, sha="0" * 12, iters=[18, 19])
    assert len(nw.plateau_allowed_pass([dict(row, plateau_allowed=again)], seen, NOW + 2700)) == 1      # another file (sha): a row
    assert len((hub / nw.PLATEAU_ALLOW_LEDGER).read_text().splitlines()) == 4


def test_a_row_without_a_unit_or_allowance_is_skipped(hub):
    assert nw.plateau_allowed_pass([prow(unit="", plateau_allowed={"sha": "a", "iters": [1], "best": 1, "factor": 2, "curve": [1.0]}), prow(unit=UNIT)], {}, NOW) == []
    assert not (hub / nw.PLATEAU_ALLOW_LEDGER).exists()


def test_the_ledger_is_written_before_its_mark_and_a_failing_write_never_raises(kit, hub, capsys):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    row = prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)
    (hub / "lanes").rename(hub / "lanes.gone")
    (hub / "lanes").write_text("a file where the directory should be")                 # the write fails
    seen = {}
    assert nw.plateau_allowed_pass([row], seen, NOW) == []                              # no exception ...
    assert "plateau-allowed pass failed" in capsys.readouterr().err
    assert seen["plateau_allowed"] == {}                                                # ... and no mark: the next pass writes it
    (hub / "lanes").unlink()
    (hub / "lanes.gone").rename(hub / "lanes")
    assert len(nw.plateau_allowed_pass([row], seen, NOW + 60)) == 1


def test_a_missing_lanes_dir_or_a_malformed_row_never_stops_a_cancel(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    calls = []
    c = lambda u: (calls.append(u), (0, "ok"))[1]                                      # noqa: E731
    bad = prow(unit="u-bad", kit=str(kit), plateau="", plateau_allowed={"sha": None})                    # a malformed allowed curve (no iters / best)
    r = prow(unit="u-hs", kit=str(kit), kind="other", stage="pregrt_ff_hold", plateau="HOLD-STALL pregrt_ff_hold: x", plateau_class=nw.HOLD_STALL, drc_summary="")
    assert nw.plateau_allowed_pass([bad], {}, NOW) == []
    done = nw.design_fail_pass([r, bad], {}, NOW, cancel=c)
    assert calls == ["u-hs"] and done[0]["class"] == nw.HOLD_STALL


IGNORED = {
    "expired": dict(expires=lambda: utc(time.time() - 60)),
    "wrong unit": dict(unit="oth-ubuntu-9-9"),
    "wrong kit": dict(kit="/srv/some/other/kit"),
    "missing coord_ref": dict(coord_ref=None),
    "empty coord_ref": dict(coord_ref=""),
    "coord_ref x": dict(coord_ref="x"),
    "coord_ref blank": dict(coord_ref="   "),
    "registered_by me": dict(registered_by="me"),
    "missing registered_by": dict(registered_by=None),
    "missing reason": dict(reason=None),
    "short reason": dict(reason="x"),
    "missing written_at": dict(written_at=None),
    "window not yet reached": dict(iter_from=19, iter_to=24),
    "window already passed": dict(iter_from=10, iter_to=17),
    "expiry more than 24 h after written_at": dict(written_at=lambda: utc(time.time() - 3600), expires=lambda: utc(time.time() + 30 * 3600)),
    "written_at in the future": dict(written_at=lambda: utc(time.time() + 3600), expires=lambda: utc(time.time() + 7200)),
    "bad expiry text": dict(expires="tomorrow"),
    "factor 1": dict(rise_factor=1.0),
    "factor above the clamp": dict(rise_factor=11.0),
    "factor not finite": dict(rise_factor="nan"),
    "factor infinite": dict(rise_factor="inf"),
    "reversed window": dict(iter_from=24, iter_to=14),
    "window beyond 200": dict(iter_from=0, iter_to=201),
    "negative window": dict(iter_from=-1, iter_to=20),
    "best_ref zero": dict(best_ref=0),
    "best_ref huge": dict(best_ref=1e12),
    "best_ref text": dict(best_ref="abc"),
}


@pytest.mark.parametrize("name", sorted(IGNORED))
def test_an_invalid_or_foreign_allowance_is_ignored_and_the_cancel_is_as_today(kit, hub, name):
    over = {k: (v() if callable(v) else v) for k, v in IGNORED[name].items()}
    allow(kit, issue_to=hub, **over)
    assert judge(kit) == (GOLDEN, None), name


def test_without_a_coord_issued_line_there_is_no_allowance_whatever_the_lane_wrote(kit, hub):
    allow(kit)                                                                          # no refs file at all
    assert judge(kit) == (GOLDEN, None)
    for line in ("%s\t%s\t%s\t%s" % ("COORD 12-21 other", UNIT, LANE, utc(time.time() + 3600)),            # another ref
                 "%s\t%s\t%s\t%s" % (REF, "oth-ubuntu-9-9", LANE, utc(time.time() + 3600)),                 # another unit
                 "%s\t%s\t%s\t%s" % (REF, UNIT, "SOME-OTHER-LANE", utc(time.time() + 3600)),                 # another lane
                 "%s\t%s\t%s\t%s" % (REF, UNIT, LANE, utc(time.time() - 60)),                                # COORD's own line expired
                 "%s\t%s\t%s\t%s\t%s" % (REF, UNIT, LANE, utc(time.time() + 3600), "0" * 12),               # COORD pinned another file
                 "garbage"):
        (hub / nw.PLATEAU_ALLOW_REFS).write_text(line + "\n")
        assert judge(kit) == (GOLDEN, None), line


def test_a_coord_line_may_pin_the_exact_file(kit, hub):
    a = allow(kit)
    sha = nw.plateau_allowance(str(kit), UNIT, time.time())[0]
    assert sha is None                                                                  # not issued yet
    (hub / nw.PLATEAU_ALLOW_REFS).write_text("")
    issue(hub, sha="0" * 12)
    assert judge(kit)[0] == GOLDEN
    import hashlib
    real = hashlib.sha256((kit / nw.PLATEAU_ALLOW).read_bytes()).hexdigest()[:12]
    (hub / nw.PLATEAU_ALLOW_REFS).write_text("")
    issue(hub, sha=real[:8])
    assert judge(kit)[0] == ""                                                           # the pinned file
    (kit / nw.PLATEAU_ALLOW).write_text(json.dumps(dict(a, reason="an edited copy of the pinned file")))
    assert judge(kit)[0] == GOLDEN                                                       # an edit ends it


def test_the_allowance_ends_at_the_earlier_of_the_two_expiries(kit, hub):
    allow(kit, expires=utc(time.time() + 6 * 3600))
    issue(hub, exp=utc(time.time() + 3600))
    assert nw.plateau_allowance(str(kit), UNIT, time.time() + 1800)[0] is not None
    assert nw.plateau_allowance(str(kit), UNIT, time.time() + 7200)[0] is None


def test_a_symlink_a_fifo_a_directory_and_an_oversized_file_are_ignored_without_hanging(kit, hub, tmp_path):
    a = allow(kit, issue_to=hub)
    real = tmp_path / "elsewhere.json"
    real.write_text((kit / nw.PLATEAU_ALLOW).read_text())
    (kit / nw.PLATEAU_ALLOW).unlink()
    (kit / nw.PLATEAU_ALLOW).symlink_to(real)                                           # an allowance naming this kit by a link to another file
    assert judge(kit) == (GOLDEN, None)
    (kit / nw.PLATEAU_ALLOW).unlink()
    os.mkfifo(kit / nw.PLATEAU_ALLOW)
    t0 = time.time()
    assert judge(kit) == (GOLDEN, None) and time.time() - t0 < 5                       # a FIFO nobody writes: no hang
    (kit / nw.PLATEAU_ALLOW).unlink()
    (kit / nw.PLATEAU_ALLOW).mkdir()
    assert judge(kit) == (GOLDEN, None)
    (kit / nw.PLATEAU_ALLOW).rmdir()
    (kit / nw.PLATEAU_ALLOW).write_text(json.dumps(dict(a, reason="x" * 20000)))
    assert judge(kit) == (GOLDEN, None)                                                 # larger than the cap
    (kit / nw.PLATEAU_ALLOW).write_text("[" * 100000)                                   # nesting deeper than the parser's stack
    assert judge(kit) == (GOLDEN, None)


def test_a_file_that_is_not_ours_is_ignored(kit, hub, monkeypatch):
    allow(kit, issue_to=hub)
    assert judge(kit)[0] == ""
    monkeypatch.setattr(nw.os, "getuid", lambda: os.getuid() + 1)                       # owned by another user than the watchdog's
    assert judge(kit) == (GOLDEN, None)


def test_malformed_and_non_object_files_are_ignored(kit, hub):
    issue(hub)
    p = kit / nw.PLATEAU_ALLOW
    for text in ("{not json", "[]", "null", '"x"', ""):
        p.write_text(text)
        assert judge(kit) == (GOLDEN, None)


def test_window_edges_are_exact(kit, hub):
    allow(kit, issue_to=hub, iter_from=18, iter_to=18)
    assert judge(kit)[0] == ""                                                         # the rise matches at iteration 18: inside
    allow(kit, iter_from=14, iter_to=17)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration short on the high side
    allow(kit, iter_from=19, iter_to=30)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration late on the low side


def test_a_rise_beyond_the_factor_cancels_inside_the_window(kit, hub):
    allow(kit, issue_to=hub, rise_factor=5.0)                                          # 5 x 337 = 1,685 < 1,801
    assert judge(kit) == (GOLDEN, None)
    allow(kit, rise_factor=5.4)                                                        # 1,819.8 >= 1,801
    assert judge(kit)[0] == ""
    allow(kit, rise_factor=8.0, best_ref=100)                                          # the floor the factor applies to: 8 x 100 = 800 < 1,801
    assert judge(kit) == (GOLDEN, None)


def test_a_later_rise_past_the_window_cancels_even_after_an_allowed_one(kit, hub):
    allow(kit, issue_to=hub, iter_to=19)
    later = CURVE + [1170, 4000, 4100]                                                 # iterations 19, 20, 21: 12x the best, outside the window
    ev, pal = judge(kit, later)
    assert ev.startswith("DRT-PLATEAU rise") and "iteration 20" in ev and pal is None


def test_the_allowance_of_unit_a_does_not_protect_unit_b(kit, hub):
    allow(kit, issue_to=hub)
    assert judge(kit, CURVE, UNIT)[0] == ""
    assert judge(kit, CURVE, "oth-ubuntu-2-2") == (GOLDEN, None)
    assert judge(kit, CURVE, None) == (GOLDEN, None) and nw.drt_plateau_judge(CURVE, None, UNIT, time.time()) == (GOLDEN, None)


def test_a_curve_that_never_matched_stays_empty_and_logs_nothing(kit, hub):
    allow(kit, issue_to=hub)
    assert judge(kit, PAD + [337, 337, 337]) == ("", None)


def test_apply_drt_plateau_is_the_scan_half_reads_the_rows_own_unit_and_survives_errors(kit, hub, tmp_path, monkeypatch):
    log = tmp_path / "5_2_route.log"
    text = "".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE)
    log.write_text(text)
    row = {"unit": UNIT, "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert row["plateau"] == GOLDEN                                                    # no file: today
    allow(kit, issue_to=hub)
    row = {"unit": UNIT, "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert "plateau" not in row and row["plateau_allowed"]["iters"] == [18]
    row = {"unit": "oth-other-1-2", "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert row["plateau"] == GOLDEN and "plateau_allowed" not in row
    monkeypatch.setattr(nw, "drt_plateau_judge", lambda *a, **k: {}["no such key"])                  # an allowance bug must not change the verdict
    row = {"unit": UNIT, "kit": str(kit)}
    nw.apply_drt_plateau(row, text, str(log), time.time())
    assert row["plateau"] == GOLDEN


def _scan_fixture(tmp_path, monkeypatch, kit, vals, unit):
    """a real nw.scan() over one fake DRT container: the live path from the container's scope and log to the row"""
    log = kit / "logs" / "5_2_route.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in vals))
    c = dict(Id="cid1", Name="/dpkit-x-1", HostConfig=dict(Memory=48 << 30), State=dict(Pid=321, Paused=False, StartedAt="2001-09-09T00:00:00"), Config=dict(Cmd=[], Image="asap7"), Mounts=[])
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "state"))
    os.makedirs(tmp_path / "state", exist_ok=True)
    monkeypatch.setattr(nw, "sh", lambda *a, **k: json.dumps([c]) if a[1] == "inspect" else "cid1")
    monkeypatch.setattr(nw, "scopes", lambda: {unit: [777]})
    monkeypatch.setattr(nw, "owner_pid", lambda name: 777)
    monkeypatch.setattr(nw, "proc_info", lambda p: ("run_kit.sh", str(kit)))
    monkeypatch.setattr(nw, "proc_env", lambda p, k: "")
    monkeypatch.setattr(nw, "proc_env_prio", lambda p: "")
    monkeypatch.setattr(nw, "cgroup_dir", lambda pid: "cg")
    monkeypatch.setattr(nw, "cg_read", lambda cg, n: "")
    monkeypatch.setattr(nw, "cpu_usec", lambda cg: 0)
    monkeypatch.setattr(nw, "mem_gb", lambda cg: 1.0)
    monkeypatch.setattr(nw, "work_dir", lambda m: str(kit))
    monkeypatch.setattr(nw, "candidate_logs", lambda *a: (str(log), time.time()))
    monkeypatch.setattr(nw, "fairshare_paused", lambda row, now: False)
    for name in ("vis_pass", "end_early_pass", "marker_box_pass"):
        monkeypatch.setattr(nw, name, lambda *a, **k: None)
    monkeypatch.setattr(nw.time, "sleep", lambda s: None)
    return nw.scan(now=time.time() + 4 * 3600, act=False, probe_s=0)


def test_the_live_scan_applies_the_allowance_to_the_rows_unit_and_kit(tmp_path, monkeypatch, hub, kit):
    rows, _ = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    r = [x for x in rows if x["container"] == "dpkit-x-1"][0]
    assert r.get("plateau") == GOLDEN and "plateau_allowed" not in r                    # no file: the cancel evidence as today
    allow(kit, issue_to=hub)
    rows, _ = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    r = [x for x in rows if x["container"] == "dpkit-x-1"][0]
    assert not r.get("plateau") and r["plateau_allowed"]["iters"] == [18] and r["unit"] == UNIT
    rows, _ = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, "oth-ubuntu-77-77")      # the same kit under another unit id: not protected
    r = [x for x in rows if x["container"] == "dpkit-x-1"][0]
    assert r.get("plateau") == GOLDEN


def test_other_classes_never_read_the_file(kit, hub, tmp_path, monkeypatch):
    allow(kit, issue_to=hub)
    calls = []
    c = lambda u: (calls.append(u), (0, "ok"))[1]                                      # noqa: E731
    r = prow(unit=UNIT, kit=str(kit), kind="other", stage="pregrt_ff_hold", plateau="HOLD-STALL pregrt_ff_hold: x", plateau_class=nw.HOLD_STALL, drc_summary="")
    done = nw.design_fail_pass([r], {}, NOW, cancel=c)
    assert calls == [UNIT] and done[0]["class"] == nw.HOLD_STALL
    calls.clear()
    seen = {}
    g = grow(unit=UNIT, kit=str(kit), work=str(kit))
    nw.design_fail_pass([g], seen, NOW - 7300, cancel=c)
    nw.design_fail_pass([g], seen, NOW, cancel=c)
    assert calls == [UNIT]                                                             # LAUNCH-GUARD / GRT-LABEL DESIGN-FAIL still cancels with the file present


def test_the_replay_tool_gives_the_same_verdict_as_the_live_judge(tmp_path, hub):
    here = os.path.dirname(os.path.abspath(__file__))
    work = tmp_path / "ws" / UNIT / "logs"
    work.mkdir(parents=True)
    log = work / "5_2_route.log"
    log.write_text("".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE))
    kitdir = tmp_path / "ws" / UNIT
    now = time.time()
    st = tmp_path / "state.json"
    st.write_text(json.dumps({"jobs": {f"abc123|{log}": {"samples": [[now - 7200, 5], [now - 60, len(CURVE)]]}}}))

    def replay():
        p = subprocess.run([sys.executable, os.path.join(here, "noprog_plateau_replay.py"), "--hours", "24", "--state", str(st)],
                           capture_output=True, text=True, env=dict(os.environ, NOPROG_HOST="h1", OT_COORD_DIR=str(hub)))
        return [json.loads(x) for x in p.stdout.splitlines() if x.startswith("{")], p.stderr
    out, err = replay()
    assert len(out) == 1 and out[0]["rule"] == "DRT-PLATEAU" and out[0]["evidence"] == GOLDEN, err
    allow(kitdir, issue_to=hub, kit=str(kitdir))
    out, err = replay()
    assert out == [], err                                                              # allowed: the dry run, like the live scan, would not stop it
    allow(kitdir, kit=str(kitdir), expires=utc(time.time() - 60))
    out, err = replay()
    assert len(out) == 1 and out[0]["evidence"] == GOLDEN
    allow(kitdir, kit=str(kitdir), unit="oth-ubuntu-7-7")                              # another unit's allowance in this kit dir: the log path does not name it
    out, err = replay()
    assert len(out) == 1 and out[0]["evidence"] == GOLDEN


def test_the_hub_commits_the_allowed_ledger_and_an_allowed_row_stops_nothing(tmp_path, monkeypatch, kit):
    coord_dir, state = tmp_path / "coord", tmp_path / "state"
    (coord_dir / "lanes").mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(nw, "COORD", str(coord_dir))
    monkeypatch.setattr(nw, "STATE_DIR", str(state))
    monkeypatch.setattr(nw, "HOSTS", ["epyc9"])
    monkeypatch.setattr(nw, "unsignable_pass", lambda *a, **k: ("report", [], []))
    monkeypatch.setattr(nw, "grt_flat_pass", lambda *a, **k: ("report", [], []))
    pal = dict(unit=UNIT, kit=str(kit), registered_by=LANE, coord_ref=REF, factor=8.0, sha="ab" * 6, best=337, iters=[18], curve=[337.0, 1801.0, 1180.0])
    row = prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal, verdict="PROGRESS", why="x", detail="", metric="x", stage_age_h=5, log_age_h=0, lines=1)
    commits = []

    def run_host(host, cmd, **kw):
        return subprocess.CompletedProcess(cmd, 0, json.dumps({"rows": [row]}) if "report.json" in cmd else "", "")

    def run(cmd, **kw):
        if cmd[0] == "bash":
            commits.append(cmd)
            return subprocess.CompletedProcess(cmd, 0, "PUSHED abcdef\n", "")
        return subprocess.CompletedProcess(cmd, 0, "", "")
    monkeypatch.setattr(nw, "run_host", run_host)
    monkeypatch.setattr(nw.subprocess, "run", run)
    called = []
    monkeypatch.setattr(nw, "ot_run_cancel", lambda u: called.append(u) or (0, "x"))
    nw.hub(now=NOW, post=True)
    assert called == [] and (coord_dir / nw.PLATEAU_ALLOW_LEDGER).read_text().count("ALLOWED") == 1
    assert any(nw.PLATEAU_ALLOW_LEDGER in c for c in commits), commits               # the ledger is committed with the pass, not left uncommitted


def test_a_fifo_that_holds_a_valid_allowance_is_still_not_a_regular_file(kit, hub):
    a = allow(kit, issue_to=hub)
    body = (kit / nw.PLATEAU_ALLOW).read_bytes()
    (kit / nw.PLATEAU_ALLOW).unlink()
    os.mkfifo(kit / nw.PLATEAU_ALLOW)
    fd = os.open(kit / nw.PLATEAU_ALLOW, os.O_RDWR)                                    # a writer that already put the valid JSON in the pipe
    try:
        os.write(fd, body)
        assert judge(kit) == (GOLDEN, None)
        assert nw.read_small_regular(str(kit / nw.PLATEAU_ALLOW)) is None
    finally:
        os.close(fd)


def test_the_read_cap_is_on_the_bytes_read(kit, hub):
    a = allow(kit, issue_to=hub)
    p = kit / nw.PLATEAU_ALLOW
    p.write_bytes(b" " * nw.PLATEAU_ALLOW_MAX_BYTES + p.read_bytes()[:0])
    assert nw.read_small_regular(str(p)) == b" " * nw.PLATEAU_ALLOW_MAX_BYTES                # exactly the cap is read
    p.write_bytes(b" " * (nw.PLATEAU_ALLOW_MAX_BYTES + 1))
    assert nw.read_small_regular(str(p)) is None

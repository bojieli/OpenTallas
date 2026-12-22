"""PLATEAU-ALLOW 12-21 (COORD, FLEET-FIX request, REVIEW-PR612 rounds 1-2): a COORD-issued per-arm allowance for the DRT-PLATEAU RISE rule only, judged ON THE HUB.
Live case: S81-OVFSTOP-10's t6 route 337,337,337 (iterations 14-16), 1,801 at 17, 1,180 at 18 was cancelled on the router's late-phase rip-up."""
import hashlib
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
    """the HUB's coord dir (lanes/, bin/post.sh): COORD's own list lives here and nowhere else"""
    d = tmp_path / "hubcoord"
    d.mkdir()
    coord(d, monkeypatch)
    return d


def file_sha(kitdir):
    return hashlib.sha256((kitdir / nw.PLATEAU_ALLOW).read_bytes()).hexdigest()[:12]


def issue(hub, kitdir=None, unit=UNIT, ref=REF, lane=LANE, exp=None, sha="auto", raw=None):
    """append one COORD line (ref, unit, lane, expires, sha12) to the hub's list; sha 'auto' pins the kit's current file"""
    pin = file_sha(kitdir) if sha == "auto" else sha
    line = raw if raw is not None else "\t".join([ref, unit, lane, exp or utc(time.time() + 6 * 3600), pin or ""])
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
        issue(issue_to, kitdir)
    return a


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    return k


def judge(kit, vals=CURVE, unit=UNIT):
    return nw.plateau_judge_kit(vals, str(kit), unit, time.time())


def test_the_t6_curve_without_the_file_cancels_exactly_as_today(kit, hub):
    assert nw.drt_plateau_evidence(CURVE) == GOLDEN
    assert judge(kit) == (GOLDEN, None)
    assert nw.drt_plateau_judge(CURVE, None) == (GOLDEN, None)


def test_the_rules_function_keeps_the_first_match_order_of_drt_plateau_at():
    r = nw.drt_plateau_rules(CURVE)
    assert set(r) == {"rise"} and nw.drt_plateau_at(CURVE) == r["rise"] == GOLDEN
    stuck = [400194, 123176, 102681, 59441, 55677, 54030, 53466, 53197]
    assert set(nw.drt_plateau_rules(stuck)) == {"high", "flat"} and nw.drt_plateau_at(stuck).startswith("DRT-PLATEAU high")


def test_the_t6_curve_with_an_issued_allowance_is_allowed(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    assert ev == "" and pal["iters"] == [18] and pal["best"] == 337 and pal["factor"] == 8.0 and pal["curve"][-5:] == [337.0, 337.0, 337.0, 1801.0, 1180.0]


@pytest.mark.parametrize("second", [1180, 1760, 1720, 1801, 1850, 1700, 1795])
def test_the_t6_curve_family_a_rise_is_allowed_whatever_the_second_risen_total(kit, hub, second):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit, PAD + [337, 337, 337, 1801, second])                         # NM1: 1801 -> 1760 (2.3 % lower) is a rise, not "rise + flat"
    assert ev == "" and pal["iters"] == [18], second


def test_a_rise_that_then_sits_flat_or_high_is_still_cancelled(kit, hub):
    allow(kit, issue_to=hub, iter_to=60)
    flat = CURVE + [1786] * 8                                                          # B2: a rise, then dead flat at 1,786 for 8 iterations
    ev, pal = judge(kit, flat)
    assert ev.startswith("DRT-PLATEAU") and "iteration 20" in ev and pal is None        # cancelled where the flat rule's reference is the first risen total
    assert "flat" in nw.drt_plateau_rules(CURVE + [1786, 1786])
    ev, pal = judge(kit, PAD + [337, 337, 337, 1801, 1795, 1790, 1788, 1786, 1786])    # the round-2 curve: cancelled once 3 iterations of the rise are behind
    assert ev.startswith("DRT-PLATEAU") and pal is None
    allow(kit, iter_to=60, rise_factor=10.0, best_ref=1000)
    issue(hub, kit)
    big = PAD + [5000, 6000, 60000, 60000, 59000, 59000, 58500, 58000]
    ev, pal = judge(kit, big)
    assert ev.startswith("DRT-PLATEAU") and pal is None and "high" in nw.drt_plateau_rules(big[:18])
    stuck = [400194, 123176, 102681, 59441, 55677, 54030, 53466, 53197]
    allow(kit, iter_from=0, iter_to=40, rise_factor=10.0)
    issue(hub, kit)
    ev, pal = judge(kit, stuck)
    assert ev.startswith("DRT-PLATEAU high") and pal is None
    allow(kit, iter_to=60)
    issue(hub, kit)
    ev, pal = judge(kit, CURVE + [1170, 1165])                                          # a slow recovery right after the rise is not a plateau yet ...
    assert ev == "" and pal["iters"][-1] == 20
    ev, pal = judge(kit, CURVE + [1170, 1165, 1160])                                    # ... but once 3 iterations since the first risen total have passed, still above 1k, it is
    assert ev.startswith("DRT-PLATEAU") and pal is None


def test_best_ref_cannot_defeat_the_factor(kit, hub):
    allow(kit, issue_to=hub, rise_factor=1.5, best_ref=9.9e8, iter_to=60)
    creeping = PAD + [337, 337, 337] + [int(1000 * 1.25 ** i) for i in range(1, 12)]   # a count rising 25 % per iteration
    ev, pal = judge(kit, creeping)
    assert ev.startswith("DRT-PLATEAU rise") and pal is None
    allow(kit, issue_to=hub, rise_factor=1.5, best_ref=3 * 337)                         # up to 3 x the curve's own best is a legitimate floor: 1.5 x 1011 = 1516 < 1801 -> cancelled by the factor
    assert judge(kit) == (GOLDEN, None)
    allow(kit, issue_to=hub, rise_factor=2.0, best_ref=3 * 337)                         # 2 x 1011 = 2022 >= 1801: allowed
    assert judge(kit)[0] == ""
    allow(kit, issue_to=hub, rise_factor=2.0, best_ref=3 * 337 + 1)                     # one over 3 x the own best: ignored
    assert judge(kit) == (GOLDEN, None)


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


def test_two_containers_of_a_unit_with_different_last_iterations_log_one_row_not_one_per_pass(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    a, b = dict(pal, iters=[18]), dict(pal, iters=[18, 19])
    rows = [prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=a), prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=b, container="dpkit-b-2")]
    seen = {}
    for i in range(5):
        nw.plateau_allowed_pass(rows, seen, NOW + 60 * i)
    assert len((hub / nw.PLATEAU_ALLOW_LEDGER).read_text().splitlines()) == 2          # header + one row, however many passes


def test_the_marks_are_pruned_after_three_days(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    seen = {}
    nw.plateau_allowed_pass([prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)], seen, NOW)
    assert len(seen["plateau_allowed"]) == 1
    nw.plateau_allowed_pass([], seen, NOW + 3 * 86400 + 60)
    assert seen["plateau_allowed"] == {}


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
    sha = file_sha(kit)
    exp = utc(time.time() + 3600)
    for line in ("%s\t%s\t%s\t%s\t%s" % ("COORD 12-21 other", UNIT, LANE, exp, sha),                       # another ref
                 "%s\t%s\t%s\t%s\t%s" % (REF, "oth-ubuntu-9-9", LANE, exp, sha),                          # another unit
                 "%s\t%s\t%s\t%s\t%s" % (REF, UNIT, "SOME-OTHER-LANE", exp, sha),                         # another lane
                 "%s\t%s\t%s\t%s\t%s" % (REF, UNIT, LANE, utc(time.time() - 60), sha),                    # COORD's own line expired
                 "%s\t%s\t%s\t%s\t%s" % (REF, UNIT, LANE, exp, "0" * 12),                                 # COORD pinned another file
                 "%s\t%s\t%s\t%s" % (REF, UNIT, LANE, exp),                                               # no pin: an edited file would pass
                 "%s\t%s\t%s\t%s\t" % (REF, UNIT, LANE, exp),                                             # an empty pin
                 "%s\t%s\t%s\t%s\t%s" % (REF, UNIT, LANE, utc(time.time() + 30 * 86400), sha),            # a COORD expiry a month away
                 "garbage"):
        (hub / nw.PLATEAU_ALLOW_REFS).write_text(line + "\n")
        assert judge(kit) == (GOLDEN, None), line


def test_an_edited_file_under_a_live_coord_line_is_no_longer_coords(kit, hub):
    a = allow(kit, issue_to=hub)
    assert judge(kit)[0] == ""
    (kit / nw.PLATEAU_ALLOW).write_text(json.dumps(dict(a, iter_to=200, rise_factor=10.0)))   # the lane widens its own window under the live line
    assert judge(kit) == (GOLDEN, None)


def test_any_valid_matching_line_counts_an_expired_one_before_a_renewed_one_does_not_hide_it(kit, hub):
    allow(kit)
    issue(hub, kit, exp=utc(time.time() - 3600))                                        # the old, expired line first
    assert judge(kit) == (GOLDEN, None)
    issue(hub, kit, exp=utc(time.time() + 3600))                                        # then the renewed one
    assert judge(kit)[0] == ""


def test_the_allowance_ends_at_the_earlier_of_the_two_expiries(kit, hub):
    allow(kit, expires=utc(time.time() + 6 * 3600))
    issue(hub, kit, exp=utc(time.time() + 3600))
    raw = (kit / nw.PLATEAU_ALLOW).read_bytes()
    refs = nw.plateau_refs()
    assert nw.plateau_allowance_from(raw, UNIT, os.path.realpath(kit), time.time() + 1800, refs)[0] is not None
    assert nw.plateau_allowance_from(raw, UNIT, os.path.realpath(kit), time.time() + 7200, refs)[0] is None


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
    me = os.getuid()
    monkeypatch.setattr(nw.os, "getuid", lambda: me + 1)                                # owned by another user than the watchdog's
    assert judge(kit) == (GOLDEN, None)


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
    allow(kit, issue_to=hub)
    p = kit / nw.PLATEAU_ALLOW
    p.write_bytes(b" " * nw.PLATEAU_ALLOW_MAX_BYTES)
    assert nw.read_small_regular(str(p)) == b" " * nw.PLATEAU_ALLOW_MAX_BYTES                # exactly the cap is read
    p.write_bytes(b" " * (nw.PLATEAU_ALLOW_MAX_BYTES + 1))
    assert nw.read_small_regular(str(p)) is None


def test_malformed_and_non_object_files_are_ignored(kit, hub):
    p = kit / nw.PLATEAU_ALLOW
    for text in ("{not json", "[]", "null", '"x"', ""):
        p.write_text(text)
        issue(hub, kit)
        assert judge(kit) == (GOLDEN, None)


def test_window_edges_are_exact(kit, hub):
    allow(kit, issue_to=hub, iter_from=18, iter_to=18)
    assert judge(kit)[0] == ""                                                         # the rise matches at iteration 18: inside
    allow(kit, issue_to=hub, iter_from=14, iter_to=17)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration short on the high side
    allow(kit, issue_to=hub, iter_from=19, iter_to=30)
    assert judge(kit) == (GOLDEN, None)                                                # one iteration late on the low side


def test_a_rise_beyond_the_factor_cancels_inside_the_window(kit, hub):
    allow(kit, issue_to=hub, rise_factor=5.0)                                          # 5 x 337 = 1,685 < 1,801
    assert judge(kit) == (GOLDEN, None)
    allow(kit, issue_to=hub, rise_factor=5.4)                                          # 1,819.8 >= 1,801
    assert judge(kit)[0] == ""
    allow(kit, issue_to=hub, rise_factor=8.0, best_ref=100)                            # the floor the factor applies to: 8 x 100 = 800 < 1,801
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
    assert judge(kit, CURVE, None) == (GOLDEN, None)


def test_a_curve_that_never_matched_stays_empty_and_logs_nothing(kit, hub):
    allow(kit, issue_to=hub)
    assert judge(kit, PAD + [337, 337, 337]) == ("", None)


# ---- the host forwards, the hub judges (NB1)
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
    rows, _ = nw.scan(now=time.time() + 4 * 3600, act=False, probe_s=0)
    return [x for x in rows if x["container"] == "dpkit-x-1"][0]


def test_the_host_scan_keeps_the_plain_evidence_and_forwards_the_file_for_the_hub(tmp_path, monkeypatch, kit):
    host = tmp_path / "hostcoord"                                                      # the scanning host's own coord dir: writable by the lane
    (host / "lanes").mkdir(parents=True)
    monkeypatch.setattr(nw, "COORD", str(host))
    r = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    assert r.get("plateau") == GOLDEN and "plateau_allow_raw" not in r                  # no file: the cancel evidence as today, nothing forwarded
    allow(kit)
    r = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    assert r.get("plateau") == GOLDEN                                                   # the HOST never allows anything
    assert json.loads(r["plateau_allow_raw"])["unit"] == UNIT and r["plateau_vals"][-5:] == [337, 337, 337, 1801, 1180]
    assert r["plateau_kit_real"] == os.path.realpath(kit) and r["plateau_allow_kit_real"] == os.path.realpath(kit)


def test_a_refs_list_the_lane_wrote_on_the_scanning_host_issues_nothing(tmp_path, monkeypatch, kit):
    """NB1: the lane writes the kit file AND a refs list in the host's own coord dir; only the hub's own list counts"""
    host = tmp_path / "hostcoord"
    (host / "lanes").mkdir(parents=True)
    monkeypatch.setattr(nw, "COORD", str(host))
    allow(kit)
    (host / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, utc(time.time() + 3600), file_sha(kit)]) + "\n")    # self-issued on the host
    r = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    hubdir = tmp_path / "hubcoord"
    (hubdir / "lanes").mkdir(parents=True)
    monkeypatch.setattr(nw, "COORD", str(hubdir))                                     # the hub: no COORD line
    rows = [r]
    nw.apply_plateau_allowances(rows, time.time())
    assert rows[0].get("plateau") == GOLDEN and "plateau_allowed" not in rows[0]
    assert "plateau_allow_raw" not in rows[0]                                          # the forwarded text is dropped either way


def test_the_hub_judges_the_forwarded_file_against_its_own_list(tmp_path, monkeypatch, kit):
    host = tmp_path / "hostcoord"
    (host / "lanes").mkdir(parents=True)
    monkeypatch.setattr(nw, "COORD", str(host))
    allow(kit)
    r = _scan_fixture(tmp_path, monkeypatch, kit, CURVE, UNIT)
    hubdir = tmp_path / "hubcoord"
    (hubdir / "lanes").mkdir(parents=True)
    monkeypatch.setattr(nw, "COORD", str(hubdir))
    (hubdir / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, utc(time.time() + 3600), file_sha(kit)]) + "\n")     # COORD's line on the hub
    rows = [dict(r), dict(r, unit="oth-ubuntu-77-77")]                                 # the same kit text forwarded under another unit id
    nw.apply_plateau_allowances(rows, time.time())
    assert "plateau" not in rows[0] and rows[0]["plateau_allowed"]["iters"] == [18]
    assert rows[1].get("plateau") == GOLDEN and "plateau_allowed" not in rows[1]       # not protected by the other unit's allowance
    assert "plateau_vals" not in rows[0] and "plateau_kit_real" not in rows[0]


def test_the_hub_keeps_a_cancel_for_a_rise_that_then_sits_flat_and_survives_a_bad_row(tmp_path, monkeypatch, kit, hub):
    allow(kit, issue_to=hub, iter_to=60)
    base = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(),
                plateau_vals=CURVE + [1786] * 8, plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    rows = [base, {"unit": UNIT, "plateau_allow_raw": "x", "plateau_vals": "not a list"}, {"plateau_allow_raw": None}]
    nw.apply_plateau_allowances(rows, time.time())                                     # no exception on malformed rows
    assert rows[0]["plateau"].startswith("DRT-PLATEAU") and "plateau_allowed" not in rows[0]


def test_other_classes_never_read_the_file(kit, hub, tmp_path, monkeypatch):
    allow(kit, issue_to=hub)
    calls = []
    c = lambda u: (calls.append(u), (0, "ok"))[1]                                      # noqa: E731
    r = prow(unit=UNIT, kit=str(kit), kind="other", stage="pregrt_ff_hold", plateau="HOLD-STALL pregrt_ff_hold: x", plateau_class=nw.HOLD_STALL, drc_summary="",
             plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(), plateau_vals=CURVE, plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    rows = [r]
    nw.apply_plateau_allowances(rows, time.time())
    assert rows[0]["plateau_class"] == nw.HOLD_STALL and rows[0]["plateau"].startswith("HOLD-STALL")      # a HOLD-STALL row is left alone
    done = nw.design_fail_pass(rows, {}, NOW, cancel=c)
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
    assert out == [], err                                                              # allowed: the dry run, like the hub, would not stop it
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
    allow(kit)
    (coord_dir / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, utc(time.time() + 3600), file_sha(kit)]) + "\n")
    row = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, verdict="PROGRESS", why="x", detail="", metric="x", stage_age_h=5, log_age_h=0, lines=1,
               plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(), plateau_vals=CURVE, plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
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
    nw.hub(now=time.time(), post=True)
    assert called == [] and (coord_dir / nw.PLATEAU_ALLOW_LEDGER).read_text().count("ALLOWED") == 1      # the hub judged the forwarded file and let the rise through
    assert any(nw.PLATEAU_ALLOW_LEDGER in c for c in commits), commits               # the ledger is committed with the pass, not left uncommitted


def test_the_host_resolved_kit_path_is_what_the_hub_compares(kit, hub):
    a = allow(kit, kit="/host/only/symlink/to/kit", issue_to=hub)                      # the file names a link that does not exist on the hub
    raw = (kit / nw.PLATEAU_ALLOW).read_bytes()
    refs = nw.plateau_refs()
    assert nw.plateau_allowance_from(raw, UNIT, "/real/kit", time.time(), refs, claimed_kit_real="/real/kit")[0] is not None
    assert nw.plateau_allowance_from(raw, UNIT, "/real/kit", time.time(), refs)[0] is None            # without the host's resolution the named path is not the kit
    assert nw.plateau_allowance_from(raw, UNIT, "/real/kit", time.time(), refs, claimed_kit_real="/another/kit")[0] is None


def test_a_malformed_line_before_a_valid_one_does_not_hide_it(kit, hub):
    allow(kit)
    (hub / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, "not a time", file_sha(kit)]) + "\n")
    issue(hub, kit)
    assert judge(kit)[0] == ""


def test_a_judge_error_on_one_row_never_stops_the_other_rows(kit, hub):
    allow(kit, issue_to=hub)
    raw = (kit / nw.PLATEAU_ALLOW).read_text()
    bad = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, plateau_allow_raw=raw, plateau_vals=["a", "b", "c", "d"],
               plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    good = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, plateau_allow_raw=raw, plateau_vals=CURVE,
                plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    rows = [bad, good]
    nw.apply_plateau_allowances(rows, time.time())                                     # a TypeError in the first row's curve
    assert rows[0]["plateau"] == GOLDEN and "plateau_allowed" not in rows[0] and "plateau_allow_raw" not in rows[0]
    assert rows[1]["plateau_allowed"]["iters"] == [18]


def test_the_hub_takes_the_judges_evidence_when_it_differs_from_the_hosts(kit, hub):
    allow(kit, issue_to=hub, iter_to=18)
    vals = CURVE + [4000, 4100]                                                        # the rise at 18 is allowed; the next rise (iteration 19) is outside the window
    host_ev = nw.drt_plateau_evidence(vals)
    row = prow(unit=UNIT, kit=str(kit), plateau=host_ev, plateau_class=nw.DRT_PLATEAU, plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(), plateau_vals=vals,
               plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    nw.apply_plateau_allowances([row], time.time())
    assert host_ev.endswith("(> 3x)") and "iteration 18" in host_ev
    assert row["plateau"].startswith("DRT-PLATEAU") and "iteration 19" in row["plateau"] and "plateau_allowed" not in row


def test_the_unit_row_carries_the_latest_iteration_of_its_containers(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    rows = [prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=dict(pal, iters=[18])),
            prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=dict(pal, iters=[18, 19]), container="dpkit-b-2")]
    nw.plateau_allowed_pass(rows, {}, NOW)
    assert "iterations [18, 19]" in (hub / nw.PLATEAU_ALLOW_LEDGER).read_text()


def test_marks_survive_two_days_and_the_row_is_not_written_again(kit, hub):
    allow(kit, issue_to=hub)
    ev, pal = judge(kit)
    row = prow(unit=UNIT, kit=str(kit), plateau="", plateau_allowed=pal)
    seen = {}
    assert len(nw.plateau_allowed_pass([row], seen, NOW)) == 1
    assert nw.plateau_allowed_pass([row], seen, NOW + 2 * 86400) == []


# ---- follow-up (REVIEW-PR612-R3): grants survive expiry, exact 12-hex pin, replay path check
RECOVERED = CURVE + [900, 600, 300, 120, 60, 40]                                         # rose at 18 inside the window, then fully recovered


def forwarded(kit, vals):
    return prow(unit=UNIT, kit=str(kit), plateau=nw.drt_plateau_evidence(vals), plateau_class=nw.DRT_PLATEAU, plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(),
                plateau_vals=vals, plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))


def test_a_fully_recovered_run_stays_allowed_after_the_allowance_expires(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    r1 = forwarded(kit, RECOVERED)
    nw.apply_plateau_allowances([r1], now, seen=seen)
    assert "plateau" not in r1 and r1["plateau_allowed"]["iters"] == [18]            # inside the allowance
    assert [g["last"] for e in seen["plateau_grants"].values() for g in e] == [18]
    later = now + 7 * 3600                                                           # the file's 6 h are over; the host still forwards the (now expired) file
    r2 = forwarded(kit, RECOVERED)
    nw.apply_plateau_allowances([r2], later, seen=seen)
    assert "plateau" not in r2 and r2["plateau_allowed"]["iters"] == [18]            # N1: the already-allowed rise is not cancelled one minute after expiry
    r3 = prow(unit=UNIT, kit=str(kit), plateau=nw.drt_plateau_evidence(RECOVERED), plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in RECOVERED])
    nw.apply_plateau_allowances([r3], later, seen=seen)                              # the file is gone: the host forwards the curve only (drt_vals)
    assert "plateau" not in r3 and r3["plateau_allowed"]["iters"] == [18]


def test_without_a_grant_an_expired_allowance_cancels_as_before(kit, hub):
    allow(kit, issue_to=hub)
    r = forwarded(kit, RECOVERED)
    nw.apply_plateau_allowances([r], time.time() + 7 * 3600, seen={})
    assert r["plateau"] == nw.drt_plateau_evidence(RECOVERED) and "plateau_allowed" not in r
    r = forwarded(kit, RECOVERED)
    nw.apply_plateau_allowances([r], time.time() + 7 * 3600)                         # no seen state at all
    assert r["plateau"].startswith("DRT-PLATEAU")


def test_a_new_rise_after_the_expiry_cancels_even_with_a_grant(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([forwarded(kit, CURVE)], now, seen=seen)
    new_rise = CURVE + [900, 700, 800, 3500, 3600]                                   # a second rise (iteration 22) after the grant's last allowed iteration (18)
    r = prow(unit=UNIT, kit=str(kit), plateau=nw.drt_plateau_evidence(new_rise), plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in new_rise])
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
    assert r["plateau"].startswith("DRT-PLATEAU rise") and "plateau_allowed" not in r


def test_a_grant_of_unit_a_does_not_cover_unit_b_and_is_pruned_after_three_days(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([forwarded(kit, CURVE)], now, seen=seen)
    other = prow(unit="oth-ubuntu-2-2", kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in CURVE])
    nw.apply_plateau_allowances([other], now + 7 * 3600, seen=seen)
    assert other["plateau"] == GOLDEN
    nw.apply_plateau_allowances([], now + 3 * 86400 + 60, seen=seen)
    assert seen["plateau_grants"] == {}
    again = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in CURVE])
    nw.apply_plateau_allowances([again], now + 3 * 86400 + 120, seen=seen)
    assert again["plateau"] == GOLDEN


def test_the_hub_keeps_the_grants_in_its_seen_state_file(tmp_path, monkeypatch, kit):
    coord_dir, state = tmp_path / "coord", tmp_path / "state"
    (coord_dir / "lanes").mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(nw, "COORD", str(coord_dir))
    monkeypatch.setattr(nw, "STATE_DIR", str(state))
    monkeypatch.setattr(nw, "HOSTS", ["epyc9"])
    monkeypatch.setattr(nw, "unsignable_pass", lambda *a, **k: ("report", [], []))
    monkeypatch.setattr(nw, "grt_flat_pass", lambda *a, **k: ("report", [], []))
    allow(kit)
    (coord_dir / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, utc(time.time() + 3600), file_sha(kit)]) + "\n")
    row = prow(unit=UNIT, kit=str(kit), plateau=GOLDEN, plateau_class=nw.DRT_PLATEAU, verdict="PROGRESS", why="x", detail="", metric="x", stage_age_h=5, log_age_h=0, lines=1,
               plateau_allow_raw=(kit / nw.PLATEAU_ALLOW).read_text(), plateau_vals=CURVE, plateau_kit_real=os.path.realpath(kit), plateau_allow_kit_real=os.path.realpath(kit))
    monkeypatch.setattr(nw, "run_host", lambda host, cmd, **kw: subprocess.CompletedProcess(cmd, 0, json.dumps({"rows": [row]}) if "report.json" in cmd else "", ""))
    monkeypatch.setattr(nw.subprocess, "run", lambda cmd, **kw: subprocess.CompletedProcess(cmd, 0, "PUSHED abcdef\n" if cmd[0] == "bash" else "", ""))
    monkeypatch.setattr(nw, "ot_run_cancel", lambda u: (0, "x"))
    nw.hub(now=time.time(), post=True)
    saved = json.loads((state / "hub_seen.json").read_text())
    assert [g["last"] for e in saved["plateau_grants"].values() for g in e] == [18]


@pytest.mark.parametrize("pin", ["", "abc", "0123456789a", "0123456789abc", "ABCDEF012345", "zzzzzzzzzzzz"])
def test_the_pin_is_exactly_twelve_lower_case_hex_characters(kit, hub, pin):
    allow(kit)
    full = hashlib.sha256((kit / nw.PLATEAU_ALLOW).read_bytes()).hexdigest()
    exp = utc(time.time() + 3600)
    for p in (pin, full[:8], full[:11], full, full[:12].upper()):                       # a prefix of the real hash, the full hash, upper case: none is the pin
        (hub / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, exp, p]) + "\n")
        assert judge(kit) == (GOLDEN, None), p
    (hub / nw.PLATEAU_ALLOW_REFS).write_text("\t".join([REF, UNIT, LANE, exp, full[:12]]) + "\n")
    assert judge(kit)[0] == ""                                                         # exactly 12 hex: the pin


def test_the_replay_path_check_holds_even_when_coord_issued_the_line(tmp_path, hub):
    """N3: a COORD line for the unit named in an allowance found above a log whose path does not name that unit: the replay does not pick it up"""
    here = os.path.dirname(os.path.abspath(__file__))
    other = "oth-ubuntu-7-7"
    work = tmp_path / "ws" / UNIT / "logs"
    work.mkdir(parents=True)
    log = work / "5_2_route.log"
    log.write_text("".join(f"[INFO DRT-0199] Number of violations = {v}\n" for v in CURVE))
    kitdir = tmp_path / "ws" / UNIT
    now = time.time()
    st = tmp_path / "state.json"
    st.write_text(json.dumps({"jobs": {f"abc123|{log}": {"samples": [[now - 7200, 5], [now - 60, len(CURVE)]]}}}))
    allow(kitdir, kit=str(kitdir), unit=other)
    issue(hub, kitdir, unit=other)                                                      # COORD issued it for `other`, whose id the log path does not hold

    def replay():
        p = subprocess.run([sys.executable, os.path.join(here, "noprog_plateau_replay.py"), "--hours", "24", "--state", str(st)],
                           capture_output=True, text=True, env=dict(os.environ, NOPROG_HOST="h1", OT_COORD_DIR=str(hub)))
        return [json.loads(x) for x in p.stdout.splitlines() if x.startswith("{")]
    out = replay()
    assert len(out) == 1 and out[0]["evidence"] == GOLDEN


def test_a_grant_is_refreshed_while_the_run_is_seen_and_a_later_rise_inside_the_old_window_still_cancels(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([forwarded(kit, CURVE)], now, seen=seen)
    for days in (2, 4, 6):                                                           # seen every 2 days (each inside 3 days of the last sighting): the grant lives as long as the run
        r = prow(unit=UNIT, kit=str(kit), plateau=nw.drt_plateau_evidence(RECOVERED), plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in RECOVERED])
        nw.apply_plateau_allowances([r], now + days * 86400, seen=seen)
        assert "plateau" not in r and r["plateau_allowed"]["iters"] == [18], days
    second = CURVE + [900, 700, 800, 2000, 2100]                                     # a second rise at iteration 22: inside the old window (<= 24) and the factor (8 x 337), AFTER the last allowed 18
    r = prow(unit=UNIT, kit=str(kit), plateau=nw.drt_plateau_evidence(second), plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in second])
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen={"plateau_grants": json.loads(json.dumps(seen["plateau_grants"]))})
    assert r["plateau"].startswith("DRT-PLATEAU rise") and "plateau_allowed" not in r


# ---- REVIEW-PR621-622-624 G1-G5
def fwd(kit, vals, container="dpkit-a-1", unit=UNIT, **k):
    r = forwarded(kit, vals)
    r.update(container=container, unit=unit, host="h1", **k)
    return r


def curve_row(vals, container="dpkit-a-1", unit=UNIT):
    return prow(unit=unit, kit="/k", host="h1", container=container, plateau=nw.drt_plateau_evidence(vals), plateau_class=nw.DRT_PLATEAU, drt_vals=[float(v) for v in vals])


def test_g1_a_renewed_allowance_with_another_window_keeps_the_earlier_grant(kit, hub):
    allow(kit, issue_to=hub)                                                           # window 14..24: the rise at 18 is allowed and granted
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([fwd(kit, CURVE)], now, seen=seen)
    second = PAD + [337, 337, 337, 1801, 1180, 900, 700, 600, 500, 450, 400, 380, 350, 337, 337, 337, 337, 337, 337, 337, 337, 337, 337, 1801, 1180]
    allow(kit, iter_from=25, iter_to=40)                                               # the renewal: a NEW pinned window 25..40 only
    issue(hub, kit)
    r = fwd(kit, second)
    nw.apply_plateau_allowances([r], now + 7 * 3600 - 6 * 3600, seen=seen)
    assert "plateau" not in r and r["plateau_allowed"]["iters"][0] == 18 and len(r["plateau_allowed"]["iters"]) == 2        # the rise at 18 (grant) and the later one (renewal): the union
    r = fwd(kit, second)
    nw.apply_plateau_allowances([r], now + 3600, seen={})
    assert r["plateau"].startswith("DRT-PLATEAU rise")                                 # without the grant (state lost) the old rise is outside 25..40: cancelled as before
    r = fwd(kit, second)
    nw.apply_plateau_allowances([r], now + 8 * 3600, seen=seen)                        # both allowances expired: the two grants together still cover both rises
    assert "plateau" not in r and len(r["plateau_allowed"]["iters"]) == 2


def test_g2_the_grant_is_per_container_and_does_not_depend_on_row_order(kit, hub):
    allow(kit, issue_to=hub)
    now = time.time()
    a_curve = CURVE
    b_curve = PAD + [337, 337, 337, 337, 337, 337, 337, 337, 1801, 1180]                # a rise at iteration 22
    for order in ((0, 1), (1, 0)):
        seen = {}
        rows = [fwd(kit, a_curve, container="dpkit-a-1"), fwd(kit, b_curve, container="dpkit-b-1")]
        nw.apply_plateau_allowances([rows[i] for i in order], now, seen=seen)
        assert all(r["plateau_allowed"] for r in rows)
        assert len(seen["plateau_grants"]) == 2
        after = [curve_row(a_curve, "dpkit-a-1"), curve_row(b_curve, "dpkit-b-1")]
        nw.apply_plateau_allowances([after[i] for i in order], now + 7 * 3600, seen=seen)
        assert all("plateau" not in r and r["plateau_allowed"] for r in after)         # each keeps exactly its own
    other = curve_row(PAD + [337, 337, 337, 337, 337, 1801, 1180], "dpkit-a-1")        # ANOTHER curve under the same unit and container: its first rise (iteration 19) is <= the grant's last
    nw.apply_plateau_allowances([other], now + 7 * 3600, seen=seen)
    assert other["plateau"].startswith("DRT-PLATEAU rise") and "plateau_allowed" not in other


def test_g3_a_slow_recovery_of_the_granted_rise_is_covered_a_new_rise_is_not(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    seen_curve = PAD + [337, 337, 337, 1801, 1760]                                     # seen fresh up to iteration 18 (1760 still > 3 x best)
    nw.apply_plateau_allowances([fwd(kit, seen_curve)], now, seen=seen)
    slow = seen_curve + [1500, 1200, 900, 600]                                         # after the expiry the same rise keeps falling
    r = curve_row(slow)
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
    assert "plateau" not in r and r["plateau_allowed"]
    again = seen_curve + [1500, 1200, 2500, 2600]                                      # a NEW rise (it climbs again)
    r = curve_row(again)
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
    assert r["plateau"].startswith("DRT-PLATEAU rise")


@pytest.mark.parametrize("bad", [[], "x", None, 5, [1, 2], {"k": 1}])
def test_g5_damaged_grant_state_never_cancels_a_valid_fresh_allowance(kit, hub, bad):
    allow(kit, issue_to=hub)
    seen = {"plateau_grants": bad}
    r = fwd(kit, CURVE)
    nw.apply_plateau_allowances([r], time.time(), seen=seen)
    assert "plateau" not in r and r["plateau_allowed"] and isinstance(seen["plateau_grants"], dict)


def test_g5_one_damaged_entry_does_not_stop_the_pruning_of_the_others(kit, hub):
    now = time.time()
    seen = {"plateau_grants": {"bad": [dict(t="x")], "old": [dict(t=now - 5 * 86400)], "fresh": [dict(t=now)], "weird": "s", "none": None}}
    nw.apply_plateau_allowances([], now, seen=seen)
    assert set(seen["plateau_grants"]) == {"fresh"}


@pytest.mark.parametrize("entry", [dict(), dict(allow={}, last=18), dict(allow=dict(iter_from="a"), last=18, psha="x"), dict(allow=dict(), last="z"), "x", None])
def test_g5_a_damaged_entry_is_no_grant_the_rule_is_as_without(kit, hub, entry):
    seen = {"plateau_grants": {"h1|%s|dpkit-a-1" % UNIT: [entry]}}
    r = curve_row(CURVE)
    nw.apply_plateau_allowances([r], time.time(), seen=seen)
    assert r["plateau"] == GOLDEN and "plateau_allowed" not in r


def test_g4_the_grant_window_edges_and_the_last_allowed_iteration_are_pinned(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([fwd(kit, CURVE)], now, seen=seen)
    g = list(seen["plateau_grants"].values())[0][0]
    assert g["last"] == 18 and g["allow"]["iter_from"] == 14 and g["psha"] == nw._prefix_sha(CURVE, 18)
    r = curve_row(PAD + [337, 337, 337, 1801, 1180, 1200])                              # the next total RISES again (1200 > 1180): iteration 19 is NOT granted (cut at last, not last + 1)
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
    assert r["plateau"].startswith("DRT-PLATEAU rise") and "iteration 19" in r["plateau"]
    nw.apply_plateau_allowances([fwd(kit, PAD + [337, 337, 337, 1801, 1180, 900, 1500])], now, seen=seen)    # a later fresh pass that allows more: last moves up (max, not min)
    assert list(seen["plateau_grants"].values())[0][0]["last"] >= 18


def test_g2_a_curve_that_differs_only_in_its_last_granted_values_is_not_the_granted_curve(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([fwd(kit, CURVE)], now, seen=seen)
    for other in (PAD + [337, 337, 337, 1850, 1180], PAD + [337, 337, 337, 1801, 1170]):       # the rise at the SAME iteration, another number at the end of the granted span
        r = curve_row(other)
        nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
        assert r["plateau"].startswith("DRT-PLATEAU rise") and "plateau_allowed" not in r, other


def test_g3_the_continuation_never_outlives_the_granted_window(kit, hub):
    allow(kit, issue_to=hub, iter_to=20)
    seen = {}
    now = time.time()
    nw.apply_plateau_allowances([fwd(kit, PAD + [337, 337, 337, 1801, 1760])], now, seen=seen)
    slow = PAD + [337, 337, 337, 1801, 1760, 1650, 1550, 1450, 1350, 1250, 1150, 1050]          # keeps falling (5 % per 3 iterations: no plateau), always > 3 x best, past iteration 20
    r = curve_row(slow)
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)
    assert r["plateau"].startswith("DRT-PLATEAU rise") and "iteration 21" in r["plateau"] and "plateau_allowed" not in r


def test_g1_a_second_fresh_pass_of_the_same_file_keeps_one_grant_entry(kit, hub):
    allow(kit, issue_to=hub)
    seen = {}
    now = time.time()
    for i in range(3):
        nw.apply_plateau_allowances([fwd(kit, CURVE)], now + i, seen=seen)
    assert [len(v) for v in seen["plateau_grants"].values()] == [1]


# ---- COMPAT with the grant state the merged #624 code wrote (one dict per host|unit, no container, no curve hash)
def main_written_state(kit, hub, stamp):
    a, _ = nw.plateau_allowance_from((kit / nw.PLATEAU_ALLOW).read_bytes(), UNIT, os.path.realpath(kit), time.time(), nw.plateau_refs())
    assert a
    return {"plateau_grants": {"h1|%s" % UNIT: dict(allow=dict(a), last=18, t=stamp)}}


def test_a_grant_written_by_the_merged_624_code_still_allows_the_unit_after_expiry_and_is_migrated(kit, hub):
    allow(kit, issue_to=hub)
    now = time.time()
    seen = main_written_state(kit, hub, now)
    r = curve_row(RECOVERED)
    nw.apply_plateau_allowances([r], now + 7 * 3600, seen=seen)                       # the allowance has expired; main would still allow this
    assert "plateau" not in r and r["plateau_allowed"]["iters"] == [18]
    assert "h1|%s" % UNIT not in seen["plateau_grants"]                                # migrated: the old key is gone ...
    assert [g["last"] for e in seen["plateau_grants"].values() for g in e] == [18]    # ... the list form holds it


def test_the_old_form_is_pruned_by_age_like_the_new_one_and_a_damaged_one_never_cancels(kit, hub):
    allow(kit, issue_to=hub)
    now = time.time()
    seen = main_written_state(kit, hub, now - 4 * 86400)
    nw.apply_plateau_allowances([], now, seen=seen)
    assert seen["plateau_grants"] == {}                                                # 4 days old: dropped
    seen = {"plateau_grants": {"h1|%s" % UNIT: dict(allow="x", last="y", t=now)}}
    r = curve_row(CURVE)
    nw.apply_plateau_allowances([r], now, seen=seen)
    assert r["plateau"] == GOLDEN                                                      # a damaged old entry is no grant: cancel as without it, no crash


def test_dropping_the_oldest_grant_is_logged_and_the_cap_is_wide(kit, hub, capsys):
    assert nw.GRANT_KEEP >= 32
    allow(kit, issue_to=hub)
    now = time.time()
    entries = [dict(allow=dict(sha="%012d" % i, iter_from=1, iter_to=2, rise_factor=2.0), last=1, psha="x", t=now) for i in range(nw.GRANT_KEEP)]
    seen = {"plateau_grants": {"h1|%s|dpkit-a-1" % UNIT: entries}}
    r = fwd(kit, CURVE)
    nw.apply_plateau_allowances([r], now, seen=seen)
    assert "plateau_allowed" in r and len(list(seen["plateau_grants"].values())[0]) == nw.GRANT_KEEP
    assert "dropping the 1 oldest" in capsys.readouterr().err

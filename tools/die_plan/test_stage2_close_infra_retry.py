"""R73 (SIGN-QC-HEAD-R2 12-15): a killed sub-step of an ECO's sign-off (short scan / record / clock pair dump, rc 137 / 143) is an
infrastructure retry: the routed ECO database is kept and measured again, never RESTOREd as if the design had failed."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage2_close as S2  # noqa: E402

JUDGE = lambda so: S2.verdict_of(so) == "SIGNED"  # noqa: E731  (the tool's own verdict runs signoff.py; the fixtures are minimal)


def _killed_record(so, reason="ERROR: no readable scan report (rc 137)"):
    so.mkdir(parents=True, exist_ok=True)
    (so / "signoff.json").write_text(json.dumps({"verdict": "NOT SIGNED", "checks": {
        "short_scan": {"verdict": "NOT RUN", "reason": reason}, "setup_tt": {"verdict": "NOT RUN"}},
        "reasons": ["short_scan: NOT RUN (%s)" % reason]}))


def _eco_db(eco_dir):
    base = eco_dir / "so_run" / "results" / "asap7" / "dp_u" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"odb")
    return base


def test_killed_signoff_names_only_a_kill(tmp_path):
    _killed_record(tmp_path / "a")
    assert "short_scan NOT RUN" in S2.killed_signoff(tmp_path / "a")
    _killed_record(tmp_path / "b", reason="ERROR: no pins.json")                 # a real error of its own: not a kill
    assert S2.killed_signoff(tmp_path / "b") == ""
    (tmp_path / "c").mkdir()
    (tmp_path / "c" / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
    assert S2.killed_signoff(tmp_path / "c") == ""
    e = tmp_path / "eco_missing"                                                    # no record and no error line: killed
    e.mkdir()
    (e / "so.log").write_text("SIGNOFF starting\n")
    assert "killed" in S2.killed_signoff(e / "so_out")
    f = tmp_path / "eco_err"                                                        # no record but an error of its own
    f.mkdir()                                                                       # (the cl4590432d ModuleNotFoundError case)
    (f / "so.log").write_text("Traceback\nModuleNotFoundError: No module named 'netlist_alias_check'\n")
    assert S2.killed_signoff(f / "so_out") == ""
    assert S2.killed_signoff(tmp_path / "nothing" / "so_out") == ""               # no record, no log: unknown, not retried


def test_killed_eco_signoff_is_remeasured_in_a_new_dir_and_the_eco_is_kept(tmp_path):
    eco_dir = tmp_path / "i1_pads" / "eco"
    base = _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")
    calls, waits = [], []

    def run(cmd, log, **kw):
        out = Path(cmd[cmd.index("--out") + 1])
        calls.append((Path(cmd[cmd.index("--base") + 1]), out, kw["env"]["OT_SIGNOFF_PROFILE"], kw["env"]["OT_ROUTE_BIND_BUDGET_S"]))
        out.mkdir(parents=True)
        (out / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
        return 0

    res = {}
    so, rc, att = S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", res, eco_dir, eco_dir / "so_out", run=run, wait=waits.append, judge=JUDGE)
    assert rc == 0 and so == eco_dir / "so_out_retry1" and waits == [64]
    assert calls == [(base, eco_dir / "so_out_retry1", "minimal", "10800")]                 # the ECO's own routed db, measured again
    assert (eco_dir / "so_out" / "signoff.json").is_file()                          # the killed record is never overwritten
    assert (base / "6_final.odb").read_bytes() == b"odb"                            # the ECO database is untouched
    assert res["final_routed_db"] == str(base / "6_final.odb") and att[0]["db"] == str(base / "6_final.odb")


def test_remeasure_that_measures_but_does_not_sign_returns_rc1(tmp_path):
    eco_dir = tmp_path / "eco"
    _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")

    def run(cmd, log, **kw):
        out = Path(cmd[cmd.index("--out") + 1])
        out.mkdir(parents=True)
        (out / "signoff.json").write_text(json.dumps({"verdict": "NOT SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
        return 1

    so, rc, att = S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", {}, eco_dir, eco_dir / "so_out", run=run, wait=lambda g: 0, judge=JUDGE)
    assert rc == 1 and len(att) == 1 and so.name == "so_out_retry1"               # the step judges it on real numbers (KEEP/RESTORE)


def test_still_killed_after_the_retries_reads_infra_not_design(tmp_path):
    eco_dir = tmp_path / "eco"
    _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")

    def run(cmd, log, **kw):
        _killed_record(Path(cmd[cmd.index("--out") + 1]))
        return 1

    so, rc, att = S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", {}, eco_dir, eco_dir / "so_out", run=run, wait=lambda g: 0, judge=JUDGE)
    assert rc == 3 and len(att) == S2.INFRA_TRIES and so == eco_dir / ("so_out_retry%d" % S2.INFRA_TRIES)
    clean = tmp_path / "clean"
    clean.mkdir()
    (clean / "signoff.json").write_text(json.dumps({"verdict": "NOT SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
    assert S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", {}, eco_dir, clean) == (clean, None, [])


def test_no_routed_db_to_remeasure_is_still_infra(tmp_path):
    eco_dir = tmp_path / "eco"
    eco_dir.mkdir()
    _killed_record(eco_dir / "so_out")
    so, rc, att = S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", {}, eco_dir, eco_dir / "so_out",
                                      run=lambda *a, **k: 0 / 0, wait=lambda g: 0)
    assert rc == 3 and att == [{"attempt": 1, "why": att[0]["why"], "db": None, "so": None}]


def test_killed_pair_dump_is_recognised_from_rc_or_log(tmp_path):
    assert S2.killed_pairs({"rc": 137}, tmp_path)
    (tmp_path / "dump.log").write_text("rc 137 FF min\nrc 137 TT max\n")
    assert S2.killed_pairs({"rc": 1}, tmp_path)
    (tmp_path / "dump.log").write_text("rc 127 FF min\n")
    assert not S2.killed_pairs({"rc": 127}, tmp_path)                               # command not found is not a kill


def test_truncated_record_is_a_kill_when_the_log_has_no_error(tmp_path):
    e = tmp_path / "eco"
    (e / "so_out").mkdir(parents=True)
    (e / "so_out" / "signoff.json").write_text('{"verdict": "NOT SIG')               # cut short by the kill
    (e / "so.log").write_text("SIGNOFF running\n")
    assert "unreadable" in S2.killed_signoff(e / "so_out")


def test_remeasure_only_when_the_runner_left_only_the_measurement_open():
    assert S2.remeasure_allowed(0, {}) and S2.remeasure_allowed(1, {})
    assert S2.remeasure_allowed(3, {"why": "final sign-off wrote no signoff.json (so.log)"})
    assert not S2.remeasure_allowed(3, {"why": "insert failed (ins/drv.log)"})
    assert not S2.remeasure_allowed(3, {"why": "incremental route failed (ins/route.log)"})


def test_retry_dir_never_reuses_an_earlier_record(tmp_path):
    (tmp_path / "so_out_retry1").mkdir()
    (tmp_path / "so_out_retry2.log").write_text("")
    assert S2.next_retry_dir(tmp_path) == tmp_path / "so_out_retry3"


def test_a_stale_final_routed_db_is_replaced_by_the_measured_one(tmp_path):
    eco_dir = tmp_path / "eco"
    base = _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")

    def run(cmd, log, **kw):
        out = Path(cmd[cmd.index("--out") + 1])
        out.mkdir(parents=True)
        (out / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
        return 0

    res = {"final_routed_db": str(tmp_path / "gone" / "6_final.odb")}
    S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", res, eco_dir, eco_dir / "so_out", run=run, wait=lambda g: 0, judge=JUDGE)
    assert res["final_routed_db"] == str(base / "6_final.odb")

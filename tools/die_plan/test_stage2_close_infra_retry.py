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
    e = tmp_path / "eco_missing"                                                    # no record, the process killed: a kill
    e.mkdir()
    (e / "so.log").write_text("SIGNOFF starting\n")
    assert "killed" in S2.killed_signoff(e / "so_out", rc=137)
    assert "killed" in S2.killed_signoff(e / "so_out", rc=-9)                       # subprocess reports the signal as -9
    assert "killed" in S2.killed_signoff(e / "so_out")                             # exit status unknown (older runner): the old log rule
    assert S2.killed_signoff(tmp_path / "nolog" / "so_out", rc=137) == ""         # no log at all: never a kill
    r = tmp_path / "refused"                                                        # signoff.py's own refusal, no error line it knows
    r.mkdir()
    (r / "so.log").write_text("signoff: no SDC\n")
    assert S2.killed_signoff(r / "so_out", rc=1) == ""
    f = tmp_path / "eco_err"                                                        # no record but an error of its own
    f.mkdir()                                                                       # (the cl4590432d ModuleNotFoundError case)
    (f / "so.log").write_text("Traceback\nModuleNotFoundError: No module named 'netlist_alias_check'\n")
    assert S2.killed_signoff(f / "so_out", rc=137) == ""
    assert S2.killed_signoff(tmp_path / "nothing" / "so_out", rc=1) == ""         # no record, not killed: not retried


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
    assert "unreadable" in S2.killed_signoff(e / "so_out", rc=137)
    assert S2.killed_signoff(e / "so_out", rc=0) == ""


def test_runner_exit_status_decides_a_missing_record(tmp_path):
    eco_dir = tmp_path / "eco"
    _eco_db(eco_dir)
    (eco_dir / "so.log").write_text("signoff: no SDC\n")
    called = []
    run = lambda *a, **k: called.append(1) or 0                                    # noqa: E731
    res = {"why": "final sign-off wrote no signoff.json (so.log)", "final_signoff_rc": 2}
    assert S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", res, eco_dir, eco_dir / "so_out", run=run, wait=lambda g: 0) == \
        (eco_dir / "so_out", None, []) and called == []                            # a refusal is never retried as infrastructure


def test_eco_once_passes_the_sign_image(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append(list(map(str, cmd))) or 0)
    (tmp_path / "o").mkdir()
    S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_u", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv", sign_image="img:x")
    assert seen[0][seen[0].index("--sign-image") + 1] == "img:x"
    S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_u", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv")
    assert "--sign-image" not in seen[1]                                            # default: the runner's own default


def test_remeasure_checkpoints_measures_each_kept_eco_into_a_new_dir(tmp_path):
    eco_dir = tmp_path / "i1_pads" / "eco"
    base = _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")
    f = tmp_path / "S2CLOSE.json"
    rec = {"name": "dp_u", "kit": str(tmp_path / "kit"), "verdict": "NOT CLOSED",
           "infra_checkpoints": [{"step": "pads", "iter": 1, "db": str(base / "6_final.odb"), "why": "short_scan NOT RUN (rc 137)"},
                                 {"step": "pads", "iter": 2, "db": str(tmp_path / "gone" / "6_final.odb"), "why": "x"}]}
    f.write_text(json.dumps(rec))
    calls = []

    def run(cmd, log, **kw):
        out = Path(cmd[cmd.index("--out") + 1])
        calls.append((Path(cmd[cmd.index("--base") + 1]), out))
        out.mkdir(parents=True)
        (out / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
        return 0

    res = S2.remeasure_checkpoints(f, "img", run=run, wait=lambda g: 0, judge=JUDGE)
    assert calls == [(base, eco_dir / "so_out_retry1")]
    assert res[0]["result"] == "SIGNED" and res[1]["result"].startswith("NO DATABASE")
    assert json.loads(f.read_text()) == rec                                         # the run's record is never rewritten
    assert json.loads((tmp_path / "INFRA_REMEASURE.json").read_text())["runs"][0]["results"][0]["signoff"] == str(eco_dir / "so_out_retry1")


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


def _signed_run(cmd, log, **kw):
    out = Path(cmd[cmd.index("--out") + 1])
    out.mkdir(parents=True)
    (out / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}}}))
    return 0


def test_a_refused_remeasure_is_rc4_with_its_reason_not_measured(tmp_path):
    eco_dir = tmp_path / "eco"
    _eco_db(eco_dir)
    _killed_record(eco_dir / "so_out")

    def run(cmd, log, **kw):
        Path(log).write_text("signoff: no SDC\n")
        return 1

    so, rc, att = S2.remeasure_killed(tmp_path / "kit", "dp_u", "img", {}, eco_dir, eco_dir / "so_out", run=run, wait=lambda g: 0, judge=JUDGE)
    assert rc == 4 and "rc 1" in att[-1]["refused"] and len(att) == 1


def _s2close(tmp_path, cks, image=None):
    f = tmp_path / "S2CLOSE.json"
    rec = {"name": "dp_u", "kit": str(tmp_path / "kit"), "infra_checkpoints": cks}
    if image:
        rec["sign_image"] = image
    f.write_text(json.dumps(rec))
    return f


def test_remeasure_uses_the_runs_image_retries_kills_and_keeps_history(tmp_path):
    eco_dir = tmp_path / "eco"
    base = _eco_db(eco_dir)
    f = _s2close(tmp_path, [{"step": "pads", "db": str(base / "6_final.odb")}], image="img:run")
    seen, n = [], [0]

    def run(cmd, log, **kw):
        seen.append(cmd[cmd.index("--image") + 1])
        n[0] += 1
        if n[0] == 1:
            _killed_record(Path(cmd[cmd.index("--out") + 1]))                       # killed again once, then signs
            return 137
        return _signed_run(cmd, log)

    res = S2.remeasure_checkpoints(f, run=run, wait=lambda g: 0, judge=JUDGE)
    assert seen == ["img:run", "img:run"] and res[0]["result"] == "SIGNED" and len(res[0]["attempts"]) == 2
    S2.remeasure_checkpoints(f, run=_signed_run, wait=lambda g: 0, judge=JUDGE)
    assert len(json.loads((tmp_path / "INFRA_REMEASURE.json").read_text())["runs"]) == 2   # the earlier entry is kept


def test_remeasure_reports_no_record_and_isolates_errors(tmp_path):
    a, b = tmp_path / "a" / "eco", tmp_path / "b" / "eco"
    da, db_ = _eco_db(a), _eco_db(b)
    f = _s2close(tmp_path, [{"db": str(da / "6_final.odb")}, {"db": str(db_ / "6_final.odb")}])
    n = [0]

    def run(cmd, log, **kw):
        n[0] += 1
        if n[0] == 1:
            Path(log).write_text("signoff: no SDC\n")
            return 1
        raise SystemExit("kit has no constraint.sdc")

    res = S2.remeasure_checkpoints(f, "img", run=run, wait=lambda g: 0, judge=JUDGE)
    assert res[0]["result"].startswith("NO RECORD (rc 1") and res[1]["result"].startswith("ERROR: SystemExit")
    saved = json.loads((tmp_path / "INFRA_REMEASURE.json").read_text())["runs"][0]["results"]
    assert [r["result"][:5] for r in saved] == ["NO RE", "ERROR"]


def test_remeasure_cli_with_nothing_to_do_is_success(tmp_path):
    f = _s2close(tmp_path, [])
    assert S2.main(["remeasure", str(f)]) == 0

"""type_status: the counting rule and the one-cause choice."""
import type_status as TS


def kit(stage, t=1000.0, **kw):
    k = {"K": "/x/kit-wave/s81/ev1/items/a/gen/a", "host": "epyc7", "stage": stage, "t": t, "m": {}, "design": "dp_a"}
    k.update(kw)
    return k


def so(setup, hold, drc, verdict="SIGNED"):
    return {"setup": setup, "hold": hold, "drc": drc, "internal": True, "verdict": verdict, "reasons": [], "t": 1000.0}


def run(kits, **kw):
    a = dict(current="ev1", running=[], hold="", wave=None, now=2000.0, index_hit=False)
    a.update(kw)
    return TS.classify(kits, **a)


def test_counting_rule():
    assert TS.passes(so(-42, 0, 0))
    assert not TS.passes(so(-42.1, 0, 0))
    assert not TS.passes(so(0, -0.1, 0))
    assert not TS.passes(so(0, 0, 1))
    assert not TS.passes(so(None, 0, 0))


def test_one_cause_per_type():
    r = run([kit("signoff", so=so(-100, -3, 4))])
    assert (r["cause_class"], r["blocker_stage"]) == ("DRC", "signoff") and "setup -100" in r["cause"]
    assert run([kit("signoff", so=so(1, 0, 0))])["cause_class"] == "PASS-NOT-COUNTED"
    assert run([kit("cts", term=("ERROR", "[ERROR GRT-0116] Global routing finished with congestion."), m={"grt_overflow": 7})])["cause_class"] == "OVERFLOW"
    assert run([kit("place", m={"place_setup": -347.0})])["cause_class"] == "SETUP"
    assert run([kit("place", m={"place_setup": 5.0})])["cause_class"] == "ROUTE-NOT-LAUNCHED"
    assert run([kit("place", m={"place_setup": 5.0})], hold="owner=X eta=2026-11-30 09:00 r")["cause_class"] == "HELD"
    assert run([])["cause_class"] == "NEVER-LAUNCHED"
    assert run([], running=[("epyc7", "/d", "3_3_place_gp")])["cause_class"] == "RUNNING"


def test_names():
    assert TS.base_name("kv3_pc_v1__cl7f648944__r817e6c402") == "kv3_pc_v1"
    assert TS.family("col_h9_r2__t1__clb8d86cd5__pv6a2b031b") == "col_h#_r#__t#"
    assert not TS.die_ok({"K": "/a/kit-wave/hbm/e/items/x"}, "s81")
    assert TS.kit_name("/c/ot-jobs/hd_turn_b-route-civil-redfish-1-2/work") == "hd_turn_b"
    assert TS.kit_name("/c/private/L/hd_lep0N_1129194241/gen/hd_lep0N") == "hd_lep0N"


def test_known_defect():
    r = TS.apply_holds(run([kit("signoff", so=so(1, 0, 0))]), ["C-X"], [])
    assert r["cause_class"] == "KNOWN-DEFECT"
    r = TS.apply_holds(run([kit("signoff", so=so(-100, 0, 0))]), ["C-X"], [])
    assert r["cause_class"] == "SETUP" and "C-X" in r["cause"]
    r = TS.apply_holds(run([kit("signoff", so=so(1, 0, 0))]), [], [("epyc7", "/x/kit-wave/", "KNOWN-DEFECT[C-Y]: z")])
    assert r["cause_class"] == "KNOWN-DEFECT"


CAP = "[ERROR RSZ-0060] Max buffer count reached."
MAKE = "make: *** [Makefile:603: do-grt] Error 2"


def test_caught_buffer_cap_is_not_the_stop_cause():
    """RSZ-0060 is the caught hold-buffer chunk cap; the run goes on (REGISTER-CLEAN 11-29)"""
    log = [CAP, "OT_HOLD_BUDGET added 200 logic_cells 1 pct 0.07", "OT_GRT_NONPORT restored exact FF SDC"] + ["x"] * 50
    assert TS.terminal_cause(log) is None
    assert TS.terminal_cause([CAP, "OT_HOLD_BUDGET added 200"]) is None
    assert TS.terminal_cause([CAP]) is None
    gate = log + ["OT_POSTCTS_GATE TT (global_routing) n 4 setup_est -175.82 hold_est -46 SETUP_TRIAGE setup_est -175.82 < -150 ps (PLAN-TRIAGE) FAIL",
                  "FAIL_POSTCTS final GRT released TT/FF policy (grt_policy.json)"]
    assert TS.terminal_cause(gate) == ("SETUP-TRIAGE", "-175.82")
    r = run([kit("grt", term=TS.terminal_cause(gate))])
    assert r["cause_class"] == "SETUP" and "-175.82" in r["cause"] and "RSZ" not in r["cause"]
    stall = log + ["OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration 11 has 1390 violations", "Terminated",
                   "OT_GRT_STOP drt_no_progress: stage rc 143 -> 21 (no re-run)"]
    assert TS.terminal_cause(stall)[0] == "GUARD-STOP"
    assert run([kit("grt", term=TS.terminal_cause(stall))])["cause_class"] == "DRC"
    # a real failure after the cap names the real error, not the cap
    dead = [CAP, "y", "[ERROR DPL-0033] detailed placement checks failed", "Error: grt.tcl, 12 DPL-0033", MAKE]
    assert "DPL-0033" in TS.terminal_cause(dead)[1]
    # the cap is the cause only when Tcl itself dies of it
    assert "RSZ-0060" in TS.terminal_cause([CAP, "Error: repair.tcl, 3 RSZ-0060", MAKE])[1]
    # an earlier, retried GRT-0116 is not the stop
    assert TS.terminal_cause(["[ERROR GRT-0116] Global routing finished with congestion.", MAKE] + ["z"] * 200) is None


def test_guard_stops_and_kills():
    line = lambda c: ["OT_GRT_STOP %s: stage rc 143 -> 21 (no re-run)" % c]
    for c, cls in (("congested", "OVERFLOW"), ("hold_structural", "HOLD"), ("timecap", "STOPPED"), ("drt_no_progress", "DRC")):
        assert run([kit("cts", term=TS.terminal_cause(line(c)))])["cause_class"] == cls
    killed = ["[INFO GRT-0102] Start extra iteration 28/50", "Terminated                 wait $_cp"]
    assert TS.terminal_cause(killed) == ("TERMINATED", "global route iterations")
    assert run([kit("cts", term=TS.terminal_cause(killed))])["cause_class"] == "STOPPED"


def test_recent_log_is_running():
    assert run([kit("grt", recent=True, m={"grt_tt_est": -11.0})])["cause_class"] == "RUNNING"
    assert run([kit("grt", goal="grt")])["cause_class"] == "ROUTE-NOT-LAUNCHED"
    assert run([kit("grt", goal="route")])["cause_class"] == "UNKNOWN"

def test_place_setup_ideal_port_macro_artifact(tmp_path):
    logs, base = tmp_path / "run/logs/asap7/d/base", tmp_path / "run/reports/asap7/d/base"
    logs.mkdir(parents=True)
    base.mkdir(parents=True)
    (logs / "3_5_place_dp.json").write_text("{}")
    path = ("Startpoint: fstart[0] (input port clocked by fclk)\nPath Type: max\n  clock network delay (ideal)\n"
            "  -162.40 254.10 macro clock tree delay\n  -176.72   slack (VIOLATED)\n")
    (base / "3_detailed_place.rpt").write_text(path)
    def truth(v):
        m = {"place_setup": v}
        TS.place_setup_truth(m, str(tmp_path), str(tmp_path / "run"), "d", str(logs))
        return m
    assert truth(-176.72) == {}
    assert truth(-300.0) == {"place_setup": -300.0}          # another worst path is kept
    (tmp_path / "place_setup_stop.json").write_text('{"wns": -11.29}')
    assert truth(-176.72) == {"place_setup": -11.29}



def test_signed_exclude_unsigns_a_unit_like_the_tally():
    """COUNT-AUDIT I9 (R79): 6 QC units carry SIGNED-EXCLUDE rows; the header counted them signed (182 vs the published 176)"""
    rows = [dict(die="qwen_compute", type="sle_su_l0__cl086d85ba", signed=True, any="yes"),
            dict(die="qwen_compute", type="other", signed=True, any="yes"),
            dict(die="qwen_kvsys", type="sle_su_l0__cl086d85ba", signed=True, any="yes")]
    n = TS.apply_signed_exclude(rows, {("QC", "sle_su_l0__cl086d85ba"): "QC-STAGE R29"})
    assert n == 1 and [r["signed"] for r in rows] == [False, True, True]
    assert rows[0]["excluded"] == "QC-STAGE R29" and rows[0]["any"] == "yes"


def test_signed_exclusions_reads_the_file(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes/SIGNED-EXCLUDE.tsv").write_text("# c\nQC\tu1\twhy one\nKV\tu2\n")
    assert TS.signed_exclusions(str(tmp_path)) == {("QC", "u1"): "why one"}
    assert TS.signed_exclusions(str(tmp_path / "none")) == {}


def test_load_universe_applies_the_exclusions(tmp_path, monkeypatch):
    """#155 review: run load_universe on real files.  A source-string check let a mutant survive (the call moved after `return`)."""
    import json
    import os
    state = tmp_path / "state"
    state.mkdir()
    cache = {"plans": {"p": {"die": "qwen_compute", "plan_types": {"u_signed": None, "u_excl": None, "u_open": None}, "signed_types": {"u_signed": [], "u_excl": []},
                             "designs": {}, "signed_designs": {}}}, "signed_records": [], "retired_records": []}
    (state / "release_tree_plan_cache.json").write_text(json.dumps(cache))
    (state / "agidock_archive_index.json").write_text(json.dumps({"agidock_index_tsv": "die\telement\tkind\n"}))
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    (coord / "lanes" / "SIGNED-EXCLUDE.tsv").write_text("# why\nQC\tu_excl\tDIE-QC 12-08: does not fit\nKV\tu_signed\tother die\n")
    monkeypatch.setenv("COUNT_LEDGER", str(tmp_path / "no-ledger.json"))
    rows, _ = TS.load_universe(os.path.dirname(os.path.abspath(TS.__file__)), str(coord), str(state))
    got = {r["type"]: (r["signed"], r["any"], r.get("excluded")) for r in rows}
    assert got["u_signed"][0] is True and got["u_open"][0] is False and "excluded" not in {k for r in rows for k in r if r["type"] == "u_signed"}
    assert got["u_excl"] == (False, "yes", "DIE-QC 12-08: does not fit")            # the exclusion ran inside load_universe


def test_apply_signed_exclude_leaves_unsigned_rows_alone():
    rows = [dict(die="qwen_compute", type="u", signed=False, any="no")]
    assert TS.apply_signed_exclude(rows, {("QC", "u"): "why"}) == 0 and rows[0] == dict(die="qwen_compute", type="u", signed=False, any="no")


def test_probe_skips_push_tmp(monkeypatch, tmp_path):
    root = tmp_path / "claude"
    for lane in (".push-tmp", ".push-tmp-backup"):
        base = root / lane / "kit/run/results/asap7/dp_X/base"
        base.mkdir(parents=True)
        (base / "6_final.odb").write_text("pytest stub")
    glob = TS.glob.glob
    monkeypatch.setattr(TS.glob, "glob", lambda p: [str(root)] if p == "/srv/opentallas-scratch*/claude" else glob(p))
    kits = TS.probe({"X"})
    assert [(k["K"], k["stage"]) for k in kits] == [(str(root / ".push-tmp-backup/kit"), "route")]


# ---- stage-2 records (12-16): the layout copies col_h9_r0_p2__t1__cl9f71e63d__pva4376595 (AUTO-CLOSE snap) ----------------------------
SHA = "15d66fcc29389dc841152d056ae00c0e399789da9f5868461874a0e4b2fd6709"


def _record(path, setup, ihold, odb, sha=SHA, drc=0, verdict="NOT SIGNED"):
    import json
    path.mkdir(parents=True, exist_ok=True)
    rec = {"checks": {"setup_tt": {"wns_ps": setup}, "hold_ff": {"wns_ps": ihold}}, "internal_hold": {"complete": True, "wns_ps": ihold},
           "route": {"drc": drc, "binding": {"state": "BOUND-RECEIPT", "odb": str(odb), "odb_sha256": sha, "drc": drc}}, "inputs": {"odb_sha256": sha}, "verdict": verdict}
    (path / "signoff.json").write_text(json.dumps(rec))
    return path / "signoff.json"


def _db(d, sha=SHA, receipt=True):
    d.mkdir(parents=True, exist_ok=True)
    (d / "6_final.odb").write_text("odb")
    if receipt:
        (d / ("route_binding.%s.drc.rpt" % sha[:16])).write_text("")
    return d / "6_final.odb"


def _stage2_kit(tmp_path, mutate=None):
    """kit with a first sign-off (setup -450.66) and a stage-2 tree: i3 rolled back (newer, -2000), i5 kept (-31.2, internal hold 0)"""
    import json
    import os
    K = tmp_path / "kit"
    (K / "run/results/asap7/dp_a/base").mkdir(parents=True)
    (K / "run/logs/asap7/dp_a/base").mkdir(parents=True)
    _record(K / "signoff_autopilot_1", -450.66, -173.26, K / "run/results/asap7/dp_a/base/6_final.odb")
    kept = _db(K / "s2close/i5_pads/eco/so_run/results/asap7/dp_a/base")
    rej = _db(K / "s2close/i3_pads/eco/so_run/results/asap7/dp_a/base", sha="0" * 64)
    f_kept = _record(K / "s2close/i5_pads/eco/so_out", -31.2, 0.0, kept, verdict="SIGNED")
    f_rej = _record(K / "s2close/i3_pads/eco/so_out", -2000.0, -300.0, rej, sha="0" * 64)
    (K / "s2close/S2CLOSE.json").write_text(json.dumps({"final_signoff": str(f_kept.parent), "final_base": str(kept.parent)}))
    for p, t in ((K / "signoff_autopilot_1/signoff.json", 1000), (f_kept, 2000), (f_rej, 3000), (kept, 1990), (rej, 2990)):
        os.utime(p, (t, t))
    if mutate:
        mutate(K, kept, f_kept)
    return K


def _probe(K):
    return TS.probe_kit(str(K / "run"), "dp_a", str(K / "run/results/asap7/dp_a/base"))


def test_stage2_final_record_is_the_measurement(tmp_path):
    so_ = _probe(_stage2_kit(tmp_path))["so"]
    assert (so_["setup"], so_["hold"], so_["drc"]) == (-31.2, 0.0, 0)      # not the first record (-450.66), not the rolled-back i3 (-2000)
    assert TS.passes(so_)


def test_stage2_record_needs_its_database(tmp_path):
    import json
    import os

    def edited_after(K, kept, f):
        os.utime(kept, (5000, 5000))                  # database written after the record: another database
    assert _probe(_stage2_kit(tmp_path / "a", edited_after))["so"]["setup"] == -450.66

    def no_receipt(K, kept, f):
        for r in kept.parent.glob("route_binding.*"):
            r.unlink()
    assert _probe(_stage2_kit(tmp_path / "b", no_receipt))["so"]["setup"] == -450.66

    def wrong_base(K, kept, f):
        (K / "s2close/S2CLOSE.json").write_text(json.dumps({"final_signoff": str(f.parent), "final_base": str(K / "elsewhere")}))
    assert _probe(_stage2_kit(tmp_path / "c", wrong_base))["so"]["setup"] == -450.66


def test_stage2_unpointed_or_replaced_database_is_ignored(tmp_path):
    import os
    k = _stage2_kit(tmp_path)
    odb = next((k / "s2close/i5_pads").rglob("6_final.odb"))
    odb.write_bytes(b"new")
    os.utime(odb, (1990, 1990))
    assert _probe(k)["so"]["setup"] == -450.66
    odb.write_bytes(b"odb")
    os.utime(odb, (1990, 1990))
    (k / "s2close/S2CLOSE.json").unlink()
    assert _probe(k)["so"]["setup"] == -450.66


def test_stage2_rejects_invalid_provenance(tmp_path):
    import json
    import os
    for i, (field, value) in enumerate((("state", "UNBOUND"), ("odb_sha256", SHA[:16]), ("drc", 1), ("input", "a"*64))):
        k = _stage2_kit(tmp_path / str(i))
        p = k / "s2close/i5_pads/eco/so_out/signoff.json"
        rec = json.loads(p.read_text())
        if field == "input":
            rec["inputs"]["odb_sha256"] = value
        else:
            rec["route"]["binding"][field] = value
        p.write_text(json.dumps(rec))
        os.utime(p, (2000, 2000))
        assert _probe(k)["so"]["setup"] == -450.66


def _rows(*dies):
    return [{"die": d, "type": "t", "kind": "type"} for d in dies] + [{"die": "s81", "type": "c", "kind": "core"}]


def test_empty_die_is_detected_and_reread(monkeypatch):
    names = [d for d, _ in TS.DIES]
    seq = [_rows(*names[1:]), _rows(*names)]          # first read: s81 has only a core row, second read is whole
    monkeypatch.setattr(TS, "load_universe", lambda *a: (seq.pop(0), {}))
    monkeypatch.setattr(TS.time, "sleep", lambda s: None)
    assert TS.empty_dies(_rows(*names[1:])) == ["S81"]
    assert TS.load_checked("h", "c", "s")[0] == _rows(*names)


def test_empty_die_keeps_old_file_and_alarms(monkeypatch, tmp_path):
    out = tmp_path / "TYPE-STATUS.tsv"
    out.write_text("old\n")
    monkeypatch.setattr(TS, "load_universe", lambda *a: (_rows(), {}))
    monkeypatch.setattr(TS.time, "sleep", lambda s: None)
    assert TS.main(["--coord", str(tmp_path), "--out", str(out)]) == 2
    assert out.read_text() == "old\n" and not (tmp_path / "TYPE-STATUS.tsv.tmp").exists()
    assert "no plan types for" in (tmp_path / "TYPE-STATUS-ALARM.txt").read_text()

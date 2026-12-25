"""routed_tier: four reporting tiers as flags; negative controls; the headline never moves (TIER-ROUTED 12-06)."""
import copy
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub_coord
from test_stage1_tally import seed_required_ledgers
import routed_tier as T

H = "a" * 64
R = "b" * 64


def rec(drc=0, shorts=0, scan="PASS", power="PASS", tt=10.0, ff=5.0, db=H, source="5_2_route.json"):
    r = {"verdict": "NOT SIGNED", "inputs": {"odb_sha256": db} if db else {},
         "checks": {"drc": {"count": drc, "source": source}, "setup_tt": {"wns_ps": tt}, "hold_ff": {"wns_ps": ff},
                    "pg_connectivity": {"verdict": power, "macros_without_supply_pin": 0, "open_macro_supply_iterms": 0}}}
    if scan:
        r["checks"]["short_scan"] = {"verdict": scan, "shorts": shorts, "odb_sha256": H}
    return r


ROW = {"die": "s81", "element": "x", "record": R, "sha256": H, "db": "/a/6_final.odb", "status": "ARCHIVED-BOTH"}


def c(r=None, row=None, **kw):
    return T.classify_record(rec() if r is None else r, ROW if row is None else row, **kw)


def flags(x):
    return tuple(x[f] for f in T.FLAGS)


def test_open_drc_timing_good_is_routed_and_timing_not_drc():
    x = c(rec(drc=7))
    assert flags(x) == (False, True, False, True) and x["drc_router"] == 7 and x["tier"] == "ROUTED+TIMING"


def store_stage2(lanes, *, db=H, parasitics="rcx", period=833.0, setup=60.0, golden_setup=60.0):
    timing = rec(drc=0, tt=24.60, ff=5.42, db=db)
    timing["schema"] = "opentallas.signoff.v1"
    timing["policy"] = dict(period_ps=period, uncertainty_setup_ps=setup, uncertainty_hold_ps=25.0,
                            sdc_uncertainty_ps=dict(setup=golden_setup, hold=25.0))
    timing["corners"] = {corner: {"done": True, "parasitics": parasitics} for corner in ("tt", "ff")}
    raw = json.dumps(timing).encode()
    receipt = hashlib.sha256(raw).hexdigest()
    directory = lanes / "stage2_timing"
    directory.mkdir(exist_ok=True)
    (directory / f"{receipt}.json").write_bytes(raw)
    return [R, H, receipt]


def test_stage2_updates_only_timing_on_exact_indexed_stage1(tmp_path):
    stage1 = dict(rec(drc=64, tt=None, ff=None), stage=1, tier="ROUTED")
    result = c(stage1)
    binding = store_stage2(tmp_path)
    T.join_stage2_timing(result, stage1, tmp_path, binding)
    assert flags(result) == (False, True, False, True)
    assert result["drc_router"] == 64 and result["power_basis"] == "pg_connectivity"
    assert result["short_basis"] == "RECORD-SCAN"
    assert (result["tier"], result["tt_ps"], result["ff_ps"], result["stage2_record"]) == ("ROUTED+TIMING", 24.60, 5.42, binding[2])
    assert c(stage1)["tt_ps"] is None


def test_stage2_keeps_other_measurements_without_timing_credit(tmp_path):
    stage1 = dict(rec(drc=64, tt=None, ff=None), stage=1, tier="ROUTED")
    for timing_frame in (dict(setup=0.0, golden_setup=0.0), dict(golden_setup=0.0), dict(period=834.0)):
        result = c(stage1)
        binding = store_stage2(tmp_path, **timing_frame)
        T.join_stage2_timing(result, stage1, tmp_path, binding)
        assert flags(result) == (False, True, False, False)
        assert (result["tier"], result["tt_ps"], result["ff_ps"], result["stage2_record"]) == (
            "ROUTED", 24.60, 5.42, binding[2])


def test_stage2_rejects_different_odb_wrong_binding_and_estimated_receipt(tmp_path):
    stage1 = dict(rec(drc=64, tt=None, ff=None), stage=1, tier="ROUTED")
    wrong_db = store_stage2(tmp_path, db="c" * 64)
    estimated = store_stage2(tmp_path, parasitics="estimate")
    exact = store_stage2(tmp_path)
    for binding in (wrong_db, estimated, ["f" * 64, *exact[1:]], [R, "c" * 64, exact[2]]):
        result = c(stage1)
        T.join_stage2_timing(result, stage1, tmp_path, binding)
        assert result["tier"] == "ROUTED" and result["tt_ps"] is None
    unexported = c(stage1, row=dict(ROW, status="NOT-EXPORTED"))
    T.join_stage2_timing(unexported, stage1, tmp_path, exact)
    assert not unexported["routed"] and not unexported["routed_timing"]
    (tmp_path / "stage2_timing" / f"{exact[2]}.json").write_text("{}")
    result = c(stage1)
    T.join_stage2_timing(result, stage1, tmp_path, exact)
    assert not result["routed_timing"] and result["tt_ps"] is None


def test_drc_zero_timing_bad_is_routed_drc_only():
    x = c(rec(drc=0, tt=-80.0))
    assert flags(x) == (False, True, True, False)


def test_both_flags_independent_and_label():
    x = c(rec(drc=0))
    assert flags(x) == (False, True, True, True) and x["tier"] == "ROUTED+DRC+TIMING" and x["label"] == "EXTRACTED"


def test_signed_off_without_scan_is_routed_with_unverified_basis():
    x = c(rec(scan=None), clean=True)
    assert flags(x) == (True, True, True, True) and x["short_basis"] == "UNVERIFIED"
    r = rec(scan=None)
    r["policy"] = {"short_scan": "required"}
    assert c(r, clean=True)["short_basis"] == "SIGNOFF-GATE"
    assert c(rec(scan=None), scans={H: [H, "0", "x"]})["short_basis"] == "SIDECAR-SCAN"
    assert c(rec())["short_basis"] == "RECORD-SCAN"
    # the fallback is for signed-off records only, and never excuses a hashless / unexported / unpowered one
    assert not c(rec(scan=None))["routed"]
    assert not c(hashless_clean(), clean=True)["routed"]
    assert not c(rec(scan=None, power="FAIL"), clean=True)["routed"]
    assert not c(rec(scan=None), row=dict(ROW, status="NOT-EXPORTED"), clean=True)["routed"]


def hashless(scan=True):
    r = rec(db=None, scan=None if not scan else "PASS")
    if scan:
        r["checks"]["short_scan"].pop("odb_sha256")
    return r


def hashless_clean():
    return hashless(scan=False)


def test_signed_off_is_only_the_counters_verdict():
    x = c(rec(drc=0), clean=True)
    assert x["signed_off"] and x["tier"] == "SIGNED-OFF"
    assert not c(rec(drc=0))["signed_off"]          # tiers 1-3 never imply signed off
    y = c(rec(scan=None), clean=True)
    assert y["signed_off"] and y["short_basis"] == "UNVERIFIED"


def test_port_only_hold_does_not_block_timing():
    r = rec(ff=-90.0)
    r["checks"]["hold_ff"].update(port_only_needs_parent=True, verdict="PASS")
    assert c(r)["routed_timing"]
    r["checks"]["hold_ff"]["verdict"] = "FAIL"
    assert not c(r)["routed_timing"]


def test_internal_ff_negative_blocks_timing():
    r = rec(ff=-5.0)
    r["checks"]["hold_ff"].update(port_only_needs_parent=True, verdict="PASS")
    r["internal_hold"] = {"wns_ps": -3.0}
    assert not c(r)["routed_timing"]


def test_negative_hashless_record():
    assert not c(hashless())["routed"]
    assert "hashless" in c(hashless())["reason"]
    assert not c(row=dict(ROW, sha256=""))["routed"]
    assert not c(row=dict(ROW, record="short"))["routed"]


def test_negative_database_hash_mismatch():
    assert not c(rec(db="c" * 64))["routed"]


def test_negative_record_hash_from_sidecar_binds():
    assert c(hashless(), record_db={R: H})["routed"]


def test_negative_short_scan_positive_unscanned_or_other_db():
    assert not c(rec(scan="FAIL", shorts=3))["routed"]
    assert not c(rec(scan="PASS", shorts=2))["routed"]
    assert not c(rec(scan=None))["routed"]
    r = rec()
    r["checks"]["short_scan"]["odb_sha256"] = "d" * 64
    assert not c(r)["routed"]


def test_short_scan_sidecar_for_exact_database_counts():
    assert c(rec(scan=None), scans={H: [H, "0", "x"]})["routed"]
    assert not c(rec(scan=None), scans={H: [H, "4", "x"]})["routed"]


def test_negative_unpowered_macro():
    assert not c(rec(power="FAIL"))["routed"]
    r = rec()
    r["checks"]["pg_connectivity"]["open_macro_supply_iterms"] = 2
    assert not c(r)["routed"]
    r = rec()
    del r["checks"]["pg_connectivity"]
    assert not c(r)["routed"]                           # no power evidence is not powered


def test_pwr_precheck_sidecar_is_estimate_and_ok_for_routing():
    r = rec()
    del r["checks"]["pg_connectivity"]
    x = c(r, pwr={H: [H, "POWERED", "static"]})
    assert x["routed"] and x["power_label"] == "ESTIMATE"


def test_negative_no_export():
    assert not c(row=dict(ROW, status="NOT-EXPORTED"))["routed"]
    assert not c(row=dict(ROW, db="", rtx_db=""))["routed"]
    assert not T.classify_record(None, ROW)["routed"]


def test_negative_router_count_missing_or_not_from_route_json():
    assert not c(rec(drc=None))["routed"]
    assert not c(rec(source="drc.rpt"))["routed"]


def test_estimate_timing_never_qualifies(monkeypatch):
    x = T.classify_record(rec(), ROW)
    assert x["timing_label"] == "EXTRACTED"
    orig = T.record_meta.tier_evidence
    monkeypatch.setattr(T.record_meta, "tier_evidence", lambda r: dict(orig(r), tt_ps=None))
    assert not c()["routed_timing"]


def test_summary_counts_are_separate():
    items = [c(rec(drc=0), clean=True), c(rec(drc=4)), c(rec(scan=None))]
    n = T.summary_line(items)
    assert n.startswith("signed-off 1 | routed 2 | routed+drc 1 | routed+timing 2")
    assert T.per_die(items)["s81"]["signed_off"] == 1


def test_rate_lines_keep_the_four_counts_apart():
    items = [c(rec(drc=0), clean=True), c(rec(drc=4))]
    (line,) = T.rate_lines(items, "2026-12-06 10:05")
    assert "signed_off=1 routed=2 routed_drc=1 routed_timing=2" in line and line.endswith("EXTRACTED")


def test_cli_rate_row_appends_once_per_identical_counts(tmp_path, monkeypatch):
    seed_required_ledgers(tmp_path)
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")   # PUBLISH-PATH-TRUTH 12-16: a throwaway tree, said deliberately
    monkeypatch.setattr(T, "classify_all", lambda *a, **k: [c(rec(drc=0), clean=True)])
    for _ in range(2):
        assert T.main(["--coord", str(tmp_path), "--index", "x", "--cache", "y", "--rate-row", "2026-12-06 10:05"]) == 0
    lines = (tmp_path / "lanes" / "ROUTED-TIER-RATE.tsv").read_text().splitlines()
    assert len(lines) == 1 and "signed_off=1 routed=1" in lines[0]


def test_merged_drc_is_stage_three_and_never_gates_routed_or_timing():
    """OWNER 12-06: stage 1 = exported detailed routing, stage 2 = timing; merged DRC (stage 3) gates neither, ROM/SRAM/PHY blocks included."""
    for merged in (None, "NOT RUN", "FAIL", "UNVERIFIABLE", "PASS"):
        r = rec()
        if merged:
            r["checks"]["merged_gds_drc"] = {"verdict": merged}
        x = c(r, merged=merged)
        assert x["routed"] and x["routed_timing"], merged


def test_known_short_removes_every_routed_tier(tmp_path):
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "h:/d/\tHOLD\tKNOWN-DEFECT[C-CHILD-CORE-SHORT]: child core short (record %s)\n" % R[:12]
        + "h:/e/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: evidence hold (record %s)\n" % ("c" * 12))
    held = T.known_short_ids(tmp_path)
    assert held == ({R[:12]}, set())
    result = c(rec())
    assert result["routed"]
    T.drop_known_short(result, held, {})
    assert flags(result) == (False, False, False, False) and result["tier"] == "NOT-ROUTED"
    other = c(rec())
    T.drop_known_short(other, (set(), set()), {H: [H, "0", "x"]})
    assert other["routed"]
    T.drop_known_short(other, (set(), set()), {H: [H, "3", "x"]})
    assert not other["routed"] and "known short" in other["reason"]


def stage2_profile(shapes=18817, scan_db=H):
    """a record of the stage-2 / "minimal" sign-off profile: checks.short_scan holds only a SUMMARY of the scan (first, odb_sha256,
    report_file, scope, short_pairs, shorts, verdict -- no block_pin_shapes), while the FULL scan, the one that says how many block pin
    shapes were read, stays at top level.  Same two-place layout pin_metal_missing and auto_export.routed_tier_pass already read."""
    r = rec(drc=0)
    r["checks"]["short_scan"] = {"verdict": "PASS", "shorts": 0, "short_pairs": 0, "first": None, "odb_sha256": H,
                                 "report_file": "6_final.short_scan.json", "scope": "all-layer"}
    r["short_scan"] = dict(r["checks"]["short_scan"], block_pin_shapes=shapes, odb_sha256=scan_db)
    return r


def test_pin_pair_evidence_is_taken_from_either_place_of_the_record():
    """BUGFIX 12-16: drop_unswept read `checks.short_scan or short_scan` and stopped at the stage-2 summary, which carries no
    block_pin_shapes -- so it read 0 and dropped records whose full scan, bound to the very same database, sat in the next key
    (84 of 105 drops measured on the hub 12-16; 3 KV units never counted).  The sweep sidecar and the candidate guard are untouched."""
    r = stage2_profile()
    x = c(r)
    assert x["routed"] and x["odb_sha256"] == H
    T.drop_unswept(x, r, swept={})
    assert x["routed"] and not x["excluded"] and x["reason"] != T.NO_PIN_PAIR
    lenient = stage2_profile()                                   # a scan that names no database is as lenient as before
    lenient["short_scan"].pop("odb_sha256")
    y = c(lenient)
    T.drop_unswept(y, lenient, swept={})
    assert y["routed"] and not y["excluded"]


def test_pin_pair_gate_still_drops_a_record_with_no_block_pin_evidence_anywhere():
    for r in (rec(drc=0), stage2_profile(shapes=0), stage2_profile(shapes=None)):
        x = c(r)
        assert x["routed"], r
        T.drop_unswept(x, r, swept={})
        assert not x["routed"] and x["excluded"] and x["reason"] == T.NO_PIN_PAIR_RESCAN_NOVER, r


def test_pin_pair_evidence_of_another_database_is_not_this_records_evidence():
    """the binding guard pin_metal_missing uses: the accepted scan must name THIS database, never another one."""
    r = stage2_profile(scan_db="c" * 64)
    x = c(r)
    assert x["routed"]                                           # classify reads the summary, which does name this database
    T.drop_unswept(x, r, swept={})
    assert not x["routed"] and x["excluded"] and x["reason"] == T.NO_PIN_PAIR_RESCAN_NOVER   # its stored scan has no version


def test_pin_pair_evidence_in_a_stage1_record_is_still_taken_from_checks():
    """PR-REVIEW-C 12-16: the other layout.  A stage-1 record keeps the FULL scan under checks.short_scan and nothing at top
    level; reading only the top-level key would drop every one of them.  Breaks if the checks.short_scan place is removed from
    the loop in drop_unswept."""
    r = rec(drc=0)
    r["checks"]["short_scan"]["block_pin_shapes"] = 18817
    assert "short_scan" not in r
    x = c(r)
    assert x["routed"]
    T.drop_unswept(x, r, swept={})
    assert x["routed"] and not x["excluded"] and x["reason"] != T.NO_PIN_PAIR


@pytest.mark.parametrize("place", ["checks", "top"])
def test_a_failing_scan_with_block_pin_shapes_is_not_pin_pair_evidence(place):
    """PR-REVIEW-C 12-16: the evidence is a scan that PASSED and read block pins.  A FAIL scan that read 18,817 pin shapes proves
    the database was looked at and found bad; it must not buy the record a place in the count.  The candidate is made routed
    through a passing summary, so the only thing under test is drop_unswept's own verdict test.  Breaks if `verdict == "PASS"`
    is removed from the loop."""
    r = stage2_profile()                                        # summary PASS under checks, full scan at top level
    if place == "checks":
        r["checks"]["short_scan"] = dict(r["checks"]["short_scan"], verdict="FAIL", shorts=3, block_pin_shapes=18817)
        r["short_scan"] = dict(r["short_scan"], block_pin_shapes=0)
    else:
        r["short_scan"] = dict(r["short_scan"], verdict="FAIL", shorts=3)
        assert r["short_scan"]["block_pin_shapes"] == 18817
    x = c(stage2_profile())                                    # routed through the passing form of the same record
    assert x["routed"]
    T.drop_unswept(x, r, swept={})
    assert not x["routed"] and x["excluded"] and x["reason"] == T.NO_PIN_PAIR_RESCAN_NOVER


def test_a_pins_only_sweep_of_the_database_is_evidence_without_any_scan():
    """the sidecar path: the database's sha is in `swept`.  Breaks if `sha in swept` stops returning early."""
    r = rec(drc=0)
    x = c(r)
    T.drop_unswept(x, r, swept={H: ["sweep"]})
    assert x["routed"] and not x["excluded"]


def test_drop_unswept_leaves_an_already_excluded_record_with_its_own_reason():
    """an earlier gate's more specific diagnosis is not overwritten.  Breaks if the candidate guard is removed."""
    r = rec(drc=0)
    x = c(r)
    x.update(routed=False, excluded=True, reason="known short (x)")
    T.drop_unswept(x, r, swept={})
    assert x["reason"] == "known short (x)"


@pytest.mark.parametrize("stale", [1, 2])
def test_a_stale_scanner_version_scan_is_dropped_as_rescan_pending_not_as_no_scan(stale):
    """Identify scans that predate pin checks or explicit RECT coverage."""
    r = stage2_profile()
    r["short_scan"].update(verdict="FAIL", scanner_version=stale)
    r["checks"]["short_scan"].update(verdict="FAIL", scanner_version=stale)
    x = c(r)
    T.drop_unswept(x, r, swept={})
    assert x["excluded"] and x["reason"] == "scanner version changed: re-scan pending"
    r = stage2_profile()
    r["short_scan"].update(verdict="FAIL", scanner_version=T.SCAN_SCANNER_VERSION)
    r["checks"]["short_scan"].update(verdict="FAIL", scanner_version=T.SCAN_SCANNER_VERSION)
    x = c(r)
    T.drop_unswept(x, r, swept={})
    assert x["excluded"] and x["reason"] == T.NO_PIN_PAIR
    r = stage2_profile()
    r["short_scan"] = r["checks"]["short_scan"] = None
    x = c(r)
    T.drop_unswept(x, r, swept={})
    assert x["reason"] == T.NO_PIN_PAIR


def test_the_scanner_version_here_is_the_scanners():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))
    import odb_short_scan
    assert T.SCAN_SCANNER_VERSION == odb_short_scan.SCANNER_VERSION

def _t15():
    """the REAL ot_s81sl_leaf__t15 record the S81 leaf lane found counted while failing its own DRC rule (abbfece4c0df, db 82730a196782)"""
    r = json.loads((Path(__file__).resolve().parent / "fixtures" / "t15_record_abbfece4.json").read_text())
    row = {"die": "s81", "element": "ot_s81sl_leaf__t15", "record": "abbfece4c0df75c4c078ad4b16a42c456c46f03d61615ed8d4769d145eb0ba9c",
           "sha256": r["inputs"]["odb_sha256"], "db": "/a/6_final.odb", "status": "ARCHIVED-BOTH"}
    return r, row


def test_real_t15_record_counts_at_routed_and_carries_the_record_drc_mark():
    r, row = _t15()
    x = T.classify_record(r, row)
    assert (x["routed"], x["routed_drc"], x["tier"]) == (True, False, "ROUTED")                 # counting does not change
    assert x["record_drc"] == "record DRC rule FAIL: 14 real DRC candidate(s) (class A 576, class B 0) of 691 markers (router 0)"


def test_a_passing_rule_or_no_section_carries_no_record_drc_mark():
    r, row = _t15()
    r["checks"]["drc_truth"]["count_rule_ok"] = True
    assert T.classify_record(r, row)["record_drc"] == ""
    del r["checks"]["drc_truth"]
    x = T.classify_record(r, row)
    assert x["routed"] and x["record_drc"] == ""                                               # a record from before the classifier: unchanged
    assert T.record_drc_mark(None) == "" and T.record_drc_mark({"checks": {"drc_truth": "x"}}) == ""


def test_the_plan_gate_mark_of_the_record_reaches_the_tier_row_and_changes_no_tier():
    r, row = _t15()
    before = T.classify_record(r, row)
    r["checks"]["plan_gate_scope"] = dict(verdict="REPORT", mark="PLAN GATE PARTLY UNJUDGED (plan ab): glue")
    x = T.classify_record(r, row)
    assert before["plan_unjudged"] == "" and x["plan_unjudged"] == "PLAN GATE PARTLY UNJUDGED (plan ab): glue"
    assert {k: v for k, v in x.items() if k != "plan_unjudged"} == {k: v for k, v in before.items() if k != "plan_unjudged"}
    assert T.plan_unjudged_mark(None) == "" and T.plan_unjudged_mark({"checks": {"plan_gate_scope": "x"}}) == ""


LIVE_NOT_MEASURED = ("NOT MEASURED (absolute DRC count did not run: CalledProcessError: Command '['/usr/local/bin/ot-heavy', '--mem', '40', '--', 'docker', "
                     "'run', '--rm', '--network', 'none', '--memory', '32g', '--user', '1000:1000', '-v', '/srv/opentallas-scratch2/claude/S81-LANE/bksel_) ")
LIVE_PERMISSION = ("NOT MEASURED (absolute DRC count did not run: PermissionError: [Errno 13] Permission denied: '/srv/opentallas-scratch2/claude/kw43-wave-1109n/"
                   "runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r0_p4__t1__pv07945c1e_1210225447/gen/col_h10_r0_p4__t1__pv07945c1) ")


def _dt(**kw):
    return {"checks": {"drc_truth": dict({"count_rule_ok": False}, **kw)}}


def test_a_rule_that_did_not_run_is_marked_not_measured_with_a_short_text():
    """#178 review F3: 48 live rows (live strings below) were labelled FAIL with a docker command line as the fix text"""
    for live, said in ((LIVE_NOT_MEASURED, "CalledProcessError"), (LIVE_PERMISSION, "PermissionError")):
        x = T.record_drc_mark(_dt(count_rule=live, router_drc=0))
        assert x == "record DRC NOT MEASURED: " + said and "docker" not in x and len(x) < 80
    assert T.record_drc_mark(_dt(error="timeout")) == "record DRC NOT MEASURED: timeout"          # no count_rule at all
    assert T.record_drc_mark(_dt()) == "record DRC NOT MEASURED: no count rule recorded"


def test_a_timed_out_record_drc_is_not_printed_as_a_plain_router_drc_zero():
    """COORD R82 N5: kv3_pv_v1e counted with record DRC 'TimeoutExpired' while its reason read 'router DRC 0.0 recorded' alone"""
    r, row = _t15()
    r["checks"]["drc_truth"].update(count_rule_ok=False, count_rule="NOT MEASURED (absolute DRC count did not run: TimeoutExpired: Command)", router_drc=0)
    x = T.classify_record(r, row)
    assert x["routed"] and x["record_drc"] == "record DRC NOT MEASURED: TimeoutExpired"
    assert "router count only" in x["reason"] and "NOT MEASURED: TimeoutExpired" in x["reason"] and "a re-run is owed" in x["reason"]
    r["checks"]["drc_truth"]["count_rule_ok"] = True
    assert "router count only" not in T.classify_record(r, row)["reason"]


def test_router_violations_are_not_marked_twice():
    """#178 review F3: 28 live rows carried 'router DRC N' as the count rule; the router_drc column already marks them"""
    assert T.record_drc_mark(_dt(count_rule="router DRC 60", router_drc=60)) == ""
    assert T.record_drc_mark(_dt(count_rule="19 real DRC candidate(s) (class A 1273, class B 2087)", report_markers=3566, router_drc=0)) == (
        "record DRC rule FAIL: 19 real DRC candidate(s) (class A 1273, class B 2087) of 3566 markers (router 0)")


def test_the_tiers_tsv_route_carries_the_record_drc_column(tmp_path):
    """#178 review F5: `stage1_tally.py --tiers` reads this TSV; without the column the mark vanished on that route"""
    assert "record_drc" in T.COLS
    head, line = T.to_tsv([dict(record_drc="record DRC NOT MEASURED: PermissionError")]).splitlines()
    cols = head.split("\t")
    assert cols.index("record_drc") == len(cols) - 5 and cols[-4:] == ["wire_top", "grt_overflow", "receipt_binding", "plan_unjudged"]      # wire_top (COORD 12-19) and grt_overflow (R100) follow it; receipt_binding (TOOLFIX 12-24) is appended last
    assert line.split("\t")[cols.index("record_drc")] == "record DRC NOT MEASURED: PermissionError"


def native_recheck(tmp_path):
    source = "record:drc; final DB differs from the router DB (nets): check_drc added 0 markers, 0 open nets"
    r = rec(source=source)
    seed = dict(sha256="c" * 64, anchor="router receipt")
    digest = dict(seed_digest="d" * 64, final_digest="e" * 64, equal=False, added_fillers=0)
    r.update(verdict="SIGNED", schema="opentallas.signoff.v1")
    r["checks"]["drc"].update(verdict="PASS", binding="RECHECKED added=0", odb_sha256=H, added=0,
                              seed=seed.copy(), digest=digest.copy(), report_count=0, open_nets=0, antenna_measured=0)
    r["checks"]["antenna"] = dict(verdict="NOT RUN", count=None, source=None)
    r["checks"]["drc"]["added_markers"] = "/tmp/added_markers.rpt"
    digest.update(opens=dict(checked=150, open=0, unresolved=0, first=[]), rejected=0)
    stem = "route_binding." + H[:16]
    log, rpt = b"native router log", b""
    files = dict(log=stem + ".router.log", rpt=stem + ".drc.rpt", log_sha256=hashlib.sha256(log).hexdigest(),
                 rpt_sha256=hashlib.sha256(rpt).hexdigest())
    binding = dict(state="RECHECKED", rechecked_state="RECHECKED", schema="opentallas.route_binding.v1",
                   odb_sha256=H, source=source, seed=seed, digest=digest, added=0, antenna=0, report_drc=0, drc=0,
                   antenna_source="check_antennas on the final database", receipt=None, iter0=None, reason=None,
                   report_source="record:drc",
                   markers=dict(file="/tmp/added_markers.rpt", exempt_first=[], seed=3, final=2, exempt=0, added=[]), evidence=files)
    r["route"] = dict(antenna_nets=None, antenna_source=None, drc=0, drc_source=source, binding=binding)
    truth = dict(schema="opentallas.drc_truth.v1", odb_sha256=H, tool_sha256=R, geo_sha256=H,
                 real_candidates=0, real_first=[], class_a=2, class_b=0, class_c=0, class_d=0, class_e=0,
                 by_rule={"ARTIFACT-A Rule M3": 2}, report_markers=2)
    root = tmp_path / "evidence/OPS-LANE/routed-rechecks" / R
    root.mkdir(parents=True)
    (root / files["log"]).write_bytes(log)
    (root / files["rpt"]).write_bytes(rpt)
    (root / "drc_truth.json").write_text(json.dumps(truth))
    return r, T.read_recheck(tmp_path, ROW, {R: r})


def test_native_recheck_is_optional_bound_and_preserves_other_gates(tmp_path):
    r, evidence = native_recheck(tmp_path)
    assert not c(r, clean=True)["routed"] and not c(r, recheck=evidence)["routed"]
    assert flags(c(r, clean=True, recheck=evidence)) == (True, True, True, True)
    assert T.read_recheck(tmp_path, ROW, {}) is None
    assert T.read_recheck(tmp_path, dict(ROW, record="../bad"), {R: r}) is None
    assert T.read_recheck(tmp_path, dict(ROW, sha256="b" * 64), {R: r}) is None
    r["checks"]["drc_truth"] = dict(count_rule_ok=False, count_rule="other DRC defect")
    result = c(r, clean=True, recheck=evidence)
    assert not result["routed_drc"] and result["record_drc"]
    r["checks"]["short_scan"]["shorts"] = 1
    assert not c(r, clean=True, recheck=evidence)["routed"]


@pytest.mark.parametrize("field,value", [
    ("checks.short_scan.odb_sha256", None), ("checks.drc.source", "accidental 5_2_route.json"),
    ("route.binding.markers.exempt_first", ["marker"]), ("checks.drc.added_markers", ["marker"]),
    ("checks.antenna.count", 1), ("checks.antenna.verdict", "FAIL"), ("route.antenna_nets", 1),
    ("route.binding.receipt", {"how":"OTHER"}), ("route.binding.iter0", 1),
    ("route.binding.state", "UNBOUND"), ("route.binding.rechecked_state", "RECHECKED-ROUTER-ITER0"),
    ("route.binding.odb_sha256", R), ("inputs.odb_sha256", R), ("checks.drc.odb_sha256", R),
    ("route.binding.seed.sha256", H), ("route.binding.digest.opens.open", 1), ("route.binding.digest.opens.unresolved", 1),
    ("route.drc", 1), ("route.binding.drc", None), ("route.binding.antenna", 1), ("route.binding.report_drc", 1),
    ("route.binding.added", 1), ("checks.drc.added", False), ("checks.drc.count", 1), ("checks.drc.open_nets", 1),
    ("checks.drc.verdict", "FAIL"), ("checks.drc.antenna_measured", 1), ("route.binding.evidence.log", "../escape"),
    ("route.binding.evidence.rpt_sha256", H), ("route.binding.markers.exempt", 1), ("verdict", "NOT SIGNED")])
def test_native_recheck_fails_closed(tmp_path, field, value):
    r, evidence = native_recheck(tmp_path)
    obj = r
    *parts, key = field.split(".")
    for part in parts:
        obj = obj[part]
    obj[key] = value
    assert not c(r, clean=True, recheck=evidence)["routed"]


def test_native_recheck_requires_intact_bytes_and_real_zero(tmp_path):
    r, (log, rpt, raw) = native_recheck(tmp_path)
    for ev in ((b"other", rpt, raw), (log, b"bad", raw), (log, rpt, b"")):
        assert not c(r, clean=True, recheck=ev)["routed"]
    for changes in (dict(by_rule={"REAL Short M3": 2}), dict(by_rule={"ARTIFACT-C Rule M3": 2}),
                    dict(by_rule={"ARTIFACT-A": 2}), dict(real_candidates=1), dict(error="timeout"), dict(odb_sha256=R), dict(report_markers=1)):
        bad = json.dumps(dict(json.loads(raw), **changes)).encode()
        assert not c(r, clean=True, recheck=(log, rpt, bad))["routed"]


def test_recheck_with_existing_native_router_source_preserved(tmp_path):
    r, _ = native_recheck(tmp_path)
    route, drc = r["route"], r["checks"]["drc"]
    drc["source"] = drc["source"].replace("record:drc", "5_2_route.json")
    route["drc_source"] = route["binding"]["source"] = drc["source"]
    assert not c(r, clean=True)["routed"]
    route["binding"]["report_source"] = "5_2_route.json"
    assert c(r)["routed"]


def test_pin_scan_wanted_lists_every_reason_drop_unswept_writes():
    """the writer of PIN-SCAN-WANTED.tsv must list each reason drop_unswept can give, and only current-plan items"""
    import stage1_tally as S
    assert set(S.PIN_SCAN_REASONS) == {T.NO_PIN_PAIR, T.NO_PIN_PAIR_RESCAN, T.NO_PIN_PAIR_RESCAN_NOVER}
    items = [dict(die="s81", element="a", odb_sha256="1" * 64, reason=T.NO_PIN_PAIR),
             dict(die="s81", element="b", odb_sha256="2" * 64, reason=T.NO_PIN_PAIR_RESCAN),
             dict(die="kv", element="c", odb_sha256="3" * 64, reason=T.NO_PIN_PAIR_RESCAN_NOVER),
             dict(die="kv", element="d", odb_sha256="4" * 64, reason=T.NO_PIN_PAIR, plan="old"),
             dict(die="kv", element="e", odb_sha256="5" * 64, reason="outline of this database not read")]
    assert S.pin_scan_wanted(items) == [("kv", "c", "3" * 64), ("s81", "a", "1" * 64), ("s81", "b", "2" * 64)]


def test_a_scan_of_another_database_is_not_stale_scan_evidence():
    """the stored-scan db-sha filter: a stale scan that names ANOTHER database does not make this record 're-scan pending'"""
    r = stage2_profile()
    for sc in (r["short_scan"], r["checks"]["short_scan"]):
        sc.update(verdict="FAIL", odb_sha256="c" * 64)
    x = c(stage2_profile())
    T.drop_unswept(x, r, swept={})
    assert x["excluded"] and x["reason"] == T.NO_PIN_PAIR


def test_a_scan_with_no_verdict_is_not_stale_scan_evidence():
    """the PASS/FAIL verdict filter: only a finished scan can be 'of an older scanner'"""
    r = stage2_profile()
    for sc in (r["short_scan"], r["checks"]["short_scan"]):
        sc.update(verdict="PENDING", scanner_version=1)
    x = c(stage2_profile())
    T.drop_unswept(x, r, swept={})
    assert x["excluded"] and x["reason"] == T.NO_PIN_PAIR


def test_a_stale_scan_of_this_database_is_re_scan_pending_in_either_place():
    for place in ("checks", "top"):
        r = stage2_profile()
        sc = r["checks"]["short_scan"] if place == "checks" else r["short_scan"]
        other = r["short_scan"] if place == "checks" else r["checks"]["short_scan"]
        sc.update(verdict="FAIL", scanner_version=1)
        other.update(verdict="PENDING")
        x = c(stage2_profile())
        T.drop_unswept(x, r, swept={})
        assert x["reason"] == T.NO_PIN_PAIR_RESCAN, place


# TOOLFIX 12-24: a route-DRC receipt must name the record's routed database (UNPROVEN-RECEIPT remark; the unit stays counted)
FRAG = "receipt; receipt for these DB bytes: router /x/route_binding.json"
FOREIGN = "016f78086baf" + "4" * 52


def receipt_rec(binding, db=H):
    r = rec(db=db, source=FRAG)
    r["route"] = {"drc": 0, "binding": binding} if binding is not None else {"drc": 0}
    return r


def test_receipt_of_another_database_is_unproven_remark_only():
    x = c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=FOREIGN)))
    assert x["receipt_binding"].startswith("UNPROVEN-RECEIPT") and "016f78086baf" in x["receipt_binding"]
    assert x["routed"] and x["routed_drc"]          # remark only: nobody leaves the count by this check


def test_receipt_equal_sha_digest_proof_and_missing_binding():
    assert c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=H)))["receipt_binding"] is None
    proof = dict(equal=True, seed_sha=FOREIGN, final_sha=H)
    assert c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=FOREIGN, digest=proof)))["receipt_binding"] is None
    for bad in (dict(equal=True, seed_sha=FOREIGN), dict(equal=False, seed_sha=FOREIGN, final_sha=H), dict(equal=True, final_sha=H)):
        got = c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=FOREIGN, digest=bad)))
        assert got["receipt_binding"].startswith("UNPROVEN-RECEIPT") and got["routed"]
    for b in (None, dict(state="BOUND-RECEIPT"), dict(state="BOUND-RECEIPT", odb_sha256="short")):
        got = c(receipt_rec(b))
        assert got["receipt_binding"].startswith("UNPROVEN-RECEIPT") and got["routed"]
    assert c(rec())["receipt_binding"] is None      # a plain 5_2_route.json count is not a receipt


def test_bound_receipt_state_without_text_fragment_is_examined():
    r = rec(db=H, source="5_2_route.json")
    r["route"] = {"drc": 0, "binding": dict(state="BOUND-RECEIPT", odb_sha256=FOREIGN)}
    assert c(r)["receipt_binding"].startswith("UNPROVEN-RECEIPT")


def test_twelve_char_binding_sha_is_unproven_not_accepted():
    got = c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=H[:12])))
    assert got["receipt_binding"].startswith("UNPROVEN-RECEIPT") and "names no database sha" in got["receipt_binding"]


def test_digest_equal_must_be_the_boolean_true():
    for eq in ("false", "true", 1, "yes"):
        proof = dict(equal=eq, seed_sha=FOREIGN, final_sha=H)
        assert c(receipt_rec(dict(state="BOUND-RECEIPT", odb_sha256=FOREIGN, digest=proof)))["receipt_binding"].startswith("UNPROVEN-RECEIPT")


def test_native_recheck_record_with_another_receipt_sha_gets_no_remark():
    src = "5_2_route.json; receipt for these DB bytes: router /x/route_binding.json"
    r = rec(db=H, source=src)
    r["route"] = {"drc": 0, "drc_source": src, "binding": dict(state="RECHECKED", rechecked_state="RECHECKED", odb_sha256=FOREIGN,
                                                                report_source="5_2_route.json", source=src)}
    x = c(r)
    assert x["receipt_binding"] is None

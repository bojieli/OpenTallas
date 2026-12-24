"""EXPORT-GATE 12-11 (R46-04/06): a NEW HEAD / QC unit is exported SIGNED only with a fresh drc_truth bound to the exported database sha and real = 0."""
import hashlib, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402

SHA = "a" * 64
OTHER = "b" * 64


def u(*truth, **kw):
    return dict(drc_truth=list(truth), **kw)


def t(sha=SHA, real=0, error=None):
    return dict(odb_sha256=sha, real_candidates=real, error=error)


def test_fresh_record_bound_to_sha_with_real_zero_passes():
    assert AE.signed_drc_gate(u(t()), SHA, "s81_head") is None
    assert AE.signed_drc_gate(u(t()), SHA, "qwen_compute") is None


def test_stale_sha_blocks():
    assert AE.signed_drc_gate(u(t(sha=OTHER)), SHA, "s81_head") == "DRC-NOT-RUN"


def test_missing_record_blocks():
    assert AE.signed_drc_gate(u(), SHA, "qwen_compute") == "DRC-NOT-RUN"
    assert AE.signed_drc_gate(dict(), SHA, "qwen_compute") == "DRC-NOT-RUN"


def test_real_above_zero_blocks_even_beside_a_clean_record():
    assert AE.signed_drc_gate(u(t(real=4)), SHA, "s81_head") == "DRC-FAIL real 4"
    assert AE.signed_drc_gate(u(t(real=0), t(real=2)), SHA, "s81_head") == "DRC-FAIL real 2"


def test_not_measured_error_or_bad_count_blocks():
    assert AE.signed_drc_gate(u(t(error="timeout")), SHA, "s81_head") == "DRC-NOT-RUN"
    assert AE.signed_drc_gate(u(t(real=None)), SHA, "s81_head") == "DRC-NOT-RUN"
    assert AE.signed_drc_gate(u(t(real=True)), SHA, "s81_head") == "DRC-NOT-RUN"


def test_other_dies_counted_releases_and_tier_routed_are_not_subject():
    assert AE.signed_drc_gate(u(), SHA, "s81") is None
    assert AE.signed_drc_gate(u(counted=True), SHA, "s81_head") is None
    assert AE.signed_drc_gate(u(tier="ROUTED"), SHA, "qwen_compute") is None


def test_probe_carries_the_gate_evidence(tmp_path):
    compile(AE.PROBE, "probe", "exec")
    root = tmp_path / "w"
    (root / "kit" / "signoff").mkdir(parents=True)
    odb = root / "kit" / "base" / "6_final.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"x" * ((1 << 20) + 5))
    h = hashlib.sha256(odb.read_bytes()).hexdigest()
    r = dict(profile="minimal", verdict="SIGNED", inputs=dict(odb=str(odb), odb_sha256=h),
             checks=dict(setup_tt=dict(verdict="PASS", wns_ps=10.0), hold_ff=dict(verdict="PASS", wns_ps=7.0),
                         drc=dict(verdict="PASS", count=0, source="5_2_route.json"),
                         drc_truth=dict(odb_sha256=h, real_candidates=0),
                         short_scan=dict(verdict="PASS", shorts=0, odb_sha256=h),
                         pg_connectivity=dict(verdict="PASS", macros_without_supply_pin=0, open_macro_supply_iterms=0)))
    (root / "kit" / "signoff" / "signoff.json").write_text(json.dumps(r))
    (root / "kit" / "signoff" / "drc_truth_x.json").write_text(json.dumps(dict(odb_sha256=OTHER, real_candidates=9)))
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    out = subprocess.run([sys.executable, "-I", str(probe), "scan", json.dumps({"hours": 1, "roots": [str(root)]})],
                         capture_output=True, text=True, cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    units = [json.loads(x) for x in out.stdout.splitlines() if x.startswith("{")]
    assert units, out.stderr[-400:]
    x = units[0]
    assert x["netlist"] == dict(lec_shas=[], counts=[])
    assert x["short_sha"] == h and x["routed_ok"] is True and x["drc_count"] == 0
    assert {(d["odb_sha256"], d["real_candidates"]) for d in x["drc_truth"]} == {(h, 0), (OTHER, 9)}
    assert AE.signed_drc_gate(x, h, "s81_head") is None      # the real-9 record is of another database sha: not bound, ignored


def test_netlist_mismatch_blocks_with_its_mark_and_no_identity_does_not():
    assert AE.signed_drc_gate(u(t(), netlist=dict(lec_shas=[OTHER])), SHA, "s81_head", SHA).startswith("NETLIST-MISMATCH")
    assert AE.signed_drc_gate(u(t(), netlist=dict(lec_shas=[SHA])), SHA, "s81_head", SHA) is None
    assert AE.signed_drc_gate(u(t()), SHA, "s81_head", SHA) is None
    assert AE.signed_drc_gate(u(t(), netlist=dict(counts=[dict(instances_in_odb=5, recorded_cells=6)])), SHA, "qwen_compute", SHA).startswith("NETLIST-MISMATCH")


def _stage2_receipt_record(h, landing=True, receipt_sha=None):
    return dict(profile="minimal", verdict="SIGNED", inputs=dict(odb_sha256=h),
                checks=dict(setup_tt=dict(verdict="PASS", wns_ps=10.0), hold_ff=dict(verdict="PASS", wns_ps=7.0),
                            drc=dict(verdict="PASS", count=0, source="receipt; receipt for these DB bytes: router route_binding.json",
                                     binding="BOUND-RECEIPT", odb_sha256=receipt_sha or h),
                            short_scan=dict(verdict="PASS", shorts=0, odb_sha256=h),            # stage-2 summary: no macro_pin_landing here
                            pg_connectivity=dict(verdict="PASS")),
                pg_connectivity=dict(verdict="PASS", macros=4, macros_without_supply_pin=0, open_macro_supply_iterms=0),
                short_scan=dict(verdict="PASS", shorts=0, odb_sha256=h, **({"macro_pin_landing": {"rule": 2, "open_on_suspect": 0, "first": []}} if landing else {})))


def test_routed_ok_reads_the_receipt_layout_and_top_level_landing():
    h = "c" * 64
    r = _stage2_receipt_record(h)
    assert AE.routed_tier_pass(r, receipt_ok=True) is True      # hd_ctl 2504eecda99a layout
    assert AE.routed_tier_pass(r) is False                      # the plain tier predicate still needs a 5_2_route count
    assert AE.routed_tier_pass(_stage2_receipt_record(h, landing=False), receipt_ok=True) is False     # landing result missing everywhere
    assert AE.routed_tier_pass(_stage2_receipt_record(h, receipt_sha="d" * 64), receipt_ok=True) is False   # receipt of another database


def test_present_but_failing_landing_result_is_never_routed():
    h = "c" * 64
    for bad in (dict(rule=2, open_on_suspect=3, first=[]), dict(rule=2, open_on_suspect=0, first=["x"]), dict(rule=2), "FAIL"):
        r = _stage2_receipt_record(h)
        r["short_scan"]["macro_pin_landing"] = bad                       # detailed (top-level) result fails
        assert AE.routed_tier_pass(r, receipt_ok=True) is False, bad
        r = _stage2_receipt_record(h)
        r["checks"]["short_scan"]["macro_pin_landing"] = bad             # stage-1 layout: result inside checks
        assert AE.routed_tier_pass(r, receipt_ok=True) is False, bad
    r = _stage2_receipt_record(h)
    r["short_scan"]["macro_pin_landing"] = dict(rule=2, open_on_suspect=0, first=[])
    assert AE.routed_tier_pass(r, receipt_ok=True) is True


def test_the_exporter_hands_the_window_edge_table_to_the_gate(monkeypatch):
    monkeypatch.setattr(AE, "edge_dismissed", lambda: {SHA: 3})
    assert AE.signed_drc_gate(u(t(real=3)), SHA, "qwen_compute") is None
    assert AE.signed_drc_gate(u(t(real=4)), SHA, "qwen_compute") == "DRC-FAIL real 4"
    assert AE.signed_drc_gate(u(), SHA, "qwen_compute") == "DRC-NOT-RUN"                  # a missing drc_truth is never lifted by a row


def test_an_unreadable_waiver_table_is_no_waiver(monkeypatch, tmp_path):
    import tally_marks
    monkeypatch.setattr(AE, "HOME", str(tmp_path)); monkeypatch.setattr(AE, "_EDGE_CACHE", [])
    monkeypatch.setattr(tally_marks, "edge_dismissed", lambda lanes: (_ for _ in ()).throw(OSError("unreadable")))
    assert AE.edge_dismissed() == {} and AE.signed_drc_gate(u(t(real=1)), SHA, "s81_head") == "DRC-FAIL real 1"


def test_the_hub_drain_reads_a_real_waiver_table_through_the_exporter(monkeypatch, tmp_path):
    """the gate runs in `drain` on the hub (rt tree: every tools file present), not in the archive host's rtx-pull that auto_export_cron.sh stocks; the real table path"""
    import test_tally_marks as TT
    lanes = tmp_path / "coord" / "lanes"; lanes.mkdir(parents=True)
    sha, _ = TT._edge_fixture(lanes, sweep_real=3, total=30)
    monkeypatch.setattr(AE, "HOME", str(tmp_path)); monkeypatch.setattr(AE, "_EDGE_CACHE", [])
    assert AE.edge_dismissed() == {sha: 3}
    assert AE.signed_drc_gate(u(t(sha=sha, real=3)), sha, "qwen_compute") is None
    assert AE.signed_drc_gate(u(t(sha=sha, real=4)), sha, "qwen_compute") == "DRC-FAIL real 4"

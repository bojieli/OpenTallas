"""OWNER 12-12 (receipt rule): the ROUTED tier export accepts a router DRC count from a route-binding receipt (BOUND-RECEIPT whose odb sha equals the short-scan
sha) instead of 5_2_route.json.  Exported as TIER-ROUTED only, never signed; the short scan on that sha, PG and the landing result must still pass."""
import copy, hashlib, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402

H = "c" * 64


def rec(h=H, receipt_sha=None, scan="PASS", shorts=0, pg="PASS", landing=True, drc=0):
    return dict(profile="stage1", verdict="NOT SIGNED", inputs=dict(odb_sha256=h),
                checks=dict(drc=dict(verdict="INFO", count=drc, source="receipt; receipt for these DB bytes: router route_binding.json", binding="BOUND-RECEIPT",
                                     odb_sha256=receipt_sha or h),
                            short_scan=dict(verdict=scan, shorts=shorts, odb_sha256=h), pg_connectivity=dict(verdict=pg)),
                pg_connectivity=dict(verdict=pg, macros=4, macros_without_supply_pin=0, open_macro_supply_iterms=0),
                short_scan=dict(verdict=scan, shorts=shorts, odb_sha256=h, **({"macro_pin_landing": {"rule": 2, "open_on_suspect": 0, "first": []}} if landing else {})))


def test_valid_receipt_is_enqueued_as_a_tier_record(tmp_path):
    so = tmp_path / "kit" / "signoff.json"
    so.parent.mkdir(parents=True)
    so.write_text(json.dumps(rec()))
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp"))


def test_refusals_stay_refusals(tmp_path):
    cases = dict(sha_mismatch=rec(receipt_sha="d" * 64), short_scan_fail=rec(scan="FAIL", shorts=3), short_scan_shorts=rec(shorts=1), pg_fail=rec(pg="FAIL"),
                 no_landing=rec(landing=False))
    for name, r in cases.items():
        so = tmp_path / name / "signoff.json"
        so.parent.mkdir(parents=True)
        so.write_text(json.dumps(r))
        assert AE.enqueue(str(so), spool=str(tmp_path / ("sp_" + name))) is None, name


def test_receipt_without_binding_state_is_refused(tmp_path):
    r = rec()
    r["checks"]["drc"]["binding"] = "UNBOUND"
    so = tmp_path / "u" / "signoff.json"
    so.parent.mkdir(parents=True)
    so.write_text(json.dumps(r))
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp")) is None


def _probe(tmp_path, r, h):
    root = tmp_path / "w"
    (root / "kit" / "signoff").mkdir(parents=True)
    odb = root / "kit" / "base" / "6_final.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"x" * ((1 << 20) + 5))
    real = hashlib.sha256(odb.read_bytes()).hexdigest()
    r = copy.deepcopy(r)
    r["inputs"] = {"odb": str(odb), "odb_sha256": real}
    r["checks"]["drc"]["odb_sha256"] = real
    r["checks"]["short_scan"]["odb_sha256"] = real
    r["short_scan"]["odb_sha256"] = real
    (root / "kit" / "signoff" / "signoff.json").write_text(json.dumps(r))
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    out = subprocess.run([sys.executable, "-I", str(probe), "scan", json.dumps({"hours": 1, "roots": [str(root)]})], capture_output=True, text=True,
                         cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    return [json.loads(x) for x in out.stdout.splitlines() if x.startswith("{")]


def test_probe_exports_a_bound_receipt_record_as_tier_routed_not_signed(tmp_path):
    units = _probe(tmp_path, rec(), H)
    assert units and units[0].get("tier") == "ROUTED" and units[0]["drc_router"] == 0
    assert units[0]["verdict"] != "SIGNED"


def test_signed_record_is_not_turned_into_a_tier_record(tmp_path):
    # a SIGNED R-MINIMAL record keeps its own path (the tier is only for records that are not a clean sign-off)
    r = rec()
    r.update(profile="minimal", verdict="SIGNED")
    r["checks"].update(setup_tt=dict(verdict="PASS", wns_ps=10.0), hold_ff=dict(verdict="PASS", wns_ps=7.0))
    r["checks"]["drc"] = dict(verdict="PASS", count=0, source="5_2_route.json")
    units = _probe(tmp_path, r, H)
    assert units and units[0].get("tier") != "ROUTED"


# ---- COORD 12-12: the receipt tier applies to records NOT on a timing-ECO iteration path, plus named handovers ----
def test_iteration_path_is_refused_at_enqueue_even_with_a_valid_receipt(tmp_path):
    so = tmp_path / "s2close" / "i0_clock" / "eco" / "so_out" / "signoff.json"
    so.parent.mkdir(parents=True)
    so.write_text(json.dumps(rec()))
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp")) is None
    ok = tmp_path / "kit" / "sta2" / "so0" / "signoff.json"
    ok.parent.mkdir(parents=True)
    ok.write_text(json.dumps(rec()))
    assert AE.enqueue(str(ok), spool=str(tmp_path / "sp2"))              # a normal path is still accepted


def _probe_at(tmp_path, sub):
    root = tmp_path / "w"
    sd = root / sub
    sd.mkdir(parents=True)
    odb = root / "base" / "6_final.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"x" * ((1 << 20) + 5))
    real = hashlib.sha256(odb.read_bytes()).hexdigest()
    r = rec()
    r["inputs"] = {"odb": str(odb), "odb_sha256": real}
    for blk in (r["checks"]["drc"], r["checks"]["short_scan"], r["short_scan"]):
        blk["odb_sha256"] = real
    (sd / "signoff.json").write_text(json.dumps(r))
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    out = subprocess.run([sys.executable, "-I", str(probe), "scan", json.dumps({"hours": 1, "roots": [str(root)]})], capture_output=True, text=True,
                         cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    return [json.loads(x) for x in out.stdout.splitlines() if x.startswith("{")]


def test_probe_flags_receipt_only_and_the_iteration_path(tmp_path):
    u = _probe_at(tmp_path, "run/s2close/i3_pads/eco/so_out")[0]
    assert u["tier"] == "ROUTED" and u["tier_receipt"] is True and u["eco_path"] is True
    u2 = _probe_at(tmp_path / "b", "kit/sta2/so0")[0]
    assert u2["tier_receipt"] is True and u2["eco_path"] is False


def test_scope_refuses_iteration_records_unless_named():
    rec_id = "ab" * 32
    u = dict(tier="ROUTED", tier_receipt=True, eco_path=True, record=rec_id)
    assert AE.receipt_scope_err(u, named=[]) != ""
    assert AE.receipt_scope_err(u, named=[rec_id[:12]]) == ""                         # a named handover is accepted, by prefix
    assert AE.receipt_scope_err(dict(u, eco_path=False), named=[]) == ""              # not an iteration path
    assert AE.receipt_scope_err(dict(u, tier_receipt=False), named=[]) == ""          # a 5_2_route count is not affected by the rule
    assert AE.receipt_scope_err(dict(u, record=None), named=["ab"]) != ""


def test_handover_file_reader(tmp_path):
    p = tmp_path / "RECEIPT-HANDOVER.tsv"
    p.write_text("# why\nbd8134ad1db2aaaa\tQC-SWEEP-FIX\nshort\tx\n\nbad8b8b7e08d\tQC-SWEEP-FIX\n")
    assert AE.receipt_handover(str(p)) == ["bd8134ad1db2aaaa", "bad8b8b7e08d"]
    assert AE.receipt_handover(str(tmp_path / "none.tsv")) == []


def test_export_hold_blocks_a_record_on_every_path(tmp_path):
    p = tmp_path / "EXPORT-HOLD.tsv"
    p.write_text("# why\n4a07d37b1c942f58aa\tCOORD 12-12 receipt DRC not signed\nshort\tx\n")
    held = AE.export_hold(str(p))
    assert held == ["4a07d37b1c942f58aa"]
    assert AE.export_hold_err(dict(record="4a07d37b1c942f58aa" + "0" * 46), held) != ""          # held by prefix, any via (spool, scan, counted)
    assert AE.export_hold_err(dict(record="b" * 64), held) == ""
    assert AE.export_hold_err(dict(record=None), held) == ""
    assert AE.export_hold(str(tmp_path / "none.tsv")) == []


def test_export_hold_signed_db_entry_holds_future_signed_records_of_that_database(tmp_path):
    p = tmp_path / "H.tsv"
    p.write_text("signed-db:98a58c711347\tw515\n4a07d37b1c94\trec\n")
    held = AE.export_hold(str(p))
    assert "signed-db:98a58c711347" in held
    sdb = dict(record="1" * 64, odb_sha="98a58c711347" + "0" * 52, verdict="SIGNED")
    assert AE.export_hold_err(sdb, held) != ""                                     # a NEW signed record of the held database
    assert AE.export_hold_err(dict(sdb, verdict="NOT SIGNED"), held) == ""         # the routed tier of that database is not held
    assert AE.export_hold_err(dict(sdb, odb_sha="aa" * 32), held) == ""            # another database
    assert AE.export_hold_err(dict(record="4a07d37b1c94" + "f" * 52, verdict="SIGNED"), held) != ""


def test_spool_triage_sets_a_held_spool_entry_aside(tmp_path, monkeypatch):
    p = tmp_path / "H.tsv"
    p.write_text("4a07d37b1c942f58\twhy\n")
    monkeypatch.setattr(AE, "EXPORT_HOLD", str(p))
    held = dict(host="h1", spool="a.json", signoff="/k/s/signoff.json", record="4a07d37b1c942f58" + "0" * 48, odb="/k/b/6_final.odb", via="spool", spool_age_s=1)
    ok = dict(held, spool="b.json", record="9" * 64)
    keep, aside, drop = AE.spool_triage(dict(units={}, last_scan=0), [held, ok], rows=[])
    assert any(f == "a.json" and "EXPORT-HOLD" in why for f, why in aside.get("h1", []))
    assert not any(c.get("spool") == "a.json" for c in keep)

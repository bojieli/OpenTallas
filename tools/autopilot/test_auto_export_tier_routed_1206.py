"""TIER-ROUTED 12-06: a DRC-open but routed record exports as tier ROUTED only; clean-signoff export rules are unchanged."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
import count_signoff as CS  # noqa: E402

H = "a" * 64


def rec(drc=3, scan="PASS", shorts=0, power="PASS", own=H, scan_sha=H, source="5_2_route.json", tt=10.0):
    r = dict(profile="minimal", verdict="NOT SIGNED", reasons=["drc: FAIL"], inputs=dict(odb_sha256=own) if own else {},
             checks=dict(setup_tt=dict(verdict="PASS", wns_ps=tt), hold_ff=dict(verdict="PASS", wns_ps=7.0),
                         drc=dict(verdict="FAIL", count=drc, source=source),
                         pg_connectivity=dict(verdict=power, macros_without_supply_pin=0, open_macro_supply_iterms=0)))
    if scan:
        r["checks"]["short_scan"] = dict(verdict=scan, shorts=shorts, odb_sha256=scan_sha)
    return r


def test_drc_open_routed_record_meets_tier_and_not_the_clean_rule():
    r = rec()
    assert AE.routed_tier_pass(r) and not AE.metadata_only_pass(r) and not AE.r_minimal_pass(r)


def test_never_counts_as_signed_off():
    r = rec()
    assert not CS.counts_signed(r)
    row = {"src": "AUTO-EXPORT-1118 h:/x TIER-ROUTED[router DRC 3, NOT signed off] NOT SIGNED"}
    assert not CS.index_record_counts({"agidock_signoffs": {"m": r}}, dict(row, meta="m"))


def test_clean_records_do_not_take_the_tier_path_and_rules_unchanged():
    # OWNER tier ruling 12-06 b: router DRC 0 with timing open is a routed record too (it exports as tier ROUTED, never signed off)
    r0 = rec(drc=0, tt=-200.0)
    assert AE.routed_tier_pass(r0) and not AE.r_minimal_pass(r0) and not CS.counts_signed(r0)
    assert not AE.routed_tier_pass(rec(drc=0, source=""))   # unbound / missing 5_2_route.json still fails
    assert not AE.routed_tier_pass(rec(drc=-1))
    assert not AE.routed_tier_pass(rec(drc=0, scan=None))   # DRC 0 does not waive the short scan
    assert not AE.routed_tier_pass(rec(drc=None))           # no count at all
    assert not AE.metadata_only_pass(rec(drc=3))           # the clean gate still refuses DRC != 0
    assert AE.r_minimal_measured(rec(drc=3)) == "DRC 3 != 0"


def test_negative_controls():
    assert not AE.routed_tier_pass(rec(scan=None))                    # no short scan
    assert not AE.routed_tier_pass(rec(scan="FAIL", shorts=2))
    assert not AE.routed_tier_pass(rec(shorts=1))
    assert not AE.routed_tier_pass(rec(scan_sha="short"))             # hashless
    assert not AE.routed_tier_pass(rec(own="b" * 64))                 # hash of another database
    assert not AE.routed_tier_pass(rec(power="FAIL"))                 # unpowered
    assert not AE.routed_tier_pass(rec(source="drc.rpt"))             # router count not from 5_2_route.json
    r = rec()
    del r["checks"]["pg_connectivity"]
    assert not AE.routed_tier_pass(r)                                 # no power evidence


def test_enqueue_spools_it_and_refuses_unscanned(tmp_path):
    so = tmp_path / "kit" / "signoff" / "signoff.json"
    so.parent.mkdir(parents=True)
    so.write_text(json.dumps(rec()))
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp"))
    so.write_text(json.dumps(rec(scan=None)))
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp2")) is None


def test_probe_carries_the_tier_predicate():
    assert "def routed_tier_pass(rec, receipt_ok=False):" in AE.PROBE
    compile(AE.PROBE, "probe", "exec")


def _run_probe(tmp_path, scan_sha_ok=True, drc=3, eco_alias=False):
    import hashlib, subprocess
    root = tmp_path / "w"
    (root / "kit" / "signoff").mkdir(parents=True)
    odb = root / "kit" / "base" / "6_final.odb"
    odb.parent.mkdir(parents=True)
    payload = odb.parent.parent / "6_final_eco.odb" if eco_alias else odb
    payload.write_bytes(b"x" * ((1 << 20) + 5))
    if eco_alias:
        odb.symlink_to(payload)
        (odb.parent / "6_final.spef").write_text("stale pre-ECO parasitics")
    h = hashlib.sha256(odb.read_bytes()).hexdigest()
    r = rec(drc=drc, own=None, scan_sha=h if scan_sha_ok else "e" * 64)
    r["inputs"] = {"odb": str(odb)}
    (root / "kit" / "signoff" / "signoff.json").write_text(json.dumps(r))
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    out = subprocess.run([sys.executable, "-I", str(probe), "scan", json.dumps({"hours": 1, "roots": [str(root)]})],
                         capture_output=True, text=True, cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    return [json.loads(x) for x in out.stdout.splitlines() if x.startswith("{")], out.stderr[-300:]


def test_probe_exports_drc_open_record_as_tier_routed_only(tmp_path):
    units, err = _run_probe(tmp_path)
    assert units and units[0].get("tier") == "ROUTED" and units[0]["drc_router"] == 3, err
    assert not CS.counts_signed(json.loads(open(units[0]["signoff"]).read()))


def test_probe_refuses_when_scan_is_of_another_database(tmp_path):
    units, _ = _run_probe(tmp_path, scan_sha_ok=False)
    assert not units


def test_block_rail_obligation_is_powered_only_with_no_rejection():
    def rail(rejected=0, verdict="REPORT"):
        r = rec()
        r["checks"]["pg_connectivity"].update(verdict=verdict, finding_verdict="PASS-WITH-BLOCK-RAIL-OBLIGATION",
                                             block_rail_obligation=dict(accepted=5, rejected=rejected, listed=5 + rejected))
        return r
    assert AE.routed_tier_pass(rail())
    assert not AE.routed_tier_pass(rail(rejected=1)) and not AE.routed_tier_pass(rail(verdict="FAIL"))


def test_probe_keeps_canonical_member_of_eco_database(tmp_path):
    units, err = _run_probe(tmp_path, eco_alias=True)
    assert len(units) == 1, err
    unit = units[0]
    assert unit["odb"].endswith("6_final_eco.odb")
    database_members = [(d, f) for d, f in unit["files"] if f.startswith("6_final.")]
    assert database_members == [(os.path.join(os.path.dirname(unit["odb"]), "base"), "6_final.odb")]

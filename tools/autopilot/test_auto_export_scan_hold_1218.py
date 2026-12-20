"""SCAN-HOLD 12-18: a stage-1 record written with OT_AUTO_EXPORT=0 is exported only through the spool (its lane's own enqueue), never by the drain's
host scan.  kv3_pv_v3ne's 96 nm re-trim record (epyc14 .../t96/kv3_pv_v3ne/kit/stage1_bf_20261218_165719) was run with OT_AUTO_EXPORT=0 and the scan
exported it at 11:58 PST 12-18, before its gate.

Every test runs the real writer (signoff.stage1_record) and the real host probe text (auto_export.PROBE in a subprocess), so the marker the writer puts in
the record is the marker the probe reads."""
import hashlib, json, os, subprocess, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import auto_export as AE  # noqa: E402
import signoff as SO  # noqa: E402

SPOOL_REL = Path(".local/state/ot-auto-export/spool")


def _stage1(tmp_path, monkeypatch, gated):
    """a routed kit (real >1 MB 6_final.odb) and its stage-1 record written by signoff.stage1_record, with or without OT_AUTO_EXPORT=0"""
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    odb = base / "6_final.odb"
    odb.write_bytes(os.urandom(64) + b"x" * ((1 << 20) + 5))
    sha = hashlib.sha256(odb.read_bytes()).hexdigest()
    m = kit / "5_2_route.json"
    m.write_text(json.dumps({"detailedroute__route__drc_errors": 0}))
    disc = dict(base=str(base), odb=str(odb), kit=str(kit), design="d", metrics={"5_2_route.json": str(m)}, record=None)
    monkeypatch.setenv("OT_STAGE1_DRC_TRUTH", "0")                  # no docker DRC classifier in a unit test
    if gated:
        monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    else:
        monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    scan = lambda d, out, image, docker: dict(verdict="PASS", shorts=0, odb_sha256=sha, shapes=10)
    pg = lambda d, out, image, docker: dict(verdict="PASS", macros_without_supply_pin=0, open_macro_supply_iterms=0)
    out = kit / "stage1_bf_20261218_165719"
    rec = SO.stage1_record(disc, out, scan=scan, pg=pg)
    monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    assert rec["tier"] == "ROUTED"
    return out / "signoff.json", rec


def _probe(tmp_path, mode, arg):
    p = tmp_path / "probe.py"
    p.write_text(AE.PROBE)
    r = subprocess.run([sys.executable, "-I", str(p), mode, json.dumps(arg)], capture_output=True, text=True, cwd=str(tmp_path),
                       env=dict(os.environ, HOME=str(tmp_path)), timeout=300)
    rows = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
    if r.returncode != 0 and not rows:
        pytest.skip("probe needs its host environment: " + r.stderr[-300:])
    return rows


def _scan(tmp_path, so):
    return [u for u in _probe(tmp_path, "scan", dict(hours=1, roots=[str(tmp_path / "kit")])) if u.get("signoff") == str(so)]


# ---- the writer ---------------------------------------------------------------------------------------------------------------------------
def test_gated_stage1_record_carries_the_scan_marker(tmp_path, monkeypatch):
    so, rec = _stage1(tmp_path, monkeypatch, gated=True)
    stored = json.loads(so.read_text())
    assert stored["auto_export"]["scan"] is False and stored["auto_export"]["reason"] == "OT_AUTO_EXPORT=0"
    assert AE.routed_tier_pass(stored) is True                     # still a ROUTED record; only the scan is held


def test_ordinary_stage1_record_has_no_marker(tmp_path, monkeypatch):
    so, rec = _stage1(tmp_path, monkeypatch, gated=False)
    assert "auto_export" not in json.loads(so.read_text())


# ---- the host scan ------------------------------------------------------------------------------------------------------------------------
def test_scan_skips_a_record_its_lane_did_not_enqueue(tmp_path, monkeypatch):
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    units = _scan(tmp_path, so)
    assert len(units) == 1, units                                   # reported, so the drain logs why
    u = units[0]
    assert u["lane_hold"] == "OT_AUTO_EXPORT=0"
    assert "not enqueued by its lane (OT_AUTO_EXPORT=0)" in u["err"]  # pick() drops any unit with err
    assert u["record"] == hashlib.sha256(so.read_bytes()).hexdigest()
    assert "odb" not in u                                           # never got as far as an export unit


def test_scan_collects_an_ordinary_record(tmp_path, monkeypatch):
    so, _ = _stage1(tmp_path, monkeypatch, gated=False)
    units = _scan(tmp_path, so)
    assert len(units) == 1 and "err" not in units[0], units
    assert units[0]["tier"] == "ROUTED" and not units[0].get("lane_hold")


def test_routed_kit_pass_also_skips_it(tmp_path, monkeypatch):
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    st = _probe(tmp_path, "stage1", dict(paths=[str(tmp_path / "kit")]))
    assert len(st) == 1 and st[0]["lane_hold"] == "OT_AUTO_EXPORT=0" and "err" in st[0], st


def _counted_probe(tmp_path):
    return lambda h, mode, arg: _probe(tmp_path, mode, arg)


def test_counted_sweep_exports_a_marked_record_the_scan_skips(tmp_path, monkeypatch):
    """review 306 (2): a counted name whose only ref is a marked stage-1 record is still exported by the counted sweep; the scan still skips it"""
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    assert _scan(tmp_path, so)[0].get("lane_hold")                                       # scan direction: held
    L = dict(units={})
    got = AE.collect_counted(L, ["h1"], refs={("kv", "kv3_pv_v3ne", "t"): [("h1", str(so))]}, probe_fn=_counted_probe(tmp_path))
    assert len(got) == 1, got                                                           # counted direction: exported
    u = got[0]
    assert "err" not in u and not u.get("lane_hold") and u["via"] == "count" and u["tier"] == "ROUTED"
    assert u["record"] == hashlib.sha256(so.read_bytes()).hexdigest()


def test_evidence_backfill_of_an_exported_marked_record_still_lists_its_files(tmp_path, monkeypatch):
    """review 306 (1): the evidence backfill probes records already exported (via the spool); the marker must not empty their file list"""
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    (tmp_path / "kit" / "land_slots.json").write_text("{}")
    ev = _probe(tmp_path, "evidence", dict(signoff=str(so)))
    assert len(ev) == 1 and ev[0]["err"] is None, ev
    assert any(f[1] == "land_slots.json" for f in ev[0]["files"]), ev


@pytest.mark.parametrize("marker", [dict(reason="OT_AUTO_EXPORT=0"), dict(scan=True, reason="x"), dict(scan=0), dict(scan=None), "scan false"])
def test_only_an_explicit_scan_false_holds(tmp_path, monkeypatch, marker):
    """review 306 (6): a marker dict without scan, with a truthy / other falsy scan value, or a non-dict marker does not hold the record"""
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    r = json.loads(so.read_text())
    r["auto_export"] = marker
    so.write_text(json.dumps(r))
    units = _scan(tmp_path, so)
    assert len(units) == 1 and "err" not in units[0] and not units[0].get("lane_hold"), units


# ---- the drain's log line (pick) -------------------------------------------------------------------------------------------------------
def test_lane_hold_is_logged_once_per_record_and_spool_skips_every_tick():
    """review 306 (3): pick() names a lane-held record once (ledger lane_hold_said by record sha), not on every tick"""
    L = dict(units={})
    held = dict(via="scan", host="epyc14", signoff="/k/stage1_bf/signoff.json", record="ab" * 32, lane_hold="OT_AUTO_EXPORT=0",
                err="not enqueued by its lane (OT_AUTO_EXPORT=0): the host scan does not export it; the lane's own enqueue does")
    line = AE.skip_note(L, dict(held), now=1000.0)
    assert line and "epyc14:/k/stage1_bf/signoff.json" in line and "not enqueued by its lane (OT_AUTO_EXPORT=0)" in line and "abababab" in line
    assert AE.skip_note(L, dict(held, via="stage1"), now=1300.0) is None                # same record, next tick / other pass: quiet
    assert AE.skip_note(L, dict(held, record="cd" * 32), now=1300.0)                    # another held record: named once too
    assert AE.skip_note(L, dict(held), now=1000.0 + AE.LANE_HOLD_SAY_S + 1)             # still held a week later: reminded
    sp = dict(via="spool", host="h1", signoff="/s/signoff.json", err="no routed DB")
    assert AE.skip_note(L, sp) == "spool h1:/s/signoff.json skipped: no routed DB"
    assert AE.skip_note(L, sp) == "spool h1:/s/signoff.json skipped: no routed DB"       # spool skips: every tick, as before
    assert AE.skip_note(L, dict(via="scan", host="h1", signoff="/x", err="not R-MINIMAL SIGNED")) is None     # ordinary scan skips: silent, as before


def test_pick_logs_through_skip_note():
    src = open(AE.__file__).read()
    body = src[src.index("    def pick(cands):"):src.index("    def export_one(u):")]
    assert "_line = skip_note(L, u)" in body and "say(_line)" in body


# ---- the lane's own enqueue still exports it -------------------------------------------------------------------------------------------
def test_explicit_enqueue_of_a_held_record_goes_through_the_spool(tmp_path, monkeypatch):
    so, rec = _stage1(tmp_path, monkeypatch, gated=True)
    spool = tmp_path / SPOOL_REL
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(spool))
    monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    p = SO.auto_export_enqueue(so, json.loads(so.read_text()))     # the lane, after its gate
    assert p and json.loads(Path(p).read_text())["record"] == hashlib.sha256(so.read_bytes()).hexdigest()
    units = _probe(tmp_path, "spool", {})
    assert len(units) == 1, units
    u = units[0]
    assert "err" not in u and not u.get("lane_hold"), u            # the spool path never reads the marker
    assert u["tier"] == "ROUTED" and u["signoff"] == os.path.realpath(so)
    # and the hub-side enqueue takes it too
    assert AE.enqueue(str(so), spool=str(tmp_path / "sp2"))


def test_gated_run_itself_does_not_spool(tmp_path, monkeypatch):
    so, rec = _stage1(tmp_path, monkeypatch, gated=True)
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "sp"))
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    assert SO.auto_export_enqueue(so, rec) is None


def test_export_hold_still_holds_a_spooled_record(tmp_path, monkeypatch):
    """EXPORT-HOLD.tsv is unchanged: a record on it is set aside from the spool, marker or not"""
    so, _ = _stage1(tmp_path, monkeypatch, gated=True)
    sha = hashlib.sha256(so.read_bytes()).hexdigest()
    h = tmp_path / "H.tsv"
    h.write_text(sha[:16] + "\twhy\n")
    monkeypatch.setattr(AE, "EXPORT_HOLD", str(h))
    u = dict(host="h1", spool="a.json", signoff=str(so), record=sha, odb="/k/b/6_final.odb", via="spool", spool_age_s=1)
    keep, aside, drop = AE.spool_triage(dict(units={}, last_scan=0), [u], rows=[])
    assert not keep and any("EXPORT-HOLD" in why for f, why in aside.get("h1", []))

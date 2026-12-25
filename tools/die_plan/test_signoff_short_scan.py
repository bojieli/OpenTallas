"""LIB-INTEG 12-05: the all-layer database short scan (odb_short_scan.py) is a sign-off gate for new records.
Positive: a scan that ran and found 0 leaves a SIGNED record SIGNED.  Negative: shorts, a scan that did not run, a
missing result: NOT SIGNED under both profiles.  Records from before the gate are unchanged.
No docker: run_short_scan() is driven with a fake docker command."""
import json
import stat
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff  # noqa: E402
import signoff_profile as SP  # noqa: E402
from test_signoff import record  # noqa: E402

# the first of the 6 real M2 shorts of QC sle_hc0 pvcaa93304 record c72dabec9742 (ECO-SHORT 12-05)
SITE = dict(cls="net", layer="M2", a="clknet_leaf_16_clk_t127", b="net107931", bbox_um=[138.667, 11.376, 138.731, 11.394])


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_SIGNOFF_PROFILE", "OT_DIE_PERIOD_PS", "OT_FLOW_TAG", "OT_SHORT_SCAN_TOOL"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")


def report(shorts=0, shapes=1000, wired=10):
    return dict(scanner_version=signoff.SHORT_SCAN_SCANNER_VERSION, shapes=shapes, shorts=shorts, short_pairs=shorts, per_layer={"M2": {}, "M5": {}},
                stats=dict(wired=wired, fixed_wired=2), sites=[SITE] * shorts)


def new_record(rep=None, rc=0, result=True):
    """a record of a new sign-off run in which every other check passes"""
    rec = record()
    rec["policy"]["short_scan"] = "required"
    if result:
        rec["short_scan"] = signoff.short_scan_result(rep, rc, odb_sha256="ab" * 32)
    return rec


def reasons(rec):
    return [r for r in rec["reasons"] if r.startswith("short_scan:")]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_clean_scan_signs(monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    rec = signoff.evaluate(new_record(report(0)))
    assert rec["checks"]["short_scan"]["verdict"] == "PASS" and rec["checks"]["short_scan"]["shorts"] == 0
    assert rec["verdict"] == "SIGNED" and not reasons(rec), rec["reasons"]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_short_blocks_a_router_zero(monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    rec = signoff.evaluate(new_record(report(6)))
    assert rec["checks"]["drc"]["verdict"] == "PASS"          # the router's count is 0
    assert rec["checks"]["short_scan"]["verdict"] == "FAIL" and rec["checks"]["short_scan"]["shorts"] == 6
    assert rec["verdict"] == "NOT SIGNED" and len(reasons(rec)) == 1, rec["reasons"]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
@pytest.mark.parametrize("kw", [dict(rep=None, rc=2), dict(rep=report(0), rc=137), dict(rep=report(0, shapes=0)),
                                dict(rep=report(0, wired=0)), dict(result=False)])
def test_scan_that_did_not_run_is_never_zero(monkeypatch, profile, kw):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    rec = signoff.evaluate(new_record(**kw))
    assert rec["checks"]["short_scan"]["verdict"] == "NOT RUN" and rec["checks"]["short_scan"]["shorts"] is None
    assert rec["verdict"] == "NOT SIGNED" and len(reasons(rec)) == 1, rec["reasons"]


def test_record_from_before_the_gate_is_unchanged():
    rec = signoff.evaluate(record())
    assert "short_scan" not in rec["checks"] and rec["verdict"] == "SIGNED"


def test_reevaluation_is_stable_and_profile_apply_alone_keeps_the_gate():
    rec = signoff.evaluate(new_record(report(1)))
    again = signoff.evaluate(rec)
    assert again["verdict"] == "NOT SIGNED" and len(reasons(again)) == 1
    SP.apply(again, "minimal")                                 # period_resign path: profile hook without evaluate()
    assert again["verdict"] == "NOT SIGNED" and len(reasons(again)) == 1


def test_a_pass_claim_with_a_nonzero_count_is_not_a_pass():
    rec = new_record(report(0))
    rec["short_scan"]["shorts"] = 3
    assert signoff.evaluate(rec)["checks"]["short_scan"]["verdict"] == "FAIL"


def fake_docker(tmp, rep, rc=0):
    """a docker stand-in: writes the report into the /out mount"""
    f = tmp / "docker.py"
    f.write_text("#!%s\nimport sys, json\nrep = %r\nout = [a for a in sys.argv if a.endswith(':/out')][0][:-5]\n"
                 "assert any(a.startswith('OT_SHORT_SCAN_ARGS=/input.odb ') and '--min-wired-frac' in a and '--no-macro' not in a for a in sys.argv)   # REVIEW-R22: macro and cell pins loaded\n"
                 "if rep is not None:\n    open(out + '/short_scan.json', 'w').write(json.dumps(rep))\nsys.exit(%d)\n"
                 % (sys.executable, rep, rc))
    f.chmod(f.stat().st_mode | stat.S_IXUSR)
    return str(f)


def disc(tmp):
    db = tmp / "6_final.odb"
    db.write_bytes(b"odb")
    return dict(odb=str(db), base=str(tmp), kit=None)


@pytest.mark.parametrize("rep,rc,want", [(report(0), 0, "PASS"), (report(2), 0, "FAIL"), (None, 2, "NOT RUN")])
def test_run_short_scan(tmp_path, rep, rc, want):
    r = signoff.run_short_scan(disc(tmp_path), tmp_path / "so", docker=fake_docker(tmp_path, rep, rc))
    assert r["verdict"] == want, r
    assert r["odb_sha256"] and (tmp_path / "so" / "short_scan" / "odb_short_scan.py").is_file()


def test_a_stale_report_is_never_reused(tmp_path):
    d, so = disc(tmp_path), tmp_path / "so"
    assert signoff.run_short_scan(d, so, docker=fake_docker(tmp_path, report(0)))["verdict"] == "PASS"
    assert signoff.run_short_scan(d, so, docker=fake_docker(tmp_path, None, 0))["verdict"] == "NOT RUN"


def test_missing_database_or_tool_is_not_run(tmp_path, monkeypatch):
    assert signoff.run_short_scan(dict(odb=str(tmp_path / "no.odb"), base=str(tmp_path)), tmp_path / "so")["verdict"] == "NOT RUN"
    monkeypatch.setattr(signoff, "short_scan_tool", lambda: None)
    r = signoff.run_short_scan(disc(tmp_path), tmp_path / "so")
    assert r["verdict"] == "NOT RUN" and "bundle" in r["reason"]


def test_bundle_carries_the_scanner(tmp_path):
    assert "odb_short_scan.py" in signoff.copy_signoff_bundle(tmp_path / "kit")
    assert (tmp_path / "kit" / "odb_short_scan.py").is_file()


def test_short_scan_gets_the_kit_pins_json(tmp_path):
    pj = tmp_path / "pins.json"
    pj.write_text(json.dumps([dict(bus="a", bit=0)] * 3))
    m, args, label = signoff.short_scan_pin_args(dict(pins=str(pj)))
    assert "/pins.json:ro" in m and args == " --pins-json /pins.json" and label == "pins.json"
    d = disc(tmp_path) | dict(pins=str(pj))
    f = tmp_path / "docker2.py"
    f.write_text("#!%s\nimport sys, json\nassert any(a.startswith('OT_SHORT_SCAN_ARGS=') and '--pins-json /pins.json' in a for a in sys.argv)\n"
                 "assert any(a.endswith(':/pins.json:ro') for a in sys.argv)\nout = [a for a in sys.argv if a.endswith(':/out')][0][:-5]\n"
                 "open(out + '/short_scan.json', 'w').write(json.dumps(%r))\n" % (sys.executable, report(0)))
    f.chmod(f.stat().st_mode | stat.S_IXUSR)
    r = signoff.run_short_scan(d, tmp_path / "so", docker=str(f))
    assert r["verdict"] == "PASS" and r["pins_expected"] == "pins.json"


def test_short_scan_without_pins_json_is_unknown_and_continues(tmp_path, capsys):
    assert signoff.short_scan_pin_args(dict(pins=None)) == ("", "", "unknown")
    assert signoff.short_scan_pin_args(dict(pins=str(tmp_path / "missing.json")))[2] == "unknown"
    r = signoff.run_short_scan(disc(tmp_path), tmp_path / "so", docker=fake_docker(tmp_path, report(0), 0))
    assert r["verdict"] == "PASS" and r["pins_expected"] == "unknown"
    assert "pins expected: unknown" in capsys.readouterr().out


def test_legacy_records_are_not_rejudged_as_fresh_scans():
    rec = new_record(report(0))
    rec["short_scan"]["scanner_version"] = 2
    assert signoff.evaluate(rec)["checks"]["short_scan"]["verdict"] == "PASS"
    old = dict(report(0), scanner_version=2)
    assert signoff.evaluate(new_record(old))["checks"]["short_scan"]["verdict"] == "NOT RUN"
    assert signoff.short_scan_result(dict(report(1), scanner_version=2), 0)["verdict"] == "FAIL"

"""SCANNER-KEY 12-16 (follow-up to #132): a stored short-scan result is reused only if THIS scanner made it.

#132 made an unchecked die_pads scan not-clean, but a stored verdict is not re-evaluated and the reuse key was the database sha plus
rule numbers, none of which a scanner fix moves: the 3 records that read PASS on a scan that checked nothing kept that PASS for ever.
The key now includes odb_short_scan.SCANNER_VERSION.  A result without it (every scan before this change) is scanned again.
    python3 -m pytest -q tools/die_plan/test_scanner_version_reuse.py"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as O  # noqa: E402
import signoff as SO  # noqa: E402
from test_odb_short_scan_pins import run  # noqa: E402


def test_the_two_copies_of_the_version_agree():
    """signoff.py runs without the scanner module (the scan runs in a container); its copy is pinned to the scanner's"""
    assert SO.SHORT_SCAN_SCANNER_VERSION == O.SCANNER_VERSION and isinstance(O.SCANNER_VERSION, int) and O.SCANNER_VERSION >= 1


def test_the_scanner_writes_its_version_into_the_report(tmp_path):
    """breaks if main() stops stamping the report"""
    rc, rep = run(tmp_path)
    assert rep["scanner_version"] == O.SCANNER_VERSION


def report(version, shorts=0):
    rep = dict(shapes=1000, shorts=shorts, short_pairs=shorts, per_layer={"M2": {}},
               stats=dict(wired=10, fixed_wired=2), sites=[dict(cls="net", layer="M2", a="a", b="b", bbox_um=[0, 0, 1, 1])] * shorts)
    if version is not None:
        rep["scanner_version"] = version
    return rep


@pytest.mark.parametrize("shorts, verdict", [(0, "PASS"), (6, "FAIL")])
def test_the_record_carries_the_version_the_scanner_reported(shorts, verdict):
    """breaks if scanner_version is dropped from the PASS copy or from the FAIL copy of short_scan_result"""
    r = SO.short_scan_result(report(O.SCANNER_VERSION, shorts), 0, odb_sha256="ab" * 32)
    assert r["verdict"] == verdict and r["scanner_version"] == O.SCANNER_VERSION


def test_the_record_carries_the_scanners_version_not_the_signers():
    """an old scanner in an old bundle must not be stamped current by a new signoff.py: the number comes from the report"""
    assert SO.short_scan_result(report(None), 0, odb_sha256="ab" * 32)["scanner_version"] is None
    assert SO.short_scan_result(report(0), 0, odb_sha256="ab" * 32)["scanner_version"] == 0


def cached(tmp_path, **scan):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed")
    sha = SO._sha_file(odb)
    (tmp_path / "stage1").mkdir(exist_ok=True)
    ss = dict(verdict="PASS", shorts=0, odb_sha256=sha, macro_pin_landing=dict(rule=2), macro_pin_contact=dict(rule=1), **scan)
    (tmp_path / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), checks=dict(short_scan=ss))))
    return SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))


def test_a_scan_by_the_current_scanner_is_reused(tmp_path):
    assert "short_scan" in cached(tmp_path, scanner_version=O.SCANNER_VERSION)


def test_a_scan_with_no_version_is_scanned_again(tmp_path):
    """the case the follow-up exists for: every record written before this change, vacuous PASS included.
    Breaks if the version term is dropped from the reuse rule."""
    assert "short_scan" not in cached(tmp_path)


@pytest.mark.parametrize("version", [0, O.SCANNER_VERSION - 1, O.SCANNER_VERSION + 1, None, "1"])
def test_a_scan_by_another_scanner_is_scanned_again(tmp_path, version):
    assert "short_scan" not in cached(tmp_path, scanner_version=version)


def test_a_failing_scan_by_an_old_scanner_is_scanned_again_too(tmp_path):
    """a FAIL is not trusted past a scanner fix either: the fix may clear it"""
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed")
    sha = SO._sha_file(odb)
    (tmp_path / "stage1").mkdir()
    ss = dict(verdict="FAIL", shorts=3, odb_sha256=sha, macro_pin_landing=dict(rule=2))
    (tmp_path / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), checks=dict(short_scan=ss))))
    assert "short_scan" not in SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))


def test_the_record_of_a_gate_failure_carries_the_version_too():
    """short_scan_result has three copies; this is the one taken when a gate (here the macro landing) fails with 0 shorts.
    Breaks if scanner_version is dropped from the `bad` copy."""
    rep = report(O.SCANNER_VERSION)
    rep["stats"]["macro_pin_landing"] = dict(rule=2, open_on_suspect=2, checked=5)
    r = SO.short_scan_result(rep, 0, odb_sha256="ab" * 32)
    assert r["verdict"] == "FAIL" and "macro_pin" in r["reason"] and r["scanner_version"] == O.SCANNER_VERSION


@pytest.mark.parametrize("version", [None, 2, str(O.SCANNER_VERSION), float(O.SCANNER_VERSION), O.SCANNER_VERSION + 1])
def test_pre_rect_or_unknown_scanner_cannot_issue_a_fresh_pass(tmp_path, version):
    assert O.SCANNER_VERSION >= 3
    result = SO.short_scan_result(report(version), 0)
    assert result["verdict"] == "NOT RUN" and result["shorts"] is None
    assert result["scanner_version"] == version and "version" in result["reason"]
    assert "short_scan" not in cached(tmp_path, scanner_version=version)


def test_mixed_kit_skips_pre_rect_copy_and_refuses_stale_fallback(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_SHORT_SCAN_TOOL", raising=False)
    monkeypatch.setattr(SO, "HERE", tmp_path)
    old = tmp_path / SO.SHORT_SCAN_TOOL
    old.write_text("SCANNER_VERSION = 2\n")
    current = Path(O.__file__)
    assert SO.short_scan_tool(current) == current
    assert SO.short_scan_tool(old) is None
    old.write_text("# no scanner version\n")
    assert SO.short_scan_tool(current) == current
    monkeypatch.setenv("OT_SHORT_SCAN_TOOL", str(old))
    assert SO.short_scan_tool(current) is None  # never silently bypass an explicit override


def test_exec_report_is_checked_even_after_current_tool_selection(tmp_path, monkeypatch):
    from test_signoff_short_scan import disc, fake_docker
    monkeypatch.delenv("OT_SHORT_SCAN_TOOL", raising=False)
    monkeypatch.setattr(SO, "HERE", tmp_path)
    (tmp_path / SO.SHORT_SCAN_TOOL).write_text("SCANNER_VERSION = 2\n")
    monkeypatch.setattr(SO, "SHORT_SCAN_FALLBACK", O.__file__)
    out = tmp_path / "out"
    for version, want in ((O.SCANNER_VERSION, "PASS"), (2, "NOT RUN"), (None, "NOT RUN")):
        result = SO.run_short_scan(disc(tmp_path), out, docker=fake_docker(tmp_path, report(version)))
        assert result["verdict"] == want and result["scanner_version"] == version, result
        assert result["tool_sha256"] == SO._sha_file(O.__file__)


@pytest.mark.parametrize("verdict", ["PASS", "FAIL"])
def test_pg_reuse_requires_current_tcl_and_this_database(tmp_path, verdict):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed")
    sha = SO._sha_file(odb)
    tcl = SO._sha_file(SO.HERE / "pg_connectivity.tcl")
    assert tcl == SO.PG_CONNECTIVITY_TCL_SHA256  # review extractor changes before updating the signer pin
    stage = tmp_path / "stage1"
    stage.mkdir()
    for db, script, expected in ((sha, tcl, True), ("old", tcl, False), (sha, "stale", False), (sha, None, False)):
        pg = dict(verdict=verdict, odb_sha256=db)
        if script:
            pg["tcl_sha256"] = script
        (stage / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), pg_connectivity=pg)))
        got = SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))
        assert ("pg_connectivity" in got) == expected, got

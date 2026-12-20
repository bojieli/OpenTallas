"""M9 route-only provenance on the real full-row and waiver paths."""
import hashlib
import json
import os
from pathlib import Path

import pytest

import test_m11_exception as T
from test_m11_exception import env, hub, stopped  # noqa: F401


@pytest.mark.parametrize("change", [
    None, b"{", b"[]", {"schema": "other"}, {"start": "place"},
    {"reused_steps": ["synth", "floorplan", "place"]},
    {"reused_steps": "cts"}, {"reused_steps": ["synth", "floorplan", "place", "cts", "grt"]},
])
def test_bad_resume(env, capsys, change):
    _, arm, m9, ledger = env
    p = m9 / "resume.json"
    before = ledger.read_bytes()
    if change is None:
        p.unlink()
    else:
        p.write_bytes(change if isinstance(change, bytes) else json.dumps({**json.loads(p.read_text()), **change}).encode())
        os.utime(p, (1_700_000, 1_700_000))
    assert "resume.json" in T.refused(capsys, "M9-PAIR", T.add(arm, m9, ledger))
    assert ledger.read_bytes() == before


@pytest.mark.parametrize("stage", ["1_synth.v", "2_floorplan.odb", "3_place.odb", "4_cts.sdc", "3_5_place_dp.log"])
@pytest.mark.parametrize("remote", [False, True])
def test_regenerated_after_resume_even_before_log(env, capsys, stage, remote):
    _, arm, m9, ledger = env
    directory = (m9 / T.GRT9).parent if stage.endswith(".log") else Path(T.X.placed_db(str(m9))).parent
    path = directory / stage
    path.write_text("rerun")
    ns = (m9 / "resume.json").stat().st_mtime_ns + 1
    os.utime(path, ns=(ns, ns))
    before = ledger.read_bytes()
    rc = T.add(arm, m9, ledger, fs9=T.ssh_as("epyc14") if remote else None)
    assert stage in T.refused(capsys, "M9-PAIR", rc)
    assert ledger.read_bytes() == before


def test_postdated_resume(env, capsys):
    _, arm, m9, ledger = env
    os.utime(m9 / "resume.json", (3_000_000, 3_000_000))
    assert "newer than" in T.refused(capsys, "M9-PAIR", T.add(arm, m9, ledger))


def test_row_identifies_both_cts_and_resume(env, capsys):
    _, arm, m9, ledger = env
    assert T.add(arm, m9, ledger) == 0, capsys.readouterr().err
    row = ledger.read_text().splitlines()[-1]
    for kit, label in [(arm, "same base 4_cts.odb"), (m9, "M9 4_cts.odb")]:
        assert label + " sha256 " + hashlib.sha256(Path(T.X.placed_db(str(kit))).read_bytes()).hexdigest() in row
    assert "resume.json sha256 " + hashlib.sha256((m9 / "resume.json").read_bytes()).hexdigest() in row


def test_waiver_requires_resume(stopped, capsys):
    _, arm, m9, ledger = stopped
    (m9 / "resume.json").unlink()
    assert "resume.json" in T.refused(capsys, "M9-PAIR", T.waive(arm, m9, ledger))


@pytest.mark.parametrize("layer", ["M11", "M9bad"])
def test_last_layer_after_stop_is_checked(stopped, capsys, layer):
    root, arm, m9, ledger = stopped
    log = m9 / T.GRT9
    stamp = log.stat().st_mtime_ns
    with log.open("a") as f:
        f.write("\n[INFO GRT-0021] Max routing layer: " + layer + "\n")
    os.utime(log, ns=(stamp, stamp))
    T.auth_row(root, m9)
    assert "GRT-0021" in T.refused(capsys, "M9-PAIR", T.waive(arm, m9, ledger))


def test_newer_report_also_invalidates_reuse(env, capsys):
    _, arm, m9, ledger = env
    reports = m9 / "run/reports/asap7/dp_x/base"
    reports.mkdir(parents=True)
    (reports / "3_place.rpt").write_text("rerun")
    assert "3_place.rpt" in T.refused(capsys, "M9-PAIR", T.add(arm, m9, ledger))


def test_t7_grt_resume_has_no_synth_entry(env, capsys):
    _, arm, m9, ledger = env
    rec = m9 / "resume.json"
    rec.write_text(json.dumps({**json.loads(rec.read_text()), "reused_steps": ["floorplan", "place", "cts"]}))
    os.utime(rec, (1_700_000, 1_700_000))
    assert T.add(arm, m9, ledger) == 0, capsys.readouterr().err
    assert T.X.strict_status(str(ledger))[0][1] == "PASS"


@pytest.mark.parametrize("change", ["resume", "both CTS", "M9 hash", "M11 hash", "missing resume hash"])
def test_status_compares_recorded_evidence(env, capsys, change):
    _, arm, m9, ledger = env
    assert T.add(arm, m9, ledger) == 0, capsys.readouterr().err
    assert T.X.strict_status(str(ledger))[0][1] == "PASS"
    if change == "resume":
        rec = m9 / "resume.json"
        rec.write_text(json.dumps({**json.loads(rec.read_text()), "why": "another run"}))
        os.utime(rec, (1_700_000, 1_700_000))
    elif change == "both CTS":
        for kit in (m9, arm):
            path = Path(T.X.placed_db(str(kit)))
            path.write_bytes(b"other database")
            os.utime(path, (1_500_000, 1_500_000))
    else:
        label = {"M9 hash": "M9 4_cts.odb sha256 ", "M11 hash": "same base 4_cts.odb sha256 ",
                 "missing resume hash": "resume.json sha256 "}[change]
        ledger.write_text(ledger.read_text().replace(label, label + "wrong" if change != "missing resume hash" else ""))
    before = ledger.read_bytes()
    _, status, detail = T.X.strict_status(str(ledger))[0]
    assert status == "FAIL" and "recorded" in detail
    assert before == ledger.read_bytes()


def test_waiver_status_checks_the_stopped_cite(stopped, capsys):
    _, arm, m9, ledger = stopped
    assert T.waive(arm, m9, ledger) == 0, capsys.readouterr().err
    assert T.X.strict_status(str(ledger), run=T.ssh_as("epyc14").run)[0][1] == "PASS"
    (m9 / "resume.json").unlink()
    assert T.X.strict_status(str(ledger), run=T.ssh_as("epyc14").run)[0][1] == "FAIL"

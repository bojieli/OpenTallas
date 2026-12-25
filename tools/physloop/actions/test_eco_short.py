"""eco_reroute never calls an output DRC 0 without a clean geometry short scan (DRC-INTEG 12-05)"""
import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eco_reroute as E

CLEAN = {"shorts": 0, "examples": []}
SHORT = {"shorts": 1, "examples": [{"layer": "M2", "nets": ["clknet_1", "d"], "bbox_um": [1.0, 2.0, 1.1, 2.018]}]}


class FakeKit:
    image = "img"

    def __init__(self, *a):
        pass


def run(tmp_path, monkeypatch, seed_ss, edited_ss=None):
    tmp_path.mkdir(exist_ok=True)
    (tmp_path / "r.odb").write_text("x")
    (tmp_path / "r.rpt").write_text("")
    seen = []

    def session(kit, db, out, mode, a, extra=None):
        Path(out, "edited.odb").write_text("y")
        seen.append(Path(out, "marks.tsv").read_text())
        return 0, "ER RESULT drvs 0 nets 1\n"

    monkeypatch.setattr(E, "Kit", FakeKit)
    monkeypatch.setattr(E, "full_check", lambda *a: "")
    monkeypatch.setattr(E, "session", session)
    monkeypatch.setattr(E, "facts", lambda *a: [])
    monkeypatch.setattr(E, "short_scan", lambda kit, db, out, a: seed_ss if Path(out).name == "seed_shorts" else edited_ss)
    monkeypatch.setattr(E.drc_truth, "run", lambda *a: {"class_a": 0, "class_b": 0, "real_candidates": 0})
    a = argparse.Namespace(work=str(tmp_path / "w"), request=None, db=str(tmp_path / "r.odb"), drc_rpt=str(tmp_path / "r.rpt"), kit=None, sdc="", image=None,
                           rungs="nets", timing=False, response=None, end_iter=64, threads=1, mem=1)
    rc = E.cmd_run(a)
    return rc, json.loads((tmp_path / "w" / "phys_response.json").read_text())["results"][0], seen


def test_a_zero_marker_route_needs_a_clean_scan(tmp_path, monkeypatch):
    rc, r, seen = run(tmp_path, monkeypatch, CLEAN)
    assert rc == 0 and r["status"] == "ALREADY" and not seen


def test_a_hidden_short_is_ripped_and_only_a_clean_edit_passes(tmp_path, monkeypatch):
    rc, r, seen = run(tmp_path, monkeypatch, SHORT, CLEAN)
    assert rc == 0 and r["status"] == "APPLIED" and "net:clknet_1 net:d" in seen[0]


def test_remaining_short_or_unmeasured_scan_is_not_drc_0(tmp_path, monkeypatch):
    assert run(tmp_path / "a", monkeypatch, SHORT, SHORT)[1]["status"] == "REFUSED"
    assert run(tmp_path / "b", monkeypatch, SHORT, {"error": "boom"})[1]["status"] == "REFUSED"
    r = run(tmp_path / "c", monkeypatch, {"error": "boom"})[1]
    assert r["status"] == "REFUSED" and "SHORT-SCAN-FAILED" in r["reason"]

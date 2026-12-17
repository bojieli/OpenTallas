"""qc_s1_reach main(): the PLAN-PROV stamp it writes (review of #93: the stamp had no test and recorded no argv).

main() is driven end to end with the geometry stubbed out, so this exercises the provenance wiring: the note carries the
input plan's sha256 (not the output's), the argv main() was called with, and the aggregate counts the old prose carried.
"""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import qc_s1_reach as Q  # noqa: E402
import ft_nudge, placement_obstacles  # noqa: E402,F401  (real imports first: main() imports them from sys.modules)
import tools.die_trial.legal_sites  # noqa: E402,F401

BODY = {"note": "PRIOR-NOTE", "lanes": {}}


def _run(tmp_path, monkeypatch, *flags):
    pin, pout, led = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "led.json"
    pin.write_text(json.dumps(BODY))
    plan = SimpleNamespace(parts={}, types={}, ports={})
    fake_s = SimpleNamespace(Plan=lambda raw, p=None: plan, DIE_PART="die")
    monkeypatch.setitem(sys.modules, "schema", fake_s)
    monkeypatch.setitem(sys.modules, "check", SimpleNamespace(CLOCK_BUF_HALO_UM=1.0))
    monkeypatch.setitem(sys.modules, "die_hop_scan", SimpleNamespace())
    monkeypatch.setattr(Q, "scan", lambda P, H, S, tabs: [("p0", "A", "B", None, 0, 1.0, 0.0, 0.0)])
    monkeypatch.setattr(Q.PROV, "_git", lambda *a, **k: None)           # unversioned scratch copy
    monkeypatch.setattr(sys, "argv", ["pytest-not-the-tool"])           # the fallback must not be what is recorded
    rc = Q.main([str(pin), str(pout), str(led), *flags])
    assert rc == 0
    return pin, pout


def test_main_stamps_the_input_sha_the_argv_and_the_counts(tmp_path, monkeypatch):
    pin, pout = _run(tmp_path, monkeypatch, "--limit", "290")
    head, _, tail = json.loads(pout.read_text())["note"].partition(" <- ")
    assert head.startswith("DIE-QC-97 S1 qc_s1_reach@unknown in=%s " % hashlib.sha256(pin.read_bytes()).hexdigest()[:12])
    assert " n=0 slots=0 limit_um=290.0 added_cycles=0 " in head
    assert "argv=[.../in.json .../out.json .../led.json --limit 290]" in head
    assert "pytest-not-the-tool" not in head
    assert tail == "PRIOR-NOTE"


def test_main_stamp_hashes_the_input_not_the_output(tmp_path, monkeypatch):
    pin, pout = _run(tmp_path, monkeypatch)
    note = json.loads(pout.read_text())["note"]
    assert hashlib.sha256(pin.read_bytes()).hexdigest()[:12] in note
    assert hashlib.sha256(pout.read_bytes()).hexdigest()[:12] not in note

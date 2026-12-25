"""WAVE-PILOT-FIX 11-18: the code default is stops_off ON (flow_guard.STOPS_OFF_DEFAULT = True).  The existing wave tests build configs without the key and exercise the
legacy hold / breaker / pilot / dedupe / probe paths (still live for hbm and for stops_off false), so they run with the default OFF; test_stops_default.py checks the
real default."""
from contextlib import nullcontext
from types import SimpleNamespace

import pytest

import flow_guard


@pytest.fixture(autouse=True)
def _isolated_hub_home(monkeypatch, tmp_path):
    """Wave tests use the fixture's hub, never the live ~/coord checkout."""
    home = tmp_path / "isolated-home"
    monkeypatch.setenv("HOME", str(home))
    (home / "coord" / "lanes").mkdir(parents=True)


@pytest.fixture(autouse=True)
def _legacy_stops_default(monkeypatch, request):
    if request.module.__name__ in ("test_stops_default",):
        return
    monkeypatch.setattr(flow_guard, "STOPS_OFF_DEFAULT", False)


@pytest.fixture(autouse=True)
def _no_real_host_verify(monkeypatch, request):
    """SNAP-RO-1119 (c): apply_marker proves the tree on every gen host over ssh; the existing apply tests use fake hosts.  test_snap_ro_1119.py exercises the real function with a fake runner."""
    import apply_reviewed_tree_marker as _A
    if request.module.__name__ == "test_snap_ro_1119":
        return
    monkeypatch.setattr(_A, "verify_tree_on_all_hosts", lambda *a, **k: ({}, {}))


@pytest.fixture(autouse=True)
def _no_bind_stamp_ssh(monkeypatch):
    """T1 (WAVE-OPS-R1): rt_tools_fields reads the bind's stamp over ssh; a test never does (tests inject BIND_STAMP_LOADER)"""
    import kit_wave as _KW
    monkeypatch.setattr(_KW, "BIND_STAMP_LOADER", lambda cfg, die, bind_out: None)


@pytest.fixture(autouse=True)
def _no_bind_landing_ssh(monkeypatch):
    """KITWAVE-BINDOUT 11-24: private_spec reads the bind's as-built / clock landing on the gen host over ssh; a test never does
    (test_kit_wave_bindout_landing.py injects BIND_LANDING_REMOTE)"""
    import kit_wave as _KW
    monkeypatch.setattr(_KW, "BIND_LANDING_REMOTE", lambda host, hub, bind_out, src: {})


@pytest.fixture(autouse=True)
def _no_real_apply_guard(monkeypatch, request):
    """P-APPLY-GUARD-SIGNED-TYPE: publish_gate.run_gate runs the dry kit_wave plan --probe (ssh to the gen host); the existing gate tests inject their checks.
    test_publish_gate_apply_guard.py exercises the real function with a fake runner."""
    import publish_gate as _PG
    if request.module.__name__ == "test_publish_gate_apply_guard":
        return
    monkeypatch.setattr(_PG, "apply_guard_check", lambda *a, **k: {"verdict": "PASS", "stub": True})


@pytest.fixture(autouse=True)
def _no_live_drain_caps(monkeypatch):
    """RT-QUAL-R3 12-05: host_drain.load_caps() reads the LIVE hub kit_wave.json (or ssh-fetches it), so a hand-set fleet drain cap (intel1/epyc2 = 100000 on the hub
    now) made every wave Step fixture row DRAIN-HOLD and the kit_wave smoke test, which gates every rt/current flip, failed on whatever the live caps were.  A test sees no
    fleet caps unless it points host_drain at its own file (KIT_WAVE_JSON moved) or replaces load_caps itself."""
    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
    import host_drain as _HD
    real, live = _HD.load_caps, _HD.KIT_WAVE_JSON

    def load_caps(*a, **k):
        return real(*a, **k) if _HD.KIT_WAVE_JSON != live else {}
    monkeypatch.setattr(_HD, "load_caps", load_caps)


@pytest.fixture(autouse=True)
def _no_remote_generation_holder(monkeypatch):
    """Pipeline tests use fake generation hosts unless they explicitly exercise a local holder."""
    import kit_wave as wave

    monkeypatch.setattr(wave, "hold_generation_directory", lambda *_: nullcontext(SimpleNamespace(poll=lambda: None)))


@pytest.fixture(autouse=True)
def _no_real_archive_verify(monkeypatch):
    """ARCHIVED-BYTES 12-16: drain() rebuilds archived_dbs.txt (AGIdock hashing over ssh, the live ~/.local/state, a push to every host) and rtx_pull() hashes
    the live rtx-pro store and reports it to the hub; AE.HOME / AE.STATE are bound at import, so a drain test would write the real files.  The builders
    have their own tests (tools/fleet/test_ot_delete_guard_archived_bytes.py) with explicit paths."""
    import sys as _sys
    _AE = _sys.modules.get("auto_export")       # only tests that imported it (at collection) can reach drain / rtx_pull
    if _AE is None:
        return
    monkeypatch.setattr(_AE, "write_guard_archived", lambda *a, **k: None)
    monkeypatch.setattr(_AE, "send_rtx_verified", lambda *a, **k: False)


class _AllPinsScanned(dict):
    """every database has a pin-gap scan with 0 pairs"""
    def get(self, sha, default=None):
        return 0 if sha else default


@pytest.fixture(autouse=True)
def _no_pin_gap_ledger(monkeypatch, request):
    """PIN-GAP 12-24: the counter needs lanes/evidence/PIN-GAP-RESULTS.tsv; the older tally tests carry none and test other rules, so every database counts as
    scanned clean there.  test_pin_gap_counter.py exercises the real ledger, the real condition and the real publish path."""
    import tally_marks as _TM
    if request.module.__name__ == "test_pin_gap_counter":
        return
    monkeypatch.setattr(_TM, "_PIN", _AllPinsScanned())
    monkeypatch.setattr(_TM, "pin_gap_rows", lambda lanes: {})

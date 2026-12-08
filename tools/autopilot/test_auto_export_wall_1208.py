"""12-08: a timer drain never outlives its wall limit behind a hung scan; the fresh spool unit is exported and indexed first."""
import argparse, sys, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402


def test_hung_scan_does_not_hold_the_drain(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    monkeypatch.setattr(AE, 'WALL_S', 0.5)
    for f in ('write_guard_exported', 'save_ledger', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    for f in ('collect_counted', 'collect_routed'):
        monkeypatch.setattr(AE, f, lambda *a, **k: [])
    fin, release, seen = [], threading.Event(), []
    monkeypatch.setattr(AE, 'finish', lambda L, have: fin.append(1))
    monkeypatch.setattr(AE, 'load_ledger', lambda: dict(units={}, last_scan=0))
    monkeypatch.setattr(AE, 'agi_index', lambda: [])
    monkeypatch.setattr(AE, 'release_held', lambda L: False)

    def collect(hosts, scan, spool=True):
        if scan:
            seen.append(AE.SCAN_PROBE_S[0])
            release.wait(20)
        return []
    monkeypatch.setattr(AE, 'collect', collect)
    t0 = time.time()
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=False, budget_s=60)) == 0
    release.set()
    assert time.time() - t0 < 5
    assert seen == [0.5]
    assert len(fin) >= 2

"""COORD R83 (4): the host scan does not export a record whose HASHED database is not one its unit name (die + element) already has an exported INDEX row
for, unless the lane enqueued it (spool) or the counter credits it (count).  kv3_pv_v3ne / v4e 12-18: the drain scan exported newer ungated 96 nm
databases over counted ones.  Run through the real drain (AE.drain) with the same harness as the SUPERSEDE-RECORD tests."""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402
from test_auto_export_supersede_record_1205 import OLD, OSHA, NEW, cand, irow, ledger  # noqa: E402

OTHER = 'd' * 64            # a 96 nm re-trim database: not the one the INDEX holds for the name


def _drain(tmp_path, monkeypatch, L, rows, cands, osha, list_only=False, hashed=None):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)

    def probe(h, mode, arg, timeout=0):
        if mode == 'hash':
            if hashed is not None:
                hashed.append(arg['paths'])
            return [{p: ((osha if p.endswith('6_final.odb') else 'sha-' + p), 10) for p in arg['paths']}]
        return []
    monkeypatch.setattr(AE, 'probe', probe)
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def test_a_scan_record_on_another_database_of_a_counted_name_is_not_exported(tmp_path, monkeypatch, capsys):
    L, rows, hashed = ledger(), [irow()], []
    c = cand(odb='/t96/base/6_final.odb', so='/t96/signoff/signoff.json', via='scan', rec='9' * 64)
    assert _drain(tmp_path, monkeypatch, L, rows, [c], OTHER, hashed=hashed) == []
    assert L['counted_name_blocked'] == {'9' * 64: OTHER} and 'already has an exported record on another database' in capsys.readouterr().out
    assert not [k for k in L['units'] if '6_final.odb' in k and 't96' in k]                          # no ledger unit: a later explicit enqueue is not blocked
    n = len(hashed)
    assert _drain(tmp_path, monkeypatch, L, rows, [c], OTHER, hashed=hashed) == [] and len(hashed) == n   # not hashed again on the next tick
    assert capsys.readouterr().out.count('already has an exported record') == 0                         # named once


def test_explicit_paths_the_same_database_and_first_exports_still_export(tmp_path, monkeypatch):
    L = ledger()
    out = _drain(tmp_path, monkeypatch, L, [irow()], [cand(odb='/t96/base/6_final.odb', so='/t96/signoff/signoff.json', via='spool', rec='9' * 64)], OTHER)
    assert len(out) == 1                                                                                # the lane's own enqueue: exported
    L = ledger()
    out = _drain(tmp_path, monkeypatch, L, [irow()], [cand(odb='/copy/base/6_final.odb', so='/copy/signoff/signoff.json', via='scan')], OSHA)
    assert len(out) == 1 and out[0]['supersedes'] == [OLD]                                              # the same database at a new path: the SUPERSEDE flow
    L = ledger()
    assert len(_drain(tmp_path, monkeypatch, L, [], [cand(odb='/t96/base/6_final.odb', so='/t96/signoff/signoff.json', via='scan', rec='9' * 64)], OTHER)) == 1   # first export
    L = ledger()
    L['counted_name_blocked'] = {'9' * 64: OTHER}
    out = _drain(tmp_path, monkeypatch, L, [irow()], [cand(odb='/t96/base/6_final.odb', so='/t96/signoff/signoff.json', via='spool', rec='9' * 64)], OTHER)
    assert len(out) == 1                                                                                # a blocked scan record is still exported once its lane enqueues it
    L = ledger()
    c = dict(cand(odb='/t96/base/6_final.odb', so='/t96/signoff/signoff.json', via='scan', rec='9' * 64), counted=True)
    assert len(_drain(tmp_path, monkeypatch, L, [irow()], [c], OTHER)) == 1                              # credited by the counter (counted): not the scan's second database

"""COORD R83 (4): the host scan does not export a record whose HASHED database is not one its unit name (die + element) already has an exported INDEX row
for, unless the lane enqueued it (spool) or the counter credits it (count).  kv3_pv_v3ne / v4e 12-18: the drain scan exported newer ungated 96 nm
databases over counted ones.  Run through the real drain (AE.drain) with the same harness as the SUPERSEDE-RECORD tests.

Rule (review of #311): ANY INDEX row of the die + element blocks, a ROUTED-tier row too, except a retired / retracted row; the same database at a new
path (SUPERSEDE-RECORD) and a first export are unaffected; the refusal is lane-visible (hub drain log + REFUSED-COUNTED-NAME.txt in the kit's dir, with the
exact enqueue command); repaired databases of a counted name go in by enqueue (spool), not by the scan."""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402
from test_auto_export_supersede_record_1205 import OLD, OSHA, NEW, cand, irow, ledger  # noqa: E402

OTHER = 'd' * 64            # a 96 nm re-trim database: not the one the INDEX holds for the name
REC = '9' * 64
SO = '/t96/signoff/signoff.json'


def _drain(tmp_path, monkeypatch, L, rows, cands, osha, list_only=False, hashed=None, markers=None, real_ledger=False):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'finish', 'kick_view_packs') + (() if real_ledger else ('save_ledger',)):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    if not real_ledger:
        monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)

    def probe(h, mode, arg, timeout=0):
        if mode == 'hash':
            if hashed is not None:
                hashed.append(arg['paths'])
            return [{p: ((osha if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}]
        if mode == 'refusal' and markers is not None:
            markers.append((h, arg))
        return []
    monkeypatch.setattr(AE, 'probe', probe)
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def _scan(via='scan', rec=REC, **kw):
    return dict(cand(odb='/t96/base/6_final.odb', so=SO, via=via, rec=rec), **kw)


def test_a_scan_record_on_another_database_of_a_counted_name_is_not_exported(tmp_path, monkeypatch, capsys):
    for via in ('scan', 'stage1'):                                                                    # both host-found paths (the PR body says 'all vias')
        L, rows, hashed, markers = ledger(), [irow()], [], []
        c = _scan(via=via, rec=REC)
        assert _drain(tmp_path / via, monkeypatch, L, rows, [c], OTHER, hashed=hashed, markers=markers) == []
        assert L['counted_name_blocked'] == {REC: dict(odb=OTHER, blocker=OLD)}, via
        out = capsys.readouterr().out
        assert out.count('REFUSED-COUNTED-NAME') == 1 and 'already has INDEX record %s' % OLD in out, via
        assert 'enqueue %s --die s81 --element wing' % SO in out                                       # the exact enqueue command is in the log line
        assert len(markers) == 1 and markers[0][0] == 'h1' and markers[0][1]['signoff'] == SO         # the marker is written next to the kit's signoff.json
        assert 'enqueue %s --die s81 --element wing' % SO in markers[0][1]['text'] and OLD in markers[0][1]['text']
        assert not [k for k in L['units'] if '6_final.odb' in k and 't96' in k]                        # no ledger unit: a later explicit enqueue is not blocked
        n = len(hashed)
        assert _drain(tmp_path / via, monkeypatch, L, rows, [c], OTHER, hashed=hashed, markers=markers) == [] and len(hashed) == n   # not hashed again
        assert capsys.readouterr().out.count('REFUSED-COUNTED-NAME') == 0 and len(markers) == 1       # named once, marker written once


def test_the_refusal_persists_in_the_real_ledger_and_says_once(tmp_path, monkeypatch, capsys):
    """review of #311 (m9 / m10): through the REAL save_ledger / load_ledger, a second drain process does not hash or name the record again"""
    rows, hashed, markers = [irow()], [], []
    c = _scan()
    for tick in range(3):
        assert _drain(tmp_path, monkeypatch, None, rows, [c], OTHER, hashed=hashed, markers=markers, real_ledger=True) == []
    assert AE.load_ledger()['counted_name_blocked'] == {REC: dict(odb=OTHER, blocker=OLD)}
    assert capsys.readouterr().out.count('REFUSED-COUNTED-NAME') == 1 and len(markers) == 1
    assert sum('6_final.odb' in p for ps in hashed for p in ps) == 1                                    # hashed in the first tick only


def test_explicit_paths_the_same_database_and_first_exports_still_export(tmp_path, monkeypatch):
    L = ledger()
    assert len(_drain(tmp_path, monkeypatch, L, [irow()], [_scan(via='spool')], OTHER)) == 1             # the lane's own enqueue: exported
    L = ledger()
    out = _drain(tmp_path, monkeypatch, L, [irow()], [cand(odb='/copy/base/6_final.odb', so='/copy/signoff/signoff.json', via='scan')], OSHA)
    assert len(out) == 1 and out[0]['supersedes'] == [OLD]                                              # the same database at a new path: the SUPERSEDE flow
    assert len(_drain(tmp_path, monkeypatch, ledger(), [], [_scan()], OTHER)) == 1                      # first export: no INDEX row of that name
    L = ledger()
    L['counted_name_blocked'] = {REC: dict(odb=OTHER, blocker=OLD)}
    assert len(_drain(tmp_path, monkeypatch, L, [irow()], [_scan(via='spool')], OTHER)) == 1             # a blocked scan record is exported once its lane enqueues it
    assert len(_drain(tmp_path, monkeypatch, ledger(), [irow()], [_scan(counted=True)], OTHER)) == 1     # credited by the counter: not the scan's second database


def test_any_index_row_blocks_except_a_retired_one_and_entries_are_re_evaluated(tmp_path, monkeypatch):
    tier = irow('AUTO-EXPORT-1118 h1:/k/w/signoff/signoff.json (spool, die by hint) TIER-ROUTED[router DRC 3, NOT signed off] EXPORTED')
    assert AE.counted_name_blocker(_scan(), [tier], OTHER) is not None                                   # a ROUTED-tier row blocks too
    retired = list(irow()); retired[10] = 'RETIRED'
    assert AE.counted_name_blocker(_scan(), [retired], OTHER) is None and AE.index_row_retired(retired)  # a retired row does not
    retracted = list(irow()); retracted[10] = 'RETRACTED'
    assert AE.counted_name_blocker(_scan(), [retracted], OTHER) is None
    chatty = list(irow()); chatty[11] = 'AUTO-EXPORT-1118 the earlier row was retired / retracted by the lane; this one is live'
    assert not AE.index_row_retired(chatty) and AE.counted_name_blocker(_scan(), [chatty], OTHER) is not None      # free text never retires a live row
    lower = list(irow()); lower[10] = ' retired '
    assert AE.index_row_retired(lower)                                                                          # the status itself: exact, case and blanks aside
    assert not AE.index_row_retired(list(irow()[:10]))
    # prune: the blocking row retired, or the record gained an INDEX row of its own, or no blocker was recorded -> re-evaluated on the next tick
    L = dict(counted_name_blocked={REC: dict(odb=OTHER, blocker=OLD)})
    AE.prune_counted_name_blocked(L, [irow()])
    assert REC in L['counted_name_blocked']                                                             # unchanged: still blocked
    AE.prune_counted_name_blocked(L, [retired])
    assert L['counted_name_blocked'] == {}                                                              # the blocking row retired
    L = dict(counted_name_blocked={REC: dict(odb=OTHER, blocker=OLD)})
    AE.prune_counted_name_blocked(L, [irow(), irow(rec=REC)])
    assert L['counted_name_blocked'] == {}                                                              # the record has its own INDEX row now
    L = dict(counted_name_blocked={REC: OTHER})
    AE.prune_counted_name_blocked(L, [irow()])
    assert L['counted_name_blocked'] == {}                                                              # an old-format entry is re-evaluated, never trusted
    # end to end: after the blocking row retires the same scan record is evaluated again (and exported when nothing else blocks it)
    L = ledger()
    L['counted_name_blocked'] = {REC: dict(odb=OTHER, blocker=OLD)}
    assert len(_drain(tmp_path, monkeypatch, L, [retired], [_scan()], OTHER)) == 1


def test_the_refusal_is_saved_before_the_log_line_and_the_marker(tmp_path, monkeypatch):
    """a crash right after the refusal (here: the marker probe dies with a BaseException, which the drain does not catch) must not lose the ledger entry"""
    class Crash(BaseException):
        pass

    def boom(h, mode, arg, timeout=0):
        if mode == 'hash':
            return [{p: ((OTHER if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}]
        if mode == 'refusal':
            raise Crash()
        return []
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'agi_index', lambda: [irow()])
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)
    monkeypatch.setattr(AE, 'probe', boom)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [_scan()] if spool else [])
    import pytest
    with pytest.raises(Crash):
        AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=False, budget_s=60))
    assert AE.load_ledger()['counted_name_blocked'] == {REC: dict(odb=OTHER, blocker=OLD)}


def test_the_first_blocking_live_row_is_the_one_named_and_an_empty_blocker_entry_is_kept():
    """follow-up of #311: several rows block -> the first non-retired row is named; an entry whose blocking row has an empty record column is not pruned on every pick"""
    retired = list(irow(rec='a' * 64)); retired[10] = 'RETIRED'
    first, second = irow(rec=OLD), irow(rec='b' * 64)
    assert AE.counted_name_blocker(_scan(), [retired, first, second], OTHER)[3] == OLD
    assert AE.counted_name_blocker(_scan(), [retired, second, first], OTHER)[3] == 'b' * 64
    assert 'already has an exported record %s' % OLD[:12] in AE.counted_name_err(_scan(), [retired, first, second], OTHER)
    nameless = irow(rec='')
    L = dict(counted_name_blocked={REC: dict(odb=OTHER, blocker='')})
    AE.prune_counted_name_blocked(L, [nameless])
    assert L['counted_name_blocked'] == {REC: dict(odb=OTHER, blocker='')}                                   # kept: nothing to match it back to
    AE.prune_counted_name_blocked(L, [nameless, irow(rec=REC)])
    assert L['counted_name_blocked'] == {}                                                                  # still re-evaluated once the record has its own row


def test_the_marker_probe_is_best_effort_with_a_short_timeout(tmp_path, monkeypatch, capsys):
    calls = []

    def probe(h, mode, arg, timeout=0):
        if mode == 'hash':
            return [{p: ((OTHER if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}]
        if mode == 'refusal':
            calls.append((h, timeout))
            raise TimeoutError('host unreachable')
        return []
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'finish', 'kick_view_packs', 'save_ledger'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    L = ledger()
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: [irow()])
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)
    monkeypatch.setattr(AE, 'probe', probe)
    two = [_scan(rec='9' * 64), dict(_scan(rec='8' * 64), odb='/t96b/base/6_final.odb', signoff='/t96b/signoff/signoff.json')]
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in two] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=False, budget_s=60)) == 0
    assert calls == [('h1', AE.MARKER_TIMEOUT_S)] and AE.MARKER_TIMEOUT_S <= 30                           # one try, short timeout; the dead host is not tried again
    assert set(L['counted_name_blocked']) == {'9' * 64, '8' * 64}                                           # both refusals are still recorded and logged
    assert capsys.readouterr().out.count('REFUSED-COUNTED-NAME') == 2

"""FLEET-OPS-R5 11-29 (COORD, GUARD/EXPORTER MISMATCH): when the drain skips a record because its ODB sha is already a genuine INDEX row it also lists the
RECORD sha (signoff.json sha256, what the delete guard looks up) in exported_records.txt, provided TT and FF equal the indexed row's.  Not for an ODB that
is only in the ledger, not for a differing TT/FF or a legacy row without figures.  Idempotent, no duplicate line, survives a rebuild of the list."""
import argparse, hashlib, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
sys.path.insert(0, str(HERE.parent / 'fleet'))
import auto_export as AE  # noqa: E402
import ot_delete_guard as g  # noqa: E402

ODB_SHA = hashlib.sha256(b'odb').hexdigest()


def kit_with_record(tmp, tt=-5.0, ff=0.5):
    kit = tmp / 'claude' / 'kit1'
    (kit / 'signoff').mkdir(parents=True)
    raw = json.dumps(dict(verdict='SIGNED', name='dp_x', profile='minimal', checks=dict(setup_tt=dict(wns_ps=tt), hold_ff=dict(wns_ps=ff)))).encode()
    (kit / 'signoff' / 'signoff.json').write_bytes(raw)
    return kit, hashlib.sha256(raw).hexdigest()


def index_row(src_tt='-5.0', src_ff='0.5', osha=ODB_SHA, legacy=False):
    src = 'old text' if legacy else 'AUTO-EXPORT-1118 h:/x/signoff.json (spool, die by lane dir) R-MINIMAL SIGNED TT %s FF %s' % (src_tt, src_ff)
    return ['s81', 'x', 't', 'f' * 64, '', '/rtx/s81/x/6_final.odb', '2097152', osha, '', 'meta', 'RTX-FULL-AGI-META', src]


def unit(rec, tt=-5.0, ff=0.5):
    return dict(host='h', odb='/x/6_final.odb', signoff='/x/signoff/signoff.json', record=rec, tt=tt, ff=ff, via='spool', spool='a.json', top='t', hint={}, files=[], display=[])


def listed(tmp, L, rows, monkeypatch):
    monkeypatch.setattr(AE, 'HOME', str(tmp / 'home'))
    monkeypatch.setattr(AE, 'main_record_shas', lambda git_dir=None: set())
    AE.write_guard_exported(L, rows, [], push=False)
    return g.load_exported(str(tmp / 'home/.local/state/ot-delete-guard/exported_records.txt'))


def test_equivalent_record_listed_and_guard_allows_then_idempotent(tmp_path, monkeypatch):
    kit, rec = kit_with_record(tmp_path)
    rows = [index_row()]
    L = {'units': {'h:/x/6_final.odb': dict(state='skip', odb_sha=ODB_SHA, why='ODB sha already in INDEX / ledger', signoff='/x/signoff/signoff.json')}}
    assert g.signed_unexported_refusal(str(kit), exported=listed(tmp_path, L, rows, monkeypatch), host='h')          # before: refused
    assert AE.backfill_equivalent(L, [unit(rec)], rows) == 1
    ex = listed(tmp_path, L, rows, monkeypatch)
    assert rec in ex and g.signed_unexported_refusal(str(kit), exported=ex, host='h') is None                          # after: allowed
    assert AE.backfill_equivalent(L, [unit(rec)], rows) == 0                                                          # idempotent
    AE.write_guard_exported(L, rows, [], push=False)
    txt = (tmp_path / 'home/.local/state/ot-delete-guard/exported_records.txt').read_text().split()
    assert txt.count(rec) == 1 and L['units']['h:/x/6_final.odb']['equiv_records'] == [rec]


def test_not_listed_on_tt_ff_mismatch_legacy_row_or_odb_not_in_index(tmp_path, monkeypatch):
    kit, rec = kit_with_record(tmp_path)
    skip = lambda: {'units': {'h:/x/6_final.odb': dict(state='skip', odb_sha=ODB_SHA, signoff='/x/s')}}
    for rows, u in (([index_row(src_tt='-6.0')], unit(rec)),                  # TT differs
                    ([index_row(src_ff='0.4')], unit(rec)),                   # FF differs
                    ([index_row(legacy=True)], unit(rec)),                    # legacy row: no figures to compare
                    ([index_row(osha='0' * 64)], unit(rec)),                  # ODB sha not an INDEX row (ledger-only sighting)
                    ([index_row()], unit(rec, tt=None))):                     # record carries no TT
        L = skip()
        assert AE.backfill_equivalent(L, [u], rows) == 0
        ex = listed(tmp_path, L, rows, monkeypatch)
        assert rec not in ex and g.signed_unexported_refusal(str(kit), exported=ex, host='h')


def test_drain_skip_branch_lists_record(tmp_path, monkeypatch):
    kit, rec = kit_with_record(tmp_path)
    rows = [index_row()]
    monkeypatch.setattr(AE, 'HOME', str(tmp_path / 'home'))
    monkeypatch.setattr(AE, 'STATE', str(tmp_path / 'state'))
    monkeypatch.setattr(AE, 'HOSTS', ())
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'main_record_shas', lambda git_dir=None: set())
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(unit(rec), files=[('/x', '6_final.odb')], spool_age_s=1)])
    monkeypatch.setattr(AE, 'probe', lambda host, mode, arg, timeout=0: [{'/x/6_final.odb': [ODB_SHA, 2 << 20, []]}] if mode == 'hash' else [])
    a = argparse.Namespace(hosts='h', scan=False, list_only=False, evidence=False, budget_s=100)
    for _ in range(2):                                   # second drain: nothing new, still exactly one line
        assert AE.drain(a) == 0
        ex = g.load_exported(str(tmp_path / 'home/.local/state/ot-delete-guard/exported_records.txt'))
        assert g.signed_unexported_refusal(str(kit), exported=ex, host='h') is None
    assert (tmp_path / 'home/.local/state/ot-delete-guard/exported_records.txt').read_text().split().count(rec) == 1

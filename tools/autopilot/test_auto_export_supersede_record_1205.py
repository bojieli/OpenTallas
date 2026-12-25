"""SUPERSEDE-RECORD 12-05 (WING-NM, COORD decision): the export is idempotent by ODB sha, so the complete SIGNED record 7458e2d025a5 of the S81 wing was
dropped because its 6_final.odb (sha ee06d5df92cb) was already an INDEX row under record 2c87809913eb, whose verdict is NOT SIGNED.  A SIGNED record of an
ODB that is indexed only by not-SIGNED records is exported as a NEW unit with its own INDEX row (keyed by ODB sha AND record id); the old unit and row
stay.  Negative controls: an archived SIGNED row, a legacy row without a verdict, a candidate that is not SIGNED, a record that already has a row, a
record already listed as an equivalent copy, an rtx-pro receipt that predates the rule."""
import argparse, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

OSHA, OLD, NEW = 'e' * 64, '2c' * 32, '74' * 32
HEAD = 'die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n'
SIGNED_SAME = 'AUTO-EXPORT-1118 h1:/k/w/signoff/signoff.json (spool, die by lane dir) R-MINIMAL SIGNED TT 301.63 FF -12.43'     # the candidate's own figures: an equivalent copy
NOT_SIGNED = 'AUTO-EXPORT-1118 h1:/k/w/signoff/signoff.json (spool, die by INDEX element) R-MINIMAL COUNTED (record verdict NOT SIGNED) TT 49.01 FF -309.08'
BY_GATES = 'AUTO-EXPORT-1118 h1:/k/w/signoff/signoff.json (spool, die by lane dir) R-MINIMAL EXPORTED, count decided by the counter gates (record verdict NOT SIGNED) TT 1 FF 2'
SIGNED = 'AUTO-EXPORT-1118 h1:/k/w/signoff/signoff.json (spool, die by lane dir) R-MINIMAL SIGNED TT 49.01 FF -309.08'


def irow(src=NOT_SIGNED, rec=OLD, osha=OSHA, unit='wing__ax_eeeeeeeeee'):
    return ['s81', 'wing', 't', rec, '', '/rtx/s81/%s/6_final.odb' % unit, '10', osha, '', 'meta', 'RTX-FULL-AGI-META', src]


def cand(rec=NEW, verdict='SIGNED', so='/k/w/signoff_new/signoff.json', odb='/k/w/base/6_final.odb', via='spool'):
    return dict(host='h1', odb=odb, signoff=so, record=rec, verdict=verdict, tt=301.63, ff=-12.43, via=via, spool='7458.json', spool_age_s=10,
                files=[(os.path.dirname(odb), '6_final.odb'), (os.path.dirname(so), 'signoff.json')], display=[], top='wing', hint={})


def ledger():
    return dict(units={'h1:/k/w/base/6_final.odb': dict(state='done', odb_sha=OSHA, record=OLD, unit='wing__ax_eeeeeeeeee', die='s81', element='wing',
                                                         signoff='/k/w/signoff/signoff.json')}, last_scan=0)


def test_row_verdict_text():
    assert AE.row_not_signed(irow(NOT_SIGNED)) and AE.row_not_signed(irow(BY_GATES))
    assert not AE.row_not_signed(irow(SIGNED))
    assert not AE.row_not_signed(irow('old text'))                 # legacy row: no verdict text, never superseded
    assert not AE.row_not_signed(irow()[:8])                       # short row


def test_superseding_rule_and_negative_controls():
    L, rows = ledger(), [irow()]
    assert AE.superseded_records(L, cand(), OSHA, rows) == [OLD]
    assert AE.superseded_records(L, cand(), OSHA, [irow(), irow(BY_GATES, rec='ab' * 32)]) == sorted([OLD, 'ab' * 32])
    assert AE.superseded_records(L, cand(verdict='NOT SIGNED'), OSHA, rows) is None      # the new record must itself be SIGNED
    assert AE.superseded_records(L, cand(verdict=None), OSHA, rows) is None
    assert AE.superseded_records(L, cand(), OSHA, [irow(SIGNED_SAME)]) is None           # archived record SIGNED with the SAME measured TT / FF: the equivalent-copy path, as before
    assert AE.superseded_records(L, cand(), OSHA, [irow(), irow(SIGNED_SAME, rec='ab' * 32)]) is None    # one SIGNED row of that ODB is enough
    assert AE.superseded_records(L, cand(), OSHA, [irow(rec=NEW)]) is None               # this record is already a row
    assert AE.superseded_records(L, cand(), OSHA, [irow(), irow(SIGNED, rec=NEW)]) is None
    assert AE.superseded_records(L, cand(), 'f' * 64, rows) is None                      # ODB not indexed: an ordinary first export
    assert AE.superseded_records(L, cand(), None, rows) is None and AE.superseded_records(L, cand(), OSHA, None) is None
    assert AE.superseded_records(L, cand(rec='zz'), OSHA, rows) is None
    L2 = ledger()
    L2['units']['h1:/copy/6_final.odb'] = dict(state='skip', odb_sha=OSHA, equiv_records=[NEW])
    assert AE.superseded_records(L2, cand(), OSHA, rows) is None                         # already listed as an equivalent copy
    L3 = ledger()
    L3['units'][AE.supersede_key('h1:/k/w/base/6_final.odb', NEW)] = dict(state='meta', odb_sha=OSHA, record=NEW)
    assert AE.superseded_records(L3, cand(), OSHA, rows) is None                         # its own unit is already on the way


def test_index_dedup_is_by_odb_sha_and_record_for_a_superseding_unit():
    rows = [irow()]
    assert AE.index_has(rows, dict(odb_sha=OSHA, record=NEW))                            # ordinary unit: ODB sha alone, as before
    assert not AE.index_has(rows, dict(odb_sha=OSHA, record=NEW, supersedes=[OLD]))
    assert AE.index_has(rows + [irow(SIGNED, rec=NEW)], dict(odb_sha=OSHA, record=NEW, supersedes=[OLD]))
    assert not AE.index_has(rows, dict(odb_sha='f' * 64, record=OLD))


def _append(root, text, *args):
    return subprocess.run([sys.executable, '-I', '-c', AE.INDEX_APPEND, str(root)] + list(args), input=text, text=True, capture_output=True)


def test_archive_index_append_keeps_the_old_row_and_adds_the_record_row(tmp_path):
    old = '\t'.join(irow()) + '\n'
    new = '\t'.join(irow(SIGNED + ' SUPERSEDES record 2c2c2c2c2c2c', rec=NEW, unit='wing__ax_eeeeeeeeee__r7474747474')) + '\n'
    (tmp_path / 'INDEX.tsv').write_text(HEAD + old)
    assert _append(tmp_path, new, OSHA).stdout.strip() == 'HAVE'                         # no record argument: ODB sha alone (old behaviour)
    assert _append(tmp_path, new, OSHA, '').stdout.strip() == 'HAVE'
    assert (tmp_path / 'INDEX.tsv').read_text() == HEAD + old
    assert _append(tmp_path, new, OSHA, NEW).stdout.strip() == 'APPENDED'
    assert (tmp_path / 'INDEX.tsv').read_text() == HEAD + old + new                      # appended; the old row is byte-identical
    assert _append(tmp_path, new, OSHA, NEW).stdout.strip() == 'HAVE'                    # idempotent by (ODB sha, record)
    assert _append(tmp_path, old, OSHA, OLD).stdout.strip() == 'HAVE'


def test_spool_file_of_a_superseding_record_is_kept(monkeypatch):
    L, rows = ledger(), [irow()]
    keep, aside, drop = AE.spool_triage(L, [cand()], rows=rows)
    assert [u['record'] for u in keep] == [NEW] and not drop and not aside
    for bad_rows, c in (([irow(SIGNED_SAME)], cand()), (rows, cand(verdict='NOT SIGNED')), (None, cand()), ([irow(rec=NEW)], cand())):
        keep, aside, drop = AE.spool_triage(ledger(), [c], rows=bad_rows)
        assert not keep
        # negative controls: dropped as before when the INDEX names the record or there is no INDEX to compare; TOOLFIX 12-24: a record the INDEX does not name is set aside
        # with its reason instead (never deleted silently as "already exported")
        if bad_rows is None or any(r[3] == NEW for r in bad_rows):
            assert drop == {'h1': ['7458.json']} and not aside
        else:
            assert not drop and aside['h1'][0][0] == '7458.json' and 'not in the INDEX' in aside['h1'][0][1]
    k2 = AE.supersede_key('h1:/k/w/base/6_final.odb', NEW)
    L['units'][k2] = dict(state='meta', odb_sha=OSHA, record=NEW, supersedes=[OLD])
    assert AE.spool_triage(L, [cand()], rows=rows)[0]                                    # exported, rtx-pro not verified yet: spool stays
    L['units'][k2]['state'] = 'done'
    assert AE.spool_triage(L, [cand()], rows=rows)[2] == {'h1': ['7458.json']}           # done: dropped


def _drain(tmp_path, monkeypatch, L, rows, cands, list_only=False, die_el=('s81', 'wing')):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'infer', lambda u, rows: (die_el[0], die_el[1], 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)

    def probe(h, mode, arg, timeout=0):
        if mode == 'hash':
            return [{p: ((OSHA if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}]
        return []
    monkeypatch.setattr(AE, 'probe', probe)
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def test_drain_exports_the_signed_record_as_a_new_unit_and_keeps_the_old(tmp_path, monkeypatch):
    L, rows = ledger(), [irow()]
    old_unit = json.dumps(L['units']['h1:/k/w/base/6_final.odb'], sort_keys=True)
    out = _drain(tmp_path, monkeypatch, L, rows, [cand()])
    assert len(out) == 1
    u = out[0]
    assert u['unit'] == 'wing__ax_%s__r%s' % (OSHA[:10], NEW[:10]) and u['supersedes'] == [OLD] and u['odb_sha'] == OSHA and u['record'] == NEW
    assert 'R-MINIMAL SIGNED TT 301.63' in u['src'] and 'SUPERSEDES record %s' % OLD[:12] in u['src']
    k2 = AE.supersede_key('h1:/k/w/base/6_final.odb', NEW)
    assert L['units'][k2]['state'] == 'meta' and L['units'][k2]['supersedes'] == [OLD]
    assert json.dumps(L['units']['h1:/k/w/base/6_final.odb'], sort_keys=True) == old_unit      # the first export's ledger unit is untouched
    row = AE.index_row(dict(L['units'][k2], odb_size=10)).rstrip('\n').split('\t')
    assert row[3] == NEW and row[7] == OSHA and row[5].endswith('/s81/%s/6_final.odb' % u['unit'])    # its own directory: nothing is overwritten
    assert _drain(tmp_path, monkeypatch, L, rows, [cand()]) == []                               # second drain: not exported twice


def test_drain_finds_a_signed_record_of_an_indexed_odb_at_a_new_path(tmp_path, monkeypatch):
    L, rows = ledger(), [irow()]
    c = cand(odb='/copy/base/6_final.odb', so='/copy/signoff/signoff.json', via='scan')
    out = _drain(tmp_path, monkeypatch, L, rows, [c])
    assert [u['unit'] for u in out] == ['wing__ax_%s__r%s' % (OSHA[:10], NEW[:10])]
    assert AE.supersede_key('h1:/copy/base/6_final.odb', NEW) in L['units'] and 'h1:/copy/base/6_final.odb' not in L['units']


def test_drain_negative_controls(tmp_path, monkeypatch):
    for rows, c in (([irow(SIGNED_SAME)], cand()),                 # archived record SIGNED, same figures
                    ([irow()], cand(verdict='NOT SIGNED')),        # new record not SIGNED
                    ([irow(), irow(SIGNED, rec=NEW)], cand())):    # record already indexed
        L = ledger()
        assert _drain(tmp_path, monkeypatch, L, rows, [c]) == []
        assert not [k for k in L['units'] if '#record=' in k]
    L = ledger()                                                   # a copy at a new path of an ODB whose archived record is SIGNED: skipped as before
    assert _drain(tmp_path, monkeypatch, L, [irow(SIGNED_SAME)], [cand(odb='/copy/base/6_final.odb', via='scan')]) == []
    assert L['units']['h1:/copy/base/6_final.odb']['state'] == 'skip'


def test_list_only_names_the_superseded_record_and_writes_nothing(tmp_path, monkeypatch, capsys):
    L = ledger()
    assert _drain(tmp_path, monkeypatch, L, [irow()], [cand()], list_only=True) == []
    line = [x for x in capsys.readouterr().out.splitlines() if x.startswith('s81\twing')]
    assert len(line) == 1 and 'SUPERSEDES %s' % OLD[:12] in line[0] and 'record %s' % NEW[:12] in line[0]
    assert not [k for k in L['units'] if '#record=' in k]


def test_finish_needs_a_receipt_from_a_pull_that_knows_the_rule(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    monkeypatch.setattr(AE, 'save_ledger', lambda L: None)
    monkeypatch.setattr(AE, 'post', lambda text: None)
    monkeypatch.setattr(AE, 'probe', lambda *a, **k: [])
    packs = []
    monkeypatch.setattr(AE, 'queue_view_packs', lambda units, state=None: packs.append(list(units)) or False)
    calls = []
    monkeypatch.setattr(AE, 'append_agi_index', lambda row, sha, record=None: calls.append((sha, record)) or True)
    k2 = AE.supersede_key('h1:/k/w/base/6_final.odb', NEW)
    unit = dict(state='meta', die='s81', element='wing', kind='t', unit='wing__ax_eeeeeeeeee__r7474747474', record=NEW, odb_sha=OSHA, odb_size=10,
                src='s', supersedes=[OLD], host='h1', signoff='/k/w/signoff_new/signoff.json', via='spool', tt=1, ff=2)
    L = dict(units={k2: dict(unit)})
    (tmp_path / 'rtx_done.jsonl').write_text(json.dumps(dict(key=k2, ok=True, note='already in rtx INDEX')) + '\n')    # pull without the rule
    AE.finish(L, set())
    assert calls == [] and L['units'][k2]['state'] == 'meta'                              # not verified: still pending
    (tmp_path / 'rtx_done.jsonl').write_text(json.dumps(dict(key=k2, ok=True, record_row=True)) + '\n')
    AE.finish(L, set())
    assert calls == [(OSHA, NEW)] and L['units'][k2]['state'] == 'done'
    assert packs == [[]]                                                                   # same routed layout: no second view pack
    plain = dict(unit, unit='wing__ax_eeeeeeeeee')
    plain.pop('supersedes')
    L = dict(units={'h1:/k/w/base/6_final.odb': plain})
    (tmp_path / 'rtx_done.jsonl').write_text(json.dumps(dict(key='h1:/k/w/base/6_final.odb', ok=True)) + '\n')        # ordinary unit: unchanged
    AE.finish(L, set())
    assert calls[-1] == (OSHA, None) and L['units']['h1:/k/w/base/6_final.odb']['state'] == 'done'


def test_pending_list_carries_the_field(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    k2 = AE.supersede_key('h1:/k/w/base/6_final.odb', NEW)
    AE.save_ledger(dict(units={k2: dict(state='meta', die='s81', unit='u', element='wing', kind='t', record=NEW, odb_sha=OSHA, supersedes=[OLD])}))
    pend = json.load(open(tmp_path / 'pending_rtx.json'))
    assert pend[0]['supersedes'] == [OLD] and pend[0]['key'] == k2


# ---- COORD 12-22: the export key is RECORD sha + DATABASE sha (S81 ba0: db indexed since 11-17, new record b80f6e817266 consumed with no INDEX row)
def test_a_new_record_with_its_own_measured_result_on_an_indexed_database_is_exported():
    L = ledger()
    assert AE.superseded_records(L, cand(), OSHA, [irow(SIGNED)]) == [OLD]                  # archived SIGNED row, other figures (49.01 / -309.08 vs 301.63 / -12.43)
    assert AE.superseded_records(L, cand(), OSHA, [irow('old text')]) == [OLD]               # legacy row: no figures, equivalence cannot be proven
    assert AE.superseded_records(L, cand(), OSHA, [irow(SIGNED_SAME)]) is None               # same figures: equivalent copy (claim_equivalent_record), not a new export
    assert AE.superseded_records(L, cand(), OSHA, [irow(SIGNED), irow(SIGNED_SAME, rec='ab' * 32)]) is None   # ANY row of the database with the same figures
    c = cand(); c['tt'] = None
    assert AE.superseded_records(L, c, OSHA, [irow(SIGNED)]) is None                         # a candidate without figures proves nothing: as before
    assert AE.superseded_records(L, cand(rec=OLD), OSHA, [irow(SIGNED)]) is None             # the record already has a row


def test_the_drain_exports_it_as_its_own_unit_and_the_old_row_stays(tmp_path, monkeypatch):
    L = ledger()
    out = _drain(tmp_path, monkeypatch, L, [irow(SIGNED)], [cand()])
    assert len(out) == 1 and [k for k in L['units'] if '#record=' in k]


def test_a_new_measured_record_is_a_record_of_the_same_unit_never_a_new_unit(tmp_path, monkeypatch):
    """COORD 12-22: unit count and denominators do not move by a re-export; a result that would land under another die / element is refused"""
    L = ledger()
    out = _drain(tmp_path, monkeypatch, L, [irow(SIGNED)], [cand()])
    assert len(out) == 1 and (out[0]['die'], out[0]['element']) == ('s81', 'wing') and out[0]['supersedes'] == [OLD]       # = die / element of the indexed row
    L2 = ledger()
    assert _drain(tmp_path, monkeypatch, L2, [irow(SIGNED)], [cand()], die_el=('s81', 'wing_other')) == []               # another element: refused, nothing exported
    assert not [k for k in L2['units'] if '#record=' in k]
    assert _drain(tmp_path, monkeypatch, ledger(), [irow(SIGNED)], [cand()], die_el=('hbm', 'wing')) == []               # another die: refused


def test_the_count_does_not_move_when_the_new_record_is_exported():
    """tally over the INDEX items before and after the re-export: same units, same stage-1 / signed numbers (the new row is a record of the same die / element)"""
    import stage1_tally as S
    from test_stage1_tally import CACHE, item
    before = [item("wing", odb_sha256="e" * 64, record="r_old", src="x:/a/signoff.json")]
    after = before + [item("wing", odb_sha256="e" * 64, record="r_new", src="x:/b/signoff.json")]
    n = lambda items: (lambda rows: (len(rows), sum(r["stage1"] == "yes" for r in rows), sum(r["signed"] == "yes" for r in rows)))(S.tally(items, CACHE))
    assert n(after) == n(before)
    assert sum(r["unit"] == "wing" for r in S.tally(after, CACHE)) <= 1

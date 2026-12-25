"""WRONG-DIE-SUPERSEDE 12-14 (COORD, OPS-LANE): a SIGNED record exported under a die name that is no plan die (hint die 'QC') is superseded by the record
of the SAME database under the right die, only with the explicit `enqueue --supersede-die`.  Both rows stay, the old die is logged, and every refusal is
checked: right-die row already exists, no SIGNED wrong-die row, dies not plan dies / equal, record not SIGNED, ledger unit already present.  A plain
enqueue writes no supersede field."""
import json, os, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

OSHA, REC, OLDREC = 'e' * 64, '60' * 32, 'e4' * 32
SIGNED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) R-MINIMAL SIGNED TT 174.2 FF 19.52'
NOTSIGNED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) R-MINIMAL COUNTED (record verdict NOT SIGNED) TT 1 FF 2'


def irow(die='QC', rec=OLDREC, osha=OSHA, src=SIGNED_SRC):
    return [die, 'w517', 'c', rec, '', '/rtx/%s/w517/6_final.odb' % die, '10', osha, '', 'meta', 'RTX-FULL-AGI-META', src]


def cand(die='qwen_compute', old='QC', rec=REC, verdict='SIGNED'):
    hint = dict(die=die, supersede_die=old) if old else dict(die=die)
    return dict(host='h1', odb='/k/base/6_final.odb', signoff='/k/so1/signoff.json', record=rec, verdict=verdict, hint=hint)


def ledger(**units):
    return dict(units=units)


def test_accepts_signed_wrong_die_row():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow()])
    assert why is None and sup == [OLDREC]


def test_same_record_id_is_allowed():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(rec=OLDREC), OSHA, [irow()])
    assert why is None and sup == [OLDREC]


def test_refuses_without_flag():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(old=None), OSHA, [irow()])
    assert sup is None and 'no supersede_die' in why


def test_refuses_when_right_die_row_exists():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(rec=OLDREC), OSHA, [irow(), irow(die='qwen_compute')])
    assert sup is None and 'already exists' in why


def test_right_die_row_of_another_record_does_not_block():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(), irow(die='qwen_compute', rec='aa' * 32)])
    assert why is None


def test_refuses_without_signed_wrong_die_row():
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, [])[0] is None
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(die='s81')])[0] is None
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(src=NOTSIGNED_SRC)])
    assert sup is None and 'SIGNED or TIER-ROUTED' in why


def test_refuses_non_plan_die_or_equal_die():
    assert AE.wrongdie_supersedes(ledger(), cand(die='QC', old='qc'), OSHA, [irow(die='qc')])[0] is None
    assert AE.wrongdie_supersedes(ledger(), cand(die='qwen_compute', old='qwen_compute'), OSHA, [irow(die='qwen_compute')])[0] is None


def test_refuses_when_record_not_signed():
    assert AE.wrongdie_supersedes(ledger(), cand(verdict='NOT SIGNED'), OSHA, [irow()])[0] is None


def test_refuses_when_ledger_unit_exists():
    key = AE.wrongdie_key('h1:/k/base/6_final.odb', REC, 'qwen_compute')
    assert AE.wrongdie_supersedes(ledger(**{key: dict(state='done')}), cand(), OSHA, [irow()])[0] is None


def test_key_is_distinct_from_record_key():
    base = 'h1:/k/base/6_final.odb'
    assert AE.wrongdie_key(base, REC, 'qwen_compute') != AE.supersede_key(base, REC)
    assert AE.wrongdie_key(base, REC, 'qwen_compute') != AE.wrongdie_key(base, REC, 's81')


def test_index_has_is_die_aware_only_for_wrong_die_units():
    u = dict(odb_sha=OSHA, record=OLDREC, supersedes=[OLDREC], die='qwen_compute', hint=dict(die='qwen_compute', supersede_die='QC'))
    assert AE.index_has([irow()], u) is False                         # the wrong-die row is not this unit's row
    assert AE.index_has([irow(), irow(die='qwen_compute')], u) is True
    plain = dict(odb_sha=OSHA, record=OLDREC, supersedes=[OLDREC], die='qwen_compute', hint={})
    assert AE.index_has([irow()], plain) is True                      # behaviour of the existing SUPERSEDE-RECORD rule is unchanged


def _enqueue(args, spool):
    return AE.enqueue(args[0], die=args[1], supersede_die=args[2], spool=spool)


def test_enqueue_writes_field_only_when_asked():
    so = {'verdict': 'SIGNED', 'profile': 'minimal'}
    import unittest.mock as M
    with tempfile.TemporaryDirectory() as d:
        sp = os.path.join(d, 'spool'); f = os.path.join(d, 'signoff.json'); open(f, 'w').write('{}')
        with M.patch.object(AE, 'marker_defect', return_value=False), M.patch.object(AE, 'r_minimal_pass', return_value=True):
            p1 = AE.enqueue(f, die='qwen_compute', spool=sp)
            row = json.load(open(p1)); assert 'supersede_die' not in row
            p2 = AE.enqueue(f, die='qwen_compute', spool=sp, supersede_die='QC')
            assert json.load(open(p2))['supersede_die'] == 'QC' and json.load(open(p2))['die'] == 'qwen_compute'


def test_cli_refuses_bad_dies():
    for extra in (['--die', 'ZZ', '--supersede-die', 'x'], ['--die', 'qwen_compute', '--supersede-die', 'qwen_compute']):
        r = subprocess.run([sys.executable, '-I', str(HERE / 'auto_export.py'), 'enqueue', '/nonexistent/signoff.json'] + extra, capture_output=True, text=True)
        assert r.returncode == 2 and 'plan die' in r.stdout


# ---- end to end on a scratch ledger: enqueue --supersede-die -> drain -> new qwen_compute unit AND the old QC unit kept -------------------------
import argparse  # noqa: E402

KEY = 'h1:/k/base/6_final.odb'


def _scratch_ledger():
    return dict(units={KEY + '#record=' + OLDREC[:16]: dict(state='done', odb_sha=OSHA, record=OLDREC, unit='w517__ax_eeeeeeeeee', die='QC', element='w517',
                                                           signoff='/k/so0/signoff.json', hint=dict(die='QC'))}, last_scan=0)


def _e2e_cand(old='QC', die='qwen_compute', rec=REC):
    c = cand(die=die, old=old, rec=rec)
    c['hint']['element'] = 'w517'
    c.update(spool='60.json', spool_age_s=10, via='spool', tt=174.2, ff=19.52, top='w517', files=[('/k/base', '6_final.odb'), ('/k/so1', 'signoff.json')], display=[])
    return c


def _drain_e2e(tmp_path, monkeypatch, L, rows, cands, list_only=False):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)
    monkeypatch.setattr(AE, 'signed_drc_gate', lambda *a, **k: None)
    monkeypatch.setattr(AE, 'probe', lambda h, mode, arg, timeout=0: [{p: ((OSHA if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}] if mode == 'hash' else [])
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def test_e2e_new_die_unit_is_exported_and_the_wrong_die_unit_stays(tmp_path, monkeypatch):
    L, rows = _scratch_ledger(), [irow()]
    old_unit = json.dumps(L['units'][KEY + '#record=' + OLDREC[:16]], sort_keys=True)
    out = _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand()])
    assert len(out) == 1
    u = out[0]
    assert u['die'] == 'qwen_compute' and u['element'] == 'w517' and u['superseded_die'] == 'QC' and u['supersedes'] == [OLDREC]
    assert u['unit'] == 'w517__ax_%s__r%s' % (OSHA[:10], REC[:10])
    assert 'SUPERSEDES the row of the same ODB filed under die QC' in u['src'] and 'WRONG-DIE-SUPERSEDE' in u['src']
    kn = AE.wrongdie_key(KEY, REC, 'qwen_compute')
    assert L['units'][kn]['state'] == 'meta' and L['units'][kn]['die'] == 'qwen_compute'
    assert json.dumps(L['units'][KEY + '#record=' + OLDREC[:16]], sort_keys=True) == old_unit          # the QC unit is untouched
    assert len(L['units']) == 2
    assert _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand()]) == []                           # second drain: not exported twice


def test_e2e_same_record_resubmitted_under_supersede_die_is_exported(tmp_path, monkeypatch):
    # WRONG-DIE-SUPERSEDE-ORDER (12-15, real w517_n_200 case): re-filing the IDENTICAL record already exported under the wrong die (no
    # new signing) -- the candidate's own record equals OLDREC, so its k2 (supersede_key) is the exact key the first export already
    # occupies in the scratch ledger.  Before the fix this collided with the "this record already has its own unit, done" check and was
    # silently dropped; it must still produce the new qwen_compute unit and leave the QC unit untouched.
    L, rows = _scratch_ledger(), [irow()]
    old_unit = json.dumps(L['units'][KEY + '#record=' + OLDREC[:16]], sort_keys=True)
    out = _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand(rec=OLDREC)])
    assert len(out) == 1
    u = out[0]
    assert u['die'] == 'qwen_compute' and u['superseded_die'] == 'QC' and u['supersedes'] == [OLDREC]
    kn = AE.wrongdie_key(KEY, OLDREC, 'qwen_compute')
    assert L['units'][kn]['state'] == 'meta' and L['units'][kn]['die'] == 'qwen_compute'
    assert json.dumps(L['units'][KEY + '#record=' + OLDREC[:16]], sort_keys=True) == old_unit    # the QC unit is untouched
    assert len(L['units']) == 2
    assert _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand(rec=OLDREC)]) == []              # second drain: not exported twice


def test_e2e_refused_when_right_die_row_exists_or_flag_absent(tmp_path, monkeypatch):
    L, rows = _scratch_ledger(), [irow(), irow(die='qwen_compute', rec=REC)]
    assert _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand()]) == []
    L2 = _scratch_ledger()
    assert _drain_e2e(tmp_path, monkeypatch, L2, [irow()], [_e2e_cand(old=None)]) == []             # plain enqueue under the right die: still the dedup skip
    assert len(L2['units']) == 2 and L2['units'][KEY]['state'] == 'skip'


def test_e2e_list_only_prints_the_row_and_writes_no_unit(tmp_path, monkeypatch, capsys):
    L = _scratch_ledger()
    assert _drain_e2e(tmp_path, monkeypatch, L, [irow()], [_e2e_cand()], list_only=True) == []
    o = capsys.readouterr().out
    assert 'qwen_compute\tw517' in o and 'SUPERSEDES e4e4e4e4e4e4' in o


def test_e2e_index_append_is_die_aware_and_keeps_both_rows(tmp_path):
    root = tmp_path / 'agi'; root.mkdir()
    head = 'die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n'
    (root / 'INDEX.tsv').write_text(head + '\t'.join(irow()) + '\n')
    new = AE.index_row(dict(die='qwen_compute', unit='w517__ax_eeeeeeeeee__r6060606060', element='w517', kind='c', record=REC, odb_sha=OSHA, odb_size=10,
                            state='meta', src='x'))

    def app(die):
        r = subprocess.run([sys.executable, '-I', '-c', AE.INDEX_APPEND, str(root), OSHA, REC, die], input=new, text=True, capture_output=True)
        return r.stdout.strip()
    lines = [x for x in (root / 'INDEX.tsv').read_text().split('\n') if x]
    assert app('qwen_compute') in ('APPENDED', 'HAVE')
    assert app('qwen_compute') == 'HAVE'                                  # idempotent
    rows = [x.split('\t') for x in (root / 'INDEX.tsv').read_text().split('\n')[1:] if x]
    assert [r[0] for r in rows].count('QC') == 1 and [r[0] for r in rows].count('qwen_compute') == 1


def test_e2e_rtx_side_dedup_is_die_aware():
    u = dict(odb_sha=OSHA, record=OLDREC, supersedes=[OLDREC], die='qwen_compute', superseded_die='QC')     # what pending_rtx.json carries (no hint)
    assert AE.index_has([irow()], u) is False
    assert AE.index_has([irow(), irow(die='qwen_compute')], u) is True
    pend = dict(state='meta', odb_sha=OSHA, record=OLDREC, die='qwen_compute', superseded_die='QC', supersedes=[OLDREC], unit='u', host='h')
    import unittest.mock as M
    with tempfile.TemporaryDirectory() as d, M.patch.object(AE, 'STATE', d):
        AE.save_ledger(dict(units={'k': pend}))
        assert json.load(open(os.path.join(d, 'pending_rtx.json')))[0]['superseded_die'] == 'QC'


# ---- --die omitted: the die is what infer() says (COORD 12-14, KV records: qwen_kvsys by lane / wave path) ----------------------------------------
KVSO = '/x/kit-wave/qwen_kvsys/k1/items/kv3_pv_v6e/gen/signoff/signoff.json'


def _kv_cand(old='QC'):
    c = cand(die=None, old=old)
    c['hint'] = dict(supersede_die=old)
    c.update(signoff=KVSO, top='kv3_pv_v6e', spool='kv.json', spool_age_s=10, via='spool', tt=1.0, ff=2.0, files=[('/k/base', '6_final.odb'), ('/x/so', 'signoff.json')], display=[])
    return c


def test_inferred_die_is_used_when_die_is_omitted():
    assert AE.wd_die(_kv_cand(), []) == 'qwen_kvsys'
    sup, why = AE.wrongdie_supersedes(ledger(), _kv_cand(), OSHA, [irow()])
    assert why is None and sup == [OLDREC]


def test_refuses_when_the_inferred_die_equals_the_wrong_die():
    sup, why = AE.wrongdie_supersedes(ledger(), _kv_cand(old='qwen_kvsys'), OSHA, [irow(die='qwen_kvsys')])
    assert sup is None and 'equals' in why


def test_e2e_inferred_die_unit_is_exported_and_the_wrong_die_unit_stays(tmp_path, monkeypatch):
    L = _scratch_ledger()
    out = _drain_e2e(tmp_path, monkeypatch, L, [irow()], [_kv_cand()])
    assert len(out) == 1 and out[0]['die'] == 'qwen_kvsys' and out[0]['superseded_die'] == 'QC' and out[0]['element'] == 'kv3_pv_v6e'
    assert AE.wrongdie_key(KEY, REC, 'qwen_kvsys') in L['units'] and len(L['units']) == 2


def test_cli_accepts_omitted_die(tmp_path):
    f = tmp_path / 'signoff.json'
    f.write_text('{}')
    r = subprocess.run([sys.executable, '-I', str(HERE / 'auto_export.py'), 'enqueue', str(f), '--supersede-die', 'QC'], capture_output=True, text=True)
    assert r.returncode == 0 and 'infers the die' in r.stdout


ROUTED_SRC = NOTSIGNED_SRC + ' TIER-ROUTED[DRC-NOT-RUN]'


def test_wrong_die_routed_row_can_be_superseded(tmp_path, monkeypatch):
    L = ledger()
    rows = [irow(die='s81_head', src=ROUTED_SRC)]
    assert AE.row_not_signed(rows[0]) and AE.row_is_routed(rows[0])
    out = _drain_e2e(tmp_path, monkeypatch, L, rows, [_e2e_cand(old='s81_head')])
    assert len(out) == 1 and out[0]['superseded_die'] == 's81_head'
    assert L['units'][KEY + '#die=qwen_compute#record=' + REC[:16]]['die'] == 'qwen_compute'


def test_wrong_die_signed_and_routed_allowed_but_unsigned_nonrouted_blocks():
    rows = [irow(src=ROUTED_SRC), irow(rec=REC)]
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, rows) == (sorted([REC, OLDREC]), None)
    rows.append(irow(src=NOTSIGNED_SRC))
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, rows)[0] is None


def test_wrong_die_routed_still_refuses_duplicate_or_unsigned_candidate():
    rows = [irow(src=ROUTED_SRC)]
    assert 'not SIGNED' in AE.wrongdie_supersedes(ledger(), cand(verdict='NOT SIGNED'), OSHA, rows)[1]
    rows.append(irow(die='qwen_compute', rec=REC))
    assert 'already exists' in AE.wrongdie_supersedes(ledger(), cand(), OSHA, rows)[1]


def test_wrong_die_routed_list_only(tmp_path, monkeypatch, capsys):
    L = ledger()
    assert _drain_e2e(tmp_path, monkeypatch, L, [irow(src=ROUTED_SRC)], [_e2e_cand()], list_only=True) == []
    assert 'SUPERSEDES ' + OLDREC[:12] in capsys.readouterr().out
    assert not L['units']

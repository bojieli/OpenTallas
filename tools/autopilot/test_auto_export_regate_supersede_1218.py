"""REGATE-SUPERSEDE 12-18: a TIER-ROUTED row (export gate said DRC-NOT-RUN) of a database is replaced, on the SAME die, by the SIGNED record of the SAME database
once the gate passes -- only with `enqueue --regate-supersede`.  Temp ledgers / INDEX rows only; every refusal and the idempotence are checked."""
import argparse, json, subprocess, sys
from pathlib import Path
from unittest import mock as M

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

OSHA, REC, OLDREC, OTHER = 'e' * 64, '60' * 32, 'e4' * 32, 'b' * 64
ROUTED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) TIER-ROUTED[router DRC 0, NOT signed off, DRC-NOT-RUN] TT 1 FF 2'
SIGNED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) R-MINIMAL SIGNED TT 174.2 FF 19.52'
DIE = 'qwen_compute'
KEY = 'h1:/k/base/6_final.odb'


def irow(die=DIE, rec=OLDREC, osha=OSHA, src=ROUTED_SRC):
    return [die, 'w517', 'c', rec, '', '/rtx/%s/w517/6_final.odb' % die, '10', osha, '', 'meta', 'RTX-FULL-AGI-META', src]


def cand(rec=REC, **kw):
    c = dict(host='h1', odb='/k/base/6_final.odb', signoff='/k/so1/signoff.json', record=rec, verdict='SIGNED', profile='minimal',
             hint=dict(die=DIE, regate_supersede=True), bound_dbs=[OSHA], drc_truth=[dict(odb_sha256=OSHA, real_candidates=0, error=None)])
    c.update(kw)
    return c


def why(c=None, rows=None, osha=OSHA, die=DIE, L=None):
    return AE.regate_supersedes(L or dict(units={}), c or cand(), osha, die, [irow()] if rows is None else rows, None)


def test_accepts_the_good_case():
    sup, w = why()
    assert w is None and sup == [OLDREC]


def test_refuses_a_when_no_routed_row_on_this_die():
    assert 'no TIER-ROUTED' in why(rows=[irow(src=SIGNED_SRC)])[1]                        # signed row: nothing to regate
    assert 'no TIER-ROUTED' in why(rows=[irow(die='s81_head')])[1]                        # routed on ANOTHER die
    assert 'no TIER-ROUTED' in why(rows=[irow(osha=OTHER)])[1]                            # another database
    assert 'no TIER-ROUTED' in why(rows=[])[1]


def test_refuses_a_when_record_row_or_signed_row_exists():
    assert 'already exists' in why(rows=[irow(), irow(rec=REC, src=SIGNED_SRC)])[1]
    assert 'signed-tier row' in why(rows=[irow(), irow(rec='aa' * 32, src=SIGNED_SRC)])[1]


def test_refuses_b_when_the_gate_does_not_pass():
    assert 'DRC-NOT-RUN' in why(cand(drc_truth=[]))[1]
    assert 'DRC-NOT-RUN' in why(cand(drc_truth=[dict(odb_sha256=OTHER, real_candidates=0)]))[1]       # truth of another database
    assert 'DRC-NOT-RUN' in why(cand(drc_truth=[dict(odb_sha256=OSHA, real_candidates=0, error='timeout')]))[1]
    assert 'DRC-FAIL real 3' in why(cand(drc_truth=[dict(odb_sha256=OSHA, real_candidates=3)]))[1]
    assert 'NETLIST-MISMATCH' in why(cand(netlist=dict(counts=[dict(instances_in_odb=5, recorded_cells=6)])))[1]


def test_refuses_c_when_the_bytes_differ():
    assert 'no TIER-ROUTED' in why(osha=OTHER)[1]                                          # hashed file is not the INDEX database
    assert 'not bound' in why(cand(bound_dbs=[OTHER]))[1]
    assert 'not bound' in why(cand(bound_dbs=[OSHA, OTHER]))[1]
    assert 'missing' in why(osha='short')[1]


def test_refuses_d_when_not_a_verifiable_signed_record():
    assert 'not a SIGNED' in why(cand(verdict='NOT SIGNED'))[1]
    assert 'not a SIGNED' in why(cand(tier='ROUTED'))[1]
    assert 'not a SIGNED' in why(cand(profile='full'))[1]
    assert 'not a SIGNED' in why(cand(err='unreadable'))[1]
    assert 'not bound' in why(cand(bound_dbs=[]))[1]                                       # no receipt binding at all
    assert 'missing' in why(cand(rec='zz'))[1]


def test_refuses_without_flag_bad_die_or_existing_unit():
    assert 'no regate' in why(cand(hint=dict(die=DIE)))[1]
    assert 'plan die' in why(die='QC')[1]
    L = dict(units={AE.supersede_key(KEY, REC): dict(state='meta')})
    assert 'ledger already' in why(L=L)[1]


# ---- enqueue / CLI ---------------------------------------------------------------------------------------------------------------------------
def test_enqueue_writes_the_field_only_with_the_flag(tmp_path):
    f = tmp_path / 'signoff.json'
    f.write_text(json.dumps(dict(name='n')))
    sp = str(tmp_path / 'sp')
    with M.patch.object(AE, 'marker_defect', return_value=False), M.patch.object(AE, 'r_minimal_pass', return_value=True):
        assert 'regate_supersede' not in json.load(open(AE.enqueue(f, die=DIE, spool=sp)))
        assert json.load(open(AE.enqueue(f, die=DIE, spool=sp, regate_supersede=True)))['regate_supersede'] is True


def test_cli_refuses_bad_combinations():
    for extra in (['--die', 'ZZ'], ['--die', DIE, '--supersede-die', 'QC']):      # TOOLFIX 12-24: QC is an alias now; ZZ is the bad die
        r = subprocess.run([sys.executable, '-I', str(HERE / 'auto_export.py'), 'enqueue', '/nonexistent/signoff.json', '--regate-supersede'] + extra, capture_output=True, text=True)
        assert r.returncode == 2 and 'plan die' in r.stdout


# ---- end to end: the drain on a scratch ledger -------------------------------------------------------------------------------------------------
def _ledger():
    return dict(units={KEY: dict(state='done', odb_sha=OSHA, record=OLDREC, unit='w517__ax_eeeeeeeeee', die=DIE, element='w517', signoff='/k/so0/signoff.json')}, last_scan=0)


def _c(**kw):
    c = cand(**kw)
    c['hint']['element'] = 'w517'
    c.update(spool='60.json', spool_age_s=10, via='spool', tt=174.2, ff=19.52, top='w517', files=[('/k/base', '6_final.odb'), ('/k/so1', 'signoff.json')], display=[])
    return c


def _drain(tmp_path, mp, L, rows, cands, dropped=None):
    mp.setattr(AE, 'STATE', str(tmp_path))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        mp.setattr(AE, f, lambda *a, **k: None)
    mp.setattr(AE, 'load_ledger', lambda: L)
    mp.setattr(AE, 'agi_index', lambda: rows)
    mp.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    mp.setattr(AE, 'release_held', lambda L, **k: False)

    def probe(h, mode, arg, timeout=0):
        if mode == 'rmspool' and dropped is not None:
            dropped.extend(arg['files'])
        if mode == 'asidespool' and dropped is not None:
            dropped.extend('ASIDE:' + f for f, _why in arg['items'])
        return [{p: ((OSHA if p.endswith('6_final.odb') else 'sha-' + p), 10, []) for p in arg['paths']}] if mode == 'hash' else []
    mp.setattr(AE, 'probe', probe)
    out = []
    mp.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    mp.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=False, budget_s=60)) == 0
    return out


def test_e2e_exports_new_record_same_die_keeps_old_and_is_idempotent(tmp_path, monkeypatch):
    L, rows = _ledger(), [irow()]
    old = json.dumps(L['units'][KEY], sort_keys=True)
    out = _drain(tmp_path, monkeypatch, L, rows, [_c()])
    assert len(out) == 1
    u = out[0]
    assert u['die'] == DIE and u['supersedes'] == [OLDREC] and u['unit'] == 'w517__ax_%s__r%s' % (OSHA[:10], REC[:10])
    assert 'REGATE-SUPERSEDE' in u['src'] and 'R-MINIMAL SIGNED' in u['src'] and 'TIER-ROUTED[' not in u['src']
    assert 'superseded_die' not in u
    assert json.dumps(L['units'][KEY], sort_keys=True) == old and len(L['units']) == 2          # the ROUTED unit is untouched
    assert _drain(tmp_path, monkeypatch, L, rows, [_c()]) == [] and len(L['units']) == 2        # second drain: no second row
    L['units'][AE.supersede_key(KEY, REC)]['state'] = 'done'                                  # rtx-pro verified + INDEX row appended
    dropped = []
    assert _drain(tmp_path, monkeypatch, L, rows, [_c()], dropped) == [] and dropped == ['60.json']    # the spool file is dropped as done


def test_e2e_refused_cases_export_nothing_and_without_flag_stays_dropped(tmp_path, monkeypatch):
    L = _ledger()
    assert _drain(tmp_path, monkeypatch, L, [irow()], [_c(drc_truth=[])]) == []                            # gate fails
    assert L['units'] == _ledger()['units']                                                               # nothing written, the ROUTED unit not turned into a skip
    assert _drain(tmp_path, monkeypatch, _ledger(), [irow(src=SIGNED_SRC)], [_c()]) == []                  # old row not ROUTED
    assert _drain(tmp_path, monkeypatch, _ledger(), [irow()], [_c(bound_dbs=[OTHER])]) == []               # receipt bound elsewhere
    dropped = []
    c = _c()
    c['hint'] = dict(die=DIE, element='w517')
    # plain enqueue: not exported (the stock dedup).  TOOLFIX 12-24: the record is not in the INDEX, so its spool file is SET ASIDE with a reason, not deleted
    assert _drain(tmp_path, monkeypatch, _ledger(), [irow()], [c], dropped) == [] and dropped == ['ASIDE:60.json']


def test_index_append_same_die_new_record_keeps_both_rows(tmp_path):
    root = tmp_path / 'agi'
    root.mkdir()
    (root / 'INDEX.tsv').write_text('die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n' + '\t'.join(irow()) + '\n')
    new = AE.index_row(dict(die=DIE, unit='w517__ax_eeeeeeeeee__r6060606060', element='w517', kind='c', record=REC, odb_sha=OSHA, odb_size=10, state='meta', src='x'))

    def app():
        return subprocess.run([sys.executable, '-I', '-c', AE.INDEX_APPEND, str(root), OSHA, REC, ''], input=new, text=True, capture_output=True).stdout.strip()
    assert app() == 'APPENDED' and app() == 'HAVE'
    rows = [x.split('\t') for x in (root / 'INDEX.tsv').read_text().split('\n')[1:] if x]
    assert [r[3] for r in rows] == [OLDREC, REC]


def test_probe_forwards_the_spool_field():
    assert '("die", "element", "kind", "supersede_die", "regate_supersede")' in AE.PROBE      # the host-side spool reader copies the hint into the unit

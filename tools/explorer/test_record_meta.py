import base64
import gzip
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'tools'))
import record_defects   # noqa: E402
import record_meta      # noqa: E402
import server           # noqa: E402


def _rec(ff=-24.0):
    return dict(verdict='NOT SIGNED', route=dict(drc=0), reasons=['probe_through: FAIL probe kit'],
                checks=dict(setup_tt=dict(wns_ps=12.5), hold_ff=dict(wns_ps=ff, port_only_needs_parent=True, verdict='PASS')))


def test_summary_keeps_recorded_statuses():
    s = record_meta.summarize(_rec(), 'a' * 64, 'NOT EQUIVALENT')
    assert (s['verdict'], s['tt_setup_wns_ps'], s['ff_hold_wns_ps'], s['drc'], s['probe_through'], s['lec']) == (
        'NOT SIGNED', 12.5, -24.0, 0, True, 'NOT EQUIVALENT')
    assert 'input ports only' in s['port_hold'] and 'not run' in s['port_hold']
    assert record_meta.summarize({})['tt_setup_wns_ps'] is None


def _index(tmp_path):
    rows = ['die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256',
            's81\tx\tt\t%s\t\t/r/s81/x__ax_1/6_final.odb\t1\t%s' % ('1' * 64, 'e' * 64),
            's81\ty\tt\t%s\t\t/r/s81/y__ax_2/6_final.odb\t1\t%s' % ('2' * 64, 'f' * 64)]
    return '\n'.join(rows)


def test_defects_from_hold_and_revoke_lists(tmp_path):
    (tmp_path / 'lanes').mkdir()
    (tmp_path / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv').write_text(
        'epyc7:/k/x\tHOLD\tKNOWN-DEFECT[C-FUNC]: wrong output | row\t2026\nepyc7:/k/z\tCLEARED\tKNOWN-DEFECT[C-OLD]: gone\t2026\n')
    got = record_defects.defects(tmp_path, _index(tmp_path), lambda coord, lines: {'1' * 64}, {'f' * 64})
    assert [d['class'] for d in got['s81/x__ax_1']['defects']] == ['C-FUNC']
    assert [d['class'] for d in got['s81/y__ax_2']['defects']] == ['REVOKED']


def test_server_prefers_the_clean_export_and_shows_the_defect(tmp_path, monkeypatch):
    def exp(name, mtime):
        return dict(die='s81', name=name, mtime=mtime, signoff_summary=record_meta.summarize(_rec()))
    arch, defs = tmp_path / 'a.json', tmp_path / 'd.json'
    arch.write_text(json.dumps(dict(export=[exp('x__ax_1', 1), exp('x__ax_9', 2)])))
    defs.write_text(json.dumps(dict(units={'s81/x__ax_9': dict(die='s81', defects=[{'class': 'C-FUNC', 'text': 't'}])})))
    monkeypatch.setattr(server, 'ARCHIVE_INDEX', arch)
    monkeypatch.setattr(server, 'DEFECTS', defs)
    monkeypatch.setattr(server, '_SIG', dict(key=None, by_unit={}, by_name={}, defects={}))
    r = dict(die='s81', name='x', archive=dict(units=['x__ax_1', 'x__ax_9']))
    assert server.signoff_record(r)['unit'] == 'x__ax_1' and server.signoff_record(r)['known_defect'] == []
    only = server.signoff_record(dict(die='s81', name='x', archive=dict(units=['x__ax_9'])))
    assert only['known_defect'][0]['class'] == 'C-FUNC'
    assert server.signoff_record(dict(die='s81', name='absent', archive={})) is None


def test_legacy_export_takes_its_figures_from_the_signed_store(tmp_path, monkeypatch):
    rid = 'a' * 64
    arch = tmp_path / 'a.json'
    arch.write_text(json.dumps(dict(export=[], agidock_index_tsv='die\telement\tkind\trecord\tdb\trtx_db\ns81\tx\tc\t%s\t\t/r/s81/x/6_final.odb' % rid)))
    (tmp_path / 'records' / 'aa').mkdir(parents=True)
    blob = base64.b64encode(gzip.compress(json.dumps(_rec()).encode())).decode()
    with gzip.open(tmp_path / 'records' / 'aa' / (rid + '.json.gz'), 'wt') as f:
        json.dump(dict(signoff_json=blob), f)
    monkeypatch.setattr(server, 'ARCHIVE_INDEX', arch)
    monkeypatch.setattr(server, 'DEFECTS', tmp_path / 'none.json')
    monkeypatch.setattr(server, 'SIGNED_STORE', tmp_path)
    monkeypatch.setattr(server, '_SIG', dict(key=None, by_unit={}, by_name={}, defects={}))
    got = server.signoff_record(dict(die='s81', name='x', archive=dict(units=['x'])))
    assert got['record'] == rid and got['tt_setup_wns_ps'] == 12.5 and got['unit'] == 'x'

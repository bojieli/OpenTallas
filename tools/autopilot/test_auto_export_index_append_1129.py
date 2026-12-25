"""a full archive volume must not leave half an INDEX row, and a garbled line must not count as the record being indexed"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402

HEAD = 'die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n'


def row(name, sha):
    return '\t'.join(['s81', name, 't', 'r', '', '/r/%s/6_final.odb' % name, '1', sha, 'p', 'm', 'RTX-FULL-AGI-META', 's']) + '\n'


def append(root, text, sha, prelude=''):
    return subprocess.run([sys.executable, '-I', '-c', prelude + AE.INDEX_APPEND, str(root), sha], input=text, text=True, capture_output=True)


def test_append_starts_a_new_line_and_ignores_a_garbled_line(tmp_path):
    a, b = 'a' * 64, 'b' * 64
    half = row('x', a)[:-20].rstrip('\t')
    (tmp_path / 'INDEX.tsv').write_text(HEAD + half)
    assert append(tmp_path, row('y', b), b).stdout.strip() == 'APPENDED'
    assert (tmp_path / 'INDEX.tsv').read_text().splitlines()[-1].split('\t')[1] == 'y'
    assert append(tmp_path, row('y', b), b).stdout.strip() == 'HAVE'
    merged = HEAD + row('x', a)[:60] + row('y', b)
    assert AE.garbled_shas(merged) == {b}
    (tmp_path / 'INDEX.tsv').write_text(merged)
    assert append(tmp_path, row('y', b), b).stdout.strip() == 'APPENDED'
    assert AE.garbled_shas((tmp_path / 'INDEX.tsv').read_text()) == set()


def test_failed_write_leaves_the_file_unchanged(tmp_path):
    (tmp_path / 'INDEX.tsv').write_text(HEAD)
    short = 'import os\n_w=os.write\nos.write=lambda fd,b:_w(fd,b[:10])\n'
    r = append(tmp_path, row('y', 'b' * 64), 'b' * 64, prelude=short)
    assert r.returncode and (tmp_path / 'INDEX.tsv').read_text() == HEAD


def test_requeue_only_done_split_units_with_a_garbled_row():
    L = dict(units=dict(g=dict(state='done', how_stored=AE.SPLIT_STATUS, odb_sha='g'), k=dict(state='done', how_stored=AE.SPLIT_STATUS, odb_sha='k'),
                        s=dict(state='skip', odb_sha='g')))
    assert AE.requeue_garbled(L, {'g'}) == 1
    assert [L['units'][x]['state'] for x in 'gks'] == ['meta', 'done', 'skip']


def test_archive_full_unit_is_retried_and_staged_to_rtx(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    u = dict(state='err', err='mkdir failed: mkdir: No space left on device', tries=3, unit='x__ax_1', shas={'6_final.odb': 'a'}, die='s81')
    other = dict(state='err', err='stream failed', tries=3, unit='y', shas={}, die='s81')
    AE.save_ledger(dict(units={'h:/x': u, 'h:/y': other}))
    import json
    pend = json.loads((tmp_path / 'pending_rtx.json').read_text())
    assert [(p['key'], p['mode'], p['stage_only']) for p in pend] == [('h:/x', 'host', True)]
    assert AE.archive_full(u) and not AE.archive_full(other)


def test_tar_short_write_counts_as_archive_full():
    u = dict(state='err', err="stream failed host rc 0 agi rc 2 b'tar: x_ff.lib: Wrote only 2560 of 10240 bytes'")
    assert AE.archive_full(u) and not AE.archive_full(dict(state='err', err='hash mismatch'))


# COUNT-LOSS 12-23 (sle_st_a_v1__cl989804f6__cl18eece69): a DRC-NOT-RUN control row of a counted element, whose folder held only odb + sdc, replaced the counted row
def _crow(root, el, rec, status, src, files=('6_final.odb', 'signoff.json')):
    d = root / el / rec
    d.mkdir(parents=True, exist_ok=True)
    for f in files:
        (d / f).write_bytes(b'x')
    return '\t'.join(['qwen_compute', el, 't', rec, str(d / '6_final.odb'), '', '1', rec * 2, '', str(d / 'signoff.json'), status, src]) + '\n'


def _two(tmp_path):
    (tmp_path / 'INDEX.tsv').write_text(HEAD + _crow(tmp_path, 'sle_x', 'aaaa', 'ARCHIVED-BOTH', 'AUTO-EXPORT SIGNED TT -7.01'))
    return tmp_path


def test_an_incomplete_folder_gets_no_row(tmp_path):
    _two(tmp_path)
    r = append(tmp_path, _crow(tmp_path, 'sle_y', 'bbbb', 'ARCHIVED-STREAM', 'AUTO-EXPORT SIGNED', files=('6_final.odb',)), 'bbbb' * 2)
    assert r.returncode and 'INCOMPLETE' in r.stderr and 'sle_y' not in (tmp_path / 'INDEX.tsv').read_text()
    (tmp_path / 'sle_y' / 'bbbb' / 'signoff.json').write_bytes(b'')                    # a zero-byte file is not there
    assert append(tmp_path, _crow(tmp_path, 'sle_y', 'bbbb', 'ARCHIVED-STREAM', 'AUTO-EXPORT SIGNED', files=('6_final.odb',)), 'bbbb' * 2).returncode


def test_a_control_row_of_a_counted_element_gets_its_own_element_name(tmp_path):
    _two(tmp_path)
    new = _crow(tmp_path, 'sle_x', 'dddd', 'ARCHIVED-STREAM', 'AUTO-EXPORT TIER-ROUTED[router DRC 0, NOT signed off, DRC-NOT-RUN] SIGNED')
    assert append(tmp_path, new, 'dddd' * 2).stdout.strip() == 'APPENDED'
    rows = [l.split('\t') for l in (tmp_path / 'INDEX.tsv').read_text().splitlines()[1:]]
    assert [r[1] for r in rows] == ['sle_x', 'sle_x.ctl_dddd'] and rows[1][3] == 'dddd'


def test_a_signed_row_of_a_counted_element_and_a_control_row_of_a_new_element_keep_their_names(tmp_path):
    _two(tmp_path)
    assert append(tmp_path, _crow(tmp_path, 'sle_x', 'cccc', 'ARCHIVED-BOTH', 'AUTO-EXPORT SIGNED TT 59'), 'cccc' * 2).stdout.strip() == 'APPENDED'
    assert append(tmp_path, _crow(tmp_path, 'sle_n', 'eeee', 'ARCHIVED-BOTH', 'AUTO-EXPORT DRC-NOT-RUN'), 'eeee' * 2).stdout.strip() == 'APPENDED'
    assert [l.split('\t')[1] for l in (tmp_path / 'INDEX.tsv').read_text().splitlines()[1:]] == ['sle_x', 'sle_x', 'sle_n']


def test_a_control_row_of_the_same_record_is_not_renamed(tmp_path):
    (tmp_path / 'INDEX.tsv').write_text(HEAD + _crow(tmp_path, 'sle_x', 'dddd', 'ARCHIVED-BOTH', 'AUTO-EXPORT SIGNED'))
    new = _crow(tmp_path, 'sle_x', 'dddd', 'ARCHIVED-BOTH', 'AUTO-EXPORT DRC-NOT-RUN').replace('dddddddd', 'ffffffff')      # same record id, another ODB sha
    assert append(tmp_path, new, 'ffffffff').stdout.strip() == 'APPENDED'
    assert [l.split('\t')[1] for l in (tmp_path / 'INDEX.tsv').read_text().splitlines()[1:]] == ['sle_x', 'sle_x']

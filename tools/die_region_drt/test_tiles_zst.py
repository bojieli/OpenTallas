"""routed_odb() / compress_tile() / tile_done(): a tile is routed.odb or a routed.odb.zst that matches its receipt; never a guess."""
import json
import os
import shutil
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tiles as T  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which('zstd') is None, reason='zstd not installed')
BODY = b'routed-tile-' * 5000


def _tile(tmp_path, compress=False, log=True):
    d = tmp_path / 't0_0'
    d.mkdir()
    (d / 'routed.odb').write_bytes(BODY)
    if log:
        (d / 'drt.log').write_text('x\nOT_FLOW_DONE\n')
    if compress:
        T.compress_tile(d)
    return d


def _names(d):
    return sorted(x.name for x in d.iterdir())


def test_plain_is_read_as_it_is(tmp_path):
    d = _tile(tmp_path)
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p == d / 'routed.odb'


def test_compress_makes_zst_and_receipt_and_removes_plain(tmp_path):
    d = _tile(tmp_path, compress=True)
    assert _names(d) == ['drt.log', 'routed.odb.zst', 'routed.odb.zst.json']
    r = json.loads((d / T.RECEIPT).read_text())
    assert r['odb_bytes'] == len(BODY) and r['zst_bytes'] == (d / 'routed.odb.zst').stat().st_size
    assert T.zst_verified(d)


def test_compressed_is_decompressed_to_a_temp_that_is_removed(tmp_path):
    d = _tile(tmp_path, compress=True)
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p.name.startswith('.routed.') and p.read_bytes() == BODY
        seen = p
    assert not seen.exists() and 'routed.odb' not in _names(d)


def test_temps_of_two_readers_differ(tmp_path):
    _tile(tmp_path, compress=True)
    with T.routed_odb(tmp_path, 't0_0') as a, T.routed_odb(tmp_path, 't0_0') as b:
        assert a != b and a.exists() and b.exists()


def test_temp_is_removed_when_the_reader_raises(tmp_path):
    d = _tile(tmp_path, compress=True)
    with pytest.raises(RuntimeError):
        with T.routed_odb(tmp_path, 't0_0'):
            raise RuntimeError('reader failed')
    assert _names(d) == ['drt.log', 'routed.odb.zst', 'routed.odb.zst.json']


def test_stale_temp_older_than_a_day_swept_young_one_kept_other_tile_untouched(tmp_path):
    d = _tile(tmp_path, compress=True)
    old, young = d / '.routed.h.1.aa.odb', d / '.routed.h.2.bb.odb'
    other = tmp_path / 't1_0'
    other.mkdir()
    foreign = other / '.routed.h.3.cc.odb'
    for f in (old, young, foreign):
        f.write_bytes(b'x')
    t = time.time() - 2 * 86400
    os.utime(old, (t, t))
    os.utime(foreign, (t, t))
    with T.routed_odb(tmp_path, 't0_0'):
        pass
    assert not old.exists() and young.exists() and foreign.exists()


def test_zst_without_receipt_refused(tmp_path):
    d = _tile(tmp_path, compress=True)
    (d / T.RECEIPT).unlink()
    with pytest.raises(SystemExit, match='does not match'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass


def test_zst_with_wrong_size_or_sha_refused(tmp_path):
    d = _tile(tmp_path, compress=True)
    z = d / 'routed.odb.zst'
    good = z.read_bytes()
    z.write_bytes(good[:-1] + bytes([good[-1] ^ 1]))       # same size, other sha
    assert not T.zst_verified(d)
    z.write_bytes(good + b'0')                              # other size
    assert not T.zst_verified(d)
    with pytest.raises(SystemExit, match='does not match'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass


def test_receipt_odb_sha_must_match_the_decompressed_bytes(tmp_path):
    d = _tile(tmp_path, compress=True)
    r = json.loads((d / T.RECEIPT).read_text())
    r['odb_sha256'] = '0' * 64
    (d / T.RECEIPT).write_text(json.dumps(r))
    with pytest.raises(SystemExit, match='another sha256'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass
    assert not [x for x in d.iterdir() if x.name.startswith('.routed.')]


def test_both_present_plain_matching_receipt_is_used(tmp_path):
    d = _tile(tmp_path, compress=True)
    (d / 'routed.odb').write_bytes(BODY)
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p == d / 'routed.odb'


def test_both_present_plain_not_matching_refused_even_with_a_valid_zst(tmp_path):
    d = _tile(tmp_path, compress=True)
    (d / 'routed.odb').write_bytes(b'stale partial copy')
    assert T.zst_verified(d)
    with pytest.raises(SystemExit, match='t0_0.*does not match'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass


def test_both_present_neither_matching_refused(tmp_path):
    d = _tile(tmp_path, compress=True)
    (d / 'routed.odb').write_bytes(b'other')
    (d / 'routed.odb.zst').write_bytes(b'garbage')
    with pytest.raises(SystemExit, match='does not match'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass


def test_compress_checks_the_zst_decompresses_to_the_odb(tmp_path, monkeypatch):
    d = _tile(tmp_path)
    real = T.subprocess.run

    def bad_zstd(cmd, *a, **k):
        r = real(cmd, *a, **k)
        if cmd[:2] == ['zstd', '-3']:                    # the compressor "succeeds" but writes another file's content
            other = tmp_path / 'other'
            other.write_bytes(b'something else')
            real(['zstd', '-q', '-f', '-o', cmd[cmd.index('-o') + 1], str(other)], check=True)
        return r
    monkeypatch.setattr(T.subprocess, 'run', bad_zstd)
    with pytest.raises(SystemExit, match='does not decompress'):
        T.compress_tile(d)
    assert _names(d) == ['drt.log', 'routed.odb']


def test_none_when_no_result(tmp_path):
    (tmp_path / 't0_0').mkdir()
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p is None


def test_tile_done_accepts_plain_or_verified_zst_only(tmp_path):
    d = _tile(tmp_path)
    assert T.tile_done(d)
    T.compress_tile(d)
    assert T.tile_done(d)
    (d / T.RECEIPT).unlink()
    assert not T.tile_done(d)
    (d / 'drt.log').write_text('no flow done')
    assert not T.tile_done(d)


def test_compress_refuses_an_existing_zst_and_a_missing_plain(tmp_path):
    d = _tile(tmp_path, compress=True)
    with pytest.raises(SystemExit, match='missing'):
        T.compress_tile(d)
    (d / 'routed.odb').write_bytes(BODY)
    with pytest.raises(SystemExit, match='exists'):
        T.compress_tile(d)


def test_merge_reads_tiles_through_routed_odb():
    import inspect
    src = inspect.getsource(T.merge)
    assert 'routed_odb(out, name)' in src and "'routed.odb'" not in src


def test_results_and_reroute_know_the_zst_and_receipt():
    import inspect
    assert 'routed.odb.zst' in T.RESULTS and T.RECEIPT in T.RESULTS
    assert 'RECEIPT' in inspect.getsource(T.route_tile)


def _merge_cmd(tmp_path, monkeypatch, zst):
    import types
    (tmp_path / 't0_0').mkdir()
    if zst:
        (tmp_path / 't0_0' / 'routed.odb.zst').write_bytes(b'x')
    (tmp_path / 'run.json').write_text(json.dumps(dict(ckpt='/x/ck/ckpt.odb')))
    seen = []
    monkeypatch.setattr(T.subprocess, 'run', lambda cmd, *a, **k: seen.append(cmd) or types.SimpleNamespace(returncode=0))
    monkeypatch.setattr(T.shutil, 'which', lambda n: '/usr/bin/zstd')
    a = types.SimpleNamespace(dir=tmp_path, image='img', mem=1, threads=1)
    with pytest.raises(SystemExit):
        T.host_merge(a)
    return seen[-1]


def test_merge_container_gets_the_hosts_zstd_when_a_tile_is_compressed(tmp_path, monkeypatch):
    cmd = _merge_cmd(tmp_path, monkeypatch, zst=True)
    assert '/hz/zstd:ro' in cmd and '-v /lib/x86_64-linux-gnu:/hz/lib:ro' in cmd
    assert "-e 'OT_ZSTD=/hz/lib/ld-linux-x86-64.so.2 --library-path /hz/lib /hz/zstd'" in cmd


def test_merge_container_gets_nothing_extra_for_plain_tiles(tmp_path, monkeypatch):
    cmd = _merge_cmd(tmp_path, monkeypatch, zst=False)
    assert '/hz' not in cmd and 'OT_ZSTD' not in cmd


def test_routed_odb_runs_the_zstd_the_environment_names(tmp_path, monkeypatch):
    d = _tile(tmp_path, compress=True)
    real = shutil.which('zstd')
    wrapper = tmp_path / 'myzstd'
    wrapper.write_text('#!/bin/sh\necho used >> ' + str(tmp_path / 'used.log') + '\nexec ' + real + ' "$@"\n')
    wrapper.chmod(0o755)
    monkeypatch.setenv('OT_ZSTD', str(wrapper))
    monkeypatch.setenv('PATH', str(tmp_path / 'nowhere'))          # no zstd on the PATH, as in the ORFS image
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p.read_bytes() == BODY
    assert (tmp_path / 'used.log').exists() and d.exists()


def test_merge_stops_with_a_message_when_zst_tiles_and_no_host_zstd(tmp_path, monkeypatch):
    import types
    (tmp_path / 't0_0').mkdir()
    (tmp_path / 't0_0' / 'routed.odb.zst').write_bytes(b'x')
    (tmp_path / 'run.json').write_text(json.dumps(dict(ckpt='/x/ck/ckpt.odb')))
    monkeypatch.setattr(T.shutil, 'which', lambda n: None)
    monkeypatch.setattr(T.subprocess, 'run', lambda *a, **k: pytest.fail('docker started without zstd'))
    with pytest.raises(SystemExit, match='zstd is not on this host'):
        T.host_merge(types.SimpleNamespace(dir=tmp_path, image='img', mem=1, threads=1))

"""routed_odb(): the merge reads <tile>/routed.odb or <tile>/routed.odb.zst, never both, and leaves no temp file behind."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tiles as T  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which('zstd') is None, reason='zstd not installed')


def _tile(tmp_path, plain=None, comp=None):
    d = tmp_path / 't0_0'
    d.mkdir()
    if plain is not None:
        (d / 'routed.odb').write_bytes(plain)
    if comp is not None:
        f = tmp_path / 'src.odb'
        f.write_bytes(comp)
        subprocess.run(['zstd', '-q', '-3', '-o', str(d / 'routed.odb.zst'), str(f)], check=True)
    return d


def test_plain_is_read_as_it_is(tmp_path):
    d = _tile(tmp_path, plain=b'plain')
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p == d / 'routed.odb' and p.read_bytes() == b'plain'
    assert (d / 'routed.odb').exists()


def test_compressed_is_decompressed_to_a_temp_that_is_removed(tmp_path):
    d = _tile(tmp_path, comp=b'compressed' * 1000)
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p != d / 'routed.odb.zst' and p.read_bytes() == b'compressed' * 1000
        seen = p
    assert not seen.exists() and (d / 'routed.odb.zst').exists()
    assert sorted(x.name for x in d.iterdir()) == ['routed.odb.zst']


def test_temp_is_removed_when_the_reader_raises(tmp_path):
    d = _tile(tmp_path, comp=b'x' * 100)
    with pytest.raises(RuntimeError):
        with T.routed_odb(tmp_path, 't0_0'):
            raise RuntimeError('reader failed')
    assert sorted(x.name for x in d.iterdir()) == ['routed.odb.zst']


def test_none_when_no_result(tmp_path):
    (tmp_path / 't0_0').mkdir()
    with T.routed_odb(tmp_path, 't0_0') as p:
        assert p is None


def test_both_present_refused_naming_the_tile(tmp_path):
    _tile(tmp_path, plain=b'a', comp=b'b')
    with pytest.raises(SystemExit, match='t0_0.*both'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass


def test_corrupt_zst_refused_and_no_temp(tmp_path):
    d = tmp_path / 't0_0'
    d.mkdir()
    (d / 'routed.odb.zst').write_bytes(b'not zstd')
    with pytest.raises(SystemExit, match='zstd -d'):
        with T.routed_odb(tmp_path, 't0_0'):
            pass
    assert sorted(x.name for x in d.iterdir()) == ['routed.odb.zst']


def test_merge_reads_tiles_through_routed_odb():
    import inspect
    src = inspect.getsource(T.merge)
    assert 'routed_odb(out, name)' in src and "'routed.odb'" not in src

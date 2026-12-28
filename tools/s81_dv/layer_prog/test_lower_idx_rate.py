"""the index scan job of lower_idx leaves only with a measured P / T0 (lower_bk.reader_rate)"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eng_window  # noqa: E402
import lower_idx as LI  # noqa: E402
from layer_prog.test_bound_ctl_lanes import rate_record  # noqa: E402

SCORE = dict(op='attn.idx.score', start=100.0, end=900.0)


@pytest.fixture
def scan(monkeypatch, tmp_path):
    """lower() of the scan step on rank 0, shard die 0 of 3, 2,048 keys; the query is all zero"""
    meta = dict(layer='L14', layer_index=14, rank=0, state=dict(rows={'14': dict(index_keys=2047)}))
    val = {'ops/attn.idx.q.bin': np.zeros((32, 128)), 'ops/attn.idx.weights.bin': np.zeros(32)}
    names = ('attn.idx.newkey', 'attn.idx.score', 'attn.idx.q', 'attn.idx.weights')
    monkeypatch.setattr(LI, '_fx', lambda fx: (fx, meta, {}, {n: {} for n in names}))
    monkeypatch.setattr(LI, '_ld', lambda fx, rel, info: val[rel])
    monkeypatch.setattr(LI, '_lc', lambda: type('LC', (), dict(pack_fp4_ue8m0=staticmethod(
        lambda v: (np.zeros((32, 64), np.uint8), np.zeros((32, 4), np.uint8))))))
    monkeypatch.setattr(LI, '_bench_ok', lambda: (True, 'x'))
    monkeypatch.delenv('OT_IDX_READER_RATE', raising=False)
    monkeypatch.delenv('OT_IDX_SHARD_DIE', raising=False)
    return lambda **ctx: LI.lower(None, SCORE, dict(layer='L14', fixtures=tmp_path, **ctx))


def test_no_job_without_a_record(scan, tmp_path, monkeypatch):
    for r in (scan(), scan(idx_reader_rate=rate_record(tmp_path, late_words=3))):
        assert r['status'] == 'GAP' and 'index scan job not emitted' in r['gap']['missing']
        assert not r['events'] and not r['files'] and 'idx_job' not in r
    monkeypatch.setenv('OT_IDX_READER_RATE', str(tmp_path / 'nix.json'))
    assert 'not readable' in scan()['gap']['missing']


@pytest.mark.parametrize('by_env', [False, True])
def test_job_carries_the_measured_rate(scan, tmp_path, monkeypatch, by_env):
    f = rate_record(tmp_path, P=11, T0=1300)
    if by_env:
        monkeypatch.setenv('OT_IDX_READER_RATE', str(f))
    r = scan(**({} if by_env else dict(idx_reader_rate=f)))
    assert r['status'] == 'LOWERED' and r['gap'] is None
    hdr = int(next(v for k, v in r['files'].items() if k.endswith('idx_job.hex')).split()[0], 16)
    beat = int(r['events'][0]['words'][0][1], 16) >> 1
    for w in (hdr, beat):
        assert (w >> 81 & 0xFFFF, w >> 97 & 0xF) == (1300, 11)
    j = r['idx_job']
    assert (j['P'], j['T0'], j['rate_record']) == (11, 1300, str(f))
    assert j['cycles_model'] == 65 + 1300 + 10 + 11 * -(-j['N'] // 16) and 'T0 1300 P 11 ' in r['events'][0]['payload']


def test_job_and_length_have_no_default_rate():
    with pytest.raises(TypeError):
        LI.idx_job('x')
    with pytest.raises(TypeError):
        LI.scan_cycles(16)


def test_the_scan_is_a_reader_of_all_channels_for_its_whole_length(scan, tmp_path):
    """eng_window.py keeps it out of an Engram window; its open reads are not known, so it counts with the reader's limit"""
    r = scan(idx_reader_rate=rate_record(tmp_path, P=11, T0=1300))
    (x,), j = r['hbm_readers'], r['idx_job']
    assert (x['first'], x['last'], x['done'], x['open'], x['limit']) == (j['t_hdr'], j['t_hdr'] + j['cycles_model'], x['last'], None, 24) and 'channels' not in x
    with pytest.raises(ValueError, match='ENGRAM_OPEN_WORDS: 24 .*index scan'):
        eng_window.check([j['t_hdr']], [x])

"""A compressed layer of the die at position 2, from the fixture files to the q frames: the selected rows that the die holds itself.
The fixture is synthetic (random rows, no model data); its ops are computed with the campaign's own arithmetic, so Job's anchors hold."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1])]
import lower_svc as L  # noqa: E402
import rtl_hdc_v41x_attn_campaign as C  # noqa: E402

RANK = 2
# id bits: [5:4] die position, [7:6] stack.  Rows of all four positions, some of another stack
SEL = np.array(sorted([0x003, 0x013, 0x023, 0x02a, 0x031, 0x063, 0x0a5, 0x123, 0x12f, 0x135, 0x222, 0x305, 0x3e1, 0x321]), np.int64)
HELD = [int(g) for g in SEL if (int(g) >> 4) & 3 == RANK and (int(g) >> 6) & 3 == L.ST]


@pytest.fixture(scope='module')
def fx(tmp_path_factory):
    d = tmp_path_factory.mktemp('fx')
    V, rng, li = C.V, np.random.default_rng(3), 1
    h0, h1 = heads = [RANK * L.H, (RANK + 1) * L.H]
    job = C.random_job(rng, L.H, L.D, L.WIN + len(SEL), L.WIN)
    own = rng.standard_normal(L.D).astype(np.float32)
    codes, scales = C.fp8_row_codes(own)
    job.codes[L.WIN - 1], job.scales[L.WIN - 1] = codes, scales
    kvm, (sc, pv) = job.kvm(), job.expected()
    idx = {k: {} for k in ('ops', 'files')}

    def put(kind, name, a, **kw):
        rel = f'ops/{name}.bin' if kind == 'ops' else name
        a = np.asarray(a)
        (d / rel).parent.mkdir(exist_ok=True)
        (d / rel).write_bytes(a.tobytes())
        idx[kind][name] = dict(dtype=a.dtype.str, shape=list(a.shape), sha256=hashlib.sha256(a.tobytes()).hexdigest(), **kw)

    def all_heads(a):                                          # the other ranks' heads: other data, never used by this die
        out = np.full((4 * L.H,) + a.shape[1:], 3, np.float32)
        out[h0:h1] = a
        return out
    ck = np.zeros((int(SEL.max()) + 1, L.D // 2), np.uint8)
    cs = np.zeros((len(ck), L.D // 16), np.uint8)
    ck[SEL] = job.codes[L.WIN:, 0::2] | job.codes[L.WIN:, 1::2] << 4
    cs[SEL] = job.scales[L.WIN:]
    put('files', 'state/kv.window.codes.bin', job.codes[:L.WIN - 1].astype(np.uint8))
    put('files', 'state/kv.window.scale.bin', job.scales[:L.WIN - 1, 0::2].astype(np.uint8))
    put('files', f'state/kv.ckv{li}.codes.bin', ck)
    put('files', f'state/kv.ckv{li}.scale.bin', cs)
    put('files', 'weights/attn_sink.bin', np.linspace(-1, 1, L.H, dtype=np.float32), rows=heads)
    scale = np.float32(L.D ** -0.5)
    for name, a in {'attn.own_row_write': own, 'attn.q_rope': all_heads(job.q), 'attn.exp': all_heads(job.p),
                    'attn.idx.topk_final': SEL, 'attn.window_load': kvm[:L.WIN], 'attn.gather': kvm[L.WIN:], 'attn.rows_allgather': kvm,
                    'attn.scores': all_heads(V.mul(sc, scale)), 'attn.pv': all_heads(pv), 'attn.sink': np.ones(4 * L.H, np.float32)}.items():
        put('ops', name, np.asarray(a, np.int64 if a is SEL else np.float32))
    (d / 'meta.json').write_text(json.dumps(dict(
        layer='L1', layer_index=li, kind='compressed+indexer', rank=RANK, position=1000,
        tp_split=dict(heads=[[L.H * r, L.H * (r + 1)] for r in range(4)]))))
    for k, v in idx.items():
        (d / f'{k}.json').write_text(json.dumps(v))
    return d


@pytest.mark.parametrize('heads', [16, 8])
def test_the_die_at_position_2_fetches_its_own_rows(fx, heads):
    L._CACHE.clear()
    ctx = dict(fixtures=fx, layer='L1', svc_allq=True, svc_heads=heads, svc_timing_profile='legacy_fg3')
    r = L.lower(None, dict(op='attn.own_row_write'), ctx)
    assert r.get('status') != 'GAP', r.get('gap')
    (job, s), = L._CACHE.values()
    frames = {k: [w for _, w in v] for k, v in s['frame_words'].items()}
    # the position the slice is told
    assert frames['CFG'][0] >> 55 & 7 == 4 | RANK
    # every selected id is announced; the slice itself takes the ones of its position and stack
    n = len(SEL)
    ids = [frames['SEL_IDS'][1 + i // 16] >> 32 * (i % 16) & 0xFFFFFFFF for i in range(n)]
    assert ids == SEL.tolist() and HELD == [0x23, 0x2a, 0x123, 0x12f, 0x222, 0x321]
    # exactly the other rows come as ROWS words, each for all 8 tile pairs
    rows = [(w & 1023, w >> 31 & 7) for w in frames['ROWS'][1:]]
    assert sorted(rows) == [(k, p) for k in range(n) if int(SEL[k]) not in HELD for p in range(8)]
    # and the die's own HBM image holds exactly its own rows
    blocks = {k & 0xFFFFFFFF for k in job.hbm_image()}
    assert {(a - L.SB) // 9 for a in blocks if L.SB <= a < L.SB + 9 * 64} == {g >> 9 for g in HELD}
    for k, g in enumerate(SEL.tolist()):
        o, pc = 144 * (g & 15), g >> 8 & 1
        a = pc << 32 | L.SB + 9 * (g >> 9) + (o >> 8)
        img = job.hbm_image()
        two = img.get(a, 0) | img.get(a + 1, 0) << 256
        assert (two >> (o & 255) & (1 << 144) - 1 == job.tile_row(L.WIN + k, L.tile_of(0))) == (g in HELD), hex(g)

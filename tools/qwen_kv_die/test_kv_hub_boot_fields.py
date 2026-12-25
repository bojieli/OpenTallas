import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
S = importlib.util.spec_from_file_location('kv_hub_boot_fields', Path(__file__).with_name('kv_hub_boot_fields.py'))
F = importlib.util.module_from_spec(S)
S.loader.exec_module(F)


def vals():
    return {n: 400 if n.startswith(("TRUNK_D", "FLAG_D")) else hi for n, lo, hi in F.FIELDS}    # upper limits; check slot <= 1023


def test_header_is_current():
    assert (ROOT / 'rtl/qwen_sys/kv_hubboot_20261225/kv_hub_boot_fields.svh').read_text() == F.svh()


def test_round_trip_and_parity():
    v = {n: lo for n, lo, hi in F.FIELDS}
    up = F.pack(v)
    for i, (n, lo, hi) in enumerate(F.FIELDS):
        f = up[i // 2] >> (12 * (i % 2)) & 0xFFF
        assert f & 0x400 and bin(f).count('1') % 2 == 1
        x = f & 0x3FF
        assert (x - 1024 if lo < 0 and x > 511 else x) == v[n]


@pytest.mark.parametrize('kind', ['missing', 'unknown', 'high', 'low', 'text'])
def test_bad_values_stop(kind):
    v = vals()
    if kind == 'missing':
        v.pop('FR_OFS')
    elif kind == 'unknown':
        v['X'] = 1
    else:
        v['RET_PAD.EN_3'] = {'high': 64, 'low': -1, 'text': '3'}[kind]
    with pytest.raises(ValueError):
        F.pack(v)


def test_merge_keeps_the_old_words_and_seal():
    old = list(range(95)) + [0x514B564443464731]
    new = F.merge(old, vals())
    assert [w & (1 << 40) - 1 for w in new[:-1]] == old[:-1] and new[-1] == old[-1]
    with pytest.raises(ValueError):
        F.merge(new, vals())


def lane_table(seed=1):
    import random
    r = random.Random(seed)
    port, pair, hs = {}, [], []
    for p in (0, 1):
        ps = [f'{s}_{k}' for s in (F.STACKS[p], F.STACKS[p + 2]) for k in range(4)]
        trunk = r.randint(100, 125)
        for n in ps:
            port[n] = dict(rq=r.randint(40, 70), vport=r.randint(100, 110), ret=r.randint(60, 80), e=r.randint(130, 220))
        h = max(port[n]['rq'] + port[n]['vport'] + port[n]['ret'] for n in ps) + 3
        for n in ps:
            port[n]['vb'] = h + trunk - port[n]['rq'] - port[n]['vport']
        pair.append(dict(trunk=trunk, flag=r.randint(90, 190), join=3, sum_late=1, rh={n: r.randint(88, 125) for n in ('a0', 'a1', 'b0', 'b1')}))
        hs.append(h)
    end = max(hs[p] + pair[p]['trunk'] + 3 + x for p in (0, 1) for x in pair[p]['rh'].values())
    return dict(port=port, pair=pair, ahub=dict(ap=dict(WS=-36, WN=-36, ES=-34, EN=-35), fr=-7),
                attn={'HUB_START_DLY': 126, 'PV_LAG': 149, 'D_RL_ADD': end - hs[0] - 2 + 6, 'SERVICE_PAD': 576, 'Z_ADD': 127, 'EXP_ADD': 69, 'STACK_ADD.WS': 0,
                      'STACK_ADD.WN': 53, 'STACK_ADD.ES': 0, 'STACK_ADD.EN': 59, 'PUB_GAP': 176})


def test_derive_aligns_every_lane():
    for seed in range(20):
        t = lane_table(seed)
        v, facts = F.derive(t)
        for p in (0, 1):
            ps = [f'{s}_{k}' for s in (F.STACKS[p], F.STACKS[p + 2]) for k in range(4)]
            fia, trunk = v[f'FIRST_INPUT_AGE.pair{p}'], v[f'TRUNK_D.pair{p}']
            for n in ps:
                q = t['port'][n]
                assert q['rq'] + q['vport'] + q['ret'] + 3 + v[f'RET_PAD.{n}'] == fia - 1
                assert v[f"E_DLY.{n}"] + F.E_FIX + q["e"] == fia - 1 + trunk
        assert min(v[f'RET_PAD.{n}'] for n in t['port']) == 0
        assert min(v[f'RH_PAD.pair{p}.{n}'] for p in (0, 1) for n in ('a0', 'a1', 'b0', 'b1')) == 0
        assert facts['shortest reset (cycles)'] > 200


@pytest.mark.parametrize('change', ['vb', 'ret', 'e', 'rh', 'port', 'slot', 'join2', 'late2', 'nolate', 'drl+', 'drl-'])
def test_derive_stops(change):
    t = lane_table()
    if change == 'vb':
        t['port']['ES_2']['vb'] += 1
    elif change == 'ret':
        t['port']['WS_1']['ret'] = 0
    elif change == 'e':
        t["port"]["EN_3"]["e"] = -400          # E delay past its 511
    elif change == 'rh':
        t['pair'][1]['rh']['b1'] += 90
    elif change == 'port':
        del t['port']['WN_0']
    elif change == 'join2':                                 # the go of today's hub_C with a sum lane of depth 2; result ages moved along
        t['pair'] = [dict(p, join=2) for p in t['pair']]
        t['attn']['D_RL_ADD'] -= 1
    elif change == 'late2':
        t['pair'][1]['sum_late'] = 2
    elif change == 'nolate':
        del t['pair'][0]['sum_late']
    elif change in ('drl+', 'drl-'):
        t['attn']['D_RL_ADD'] += 1 if change == 'drl+' else -1
    else:
        t['pair'][0]['flag'] = 511
        t['pair'][0]['trunk'] = 511
    with pytest.raises(ValueError, match={'join2': 'JOIN_GO 2 ', 'late2': 'JOIN_GO 3 ', 'nolate': 'sum_late', 'drl+': 'D_RL_ADD', 'drl-': 'D_RL_ADD'}.get(change)):
        F.derive(t)


def test_join2_is_right_without_a_late_sum():
    t = lane_table()
    t['pair'] = [dict(p, join=2, sum_late=0) for p in t['pair']]
    t['attn']['D_RL_ADD'] -= 1
    assert F.derive(t)[0]['JOIN_GO.pair0'] == 2


def test_die_cfg_image_carries_the_values():
    import kv_static_kvjf_join as J
    a = [1] * 32
    plain = J.die_cfg_image(a, a, a, [0] * 43, 1, ages=[0] * 19)
    v = F.derive(lane_table())[0]
    full = J.die_cfg_image(a, a, a, [0] * 43, 1, ages=[0] * 19, hub_values=v)
    assert [w & ((1 << 40) - 1) for w in full[:-1]] == plain[:-1] and full[-1] == plain[-1]
    assert [w >> 40 for w in full[:-1]] == F.pack(v)

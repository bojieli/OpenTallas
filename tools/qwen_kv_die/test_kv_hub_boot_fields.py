import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
S = importlib.util.spec_from_file_location('kv_hub_boot_fields', Path(__file__).with_name('kv_hub_boot_fields.py'))
F = importlib.util.module_from_spec(S)
S.loader.exec_module(F)


def vals():
    return {n: hi for n, lo, hi in F.FIELDS}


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

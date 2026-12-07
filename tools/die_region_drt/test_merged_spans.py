import random

import numpy as np

import tiles as T


def union(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(v) for v in out]


def test_merged_spans_matches_plain_union():
    rng = random.Random(7)
    for _ in range(50):
        iv = [(a, a + rng.randint(0, 40)) for a in (rng.randint(0, 2000) for _ in range(rng.randint(1, 200)))]
        a = np.array(iv, dtype=np.int64)
        assert T.merged_spans(a[:, 0], a[:, 1]) == union(iv)

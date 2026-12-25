"""PackedIndex gives the answers of Index from arrays (S81 25 Dec: the clear-column tables of 319 types took over 330 GB as Python lists)."""
import gzip
import json
import random
import sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import block_metal as BM
import clock_bay_openings as BO
import die_trial as DT


def rects(rng, n):
    out = []
    for _ in range(n):
        x, y = rng.randrange(-5000, 90000), rng.randrange(-5000, 90000)
        w, h = rng.choice([(40, 40), (3000, 60), (60, 5000), (40000, 80), (80, 40000), (30000, 30000), (0, 50), (2000, 2000)])
        out.append((x, y, x + w, y + h))
    return out


def test_packed_index_answers_like_the_index():
    rng = random.Random(5)
    rs = rects(rng, 1500)
    a, b = BM.Index(rs), BM.PackedIndex(np.array(rs))
    hits = 0
    for q in rects(rng, 1500) + rs[:300] + [(-10**6, -10**6, 10**6, 10**6)]:
        want = a.near(q)
        assert b.near(q) == want
        hits += bool(want)
    assert 300 < hits < 1800
    assert BM.PackedIndex([]).near((0, 0, 10, 10)) == set()


def test_layer_array_is_layer_rects():
    m = {"layers": {"M3": {"rects": [1, 2, 3, 4, 5, 6, 7, 8]}, "M4": [9, 9, 10, 10]}}
    for L in ("M3", "M4", "M5"):
        assert [tuple(r) for r in BM.layer_array(m, L).tolist()] == [tuple(r) for r in BM.layer_rects(m, L)]
    with pytest.raises(ValueError, match="32 bits"):
        BM.layer_array({"layers": {"M3": [0, 0, 2**31, 1]}}, "M3")


class Map:
    def columns(self, x, y):
        return [(x + d, y, x + d + 162, y + 180) for d in range(0, 1458, 54)]


@pytest.mark.parametrize("workers", [1, 3])
def test_bay_columns_same_choice_as_with_lists(tmp_path, monkeypatch, workers):
    rng = random.Random(7)
    maps, want = {}, {}
    monkeypatch.setattr(BO, "HALO_NM", {"M3": 36, "M5": 24})
    for t in ("a", "b", "c", "without"):
        maps[t] = Map()
        if t != "without":
            blk = {L: rects(rng, 400) for L in ("M2", "M3", "M4", "M5")}
            with gzip.open(tmp_path / f"{t}.bm.json.gz", "wt") as f:
                json.dump({"schema": BM.SCHEMA, "layers": {L: {"rects": [v for r in rs for v in r]} for L, rs in blk.items()}}, f)
            c = BO.Columns(maps[t])
            c.idx, c.hidx = [BM.Index(rs) for L, rs in blk.items() if L in BO.COLUMN_LAYERS], {L: BM.Index(blk[L]) for L in ("M3", "M5")}
            want[t] = c
    monkeypatch.setattr(DT, "BAY_MAPS", maps)
    monkeypatch.setattr(DT, "KIT_WORKERS", workers)
    got = DT.bay_columns(tmp_path)
    assert list(got) == ["a", "b", "c"]
    seen = set()
    for t, c in got.items():
        assert all(isinstance(i, BM.PackedIndex) for i in c.idx) and len(c.idx) == 3 and set(c.hidx) == {"M3", "M5"}
        for _ in range(300):
            x, y = rng.randrange(0, 80000), rng.randrange(0, 80000)
            assert c(x, y) == want[t](x, y)
            seen.add(len(c(x, y)))
    assert seen == {0, 1, 2} or seen == {0, 2}

"""station_field_compact.py: scattered per-bit groups become one compact block per register, bit order kept, legal and collision-free.
The contract tested is the geometry of the written plan (grid, order, legality, no shared site), not a snapshot of the tool's choices."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import station_field_compact as M  # noqa: E402

CELL = [1.404, 0.27]


def _group(n, x0, y0, spread):
    """scattered group: bit i on its own far-apart site (like the per-bit rows of the old pin windows)"""
    return [[round(round((x0 + (i % 7) * spread) / 0.054) * 0.054, 6), round(round((y0 + (i // 7) * spread) / 0.27) * 0.27, 6)] for i in range(n)]


def _plan(n=30, extra_groups=None):
    st = dict(conn="bus:b", regs_um=[[100.0, 100.0], [400.0, 100.0]], from_um=[0, 100], to_um=[500, 100], bit_site_cell_um=CELL,
              bit_sites_um=[_group(n, 100, 100, 20.0), _group(n, 400, 100, 20.0)])
    ents = [st] + ([extra_groups] if extra_groups else [])
    return {"partition_types": {"T": {"outline_um": [800.0, 400.0], "internal_stations": ents}}}


def _rects(t):
    return [(80.0, 60.0, 130.0, 140.0)]            # a core near register 0


def _bbox(g):
    return min(p[0] for p in g), min(p[1] for p in g), max(p[0] for p in g) + CELL[0], max(p[1] for p in g) + CELL[1]


def test_groups_become_compact_in_bit_order_on_the_grid():
    raw = _plan()
    old = [list(map(list, g)) for g in raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"]]
    M.compact(raw, "T", [0], rows=6, rects_fn=_rects)
    for g, o in zip(raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"], old):
        assert len(g) == len(o) == 30
        x0, y0, x1, y1 = _bbox(g)
        assert (x1 - x0) <= 5 * CELL[0] + 1e-6 and (y1 - y0) <= 6 * CELL[1] + 1e-6          # 5 columns x 6 rows
        assert all(M.on_grid(x, M.SITE_W) and M.on_grid(y, M.ROW_H) for x, y in g)
        mnx, mny = x0, y0
        for i, (x, y) in enumerate(g):                                                     # bit i -> column i // 6, row i % 6
            assert abs(x - (mnx + (i // 6) * CELL[0])) < 1e-6 and abs(y - (mny + (i % 6) * CELL[1])) < 1e-6
        assert not (x0 < 130.0 and 80.0 < x1 and y0 < 140.0 and 60.0 < y1)                 # clear of the core
    sites = [tuple(p) for g in raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"] for p in g]
    assert len(set(sites)) == len(sites)


def test_no_block_on_a_site_another_register_holds():
    free = _plan()
    M.compact(free, "T", [0], rows=6, rects_fn=lambda t: [])
    first = free["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][0]
    other = dict(conn="bus:o", regs_um=[[100.0, 100.0]], bit_site_cell_um=CELL, bit_sites_um=[[list(first[7])]])     # holds one site of the block it would take
    raw = _plan(extra_groups=other)
    held = set(M.cells_of(first[7][0], first[7][1], CELL[0]))
    M.compact(raw, "T", [0], rows=6, rects_fn=lambda t: [])
    got = raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][0]
    assert got != first
    assert not any(k in held for x, y in got for k in M.cells_of(x, y, CELL[0]))


def test_block_stays_inside_the_outline_inset():
    raw = _plan()
    raw["partition_types"]["T"]["internal_stations"][0]["regs_um"][0] = [3.0, 3.0]
    M.compact(raw, "T", [0], rows=6, rects_fn=lambda t: [])
    x0, y0, x1, y1 = _bbox(raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][0])
    assert x0 >= M.INSET - 1e-6 and y0 >= M.INSET - 1e-6


def test_refusals_are_named():
    raw = _plan()
    raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][1] = raw["partition_types"]["T"]["internal_stations"][0]["bit_sites_um"][1][:-1]
    with pytest.raises(M.FieldError, match="differ in bit count"):
        M.compact(raw, "T", [0], rows=6, rects_fn=_rects)
    raw = _plan()
    with pytest.raises(M.FieldError, match="no legal"):
        M.compact(raw, "T", [0], rows=6, radius=20.0, rects_fn=lambda t: [(0.0, 0.0, 800.0, 400.0)])
    raw = _plan()
    raw["partition_types"]["T"]["internal_stations"][0]["bit_site_cell_um"] = [1.4, 0.27]
    with pytest.raises(M.FieldError, match="off the placement grid"):
        M.compact(raw, "T", [0], rows=6, rects_fn=_rects)


def test_cli_writes_receipt(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "obstacle_rects", _rects)
    monkeypatch.setattr(M, "compact", lambda raw, t, s, rows=None, radius=80.0, rects_fn=_rects, _c=M.compact: _c(raw, t, s, rows, radius, rects_fn))
    p = tmp_path / "in.json"
    p.write_text(json.dumps(_plan()))
    out = tmp_path / "out.json"
    assert M.main([str(p), str(out), "--type", "T", "--station", "0", "--rows", "6"]) == 0
    rec = json.loads(Path(str(out) + ".field_compact.receipt.json").read_text())
    assert len(rec["groups"]) == 2 and rec["groups"][0]["rows"] == 6 and rec["plan_out_sha256"] == M.sha(out)
    assert M.main([str(p), str(out), "--type", "T", "--station", "0"]) == 1                 # never clobbers

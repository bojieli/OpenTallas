"""CLK-TOOL-REACH-SPEED: reach_detour (vectorised legality grid + C / python A*) returns exactly what
reach_detour_legacy returns; the persistent route cache is keyed by the search box content."""
import json
import os
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402


class Fake:
    """SiteMap stand-in with the same legality rule (partition rect inset 0.5 inclusive, forbidden rect strict)"""
    bay = None

    def __init__(self, W, H, parts, forb):
        self.W, self.H, self.parts, self.forb = W, H, parts, forb

    def legal(self, q):
        x, y = q
        if not any(r[0] + .5 <= x <= r[2] - .5 and r[1] + .5 <= y <= r[3] - .5 for r in self.parts):
            return False
        if any(r[0] < x < r[2] and r[1] < y < r[3] for r in self.forb):
            return False
        return self.bay is None or self.bay.near(q)


def random_case(seed):
    rnd = random.Random(seed)
    W, H = 3000., 2000.
    parts = [(0, 0, W, H)] if seed % 3 else [(0, 0, 1500, H), (1500, 0, W, H)]
    forb = []
    for _ in range(rnd.randint(1, 12)):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        forb.append((x, y, x + rnd.uniform(5, 900), y + rnd.uniform(5, 700), "core"))
    a = (rnd.uniform(10, 500), rnd.uniform(10, H - 10))
    b = (rnd.uniform(2000, W - 10), rnd.uniform(10, H - 10))
    return Fake(W, H, parts, forb), a, b


def three(site, a, b, reach=120, monkeypatch=None, **kw):
    old = DT.reach_detour_legacy(site, a, b, reach, **kw)
    new = DT.reach_detour_fast(site, a, b, reach, **kw)
    os.environ["OT_REACH_NO_C"] = "1"
    try:
        py = DT.reach_detour_fast(site, a, b, reach, **kw)
    finally:
        del os.environ["OT_REACH_NO_C"]
    return old, new, py


@pytest.mark.parametrize("seed", range(40))
@pytest.mark.parametrize("margin", [100., 300.])
def test_random_identity(seed, margin):
    site, a, b = random_case(seed)
    old, new, py = three(site, a, b, margin=margin)
    assert new == old
    assert py == old


def test_random_has_both_found_and_none():
    got = [three(*random_case(s), margin=100.)[0] for s in range(40)]
    assert any(g is None for g in got) and any(g is not None for g in got)


def test_open_field_tie_plateau():
    site = Fake(1000., 1000., [(0, 0, 1000., 1000.)], [])
    old, new, py = three(site, (13.3, 17.7), (700.1, 523.9), margin=50.)
    assert old is not None and new == old and py == old


def test_start_and_goal_forced_legal():
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(0, 0, 60., 400., "c"), (900., 0, 1000., 400., "c")])
    old, new, py = three(site, (30., 200.), (950., 200.), margin=50.)
    assert old is not None and new == old and py == old


def test_thin_wall_jump_and_no_path():
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 410., 400., "c")])        # 10 um wall: jumpable
    old, new, py = three(site, (100., 200.), (800., 200.), margin=50.)
    assert old is not None and new == old and py == old
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 700., 400., "c")])        # 300 um wall > reach: no path
    old, new, py = three(site, (100., 200.), (800., 200.), margin=50.)
    assert old is None and new is None and py is None


def test_wall_needs_wider_margin():
    site = Fake(3000., 3000., [(0, 0, 3000., 3000.)], [(1000., 800., 1100., 2300., "c")])
    old, new, py = three(site, (900., 1500.), (1300., 1500.), margin=100., reach=60)
    assert old is None and new is None and py is None
    old, new, py = three(site, (900., 1500.), (1300., 1500.), margin=1000., reach=60)
    assert old is not None and new == old and py == old


def test_max_expand_exceeded():
    site = Fake(1000., 1000., [(0, 0, 1000., 1000.)], [])
    for me in (5, 3000):
        old, new, py = three(site, (13.3, 17.7), (700.1, 523.9), margin=50., max_expand=me)
        assert old is None and new is None and py is None
    old, new, py = three(site, (13.3, 17.7), (700.1, 523.9), margin=50., max_expand=300000)
    assert old is not None and new == old and py == old


def test_grid_equals_site_legal_on_edges():
    # rect edges exactly on grid coordinates: strict (forbidden) vs inclusive (partition inset) comparisons
    step, x0, y0 = 5.4, 0.0, 0.0
    xs = [round(x0 + i * step, 3) for i in range(40)]
    ys = [round(y0 + j * step, 3) for j in range(30)]
    site = Fake(500., 500., [(xs[2] - .5, ys[2] - .5, xs[35] + .5, ys[25] + .5), (xs[3], ys[3], xs[5], ys[5])],
                [(xs[10], ys[8], xs[14], ys[12], "c"), (xs[20] - 0.0004, ys[8], xs[22], ys[12] + 0.0004, "c")])
    ok = DT._rd_legal_grid(site, xs, ys, (0, 0), (39, 29))
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            want = site.legal((x, y)) or (i, j) in ((0, 0), (39, 29))
            assert bool(ok[i, j]) == want, (i, j)


def test_forced_cells_are_legal_even_inside_forbidden():
    site = Fake(100., 100., [(0, 0, 100., 100.)], [(0, 0, 100., 100., "c")])
    ok = DT._rd_legal_grid(site, [0., 5.4, 10.8], [0., 5.4], (0, 0), (2, 1))
    assert ok[0, 0] and ok[2, 1] and not ok[1, 0]


def test_next_legal_tables():
    import numpy as np
    ok = np.zeros((6, 2), dtype=bool)
    ok[[0, 3, 5], :] = True
    t = DT._rd_next_legal(ok, 2)                    # order: (-1,0) (0,-1) (0,1) (1,0)
    assert t[3][:, 0].tolist() == [0, 2, 1, 2, 1, 0]
    assert t[0][:, 0].tolist() == [0, 1, 2, 0, 1, 2]
    assert t[2][:, 0].tolist() == [1, 0, 0, 1, 0, 1] and t[1][:, 1].tolist() == [1, 0, 0, 1, 0, 1]
    assert t[2][:, 1].tolist() == [0] * 6 and t[1][:, 0].tolist() == [0] * 6


def test_legacy_switch(monkeypatch):
    site, a, b = random_case(3)
    monkeypatch.setenv("OT_REACH_DETOUR_LEGACY", "1")
    monkeypatch.setattr(DT, "reach_detour_fast", lambda *x, **k: pytest.fail("fast used"))
    assert DT.reach_detour(site, a, b, 120, margin=300.) == DT.reach_detour_legacy(site, a, b, 120, margin=300.)


def test_reach_fix_leg_identical(monkeypatch):
    site = Fake(3000., 3000., [(0, 0, 3000., 3000.)], [(1000., 1400., 1100., 1600., "c")])
    a, b = (900., 1500.), (1300., 1500.)
    p, nd = {"x": a[0], "y": a[1]}, {"x": b[0], "y": b[1], "id": 7}
    chain = [a, (1000., 1500.), (1100., 1500.), b]
    res = {}
    for name, legacy in (("old", "1"), ("new", None)):
        if legacy:
            monkeypatch.setenv("OT_REACH_DETOUR_LEGACY", "1")
        else:
            monkeypatch.delenv("OT_REACH_DETOUR_LEGACY", raising=False)
        try:
            res[name] = DT.reach_fix_leg(site, p, nd, [a, b], chain, 120., 250., False)
        except ValueError as e:
            res[name] = str(e)
    assert res["old"] == res["new"]


@pytest.mark.parametrize("w", [96., 100., 104., 107., 109., 111., 113., 116., 120.])
def test_jump_limit_wall_widths(w):
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 400. + w, 400., "c")])
    old, new, py = three(site, (100., 200.), (800., 200.), margin=50.)
    assert new == old and py == old


def test_jump_limit_both_outcomes():
    got = []
    for w in (96., 120.):
        site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 400. + w, 400., "c")])
        got.append(DT.reach_detour_fast(site, (100., 200.), (800., 200.), 120, margin=50.))
    assert got[0] is not None and got[1] is None


class Bay:
    """bay stand-in: a point is a site only on a 2 um comb (python, per point, like clock_bay_legal.BayNear)"""
    def near(self, q):
        return not (60. < q[1] < 200. and int(q[0]) % 7 < 3)


@pytest.mark.parametrize("seed", range(6))
def test_bay_identity(seed):
    site, a, b = random_case(seed)
    site.bay = Bay()
    old, new, py = three(site, a, b, margin=100.)
    assert new == old and py == old


def test_bay_changes_route():
    class Block:
        def near(self, q):
            return not (390. < q[0] < 520. and q[1] < 300.)
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [])
    a, b = (100., 100.), (800., 100.)
    r0 = DT.reach_detour_fast(site, a, b, 120, margin=250.)
    site.bay = Block()
    r1 = DT.reach_detour_fast(site, a, b, 120, margin=250.)
    assert r1 is not None and r1 == DT.reach_detour_legacy(site, a, b, 120, margin=250.) and r1 != r0


# seeds found by mutating the heap order of the new search: removing the cell compare (c), the cost compare (g) or the
# direction compare (d) of the heap tuple (f, g, c, d) changes the route of exactly these cases
TIE_CASES = [(23, 60), (25, 60), (27, 40), (80, 40), (81, 60), (56, 30), (62, 60), (78, 60), (217, 40), (355, 60),
             (38, 60), (199, 60)]


@pytest.mark.parametrize("seed,reach", TIE_CASES)
def test_tie_break_order_identical(seed, reach):
    rnd = random.Random(seed)
    W = H = 400.
    forb = []
    for _ in range(rnd.randint(0, 4)):
        x, y = rnd.uniform(0, 300), rnd.uniform(0, 300)
        forb.append((x, y, x + rnd.uniform(5, 100), y + rnd.uniform(5, 100), "c"))
    site = Fake(W, H, [(0, 0, W, H)], forb)
    a = (rnd.uniform(5, 100), rnd.uniform(5, 395))
    b = (rnd.uniform(250, 395), rnd.uniform(5, 395))
    old, new, py = three(site, a, b, reach, margin=40.)
    assert old is not None and new == old and py == old


def test_cache_key_touching_rects(tmp_path):
    site, a, b = random_case(5)
    base = DT._rd_cache_key(site, a, b, 120, 5.4, 300., 20., 2_000_000)
    x0, x1 = max(0, min(a[0], b[0]) - 300), min(site.W, max(a[0], b[0]) + 300)
    y0 = max(0, min(a[1], b[1]) - 300)
    # a forbidden rect overlapping the box edge by 0.5 um changes the key; one 20 um outside does not
    edge = Fake(site.W, site.H, site.parts, site.forb + [(x1 - 0.5, y0 + 10, x1 + 40, y0 + 30, "c")])
    assert DT._rd_cache_key(edge, a, b, 120, 5.4, 300., 20., 2_000_000) != base
    out = Fake(site.W, site.H, site.parts, site.forb + [(x1 + 20, y0 + 10, x1 + 40, y0 + 30, "c")])
    assert DT._rd_cache_key(out, a, b, 120, 5.4, 300., 20., 2_000_000) == base
    # the partition rectangles are part of the key
    part = Fake(site.W, site.H, site.parts + [(x0 + 10, y0 + 10, x0 + 20, y0 + 20)], site.forb)
    assert DT._rd_cache_key(part, a, b, 120, 5.4, 300., 20., 2_000_000) != base
    s2 = Fake(3000., 2000., [(0, 0, 3000., 2000.)], [])
    k0 = DT._rd_cache_key(s2, (1500., 1000.), (1600., 1000.), 120, 5.4, 100., 20., 2_000_000)
    s3 = Fake(3000., 2000., [(0, 0, 3000., 2000.), (10., 10., 20., 20.)], [(30., 30., 50., 50., "c")])
    assert DT._rd_cache_key(s3, (1500., 1000.), (1600., 1000.), 120, 5.4, 100., 20., 2_000_000) == k0


# ---- persistent cache -------------------------------------------------------------------------------------------

def test_cache_hit_miss_and_keying(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_REACH_DETOUR_CACHE", str(tmp_path))
    site, a, b = random_case(5)
    calls = []
    real = DT.reach_detour_fast
    monkeypatch.setattr(DT, "reach_detour_fast", lambda *x, **k: calls.append(1) or real(*x, **k))
    r1 = DT.reach_detour(site, a, b, 120, margin=300.)
    r2 = DT.reach_detour(site, a, b, 120, margin=300.)
    assert len(calls) == 1 and r1 == r2 and len(list(tmp_path.glob("*.json"))) == 1
    # a rect far outside the box: same key, a hit
    site2 = Fake(site.W, site.H, site.parts, site.forb + [(2900., 1900., 2990., 1990., "c")])
    x0, x1 = max(0, min(a[0], b[0]) - 300), min(site.W, max(a[0], b[0]) + 300)
    y0, y1 = max(0, min(a[1], b[1]) - 300), min(site.H, max(a[1], b[1]) + 300)
    assert not (2990. >= x0 - 1 and 2900. <= x1 + 1 and 1990. >= y0 - 1 and 1900. <= y1 + 1)
    assert DT.reach_detour(site2, a, b, 120, margin=300.) == r1 and len(calls) == 1
    # a rect inside the box: miss, and the answer is the one of THAT site
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    site3 = Fake(site.W, site.H, site.parts, site.forb + [(mid[0] - 3, mid[1] - 3, mid[0] + 3, mid[1] + 3, "c")])
    r3 = DT.reach_detour(site3, a, b, 120, margin=300.)
    assert len(calls) == 2 and r3 == DT.reach_detour_legacy(site3, a, b, 120, margin=300.)
    # other arguments: other key
    DT.reach_detour(site, a, b, 120, margin=301.)
    DT.reach_detour(site, a, b, 121, margin=300.)
    assert len(calls) == 4 and len(list(tmp_path.glob("*.json"))) == 4


def test_cache_stores_none(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_REACH_DETOUR_CACHE", str(tmp_path))
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 700., 400., "c")])
    calls = []
    real = DT.reach_detour_fast
    monkeypatch.setattr(DT, "reach_detour_fast", lambda *x, **k: calls.append(1) or real(*x, **k))
    assert DT.reach_detour(site, (100., 200.), (800., 200.), 120, margin=50.) is None
    assert DT.reach_detour(site, (100., 200.), (800., 200.), 120, margin=50.) is None
    assert len(calls) == 1


def test_cache_skipped_with_bay(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_REACH_DETOUR_CACHE", str(tmp_path))
    site, a, b = random_case(5)

    class Bay:
        def near(self, q):
            return True
    site.bay = Bay()
    DT.reach_detour(site, a, b, 120, margin=300.)
    assert not list(tmp_path.glob("*.json"))


def test_cache_corrupt_file_recomputed(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_REACH_DETOUR_CACHE", str(tmp_path))
    site, a, b = random_case(5)
    r = DT.reach_detour(site, a, b, 120, margin=300.)
    (f,) = list(tmp_path.glob("*.json"))
    f.write_text("{not json")
    assert DT.reach_detour(site, a, b, 120, margin=300.) == r
    assert json.loads(f.read_text())["route"] is not None


def test_record_and_verify(tmp_path, monkeypatch):
    import subprocess
    monkeypatch.setenv("OT_REACH_DETOUR_RECORD", str(tmp_path))
    monkeypatch.setattr(Fake, "__module__", "test_reach_detour_speed")      # importable by the verifier's pickle.load
    monkeypatch.setitem(sys.modules, "test_reach_detour_speed", sys.modules[__name__])
    for s in (1, 2, 4):
        site, a, b = random_case(s)
        DT.reach_detour(site, a, b, 120, margin=100.)
    assert len(list(tmp_path.glob("site*.pkl"))) == 3 and len((tmp_path / "calls.jsonl").read_text().splitlines()) == 3
    cmd = [sys.executable, str(Path(__file__).resolve().parent / "reach_detour_verify.py"), str(tmp_path), "--n", "3", "--workers", "1"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0 and "identical 3/3" in r.stdout, r.stdout + r.stderr
    # a tampered record must be reported
    rows = [json.loads(x) for x in (tmp_path / "calls.jsonl").read_text().splitlines()]
    rows[0]["route"] = None if rows[0]["route"] is not None else [[0.0, 0.0], [1.0, 1.0]]
    (tmp_path / "calls.jsonl").write_text("\n".join(json.dumps(x) for x in rows) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 1 and "identical 2/3" in r.stdout


def test_verify_unpickler_maps_main_classes():
    import io
    import reach_detour_verify as V
    u = V._Unpickler(io.BytesIO(b""))
    assert u.find_class("__main__", "SiteMap") is DT.SiteMap
    assert u.find_class("collections", "OrderedDict").__name__ == "OrderedDict"
    with pytest.raises((AttributeError, ImportError)):
        u.find_class("__main__", "NoSuchClassAnywhere")


# ---- C -> python fallback log, cache entry validation ----------------------------------------------------------------

def test_fallback_logged_once(monkeypatch, capsys):
    site, a, b = random_case(5)
    monkeypatch.setattr(DT, "_RD_FALLBACK_NOTED", False)
    monkeypatch.setenv("OT_REACH_NO_C", "1")
    r1 = DT.reach_detour_fast(site, a, b, 120, margin=300.)
    r2 = DT.reach_detour_fast(site, a, b, 120, margin=300.)
    err = capsys.readouterr().err
    assert err.count("reach_detour: python A* fallback") == 1 and "OT_REACH_NO_C=1" in err
    assert r1 == r2 == DT.reach_detour_legacy(site, a, b, 120, margin=300.)


def test_fallback_logged_with_reason_when_c_unavailable(monkeypatch, capsys):
    import reach_astar_c
    site, a, b = random_case(5)

    def boom():
        raise reach_astar_c.ReachAstarUnavailable("gcc: not found")
    monkeypatch.setattr(reach_astar_c, "_lib", boom)
    monkeypatch.setattr(DT, "_RD_FALLBACK_NOTED", False)
    monkeypatch.delenv("OT_REACH_NO_C", raising=False)
    assert DT.reach_detour_fast(site, a, b, 120, margin=300.) == DT.reach_detour_legacy(site, a, b, 120, margin=300.)
    err = capsys.readouterr().err
    assert err.count("python A* fallback") == 1 and "no C A* (gcc: not found)" in err


def test_no_fallback_line_when_c_runs(monkeypatch, capsys):
    site, a, b = random_case(5)
    monkeypatch.setattr(DT, "_RD_FALLBACK_NOTED", False)
    monkeypatch.delenv("OT_REACH_NO_C", raising=False)
    DT.reach_detour_fast(site, a, b, 120, margin=300.)
    assert "fallback" not in capsys.readouterr().err


def _cached(tmp_path, monkeypatch, forb_extra=()):
    monkeypatch.setenv("OT_REACH_DETOUR_CACHE", str(tmp_path))
    for seed in range(60):
        site, a, b = random_case(seed)
        site = Fake(site.W, site.H, site.parts, site.forb + list(forb_extra))
        route = DT.reach_detour_legacy(site, a, b, 120, margin=300.)
        if route is not None and len(route) >= 5:
            break
    else:
        pytest.fail("no case with a bent route")
    DT.reach_detour(site, a, b, 120, margin=300.)
    (f,) = list(tmp_path.glob("*.json"))
    return site, a, b, route, f, json.loads(f.read_text())


def _corrupt_case(tmp_path, monkeypatch, capsys, edit, expect):
    site, a, b, route, f, ent = _cached(tmp_path, monkeypatch)
    capsys.readouterr()
    assert DT.reach_detour(site, a, b, 120, margin=300.) == route and capsys.readouterr().err == ""    # a good entry is used
    edit(ent, route)
    f.write_text(json.dumps(ent))
    calls = []
    real = DT.reach_detour_fast
    monkeypatch.setattr(DT, "reach_detour_fast", lambda *x, **k: calls.append(1) or real(*x, **k))
    assert DT.reach_detour(site, a, b, 120, margin=300.) == route          # recomputed, never the corrupt route
    assert len(calls) == 1
    err = capsys.readouterr().err
    assert "dropping" in err and expect in err
    again = json.loads(f.read_text())
    assert again["route"] == [list(q) for q in route] and again["key"] == f.stem      # entry rewritten valid
    assert DT.reach_detour(site, a, b, 120, margin=300.) == route and len(calls) == 1


def _resha(ent):
    ent["route_sha"] = DT._rd_route_sha(ent["route"])


def test_corrupt_flipped_key_sha(tmp_path, monkeypatch, capsys):
    def edit(ent, route):
        ent["key"] = ("0" if ent["key"][0] != "0" else "1") + ent["key"][1:]
    _corrupt_case(tmp_path, monkeypatch, capsys, edit, "entry key differs")


def test_corrupt_route_sha(tmp_path, monkeypatch, capsys):
    def edit(ent, route):
        ent["route"][1][0] += 5.4                    # payload changed, sha not
    _corrupt_case(tmp_path, monkeypatch, capsys, edit, "route sha mismatch")


def test_corrupt_path_with_gap(tmp_path, monkeypatch, capsys):
    def edit(ent, route):
        del ent["route"][2]                          # a missing bend: a diagonal jump, sha made consistent
        _resha(ent)
    _corrupt_case(tmp_path, monkeypatch, capsys, edit, "gap")


def test_corrupt_path_cell_outside_grid(tmp_path, monkeypatch, capsys):
    def edit(ent, route):
        far = 1e6
        ent["route"] = [ent["route"][0], [ent["route"][0][0], far], [ent["route"][-1][0], far], ent["route"][-1]]
        _resha(ent)
    _corrupt_case(tmp_path, monkeypatch, capsys, edit, "outside the search box")


def test_corrupt_path_does_not_join_a_and_b(tmp_path, monkeypatch, capsys):
    def edit(ent, route):
        ent["route"][-1] = [ent["route"][-1][0] + 5.4, ent["route"][-1][1]]
        _resha(ent)
    _corrupt_case(tmp_path, monkeypatch, capsys, edit, "does not run from a to b")


def test_corrupt_illegal_bend(tmp_path, monkeypatch, capsys):
    site, a, b, route, f, ent = _cached(tmp_path, monkeypatch)
    # an inner bend moved onto a forbidden core: still axis-parallel, in the box, a to b, sha consistent
    bend = route[2]
    capsys.readouterr()
    ent["route"][2] = [bend[0], bend[1]]
    ent["route"][1] = [route[1][0], route[1][1]]
    site.forb.append((bend[0] - 50., bend[1] - 50., bend[0] + 50., bend[1] + 50., "core"))
    # the site changed, so its key changed: store the bad entry under the new key
    key = DT._rd_cache_key(site, a, b, 120, 5.4, 300., 20., 2_000_000)
    ent["key"] = key
    _resha(ent)
    (tmp_path / (key + ".json")).write_text(json.dumps(ent))
    new = DT.reach_detour(site, a, b, 120, margin=300.)
    assert new == DT.reach_detour_legacy(site, a, b, 120, margin=300.) and new != route
    err = capsys.readouterr().err
    assert "dropping" in err and "not a legal site" in err


def test_corrupt_unparsable_and_old_format_entries(tmp_path, monkeypatch, capsys):
    site, a, b, route, f, ent = _cached(tmp_path, monkeypatch)
    capsys.readouterr()
    f.write_text(json.dumps({"route": ent["route"]}))             # first-version entry: no key / sha
    assert DT.reach_detour(site, a, b, 120, margin=300.) == route
    assert "unknown entry format" in capsys.readouterr().err

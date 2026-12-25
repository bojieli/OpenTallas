"""CLK-TOOL-REACH-SPEED-2: legal_detour_astar (single-cell grid A*) on the vectorised grid + C search returns exactly what
legal_detour_astar_legacy returns."""
import os
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402
from test_reach_detour_speed import Fake, random_case  # noqa: E402


def three(site, a, b, **kw):
    old = DT.legal_detour_astar_legacy(site, a, b, **kw)
    new = DT.legal_detour_astar_fast(site, a, b, **kw)
    os.environ["OT_REACH_NO_C"] = "1"
    try:
        py = DT.legal_detour_astar_fast(site, a, b, **kw)
    finally:
        del os.environ["OT_REACH_NO_C"]
    return old, new, py


@pytest.mark.parametrize("seed", range(40))
@pytest.mark.parametrize("margin", [60., 150.])
def test_random_identity(seed, margin):
    site, a, b = random_case(seed)
    old, new, py = three(site, a, b, margin=margin)
    assert new == old and py == old


def test_random_has_both_found_and_none():
    got = [three(*random_case(s), margin=60.)[0] for s in range(40)]
    assert any(g is None for g in got) and any(g is not None for g in got)


def tie_case(seed):
    rnd = random.Random(seed)
    W = H = 300.
    forb = []
    for _ in range(rnd.randint(0, 4)):
        x, y = rnd.uniform(0, 220), rnd.uniform(0, 220)
        forb.append((x, y, x + rnd.uniform(5, 80), y + rnd.uniform(5, 80), "c"))
    site = Fake(W, H, [(0, 0, W, H)], forb)
    return site, (rnd.uniform(5, 60), rnd.uniform(5, 295)), (rnd.uniform(200, 295), rnd.uniform(5, 295))


# found by mutating the heap compare of the C search: without the c / g / d compare these seeds change route
@pytest.mark.parametrize("seed", [1, 2, 11, 14, 19, 20, 84, 90, 270, 277])
def test_tie_break_identical(seed):
    site, a, b = tie_case(seed)
    old, new, py = three(site, a, b, margin=40.)
    assert old is not None and new == old and py == old


def test_turn_penalty_matters():
    site = Fake(300., 300., [(0, 0, 300., 300.)], [])
    for turn in (0.0, 20.0, 400.0):
        old, new, py = three(site, (10., 10.), (250., 200.), margin=30., turn_um=turn)
        assert new == old and py == old
    r0 = DT.legal_detour_astar_fast(site, (10., 10.), (250., 200.), margin=30., turn_um=0.0)
    r1 = DT.legal_detour_astar_fast(site, (10., 10.), (250., 200.), margin=30., turn_um=400.0)
    assert r0 != r1 or len(r1) <= 4


def test_endpoints_inside_keepout_are_forced_legal():
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(30., 196., 34., 201., "c"), (948., 196., 953., 201., "c")])
    assert not site.legal((32.4, 198.6)) and not site.legal((950.4, 198.6))      # the start / goal cells themselves
    old, new, py = three(site, (30., 200.), (950., 200.), margin=50.)
    assert old is not None and new == old and py == old


def test_no_path_none():
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [(400., 0, 410., 400., "c")])
    old, new, py = three(site, (100., 200.), (800., 200.), margin=50.)
    assert old is None and new is None and py is None


def test_wall_needs_wider_margin():
    site = Fake(3000., 3000., [(0, 0, 3000., 3000.)], [(1000., 800., 1100., 2300., "c")])
    a, b = (900., 1500.), (1300., 1500.)
    assert three(site, a, b, margin=100.) == (None, None, None)
    old, new, py = three(site, a, b, margin=1000.)
    assert old is not None and new == old and py == old


def test_bay_identity():
    class Block:
        def near(self, q):
            return not (390. < q[0] < 520. and q[1] < 150.)
    site = Fake(1000., 400., [(0, 0, 1000., 400.)], [])
    site.bay = Block()
    old, new, py = three(site, (100., 100.), (800., 100.), margin=250.)
    assert old is not None and new == old and py == old


def test_dispatcher(monkeypatch):
    site, a, b = random_case(3)
    calls = []
    monkeypatch.setattr(DT, "legal_detour_astar_fast", lambda *x, **k: calls.append("fast") or "F")
    monkeypatch.setattr(DT, "legal_detour_astar_legacy", lambda *x, **k: calls.append("legacy") or "L")
    monkeypatch.delenv("OT_REACH_DETOUR_LEGACY", raising=False)
    assert DT.legal_detour_astar(site, a, b) == "F"
    monkeypatch.setenv("OT_REACH_DETOUR_LEGACY", "1")
    assert DT.legal_detour_astar(site, a, b) == "L"
    monkeypatch.delenv("OT_REACH_DETOUR_LEGACY")
    monkeypatch.setattr(DT, "DETOUR_SEAM_PASS", True)          # the seam probe needs site.why per point: legacy search
    assert DT.legal_detour_astar(site, a, b) == "L"
    assert calls == ["fast", "legacy", "legacy"]


def test_fallback_line_once(monkeypatch, capsys):
    site, a, b = random_case(5)
    monkeypatch.setattr(DT, "_RD_FALLBACK_NOTED", False)
    monkeypatch.setenv("OT_REACH_NO_C", "1")
    r = DT.legal_detour_astar_fast(site, a, b, margin=100.)
    DT.legal_detour_astar_fast(site, a, b, margin=100.)
    err = capsys.readouterr().err
    assert err.count("python A* fallback") == 1
    assert r == DT.legal_detour_astar_legacy(site, a, b, margin=100.)


def test_legal_detour_memo_and_adaptive_wrapper_use_the_same_route(monkeypatch):
    site, a, b = random_case(7)
    monkeypatch.setenv("OT_REACH_DETOUR_LEGACY", "1")
    old = DT.legal_detour(Fake(site.W, site.H, site.parts, site.forb), a, b, margin=150.)
    monkeypatch.delenv("OT_REACH_DETOUR_LEGACY")
    new = DT.legal_detour(Fake(site.W, site.H, site.parts, site.forb), a, b, margin=150.)
    assert new == old


def test_record_and_verify_legal_kind(tmp_path, monkeypatch):
    import json
    import subprocess
    monkeypatch.setenv("OT_REACH_DETOUR_RECORD", str(tmp_path))
    monkeypatch.setattr(Fake, "__module__", "test_reach_detour_speed")
    monkeypatch.setitem(sys.modules, "test_reach_detour_speed", sys.modules["test_reach_detour_speed"])
    for s in (1, 2, 4):
        site, a, b = random_case(s)
        DT.legal_detour_astar(site, a, b, margin=100.)
    rows = [json.loads(x) for x in (tmp_path / "calls.jsonl").read_text().splitlines()]
    assert [r["kind"] for r in rows] == ["legal"] * 3
    cmd = [sys.executable, str(Path(__file__).resolve().parent / "reach_detour_verify.py"), str(tmp_path), "--n", "3", "--workers", "1"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0 and "identical 3/3" in r.stdout, r.stdout + r.stderr
    rows[0]["route"] = None if rows[0]["route"] is not None else [[0.0, 0.0], [1.0, 1.0]]
    (tmp_path / "calls.jsonl").write_text("\n".join(json.dumps(x) for x in rows) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 1 and "identical 2/3" in r.stdout


def test_window_clipped_at_site_edge_goal_in_last_column_and_row():
    """(l11) margin box clipped by site.W/H and (W - x0) / step has fraction > .5: round() puts the goal one past the
    window, the cell() clamp must pin it to the last column / row (nx - 1, ny - 1)"""
    site = Fake(300., 300., [(0, 0, 300., 300.)], [(100., 100., 160., 300., "c")])
    a, b = (10., 10.), (300., 300.)
    step = 5.4
    assert round(300. / step) == 56 and int(300. / step) + 1 == 56      # goal index 56 would be outside nx = 56
    old, new, py = three(site, a, b, margin=500.)
    assert old is not None and new == old and py == old
    assert new[-1] == (300., 300.)
    last = DT.legal_detour_astar_fast(site, a, (297., 297.), margin=500.)   # the last grid column / row itself
    assert last == DT.legal_detour_astar_legacy(site, a, (297., 297.), margin=500.)


def test_record_mode_dispatches_legal_kind_not_reach(tmp_path, monkeypatch):
    """(l10) with OT_REACH_DETOUR_RECORD the legal_detour_astar dispatcher takes the record path with kind 'legal' (and the
    search it records is the fast one); the reach path is not entered"""
    import json
    monkeypatch.setenv("OT_REACH_DETOUR_RECORD", str(tmp_path))
    monkeypatch.delenv("OT_REACH_DETOUR_LEGACY", raising=False)
    monkeypatch.setattr(DT, "reach_detour_fast", lambda *a, **k: pytest.fail("reach search entered for a legal call"))
    seen = []
    real = DT.legal_detour_astar_fast
    monkeypatch.setattr(DT, "legal_detour_astar_fast", lambda *a, **k: seen.append(1) or real(*a, **k))
    site, a, b = random_case(2)
    route = DT.legal_detour_astar(site, a, b, margin=100.)
    rows = [json.loads(x) for x in (tmp_path / "calls.jsonl").read_text().splitlines()]
    assert len(rows) == 1 and rows[0]["kind"] == "legal" and seen == [1]
    assert rows[0]["margin"] == 100. and (rows[0]["route"] is None) == (route is None)

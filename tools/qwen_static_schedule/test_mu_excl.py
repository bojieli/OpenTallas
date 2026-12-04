"""KV-CAL2-K 2026-12-03: exclusivity checks must see a nested other-user interval behind a permitted same-user overlap
(sorted [A_u0 long][B_u0 inside A][C_u1 inside A, after B]: C compared only with B), also across the frame edge."""
import random
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from qwen_static_schedule import mu_calendar as M              # noqa: E402
from qwen_static_schedule import mu_d2d_ovl as D               # noqa: E402
from qwen_static_schedule import mu_frame_brute as B           # noqa: E402
from qwen_static_schedule import mu_opcal as O                 # noqa: E402
from qwen_static_schedule import mu_qc_cal as Q                # noqa: E402
from qwen_static_schedule.calendar import ScheduleError        # noqa: E402


def XF():
    """imported on use: xs_field_calendar reads S81 recipe records at import"""
    p = str(TOOLS / "s81_dv/layer_prog")
    if p not in sys.path:
        sys.path.append(p)
    import xs_field_calendar
    return xs_field_calendar

H = 1000
# (user-0 kv.lp windows: a long one and one of its own nested in it; user-1 window start; legal user-1 start)
CASES = {"nested": ([(0, 50), (1, 2)], 5, 50), "wrap": ([(900, 1030), (935, 936)], 10, 30)}


def blk(w, res="kv.lp"):
    return dict(windows={res: list(w)}, length=H, kind="x")


# ------------------------------------------------------------------------------------- compile_frame whole-frame check
def frame(monkeypatch, w0, s1, blind):
    """compile_frame on a minimal one-unit token; blind=True: the placement search sees nothing, so only the
    independent whole-frame check stands between the colliding schedule and the caller"""
    u0, uf = [("u0", blk(w0))], [("uf", blk([(0, 1)]))]
    monkeypatch.setattr(O, "segments", lambda p: ({}, {}))
    monkeypatch.setattr(O, "token_units", lambda p, s, g, filler, layers=36: uf if filler else u0)
    monkeypatch.setattr(M, "single_user_period", lambda p, layers=36: H)
    monkeypatch.setattr(O, "check_root_merge", lambda cal: 0)
    if blind:
        monkeypatch.setattr(O.CyclicRes, "collides", lambda self, wins, t0, owner=None: None)
    return O.compile_frame(1, p=dict(check_emb=False), starts=[s1, 300, 600], filler_tokens=1)


@pytest.mark.parametrize("case", sorted(CASES))
def test_frame_check_refuses_hidden_nested(monkeypatch, case):
    w0, s1, _ = CASES[case]
    with pytest.raises(ScheduleError, match="frame collision"):
        frame(monkeypatch, w0, s1, blind=True)


@pytest.mark.parametrize("case", sorted(CASES))
def test_frame_check_keeps_same_user_overlap_and_abutting(monkeypatch, case):
    w0, _, ok = CASES[case]
    assert frame(monkeypatch, w0, ok, blind=True)["H"] == H


@pytest.mark.parametrize("case", sorted(CASES))
def test_scheduler_sees_hidden_nested(case):
    w0, s1, ok = CASES[case]
    R = O.CyclicRes(H)
    R.add({"kv.lp": w0}, 0, 0)
    one = {"kv.lp": [(0, 1)]}
    assert R.collides(one, s1, 1) is not None
    assert R.collides(one, ok, 1) is None
    assert R.collides(one, s1, 0) is None                       # the owner's own windows stay permitted
    t = R.earliest(one, s1, 1)
    assert t % H == ok % H


# ------------------------------------------------------------------------------------- compute-die unit windows
def unit_cal(w0, s1):
    return dict(H=H, inputs={}, schedule={0: [("a", 0, blk(w0))], 1: [("c", s1, blk([(0, 1)]))]})


@pytest.mark.parametrize("case", sorted(CASES))
def test_unit_windows_refuses_hidden_nested(case):
    w0, s1, ok = CASES[case]
    assert any("unit collision on kv.lp" in x for x in Q.check_unit_windows(unit_cal(w0, s1), 0))
    assert Q.check_unit_windows(unit_cal(w0, ok), 0) == []


# ------------------------------------------------------------------------------------- KV attention service windows
def kv_check(monkeypatch, win, period):
    monkeypatch.setattr(M, "kv_programme_events",
                        lambda rows, gaps, starts, period=None, detail=False: ({}, list(win), [], [], []))
    return M.check_kv_programme([], [[0] * 36 for _ in range(4)], {}, period)


def att(w0, s1):
    return [(a, b, 0, 0, i + 1) for i, (a, b) in enumerate(w0)] + [(s1, s1 + 1, 1, 0, 1)]


@pytest.mark.parametrize("case,period", [("nested", H), ("nested", None), ("wrap", H)])
def test_kv_attention_refuses_hidden_nested(monkeypatch, case, period):
    w0, s1, ok = CASES[case]
    with pytest.raises(ScheduleError, match="KV attention service windows overlap"):
        kv_check(monkeypatch, att(w0, s1), period)
    assert kv_check(monkeypatch, att(w0, ok), period)["collisions"] == 0


# ------------------------------------------------------------------------------------- S81 field windows (inclusive)
def field(windows, shifts):
    w = [dict(op=f"op{i}", first_accept=a, last_retire=b) for i, (a, b) in enumerate(windows)]
    return XF().mu_check(w, shifts, H, H)


@pytest.mark.parametrize("windows,shifts", [([(0, 100), (10, 11)], [0, 50]),
                                            ([(0, 100), (55, 56)], [950, 20])])     # user 0 across the period edge
def test_field_windows_refuse_hidden_nested(windows, shifts):
    r = field(windows, shifts)
    assert not r["PASS"] and r["collisions"] > 0


def test_field_windows_keep_same_user_and_adjacent():
    assert field([(0, 100), (10, 11)], [0, 101])["PASS"]        # inclusive ends: 101 is the first free cycle
    assert not field([(0, 100), (10, 11)], [0, 100])["PASS"]


# ------------------------------------------------------------------------------------- D2D OVL build is scoped
ROPE = TOOLS.parent / "results/arch/kv_rope_row73_1021/pair/program/calendar.json"
TOKEN = TOOLS.parent / "results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz"


def test_d2d_pair_build_restores_layer_windows():
    keep = M.LAYER_WINDOWS
    key = lambda b: (b["cal"]["H"], {u: [(n, t) for n, t, _ in s] for u, s in b["cal"]["schedule"].items()})
    try:
        before = key(D.build(frame=2, kv_codec=2))
        first = key(D.build(frame=2, kv_codec=2, pair_calendar=ROPE, token_path=TOKEN))
        assert M.LAYER_WINDOWS is keep
        assert key(D.build(frame=2, kv_codec=2)) == before
        assert key(D.build(frame=2, kv_codec=2, pair_calendar=ROPE, token_path=TOKEN)) == first
    finally:
        M.LAYER_WINDOWS = keep


# ------------------------------------------------------------------- randomized cross-check against brute-force oracles
N = 4000


def rand_sched(rnd, h):
    """small random periodic schedule {user: [(name, t0, block)]}: units up to three frames out, windows shorter than
    the frame, a shared-by-own-user resource (kv.lp) and an exclusive one (me); user 0..3"""
    sched = {}
    for u in range(rnd.randint(2, 4)):
        seq = []
        for i in range(rnd.randint(1, 3)):
            w = {}
            for res, p in (("kv.lp", 0.9), ("me", 0.15)):
                if rnd.random() < p:
                    for _ in range(rnd.randint(1, 3)):
                        a = rnd.randrange(h)
                        n = rnd.choice((1, 1, 2, rnd.randint(1, h // 2), rnd.randint(1, h - 1)))
                        w.setdefault(res, []).append((a, a + n))
            seq.append((f"u{u}.{i}", rnd.randrange(-h, 3 * h), dict(windows=w, length=h, kind="x")))
        sched[u] = seq
    return sched


def test_random_frames_match_brute():
    rnd, seen = random.Random(20261203), [0, 0]
    for _ in range(N):
        h = rnd.choice((40, 97, 200, 1000))
        sched = rand_sched(rnd, h)
        if not any(blk_["windows"] for s in sched.values() for _, _, blk_ in s):
            continue
        want = bool(B.check_frame(sched, h)["clashes"])
        assert bool(O.frame_clashes(sched, h)) == want, (h, sched)
        assert bool(Q.check_unit_windows(dict(H=h, inputs={}, schedule=sched), 0)) == want, (h, sched)
        seen[want] += 1
    assert min(seen) > N // 20, seen


def pairwise(x, y):
    """the checkers' half-open convention, zero-length included"""
    return x[0] < y[1] and y[0] < x[1]


def rand_items(rnd, h, zero):
    out = []
    for _ in range(rnd.randint(1, 7)):
        a = rnd.randrange(h)
        n = rnd.choice((0 if zero else 1, 1, 2, rnd.randint(1, h // 2), rnd.randint(1, h - 1)))
        out.append((a, a + n, rnd.randrange(3)))
    return out


def test_random_linear_sweep_matches_all_pairs():
    rnd, seen = random.Random(7), [0, 0]
    for _ in range(3 * N):
        it = rand_items(rnd, rnd.choice((8, 30, 200)), zero=True)
        want = any(pairwise(x, y) and x[2] != y[2] for i, x in enumerate(it) for y in it[i + 1:])
        got = M.other_user_overlaps(it)
        assert bool(got) == want, it
        assert all(pairwise(x, y) and x[2] != y[2] for x, y in got), (it, got)
        seen[want] += 1
    assert min(seen) > N // 20, seen


def test_random_reservations_match_all_pairs():
    rnd, seen = random.Random(11), [0, 0]
    for _ in range(N):
        h = rnd.choice((30, 200))
        have, R = rand_items(rnd, h, zero=False), M.Reservations()
        for a, b, u in have:
            R.add({"kv.lp": [(a, b)]}, 0, u)
        a = rnd.randrange(h)
        b, who = a + rnd.randint(1, 9), rnd.choice((None, 0, 1, 2))
        want = any(pairwise((a, b), x) and (who is None or x[2] != who) for x in have)
        assert (R.collides({"kv.lp": [(a, b)]}, 0, who) is not None) == want, (have, a, b, who)
        t = R.earliest({"kv.lp": [(0, b - a)]}, a, who)
        first = next(t for t in range(a, 4 * h) if not any(pairwise((t, t + b - a), x) and (who is None or x[2] != who)
                                                           for x in have))
        assert t == first, (have, a, b, who)
        seen[want] += 1
    assert min(seen) > N // 20, seen


def test_random_kv_attention_matches_brute(monkeypatch):
    rnd, seen = random.Random(13), [[0, 0], [0, 0]]
    for _ in range(N):
        h = rnd.choice((30, 97, 500))
        it = rand_items(rnd, h, zero=False)
        period = h if rnd.random() < 0.7 else None
        if period:
            it = [(a + k, b + k, u) for a, b, u in it for k in [h * rnd.randrange(3)]]
            want = bool(B.clashes_of(it, h, lambda x, y: x[2] == y[2]))
        else:
            want = any(pairwise(x, y) and x[2] != y[2] for i, x in enumerate(it) for y in it[i + 1:])
        try:
            kv_check(monkeypatch, [(a, b, u, 0, i) for i, (a, b, u) in enumerate(it)], period)
            got = False
        except ScheduleError as e:
            assert "attention service windows overlap" in str(e)
            got = True
        assert got == want, (period, it)
        seen[bool(period)][want] += 1
    assert min(min(s) for s in seen) > N // 50, seen


def test_random_field_windows_match_brute():
    rnd, seen = random.Random(17), [0, 0]
    for _ in range(N):
        h = rnd.choice((40, 97, 1000))
        w = [(a, b - 1) for a, b, _ in rand_items(rnd, h // 2, zero=False)[:4]]      # inclusive ends, shorter than h
        shifts = [rnd.randrange(2 * h) for _ in range(rnd.randint(2, 3))]
        it = [(a + s, b + s + 1, k) for k, s in enumerate(shifts) for a, b in w]
        want = bool(B.clashes_of(it, h, lambda x, y: x[2] == y[2]))
        r = XF().mu_check([dict(op=str(i), first_accept=a, last_retire=b) for i, (a, b) in enumerate(w)], shifts, h, h)
        assert bool(r["collisions"]) == want, (h, w, shifts)
        seen[want] += 1
    assert min(seen) > N // 50, seen

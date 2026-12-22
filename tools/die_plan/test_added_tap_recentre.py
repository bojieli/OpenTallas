"""added_tap_recentre: frozen reset contract guard + collector_tree republish (DIE-S81-49 11-02)."""
import copy
import json

import pytest

import added_tap_recentre as A
import pin_template as PT
import reset_tree as RT


def _tree(**kw):
    t = dict(root=[10.0, 20.0], entry="relayed", sync_stages=2, depth=3, own_depth=3, tap_depth={"0": 1, "1": 2},
             taps=["clk", "clk_t1"], n_clock_taps=2, n_reset_consumers=2, local_reset_taps=False, outs=[[1.0, 2.0]],
             core_resets=[], relays=[dict(name="u_rrl_0", xy=[5.0, 5.0], d="rst_root_n", q="rst_rl_0", depth=1, tap=0)])
    t.update(kw)
    return t


def _raw(tree=None):
    ck = dict(tap_mode="grid+explicit", added_taps=[])
    if tree is not None:
        ck["landing_contract"] = dict(collector_tree=tree, collector_root_node="rst_root_n")
    return dict(partition_types=dict(ty=dict(outline_um=[100.0, 100.0], clock=ck)))


def _solved(monkeypatch, tree):
    # tuples / int keys, as reset_tree returns them
    t = copy.deepcopy(tree)
    t["root"] = tuple(t["root"]); t["tap_depth"] = {int(k): v for k, v in t["tap_depth"].items()}
    monkeypatch.setattr(RT, "for_type", lambda P, tn: copy.deepcopy(t))


def test_guard_without_published_tree_is_open(monkeypatch):
    _solved(monkeypatch, _tree(n_clock_taps=3))
    assert A.reset_guard(None, _raw(), "ty") is None


def test_guard_accepts_resited_relays(monkeypatch):
    raw = _raw(_tree())
    _solved(monkeypatch, _tree(relays=[dict(name="u_rrl_0", xy=[7.0, 5.0], d="rst_root_n", q="rst_rl_0", depth=1, tap=0)]))
    assert A.reset_guard(None, raw, "ty") is None
    assert not A.tree_matches(None, raw, "ty")


def test_guard_rejects_added_tap_renumbering(monkeypatch):
    raw = _raw(_tree())
    _solved(monkeypatch, _tree(n_clock_taps=3, n_reset_consumers=3, taps=["clk", "clk_t1", "clk_t2"]))
    assert A.reset_guard(None, raw, "ty") == "taps"


def test_guard_rejects_depth_change(monkeypatch):
    raw = _raw(_tree())
    _solved(monkeypatch, _tree(tap_depth={"0": 1, "1": 3}))
    assert A.reset_guard(None, raw, "ty") == "tap_depth"


def test_tree_matches_normalises_tuples_and_int_keys(monkeypatch):
    raw = _raw(_tree())
    _solved(monkeypatch, _tree())
    assert A.tree_matches(None, raw, "ty")


def test_republish_plan_and_sidecar(monkeypatch):
    raw = _raw(_tree())
    side = dict(collector=dict(types=dict(ty=dict(tree=_tree()))))
    moved = [dict(name="u_rrl_0", xy=[7.0, 5.0], d="rst_root_n", q="rst_rl_0", depth=1, tap=0),
             dict(name="u_rrl_1", xy=[9.0, 5.0], d="rst_rl_0", q="rst_rl_1", depth=2, tap=1)]
    _solved(monkeypatch, _tree(relays=moved))
    assert A.republish(None, raw, "ty", side) == (1, 2, 2)
    pub = raw["partition_types"]["ty"]["clock"]["landing_contract"]["collector_tree"]
    assert pub["relays"] == moved and pub["root"] == [10.0, 20.0]
    assert side["collector"]["types"]["ty"]["tree"] == pub
    assert A.tree_matches(None, raw, "ty")


def test_republish_refuses_diverged_sidecar(monkeypatch):
    raw = _raw(_tree())
    side = dict(collector=dict(types=dict(ty=dict(tree=_tree(depth=4)))))
    _solved(monkeypatch, _tree())
    with pytest.raises(ValueError, match="sidecar collector tree differs"):
        A.republish(None, raw, "ty", side)


def test_dumps_like_keeps_repo_plan_format():
    raw = dict(schema="x", partition_types=dict(ty=dict(ft_slots=[dict(name="ft0", w=1)], clock=dict(a=[1, 2]))))
    src = PT.dumps(raw)
    raw["partition_types"]["ty"]["clock"]["a"] = [3, 4]
    out = A.dumps_like(raw, src)
    assert out == PT.dumps(raw) and '{"name":"ft0","w":1}' in out
    plain = json.dumps(dict(a=1), indent=1) + "\n"
    assert A.dumps_like(dict(a=2), plain) == json.dumps(dict(a=2), indent=1) + "\n"


def test_cache_reset_clears_reset_tree_tap_memo():
    class P:
        pass
    p = P(); p._reset_tree_cache = {"x": 1}
    RT._TAPS[("k", "ty")] = (p, [])
    A.S_reset_cache(p)
    assert ("k", "ty") not in RT._TAPS and "_reset_tree_cache" not in p.__dict__


def _cov_plan(added, boxes, grid=()):
    class P:
        pass
    p = P()
    p.types = dict(ty=dict(outline_um=[200.0, 200.0], clock=dict(tap_mode="grid+explicit",
                                                                   added_taps=[dict(name=n, xy=list(xy)) for n, xy in added])))
    p._boxes, p._grid = dict(boxes), list(grid)
    return p


def _cov_env(monkeypatch, p_after, sinks_of):
    """COVERED-TAP-1129 harness: real legal()/covered()/resite_covered()/candidates(); the plan geometry stubs are the
    grid (S._grid_taps), the placement boxes (placement_obstacles.placement_boxes, halo applied like the real one), the
    before-plan sink assignment (tap_sinks) and check() = every tap legal and every sink within the radius"""
    import placement_obstacles as PO
    import schema as S
    monkeypatch.setattr(S, "_grid_taps", lambda P, tn: list(P._grid))
    monkeypatch.setattr(PO, "placement_boxes", lambda t, halo=0.0: {k: (a - halo, b - halo, c + halo, d + halo)
                                                                     for k, (a, b, c, d) in p_after._boxes.items()})
    monkeypatch.setattr(A, "_sites", lambda P, tn: A._site_rows(P, tn))
    monkeypatch.setattr(A, "S_reset_cache", lambda P: None)
    names = [n for n, _x, _y in A._site_rows(p_after, "ty")]
    sinks = [s for n in names for s in sinks_of.get(n, [])]
    asg = [i for i, n in enumerate(names) for _s in sinks_of.get(n, [])]
    monkeypatch.setattr(A, "tap_sinks", lambda P, tn: ([(n, 0.0, 0.0) for n in names], sinks, asg, None, None, 50.0))

    def check(P, tn):
        rows = A._site_rows(P, tn)
        if A.covered(P, tn):
            return "violates outline/halo/tap spacing"
        far = [s for s, j in zip(sinks, asg) if abs(s[0] - rows[j][1]) + abs(s[1] - rows[j][2]) > 50.0]
        return f"{len(far)} sinks beyond radius" if far else None
    monkeypatch.setattr(A, "check", check)


def test_covered_tap_moves_to_legal_candidate_and_check_passes(monkeypatch):
    # a core seated over [80,120]x[80,120] covers clk_t1 at (100,100); its sinks sit east of the core
    p = _cov_plan([("clk_t1", (100.0, 100.0)), ("clk_t2", (30.0, 30.0))], {"u_core": (80.0, 80.0, 120.0, 120.0)})
    _cov_env(monkeypatch, p, {"clk_t1": [(135.0, 100.0), (140.0, 110.0)], "clk_t2": [(30.0, 35.0)]})
    raw = dict(partition_types=p.types)
    assert A.covered(p, "ty") == ["clk_t1"]
    assert A.check(p, "ty") is not None
    moves = A.resite_covered(p, p, raw, "ty", step=0.054)
    assert [m["tap"] for m in moves] == ["clk_t1"] and moves[0]["old_xy"] == [100.0, 100.0]
    x, y = moves[0]["new_xy"]
    assert A.legal(p, "ty", x, y, "clk_t1") and not (80 - 8.64 < x < 120 + 8.64 and 80 - 8.64 < y < 120 + 8.64)
    assert raw["partition_types"]["ty"]["clock"]["added_taps"][0]["xy"] == [x, y]
    assert raw["partition_types"]["ty"]["clock"]["added_taps"][1]["xy"] == [30.0, 30.0]       # uncovered tap untouched
    assert A.check(p, "ty") is None and A.covered(p, "ty") == []


def test_covered_grid_tap_or_no_candidate_raises(monkeypatch):
    p = _cov_plan([("clk_t1", (40.0, 40.0))], {"u_core": (80.0, 80.0, 120.0, 120.0)}, grid=[("clk", 100.0, 100.0)])
    _cov_env(monkeypatch, p, {"clk_t1": [(40.0, 45.0)]})
    with pytest.raises(ValueError, match="grid tap"):
        A.resite_covered(p, p, dict(partition_types=p.types), "ty")
    # sinks deep inside a core that fills the radius box: no legal site
    q = _cov_plan([("clk_t1", (100.0, 100.0))], {"u_core": (20.0, 20.0, 180.0, 180.0)})
    _cov_env(monkeypatch, q, {"clk_t1": [(100.0, 100.0)]})
    with pytest.raises(ValueError, match="no legal site"):
        A.resite_covered(q, q, dict(partition_types=q.types), "ty")


def test_uncovered_type_is_untouched(monkeypatch):
    p = _cov_plan([("clk_t1", (30.0, 30.0))], {"u_core": (80.0, 80.0, 120.0, 120.0)})
    _cov_env(monkeypatch, p, {"clk_t1": [(30.0, 35.0)]})
    assert A.resite_covered(p, p, dict(partition_types=p.types), "ty") == []


def test_explicit_core_taps_are_never_covered_or_moved(monkeypatch):
    # explicit table: a core clock pin tap sits inside its own core (kind "core"); clk_t1 is the one tap the moved core covers
    import schema as S
    p = _cov_plan([], {"u_core": (80.0, 80.0, 120.0, 120.0)})
    p.types["ty"]["clock"] = dict(tap_mode="explicit", taps=[
        dict(name="u_core.clk", xy=[100.0, 100.0], kind="core"), dict(name="clk_t1", xy=[100.0, 110.0])])
    _cov_env(monkeypatch, p, {"clk_t1": [(135.0, 100.0)]})
    monkeypatch.setattr(S, "core_taps", lambda P, tn: [])
    raw = dict(partition_types=p.types)
    assert A.covered(p, "ty") == ["clk_t1"]                          # the core tap is not judged
    moves = A.resite_covered(p, p, raw, "ty", step=0.054)
    assert [m["tap"] for m in moves] == ["clk_t1"]
    rows = {e["name"]: e["xy"] for e in raw["partition_types"]["ty"]["clock"]["taps"]}
    assert rows["u_core.clk"] == [100.0, 100.0]                      # the core tap stays on its core's clock pin


def test_a_moved_tap_is_not_served_the_covered_tap_error_of_the_process_cache(monkeypatch):
    """reset_tree.for_type caches by digests memoised on the plan: after a covered tap is moved (S_reset_cache), the same process solves the edited plan; a truly covered tap still refuses"""
    import types as _t
    import reset_tree as RT
    RT.cache_clear()
    monkeypatch.setattr(RT, "_CBC", _t.SimpleNamespace(reset_hop_cap_um=lambda plan=None: 405.0))
    solves = []

    def uncached(P, tn, reach=None):
        solves.append(P.raw["partition_types"][tn]["tap_xy"])
        if P.raw["partition_types"][tn]["tap_xy"] == [10.0, 10.0]:             # the tap sits under a core
            raise ValueError("ty: tap t0 is covered by a core")
        return {"relays": [], "tap": P.raw["partition_types"][tn]["tap_xy"]}
    monkeypatch.setattr(RT, "for_type_uncached", uncached)
    monkeypatch.setattr(RT, "_with_export_seats", lambda P, tn, T: T)
    P = _t.SimpleNamespace(path=None, raw={"partition_types": {"ty": {"tap_xy": [10.0, 10.0]}}}, types={"ty": {}})
    for _ in range(2):
        with pytest.raises(ValueError, match="covered by a core"):
            RT.for_type(P, "ty")
    assert len(solves) == 1                                                       # the error is cached while nothing changed
    A.S_reset_cache(P)
    with pytest.raises(ValueError, match="covered by a core"):                    # truly still covered: refuses again
        RT.for_type(P, "ty")
    P.raw["partition_types"]["ty"]["tap_xy"] = [20.0, 10.0]                       # the tap is moved to a free place
    A.S_reset_cache(P)
    assert RT.for_type(P, "ty")["tap"] == [20.0, 10.0]                            # same process: solved, not the cached error
    RT.cache_clear()

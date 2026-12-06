"""C-RESETCHAIN (KV-INTEG 12-05): reset_refresh.construct + landing_remap.rstnode_apply ring finals.
KV m1 c4831ba76411 strict bind: kv3_hgi* 5 x EMIT 'original ... D != literal predecessor' (branches ending on the landing ring relay
cland_reset_ft0_i left on a sibling subtree), 4 x EMIT 'origin reset phase/equation differs' (origin node renumbered by the strip row)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_remap as LR  # noqa: E402
import reset_refresh as RR  # noqa: E402


def _tree():
    # root -> 1 -> 2 -> 3 -> t0 (tap 0);  2 -> 7 -> 8 -> t1 (tap 1, sibling subtree)
    rel = [("rst_rl_1", "rst_root_n"), ("rst_rl_2", "rst_rl_1"), ("rst_rl_3", "rst_rl_2"), ("rst_n_t0", "rst_rl_3"),
           ("rst_rl_7", "rst_rl_2"), ("rst_rl_8", "rst_rl_7"), ("rst_n_t1", "rst_rl_8")]
    return dict(relays=[dict(q=q, d=d, xy=[0, 0], kind="tap" if q.startswith("rst_n_t") else "wire") for q, d in rel])


def _type(branches):
    return dict(outline_um=[10, 10], clock=dict(landing_raw_branches=copy.deepcopy(branches)))


def _br(name, base, stages, consumers):
    return dict(name=name, base=base, consumers=consumers, stages=[dict(original=o, xy_um=[1, 1]) for o in stages])


def _chain(b):
    return [b["base"]] + [s["original"] for s in b["stages"]]


def test_ring_final_chain_rebuilt_from_ring_parent():
    """the sibling-subtree chain (7, 8 -> ring relay) becomes the literal chain above the ring relay's real D (rst_rl_3)"""
    t = _type([_br("o", "rst_rl_7", ["rst_rl_8", "cland_reset_ft0_i"], ["origin"]),
               _br("fs", "rst_rl_1", ["rst_rl_2", "rst_rl_3", "cland_reset_ft0_i"], ["fstart:ft0_o"])])
    ch, bad = LR.rstnode_apply(t, {}, _tree(), ring={"cland_reset_ft0_i": "rst_rl_3"})
    assert not bad and [c["name"] for c in ch] == ["o"]
    assert _chain(t["clock"]["landing_raw_branches"][0]) == ["rst_rl_2", "rst_rl_3", "cland_reset_ft0_i"]
    assert _chain(t["clock"]["landing_raw_branches"][1]) == ["rst_rl_1", "rst_rl_2", "rst_rl_3", "cland_reset_ft0_i"]
    sites = [s["xy_um"] for b in t["clock"]["landing_raw_branches"] for s in b["stages"]]
    assert all(xy == [1, 1] for xy in sites)                    # stage sites and stage count are kept


def test_ring_final_untouched_without_ring_map():
    """mutation control: without the ring parents the old behaviour stands (a non-tree final is never rewritten)"""
    t = _type([_br("o", "rst_rl_7", ["rst_rl_8", "cland_reset_ft0_i"], ["origin"])])
    was = copy.deepcopy(t)
    ch, bad = LR.rstnode_apply(t, {}, _tree())
    assert (ch, bad) == ([], []) and t == was
    ch, bad = LR.rstnode_apply(t, {}, _tree(), ring={"cland_reset_ft9_i": "rst_rl_3"})   # another band's relay
    assert (ch, bad) == ([], []) and t == was


def test_ring_final_chain_reaching_root_is_unresolved():
    t = _type([_br("o", "x", ["rst_rl_1", "rst_rl_2", "rst_rl_3", "rst_rl_3", "cland_reset_ft0_i"], ["origin"])])
    ch, bad = LR.rstnode_apply(t, {}, _tree(), ring={"cland_reset_ft0_i": "rst_rl_3"})
    assert not ch and bad and bad[0]["why"] == "chain reaches the root"


def test_single_stage_ring_branch_takes_ring_parent_as_base():
    t = _type([_br("fs2", "rst_rl_8", ["cland_reset_ft0_i"], ["fstart:ft2_o"])])
    LR.rstnode_apply(t, {}, _tree(), ring={"cland_reset_ft0_i": "rst_rl_3"})
    assert _chain(t["clock"]["landing_raw_branches"][0]) == ["rst_rl_3", "cland_reset_ft0_i"]


def _construct(t, nodes):
    raw = {"partition_types": {"v": t}}
    rep = RR.construct(raw, None, ".", {"v"}, tree_fn=lambda r, tn: _tree(), nodes_fn=lambda r, tn, g: dict(nodes))
    return raw["partition_types"]["v"], rep["v"]


def test_construct_origin_follows_first_ring_band():
    """tap-node finals: the origin node is the node of the first input ring band; every final on the old node follows, chains rebuilt"""
    t = _type([_br("o", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"]),
               _br("fs", "rst_rl_1", ["rst_rl_2", "rst_rl_3", "rst_n_t0"], ["fstart:ft0_o"])])
    t, rep = _construct(t, {"ft0_i": "rst_n_t1", "ft1_i": "rst_n_t0"})
    assert rep["origin_raw"] == "rst_n_t1" and rep["was"] == "rst_n_t0" and rep["finals"] == 2 and rep["band"] == "ft0_i"
    assert "landing_origin_raw" not in t["clock"] and rep["recorded"] is False and "failed" not in rep
    assert _chain(t["clock"]["landing_raw_branches"][0]) == ["rst_rl_7", "rst_rl_8", "rst_n_t1"]
    assert _chain(t["clock"]["landing_raw_branches"][1]) == ["rst_rl_2", "rst_rl_7", "rst_rl_8", "rst_n_t1"]


def test_construct_fixed_point_and_clean_type_unchanged():
    t = _type([_br("o", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"])])
    t1, rep1 = _construct(t, {"ft0_i": "rst_n_t0"})
    assert rep1["finals"] == 0 and rep1["chains"] == 0 and t1["clock"]["landing_raw_branches"] == t["clock"]["landing_raw_branches"]
    t2, rep2 = _construct(copy.deepcopy(t1), {"ft0_i": "rst_n_t0"})
    assert t2 == t1 and rep2["chains"] == 0


def test_construct_ring_final_type_keeps_origin_and_fixes_chain():
    t = _type([_br("o", "rst_rl_7", ["rst_rl_8", "cland_reset_ft0_i"], ["origin"])])
    t, rep = _construct(t, {"ft0_i": "rst_n_t0"})                 # ring parent = D of rst_n_t0 = rst_rl_3
    assert rep["origin_raw"] is None and rep["chains"] == 1 and "landing_origin_raw" not in t["clock"]
    assert _chain(t["clock"]["landing_raw_branches"][0]) == ["rst_rl_2", "rst_rl_3", "cland_reset_ft0_i"]


def test_construct_fails_closed_without_ring_geometry():
    t = _type([_br("o", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"])])
    _t, rep = _construct(t, {})
    assert "origin node unknown" in rep["failed"]


def test_sidecar_geoms():
    assert RR.sidecar_geoms(None) == {}
    assert RR.sidecar_geoms({"collector": {"types": {"v": {"bus_geometry": {"ft0_i": {"face": "E"}}}, "w": {}}}}) == {
        "v": {"ft0_i": {"face": "E"}}, "w": {}}


def test_construct_updates_a_recorded_origin_key_only():
    t = _type([_br("o", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"])])
    t["clock"]["landing_origin_raw"] = "rst_n_t0"
    t, rep = _construct(t, {"ft0_i": "rst_n_t1"})
    assert t["clock"]["landing_origin_raw"] == "rst_n_t1" and rep["recorded"] is True and rep["finals"] == 1


class _FakeSolver:
    def __init__(self, t, sidecar):
        self.raw, self.plan_path, self.sidecar = {"partition_types": {"v": t}}, "plan.json", sidecar

    def _run(self, fn):
        return fn()

    def tree(self, tn):
        return _tree()


def test_pre_resetchain_stale_flags_ring_final_chain(monkeypatch):
    """PRE DERIVEDNAME: the m1 gate hole (PRE 0 findings, strict bind 9 EMIT) -- a ring-final chain on a sibling subtree is a FAIL"""
    import derived_drop as DD
    monkeypatch.setattr(LR, "ring_nodes", lambda raw, tn, geom=None: {"ft0_i": "rst_n_t0"})
    bad = _type([_br("o", "rst_rl_7", ["rst_rl_8", "cland_reset_ft0_i"], ["origin"])])
    out = DD.resetchain_stale("v", bad, _FakeSolver(bad, {"collector": {"types": {}}}))
    assert len(out) == 1 and out[0].startswith("FAIL DERIVEDNAME v: stale landing reset chains") and "rst_rl_7..cland_reset_ft0_i" in out[0]
    assert bad["clock"]["landing_raw_branches"][0]["base"] == "rst_rl_7"          # a check never edits the plan
    good = _type([_br("o", "rst_rl_2", ["rst_rl_3", "cland_reset_ft0_i"], ["origin"])])
    assert DD.resetchain_stale("v", good, _FakeSolver(good, {"collector": {"types": {}}})) == []
    assert DD.resetchain_stale("v", bad, _FakeSolver(bad, None)) == []            # no sidecar: not checked, as before


def test_pre_resetchain_stale_flags_origin_node(monkeypatch):
    import derived_drop as DD
    monkeypatch.setattr(LR, "ring_nodes", lambda raw, tn, geom=None: {"ft0_i": "rst_n_t1"})
    t = _type([_br("o", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"])])
    out = DD.resetchain_stale("v", t, _FakeSolver(t, {"collector": {"types": {}}}))
    assert len(out) == 1 and "rst_n_t0 -> origin node rst_n_t1 (band ft0_i)" in out[0]


def test_pre_literal_raw_branches():
    """PRE LANDREMAP exemption: only a full literal D-chain qualifies; a ring relay may only be the last stage"""
    import plan_gate_pre as G
    dmap = {r["q"]: r["d"] for r in _tree()["relays"]}
    t = _type([_br("lit", "rst_rl_2", ["rst_rl_3", "rst_n_t0"], ["origin"]),
               _br("sib", "rst_rl_7", ["rst_rl_3", "rst_n_t0"], ["fstart:a"]),
               _br("ring", "rst_rl_2", ["rst_rl_3", "cland_reset_ft0_i"], ["fstart:b"]),
               _br("mid", "rst_rl_2", ["cland_reset_ft0_i", "rst_n_t0"], ["fstart:c"]),
               _br("empty", "rst_rl_2", [], ["fstart:d"])])
    assert G.literal_raw_branches(t, dmap) == {0, 2}
    assert G.RAWBR_PATH.match("clock/landing_raw_branches/11/base").group(1) == "11"
    assert G.RAWBR_PATH.match("clock/landing_reader_start/branches/x/stages/0/raw_reset") is None

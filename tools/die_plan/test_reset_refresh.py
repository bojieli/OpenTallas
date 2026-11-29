"""reset_refresh.py (C-RST-DEPENDENT-STALE, TOOL-RESET 11-29): one pass regenerates every table derived from the reset tree, in the
order that converges, and PRE (derived_drop DERIVEDNAME) fails a plan that skipped it.
Forms (miniatures of the real churn):
  KV q3/q4 added taps: the bind's origin node moves t12 -> t84 (new tap nearer the origin) on a NEW chain rst_rl_13/14; the plan
    finals still say rst_n_t12 (q3 bind EMIT 'origin reset phase differs'); renaming the finals alone (raw_origin_sync, q4) leaves
    the OLD chain above them (bind EMIT 'literal predecessor').
  HEAD renumber: the tree renumbers the node at the origin site rst_n_t11 -> rst_n_t12 (rule 1 by site)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derived_drop as D  # noqa: E402
import landing_remap as LR  # noqa: E402
import reset_refresh as RF  # noqa: E402


def _tree(*rows):
    return {"relays": [dict(q=q, d=d, xy=list(xy), kind=("tap" if q.startswith("rst_n_t") else "pad"), depth=i + 1)
                       for i, (q, d, xy) in enumerate(rows)]}


OLD_TREE = _tree(("rst_rl_1", "rst_root_n", (10.0, 10.0)), ("rst_rl_2", "rst_rl_1", (20.0, 10.0)),
                 ("rst_n_t12", "rst_rl_2", (50.0, 10.0)))
# KV form: t12 stays where it was, the added taps give a NEW node t84 nearer the origin on a new chain rst_rl_13 -> rst_rl_14
KV_TREE = _tree(("rst_rl_1", "rst_root_n", (10.0, 10.0)), ("rst_rl_2", "rst_rl_1", (20.0, 10.0)),
                ("rst_n_t12", "rst_rl_2", (50.0, 10.0)), ("rst_rl_13", "rst_rl_1", (12.0, 10.0)),
                ("rst_rl_14", "rst_rl_13", (30.0, 10.0)), ("rst_n_t84", "rst_rl_14", (40.0, 10.0)))
# HEAD form: the node at the OLD t12 site is renumbered t13; the name t12 now sits elsewhere
HEAD_TREE = _tree(("rst_rl_1", "rst_root_n", (10.0, 10.0)), ("rst_rl_2", "rst_rl_1", (20.0, 10.0)),
                  ("rst_n_t13", "rst_rl_2", (50.0, 10.0)), ("rst_rl_7", "rst_rl_1", (300.0, 300.0)),
                  ("rst_n_t12", "rst_rl_7", (400.0, 400.0)))


def _type():
    br = [{"name": n, "base": "rst_rl_1", "consumers": [c],
           "stages": [{"original": "rst_rl_2", "xy_um": [20.0, 10.0]}, {"original": "rst_n_t12", "xy_um": [50.0, 10.0]}]}
          for n, c in (("o", "origin"), ("fs_a", "fstart:a"))]
    return {"outline_um": [600.0, 600.0], "clock": {"landing_raw_branches": br,
                                                     "landing_contract": {"pins": [{"name": "cland_fstart_out_a",
                                                                                    "xy_um": [60.0, 0.0]}], "bands": {}}}}


def _plans():
    old = {"partition_types": {"kvx": _type()}}
    return old, copy.deepcopy(old)


class Fake:
    def __init__(self, tree):
        self.t = tree

    def relays(self, tn):
        return {r["q"]: (r["d"], tuple(r["xy"])) for r in self.t["relays"]}

    def tree(self, tn):
        return self.t

    def taps(self, tn):
        return set()


def _derivedname(t, tree):
    return [l for l in D.derivedname_type("kvx", t, Fake(tree)) if l.startswith("FAIL")]


def _refresh(old, new, tree, pick):
    trees = {id(old): OLD_TREE, id(new): tree}
    return RF.refresh(old, new, "/nonexistent", "/nonexistent", resets="rstnode", tree_fn=lambda raw, tn: trees[id(raw)],
                      picks={"kvx": pick})


def _chain_ok(t, tree):
    d = {r["q"]: r["d"] for r in tree["relays"]}
    for b in t["clock"]["landing_raw_branches"]:
        prev = b["base"]
        for s in b["stages"]:
            if d.get(s["original"]) != prev:
                return False
            prev = s["original"]
    return True


def test_kv_added_taps_one_pass_converges():
    old, new = _plans()
    rec = _refresh(old, new, KV_TREE, "rst_n_t84")
    t = new["partition_types"]["kvx"]
    for b in t["clock"]["landing_raw_branches"]:
        assert [s["original"] for s in b["stages"]] == ["rst_rl_14", "rst_n_t84"] and b["base"] == "rst_rl_13", b
    assert _chain_ok(t, KV_TREE) and len(rec["chains"]) == 2 and not rec["unresolved"]
    assert _derivedname(t, KV_TREE) == []          # PRE agrees: nothing stale


def test_pre_catches_q3_origin_stale():
    """q3 on a refreshed plan (origin recorded): a later tap row moves the bind's node and records it, the finals stay -> PRE FAILs
    on the origin node (before: only the bind did)"""
    old, new = _plans()
    new["partition_types"]["kvx"]["clock"]["landing_origin_raw"] = "rst_n_t84"
    out = _derivedname(new["partition_types"]["kvx"], KV_TREE)
    assert any("stale origin reset node" in l and "rst_n_t84 != rst_n_t12" in l for l in out), out


def test_pre_catches_q4_hand_sequence():
    """q4: names pass, then the origin rename alone (raw_origin_sync) -> the chain above the renamed finals is stale: PRE FAILs"""
    old, new = _plans()
    trees = {id(old): OLD_TREE, id(new): KV_TREE}
    LR.remap_plan(old, new, "/nonexistent", "/nonexistent", None, resets="rstnode", tree_fn=lambda raw, tn: trees[id(raw)])
    RF.origin_step(new, ["kvx"], {"kvx": "rst_n_t84"})
    t = new["partition_types"]["kvx"]
    assert not _chain_ok(t, KV_TREE)
    out = _derivedname(t, KV_TREE)
    assert any("stale landing_raw_branches" in l for l in out), out


def test_head_renumber_by_site():
    old, new = _plans()
    rec = _refresh(old, new, HEAD_TREE, "rst_n_t13")
    t = new["partition_types"]["kvx"]
    assert all(b["stages"][-1]["original"] == "rst_n_t13" for b in t["clock"]["landing_raw_branches"])
    assert _chain_ok(t, HEAD_TREE) and _derivedname(t, HEAD_TREE) == []
    assert sum(r["finals_renamed"] for r in rec["remap"]["rstnodes"]) == 2


def test_refresh_is_idempotent():
    old, new = _plans()
    _refresh(old, new, KV_TREE, "rst_n_t84")
    again = copy.deepcopy(new)
    rec = _refresh(copy.deepcopy(new), again, KV_TREE, "rst_n_t84")
    assert again == new and not rec["chains"]


def test_mutant_without_step3_is_caught(monkeypatch):
    """mutant = refresh without the chain rebuild after the origin step: the convergence test must fail"""
    real = LR.rstnode_apply
    calls = []

    def once(*a, **k):        # step 1 (inside remap_plan) runs, the step-3 call is a no-op
        calls.append(1)
        return real(*a, **k) if len(calls) <= 1 else ([], [])
    monkeypatch.setattr(RF.LR, "rstnode_apply", once)
    try:
        test_kv_added_taps_one_pass_converges()
    except AssertionError:
        return
    raise AssertionError("mutant survived")


def test_origin_check_skips_non_tap_finals():
    t = _type()
    for b in t["clock"]["landing_raw_branches"]:
        b["stages"][-1]["original"] = "cland_reset_a"
    t["clock"]["landing_origin_raw"] = "rst_n_t84"
    assert RF.origin_stale("kvx", t) == []
    assert RF.origin_stale("kvx", _type()) == []            # nothing recorded: the bind judges it


def test_bind_origin_picks(tmp_path):
    import json
    (tmp_path / "bind_report.json").write_text(json.dumps({"errors": [
        "EMIT kv3_pv_v2: kv3_pv_v2: origin reset phase/equation differs: rst_n_t84 != rst_n_t12", "EMIT other: unrelated"]}))
    (tmp_path / "bind_clock_landings.json").write_text(json.dumps({"reset_placements": {
        "kv3_pv_v2": {"count_origin": {"raw_reset": "rst_n_t1"}}, "kv3_pv_v6n": {"count_origin": {"raw_reset": "rst_n_t91"}}}}))
    assert RF.bind_origin_picks(tmp_path) == {"kv3_pv_v2": "rst_n_t84", "kv3_pv_v6n": "rst_n_t91"}


def test_no_pick_leaves_origin():
    old, new = _plans()
    rec = RF.refresh(old, new, "/nonexistent", "/nonexistent", resets="rstnode", tree_fn=lambda raw, tn: OLD_TREE)
    assert rec["origin"]["kvx"]["origin_raw"] is None and new == old


def test_rule1_miss_resolved_by_origin_step():
    """KV q3 real run: rule 1 finds no node at the OLD t12 site (t12 moved, t84 is a NEW node) -> the origin step resolves it"""
    moved = _tree(("rst_rl_1", "rst_root_n", (10.0, 10.0)), ("rst_rl_2", "rst_rl_1", (20.0, 10.0)),
                  ("rst_n_t12", "rst_rl_2", (500.0, 500.0)), ("rst_rl_13", "rst_rl_1", (12.0, 10.0)),
                  ("rst_rl_14", "rst_rl_13", (30.0, 10.0)), ("rst_n_t84", "rst_rl_14", (40.0, 10.0)))
    old, new = _plans()
    rec = _refresh(old, new, moved, "rst_n_t84")
    assert not rec["remap"]["rstnode_unresolved"] and rec["remap"]["resolved_by_origin"]
    assert _chain_ok(new["partition_types"]["kvx"], moved)

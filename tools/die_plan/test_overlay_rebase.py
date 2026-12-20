"""overlay_rebase.py (KVPVR-SETTLE step 1b): re-base a type overlay across a plan change outside its type.

Contract: the re-based overlay is accepted by type_overlay.apply_overlay on the NEW plan (the original is refused
there), and does the same thing it did on the OLD plan.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TOOL = HERE / "overlay_rebase.py"
sys.path.insert(0, str(HERE))
import overlay_rebase as R  # noqa: E402
import type_overlay as TO  # noqa: E402


def _old():
    return {"partition_types": {"T": {"outline_um": [100, 100],
                                      "contents": [{"inst": "u_a", "origin_um": [1, 1], "orient": "R0"}]},
                                "U": {"outline_um": [50, 50]}},
            "budgets": {"ft_polarity_local_sites_by_type": {"T": [[0, 1, 1]], "U": [[0, 2, 2]]}},
            "clock": {"landing_network": {"count_aligned_bind": {"root": "hub_C", "root_settle_cycles": 763}}}}


def _new(old=None):
    n = copy.deepcopy(old or _old())
    n["clock"]["landing_network"]["count_aligned_bind"]["root_settle_cycles"] = 796
    return n


def _ov(plan):
    return {"format": "type-overlay-1", "type": "T", "base_plan_sha256": TO.plan_sha(plan), "note": "n",
            "contents": {"u_a": {"origin_um": [5, 5], "orient": "R0"}}}


def test_rebased_applies_on_new_plan_and_original_does_not():
    old, new = _old(), _new()
    ov = _ov(old)
    with pytest.raises(TO.OverlayError, match="base_plan_sha256"):
        TO.apply_overlay(new, ov)
    out, pd = R.rebase(old, new, ov)
    assert pd == [("clock", "landing_network", "count_aligned_bind", "root_settle_cycles")]
    assert out["base_plan_sha256"] == TO.plan_sha(new)
    assert {k: v for k, v in out.items() if k != "base_plan_sha256"} == {k: v for k, v in ov.items() if k != "base_plan_sha256"}
    a = TO.apply_overlay(new, out)
    assert a["partition_types"]["T"]["contents"][0]["origin_um"] == [5, 5]
    assert ov["base_plan_sha256"] == TO.plan_sha(old)        # input not mutated


def test_refuses_wrong_base():
    old, new = _old(), _new()
    ov = _ov(new)
    with pytest.raises(R.RebaseError, match="OLD_PLAN canonical"):
        R.rebase(old, new, ov)


def test_refuses_not_an_overlay():
    old = _old()
    ov = dict(_ov(old), format="something-else")
    with pytest.raises(R.RebaseError, match="not a type-overlay-1 overlay"):
        R.rebase(old, _new(), ov)


def test_refuses_same_plan():
    old = _old()
    with pytest.raises(R.RebaseError, match="same plan"):
        R.rebase(old, copy.deepcopy(old), _ov(old))


@pytest.mark.parametrize("where", ["type", "ft_budget"])
def test_refuses_plan_change_inside_the_type(where):
    old = _old()
    new = _new(old)
    if where == "type":
        new["partition_types"]["T"]["outline_um"] = [100, 120]
    else:
        new["budgets"]["ft_polarity_local_sites_by_type"]["T"] = [[0, 3, 3]]
    with pytest.raises(R.RebaseError, match="inside type T"):
        R.rebase(old, new, _ov(old))


def test_change_in_another_type_is_fine():
    old = _old()
    new = _new(old)
    new["partition_types"]["U"]["outline_um"] = [50, 60]
    new["budgets"]["ft_polarity_local_sites_by_type"]["U"] = [[0, 9, 9]]
    out, pd = R.rebase(old, new, _ov(old))
    assert len(pd) == 4 and not [p for p in pd if R._type_scoped(p, "T")]


def test_refuses_when_the_overlay_does_something_else_on_the_new_plan(monkeypatch):
    """the overlaid-plan equality is a guard of its own: an apply that behaves differently on the new plan is refused"""
    real = TO.apply_overlay

    def odd(raw, ov):
        r = real(raw, ov)
        if raw["clock"]["landing_network"]["count_aligned_bind"]["root_settle_cycles"] == 796:
            r["partition_types"]["T"]["contents"][0]["origin_um"] = [6, 6]
        return r
    monkeypatch.setattr(R.TO, "apply_overlay", odd)
    old = _old()
    with pytest.raises(R.RebaseError, match="not exactly the plan diff"):
        R.rebase(old, _new(old), _ov(old))


def _write(tmp_path, old, new, ov):
    po, pn, pv = tmp_path / "old.json", tmp_path / "new.json", tmp_path / "ov.json"
    po.write_text(json.dumps(old, separators=(",", ":")))
    pn.write_text(json.dumps(new, separators=(",", ":")))
    pv.write_text(json.dumps(ov, indent=1))
    return po, pn, pv


def test_cli_writes_beside_and_never_overwrites(tmp_path):
    old = _old()
    po, pn, pv = _write(tmp_path, old, _new(old), _ov(old))
    v0 = pv.read_bytes()
    out = tmp_path / "ov.c5settle.json"
    r = subprocess.run([sys.executable, str(TOOL), str(po), str(pn), str(pv), str(out), "--why", "t"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert pv.read_bytes() == v0
    rec = json.loads((tmp_path / "ov.c5settle.json.receipt.json").read_text())
    assert rec["new_plan_canonical_sha256"] == json.loads(out.read_text())["base_plan_sha256"]
    assert rec["plan_diff_paths"] == ["clock.landing_network.count_aligned_bind.root_settle_cycles"]
    r2 = subprocess.run([sys.executable, str(TOOL), str(po), str(pn), str(pv), str(out)], capture_output=True, text=True)
    assert r2.returncode == 2
    r3 = subprocess.run([sys.executable, str(TOOL), str(po), str(pn), str(pv), str(pv)], capture_output=True, text=True)
    assert r3.returncode == 2 and pv.read_bytes() == v0


def test_cli_refusal_writes_nothing(tmp_path):
    old = _old()
    po, pn, pv = _write(tmp_path, old, _new(old), _ov(_new(old)))
    out = tmp_path / "ov.c5settle.json"
    r = subprocess.run([sys.executable, str(TOOL), str(po), str(pn), str(pv), str(out)], capture_output=True, text=True)
    assert r.returncode == 1 and not out.exists() and not list(tmp_path.glob("*.receipt.json"))

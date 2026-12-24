"""reset.relay_copies (opt-in K copies of named reset relays): default output byte-identical, copies kept, same release cycle,
typos refused.  Every test runs the changed lines (relay_copies / relay_copy_rows / check_relay_copies and both rtl_lines loops)."""
import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402

PAIR = json.loads((HERE / "examples" / "s81_pair" / "s81_pair_plan.json").read_text())


def _plan(copies=None, start=False):
    raw = copy.deepcopy(PAIR)
    raw.setdefault("reset", {}).update(release="pipelined")
    if start:
        raw["reset"]["start"] = "broadcast"
    if copies is not None:
        raw["reset"]["relay_copies"] = copies
    assert schema.validate(raw) == [], schema.validate(raw)
    return schema.Plan(raw)


def _first_relay(P, tn):
    T = RT.for_type(P, tn)
    return T, sorted(RT.physical_reset_relays(T), key=lambda r: r["name"])[0]


@pytest.mark.parametrize("start", [False, True])
def test_default_is_byte_identical_and_copies_are_kept_and_same_cycle(start):
    base = _plan(None, start)
    T0, r = _first_relay(base, "fa")
    lines0 = RT.rtl_lines(T0)
    assert RT.relay_copies(base, "fa") == {} and "relay_copies" not in T0
    P = _plan({"fa": {r["name"]: 4}}, start)
    T = RT.for_type(P, "fa")
    assert T["relay_copies"] == {r["name"]: 4}
    lines = RT.rtl_lines(T)
    # the original lines are all still there, in order (only copy lines were added)
    it = iter(lines)
    assert all(any(l == m for m in it) for l in lines0)
    added = [l for l in lines if l not in lines0]
    cells = [l for l in added if "keep_hierarchy = 1, keep = 1" in l]
    assert len(cells) == 3 and len([l for l in added if re.search(r"\(\* keep = 1 \*\) wire ", l)]) == 3
    for i, l in enumerate(cells, 1):
        assert f"{r['name']}_k{i} (" in l and f"{r['q']}_k{i})" in l
        # same d (and run) as the original relay line = the same release cycle
        orig = next(m for m in lines0 if f" {r['name']} (.clk(clk)" in m)
        assert re.search(r"\.d\([^)]*\)", l).group(0) == re.search(r"\.d\([^)]*\)", orig).group(0)
        assert ("run" in l) == ("run" in orig.split("//")[0])
    assert RT.release_clocks(T) == RT.release_clocks(T0)


def test_bad_k_and_unknown_names_are_refused():
    r = _first_relay(_plan(None), "fa")[1]
    for k in (1, 9, True, 2.5, "4"):
        with pytest.raises(RT.ResetError, match="K must be"):
            RT.relay_copies(_plan_k({"fa": {r["name"]: k}}), "fa")
    with pytest.raises(RT.ResetError, match="unknown types"):
        RT.relay_copies(_plan_k({"nosuch": {"u_rrl_0": 2}}), "fa")
    T = RT.for_type(_plan({"fa": {"u_rrl_nosuch": 2}}), "fa")
    with pytest.raises(RT.ResetError, match="not relay instances"):
        RT.rtl_lines(T)


def _plan_k(cfg):
    P = _plan(None)
    P.reset["relay_copies"] = cfg
    return P


def test_mutation_unkept_copy_is_caught():
    """control: if a copy lost its keep_hierarchy the test above must fail (checked by string, the property it relies on)."""
    r = _first_relay(_plan(None), "fa")[1]
    lines = RT.rtl_lines(RT.for_type(_plan({"fa": {r["name"]: 2}}), "fa"))
    assert sum("keep_hierarchy = 1, keep = 1" in l and f"{r['name']}_k1" in l for l in lines) == 1
    broken = [l.replace("keep_hierarchy = 1, keep = 1", "") for l in lines]
    assert sum("keep_hierarchy = 1, keep = 1" in l and f"{r['name']}_k1" in l for l in broken) == 0


def _plan_mode(mode, copies=None):
    """mode 'pipelined' = rtl_lines plain loop; 'start' = release wavefront + reset.start broadcast = the _rtl_lines_start loop.
    (the start=True of _plan keeps release pipelined, so it never reaches the START loop.)"""
    raw = copy.deepcopy(PAIR)
    raw.setdefault("reset", {}).update(release="pipelined") if mode == "pipelined" else raw.setdefault("reset", {}).update(release="wavefront", start="broadcast")
    if copies is not None:
        raw["reset"]["relay_copies"] = copies
    assert schema.validate(raw) == [], schema.validate(raw)
    return schema.Plan(raw)


@pytest.mark.parametrize("mode", ["pipelined", "start"])
def test_copies_without_a_sink_split_are_announced_loudly(mode, capsys):
    """the copy nets have no consumer in this PR: with the key set the RTL and stderr both say so, per relay, with K-1 and the net names;
    without the key nothing is printed and no NOTICE line exists (default stays byte-identical).  Both rtl loops are exercised."""
    T0, r = _first_relay(_plan_mode(mode), "fa")
    assert bool(T0.get("start")) == (mode == "start")
    capsys.readouterr()
    assert not any("NOTICE" in l for l in RT.rtl_lines(T0)) and capsys.readouterr().err == ""
    T = RT.for_type(_plan_mode(mode, {"fa": {r["name"]: 4}}), "fa")
    lines = RT.rtl_lines(T)
    err = capsys.readouterr().err
    notes = [l for l in lines if "NOTICE reset.relay_copies" in l]
    assert len(notes) == 1 and "NOT wired" in notes[0] and "sink split must follow" in notes[0]
    assert f"fa/{r['name']}: 3 copy net(s) {r['name']}_k1..{r['name']}_k3" in notes[0]
    assert notes[0].lstrip().startswith("//") and notes[0].strip("/ ") in err and err.count("NOTICE") == 1
    assert sum(f" {r['name']}_k{i} (" in l for l in lines for i in (1, 2, 3)) == 3   # the copies of this loop are really there
    assert RT.relay_copy_notice(RT.for_type(_plan_mode(mode), "fa")) == []

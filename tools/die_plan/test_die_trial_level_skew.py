"""PR-REVIEW-4 on #828 (point 2): the bay legaliser can change the wire to the nodes of one level by different amounts; level_skew measures it
and --bay-level-skew-um fails the kit; --bay-cell-secs reaches the legaliser."""
import pytest
import die_trial as D


NODES = {0: dict(parent=None, level=0), 1: dict(parent=0, level=1), 2: dict(parent=0, level=1), 3: dict(parent=1, level=2)}
BEFORE = {0: (0.0, 0.0), 1: (100.0, 0.0), 2: (0.0, 100.0), 3: (200.0, 0.0)}


def test_the_spread_per_level_is_reported_and_zero_when_nothing_moves():
    r = D.level_skew(NODES, BEFORE, dict(BEFORE))
    assert r["worst_um"] == 0.0 and set(r["per_level_um"]) == {0, 1, 2}


def test_a_node_moved_further_than_its_sibling_is_a_spread_and_a_limit_fails_the_kit():
    after = {**BEFORE, 1: (130.0, 0.0), 3: (230.0, 0.0)}          # node 1 is 30 um later, node 2 unchanged
    r = D.level_skew(NODES, BEFORE, after)
    assert r["per_level_um"][1] == 30.0 and r["worst_level"] in (1, 2) and r["worst_um"] == 30.0
    assert D.level_skew(NODES, BEFORE, after, 30.0)["worst_um"] == 30.0
    with pytest.raises(ValueError, match="per-level balance"):
        D.level_skew(NODES, BEFORE, after, 29.0)


def test_the_two_options_exist_and_default_off():
    assert D.BAY_CELL_SECS is None and D.BAY_LEVEL_SKEW_UM is None


def test_bay_cell_secs_reaches_the_legaliser_and_level_skew_is_in_the_report(monkeypatch):
    import clock_bay_legal as CB
    seen = {}

    def fake(P, place, parent_of, pins, maps, row_sites, reach, **kw):
        seen.update(kw)
        return [(c, x + (30.0 if c == "b1" else 0.0), y) for c, x, y in place], {}
    monkeypatch.setattr(CB, "legalize", fake)
    monkeypatch.setattr(D, "BAY_CTX", dict(P=None, reach_um=405.0, report=None))
    monkeypatch.setattr(D, "BAY_MAPS", {})
    monkeypatch.setattr(D, "ROW_SITES", False)
    monkeypatch.setattr(D, "DIE_CELLS", [])
    monkeypatch.setattr(D, "BAY_CELL_SECS", 20.0)
    nodes = {i: dict(NODES[i], x=BEFORE[i][0], y=BEFORE[i][1]) for i in NODES}
    node_buf = {i: f"b{i}" for i in NODES}
    place = [(f"b{i}", *BEFORE[i]) for i in NODES]
    D.bay_legalize(nodes, place, {"b1": "b0", "b2": "b0", "b3": "b1"}, node_buf, [], None)
    assert seen["cell_secs"] == 20.0
    assert D.BAY_CTX["report"]["level_skew"]["per_level_um"][1] == 30.0

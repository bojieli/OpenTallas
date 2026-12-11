"""reset_long_hops (S81-HOPS-RESET 12-11): relay chain re-plan and IN-pin move rows for G0 'no neighbour rst_o within hop_um'."""
import copy
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reset_long_hops as R  # noqa: E402


def raw0():
    return dict(reset=dict(in_sites={"T": [8.0, 100.0]},
                           die_relays={"c": dict(parent="p", site=3, sites_um=[[0, 0], [500, 0]])}))


def test_replan_relays_takes_a_chain_that_is_not_over_hard(monkeypatch):
    new = dict(parent="p", site=3, sites_um=[[0, 0], [250, 0], [500, 0]])
    monkeypatch.setattr(R.RT, "plan_die_relays", lambda P: ({"c": new}, [dict(part="c", over_hard=False, max_segment_um=250.0)]))
    raw, led = raw0(), []
    assert R.replan_relays(None, raw, "c", led)
    assert raw["reset"]["die_relays"]["c"] == new
    assert led[0]["relays_before"] == 2 and led[0]["relays_after"] == 3 and led[0]["max_segment_um"] == 250.0


def test_replan_relays_refuses_an_over_hard_chain_and_leaves_the_plan(monkeypatch):
    monkeypatch.setattr(R.RT, "plan_die_relays",
                        lambda P: ({"c": dict(parent="p", site=3, sites_um=[[1, 1]])}, [dict(part="c", over_hard=True)]))
    raw, led = raw0(), []
    before = copy.deepcopy(raw)
    assert not R.replan_relays(None, raw, "c", led)
    assert raw == before and led[0]["ok"] is False and "over_hard" in led[0]["why"]


class FakeP:
    """child c (type T, IN pin candidates on faces) next to neighbour n (type U) with published out site 0 and spare site 1."""
    parts = {"c": dict(type="T"), "n": dict(type="U")}
    types = {"T": {}, "U": {}}

    def to_die(self, part, xy):
        return (xy[0] + (1000.0 if part == "c" else 0.0), xy[1])


def fake_sites(P, tn):
    if tn == "T":
        return [dict(xy=[8.0, 100.0], mid=True), dict(xy=[8.0, 400.0], mid=False), dict(xy=[900.0, 100.0], mid=False)]
    return [dict(xy=[990.0, 400.0], mid=False), dict(xy=[990.0, 100.0], mid=False)]


def test_pin_candidates_rank_existing_outs_first_and_skip_the_current_pin(monkeypatch):
    monkeypatch.setattr(R.RT, "face_sites", fake_sites)
    sol = dict(outs={"U": [0]}, choice={"T": (8.0, 100.0)})
    raw = raw0()
    c = R.pin_candidates(FakeP(), raw, "c", sol, 275.0, 6)
    assert c[0] == [8.0, 400.0]                       # the existing out (site 0, 18 um away) beats the nearer unused site 1 of the other pin
    assert [8.0, 100.0] not in c


def fake_sites_two(P, tn):
    """two neighbour sites reachable from T's face sites (for the two-candidate pin_move tests): [8,400] -> n's published out
    site 0 (18 um); [8,700] -> n's unpublished site 1 (18 um)."""
    if tn == "T":
        return [dict(xy=[8.0, 100.0], mid=True), dict(xy=[8.0, 400.0], mid=False), dict(xy=[8.0, 700.0], mid=False)]
    return [dict(xy=[990.0, 400.0], mid=False), dict(xy=[990.0, 700.0], mid=False)]


def test_pin_move_keeps_only_a_candidate_whose_wf_solve_clears_the_part(monkeypatch):
    # no deepcopy, no wf_plan: pin_move mutates raw in place and reads only wf_solve's own parent distance for `part`.
    monkeypatch.setattr(R.RT, "face_sites", fake_sites)
    monkeypatch.setattr(R.RT, "hop_um", lambda P: 300.0)
    monkeypatch.setattr(R.RT, "MARGIN_UM", 25.0)
    monkeypatch.setattr(R, "load_plan", lambda raw, path: FakeP())
    sol0 = dict(outs={"U": [0]}, choice={"T": (8.0, 100.0)}, parent={"c": ("n", 0, 900.0)}, unreachable=[])
    seq = iter([sol0, dict(parent={"c": ("n", 0, 18.0)}, unreachable=[])])
    monkeypatch.setattr(R.RT, "wf_solve", lambda P: next(seq))
    raw, led = raw0(), []
    assert R.pin_move(FakeP(), raw, "c", "x.json", led, 3)
    assert raw["reset"]["in_sites"]["T"] == [8.0, 400.0] and "c" not in raw["reset"]["die_relays"]
    assert led[-1]["ok"] is True and led[-1]["hop_um"] == 18.0


def test_pin_move_restores_raw_and_tries_the_next_candidate_when_one_still_leaves_the_part_long(monkeypatch):
    monkeypatch.setattr(R.RT, "face_sites", fake_sites_two)
    monkeypatch.setattr(R.RT, "hop_um", lambda P: 300.0)
    monkeypatch.setattr(R.RT, "MARGIN_UM", 25.0)
    monkeypatch.setattr(R, "load_plan", lambda raw, path: FakeP())
    sol0 = dict(outs={"U": [0]}, choice={"T": (8.0, 100.0)}, parent={"c": ("n", 0, 900.0)}, unreachable=[])
    seq = iter([sol0, dict(parent={"c": ("n", 0, 900.0)}, unreachable=[]), dict(parent={"c": ("n", 0, 18.0)}, unreachable=[])])
    monkeypatch.setattr(R.RT, "wf_solve", lambda P: next(seq))
    raw, led = raw0(), []
    assert R.pin_move(FakeP(), raw, "c", "x.json", led, 3)
    assert led[0]["ok"] is False and led[1]["ok"] is True
    assert raw["reset"]["in_sites"]["T"] == [8.0, 700.0]        # the second candidate (unpublished out), not the first


def test_pin_move_leaves_raw_as_found_when_no_candidate_clears_the_part(monkeypatch):
    monkeypatch.setattr(R.RT, "face_sites", fake_sites_two)
    monkeypatch.setattr(R.RT, "hop_um", lambda P: 300.0)
    monkeypatch.setattr(R.RT, "MARGIN_UM", 25.0)
    monkeypatch.setattr(R, "load_plan", lambda raw, path: FakeP())
    sol0 = dict(outs={"U": [0]}, choice={"T": (8.0, 100.0)}, parent={"c": ("n", 0, 900.0)}, unreachable=[])
    seq = iter([sol0, dict(parent={"c": ("n", 0, 900.0)}), dict(parent={"c": ("n", 0, 900.0)})])
    monkeypatch.setattr(R.RT, "wf_solve", lambda P: next(seq))
    raw, led = raw0(), []
    before = copy.deepcopy(raw)
    assert not R.pin_move(FakeP(), raw, "c", "x.json", led, 3)
    assert raw == before and all(not r["ok"] for r in led)


def test_pin_move_treats_no_parent_as_not_cleared(monkeypatch):
    monkeypatch.setattr(R.RT, "face_sites", fake_sites)
    monkeypatch.setattr(R.RT, "hop_um", lambda P: 300.0)
    monkeypatch.setattr(R.RT, "MARGIN_UM", 25.0)
    monkeypatch.setattr(R, "load_plan", lambda raw, path: FakeP())
    sol0 = dict(outs={"U": [0]}, choice={"T": (8.0, 100.0)}, parent={"c": ("n", 0, 900.0)})
    monkeypatch.setattr(R.RT, "wf_solve", lambda P: dict(sol0, parent={"c": None}))
    raw, led = raw0(), []
    before = copy.deepcopy(raw)
    assert not R.pin_move(FakeP(), raw, "c", "x.json", led, 3)
    assert raw == before and led[0]["ok"] is False and led[0]["parent"] is None

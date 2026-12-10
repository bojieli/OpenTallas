"""FAIR-COMB (PLACE-S81-LEAF 12-10): leaf_softcs_row.reseat(fair=N) keeps every bank near its own centre where the greedy comb pushes
the later banks of a pile away.  Synthetic piles only; the real stale-bank figures are in the lane notes."""
import copy
import math
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_softcs_row as S  # noqa: E402


def _pile(nbanks=6, flops=120, cx=100.0, cy=100.0):
    banks = []
    for k in range(nbanks):
        pts = [[cx + (i % 12) * 0.54 + k * 0.54, cy + (i // 12) * 0.27] for i in range(flops)]
        banks.append({"id": "bank%d" % k, "bit_site_cell_um": [1.08, 0.27], "bit_sites_um": pts})
    return {"outline_um": [200.0, 200.0], "hard_cores": [], "clock": {"soft_reg_banks": banks}}


def _centroid(b):
    s = b["bit_sites_um"]
    return sum(p[0] for p in s) / len(s), sum(p[1] for p in s) / len(s)


def _shift(t0, t1):
    out = []
    for a, b in zip(t0["clock"]["soft_reg_banks"], t1["clock"]["soft_reg_banks"]):
        (x0, y0), (x1, y1) = _centroid(a), _centroid(b)
        out.append(abs(x1 - x0) + abs(y1 - y0))
    return out


def test_fair_keeps_counts_ids_and_unique_slots():
    t = _pile()
    t0 = copy.deepcopy(t)
    rep = S.reseat(t, fair=1)
    banks = t["clock"]["soft_reg_banks"]
    assert [b["id"] for b in banks] == [b["id"] for b in t0["clock"]["soft_reg_banks"]]
    assert [len(b["bit_sites_um"]) for b in banks] == [120] * 6
    pts = [tuple(p) for b in banks for p in b["bit_sites_um"]]
    assert len(set(pts)) == len(pts), "two flops share a slot"
    assert rep["fair"] == 1 and rep["flops"] == 720
    assert rep["max_per_5um_bin_after"] < rep["max_per_5um_bin_before"]


def test_fair_drift_is_bounded_on_a_pile():
    """on this symmetric synthetic pile the greedy comb leaves five banks nearly in place and sends the last one furthest (max 11.5 um);
    the fair comb spreads the displacement over all banks (max about 14 um): both stay far below the 40 um station limit"""
    t = _pile()
    f = copy.deepcopy(t)
    S.reseat(f, fair=1)
    assert max(_shift(t, f)) < 20.0


def test_fair_priority_pass_seats_over_limit_banks_first():
    """a stub station model reports bank0 over the limit after pass 1; pass 2 seats it first (nearest slots)"""
    calls = []
    stub = types.ModuleType("leaf_resite")

    def bank_drift(t):
        calls.append(1)
        return {"bank0": 60.0 if len(calls) == 1 else 5.0}

    stub.bank_drift = bank_drift
    sys.modules["leaf_resite"] = stub
    try:
        t = _pile()
        t0 = copy.deepcopy(t)
        rep = S.reseat(t, fair=3)
    finally:
        del sys.modules["leaf_resite"]
    assert rep["passes"] == 2 and rep["stale_after_pass"] == 0 and len(calls) == 2
    s1 = _shift(t0, t)
    assert s1[0] <= min(s1[1:]) + 1e-6, "the priority bank must have the smallest centroid shift"


def test_fair_without_station_model_is_one_pass():
    sys.modules.pop("leaf_resite", None)
    t = _pile()
    rep = S.reseat(t, fair=4)
    assert rep["passes"] == 1


def test_fair_out_of_slots_raises():
    t = _pile(nbanks=1, flops=100000)
    try:
        S.reseat(t, fair=1)
    except ValueError as e:
        assert "no free slot" in str(e)
    else:
        raise AssertionError("expected ValueError")

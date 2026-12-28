"""station_strip_rows: a wide point-seated rank becomes an ordered strip the plan gate passes; the untransformed plan fails."""
import copy

import pytest

import kit_istations as K
import station_strip_rows as S

G = pytest.importorskip("station_plan_gate")       # RD-GATE, PR #1901


def plan():
    ft = dict(name="ft0", width=1055, stations=3, regs_um=[[200.0, 0.0], [200.0, 200.0], [200.0, 400.0]],
              in_face="S", out_face="N")
    ist = [dict(conn="bus:o_x", regs_um=[[500.0, 200.0]], from_um=[500.0, 0.0], to_um=[500.0, 400.0], bits=8) for _ in range(4)]
    t = dict(outline_um=[1000.0, 500.0], buses=[dict(name="o_x", width=512, dir="out")], ft_slots=[ft], internal_stations=ist)
    return dict(partition_types=dict(T=t), budgets={})


def test_gate_red_then_green():
    p = plan()
    # judged on the failing rules, not the verdict: a type with no baseline entry is only WARN
    before = G.check_type(copy.deepcopy(p), "T")
    assert {"POINT", "DENSE"} <= {f["rule"] for f in before["fails"]}
    rows, fail = S.do_type("T", p["partition_types"]["T"])
    assert not fail
    after = G.check_type(p, "T")
    assert after["verdict"] == "PASS" and not after["fails"]


def test_sites_shape_order_and_merge():
    p = plan()
    t = p["partition_types"]["T"]
    S.do_type("T", t)
    ft = t["ft_slots"][0]
    assert [len(b) for b in ft["bit_sites_um"]] == [1056, 1056]          # stages 1..K-1, payload + epoch
    assert len(t["internal_stations"]) == 1                              # four capture rows = one chain
    bank = t["internal_stations"][0]["bit_sites_um"][0]
    assert len(bank) == 513 and len({tuple(q) for q in bank}) == 513
    per_row = [q[0] for q in bank if q[1] == bank[0][1]]
    assert per_row == sorted(per_row) and min(b - a for a, b in zip(per_row, per_row[1:])) >= S.CELL[0]


def test_no_room_is_reported_and_rows_unchanged():
    p = plan()
    t = p["partition_types"]["T"]
    t["outline_um"] = [60.0, 30.0]
    before = copy.deepcopy(t)
    rows, fail = S.do_type("T", t)
    assert fail and any(r[3] == "NO_ROOM" for r in rows)
    assert t["internal_stations"] == before["internal_stations"] and "bit_sites_um" not in t["ft_slots"][0]


def test_narrow_bound_bus_takes_first_sites_only_when_marked():
    bank = [[i * 0.162, 0.0] for i in range(513)]
    e = dict(regs_um=[[1.0, 1.0]], bit_sites_um=[bank], bit_site_cell_um=[1.404, 0.27], bit_sites_trim=True)
    assert K.exact_banks(e, 32)[0] == [bank[:33]]
    with pytest.raises(ValueError):                  # hand-written rows keep the strict width check
        K.exact_banks(dict(e, bit_sites_trim=False), 32)
    with pytest.raises(ValueError):                  # a bus WIDER than its sites is still refused
        K.exact_banks(e, 600)

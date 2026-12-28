"""station_strip_rows: a wide point-seated rank becomes an ordered strip the plan gate passes; the untransformed plan fails."""
import copy
from pathlib import Path

import pytest

import kit_istations as K
import schema as SCH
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


def test_every_site_is_inside_the_kit_core_area():
    """is_exact_bank stops the placement on a site without a row (trial pv_v4ne: y 1518.21 above the 1516.32 core top)"""
    p = plan()
    t = p["partition_types"]["T"]
    t["ft_slots"][0]["regs_um"] = [[0.0, 0.0], [999.0, 499.5], [1.0, 499.5]]
    S.do_type("T", t)
    banks = t["ft_slots"][0]["bit_sites_um"] + t["internal_stations"][0]["bit_sites_um"]
    w, h = S.CELL
    assert all(4.32 <= x and x + w <= 1000 - 4.32 + 1e-6 and 4.32 <= y and y + h <= 500 - 4.32 + 1e-6
               for b in banks for x, y in b)


def test_every_site_is_on_the_site_and_row_grid_folded_or_not():
    """trial pv_v4ne: a folded column offset of one 5.7 um bin left sites off the 0.054 site grid"""
    for k in (1, 2, 8, 16):
        for across_x in (True, False):
            for x, y in S.strip(1057, across_x, k):
                assert abs(x / S.SX - round(x / S.SX)) < 1e-6 and abs(y / S.RY - round(y / S.RY)) < 1e-6, (k, across_x, x, y)


def test_transformed_station_rows_pass_the_plan_schema():
    """bit_sites_trim is a schema key, and merged rows carry no key the schema refuses"""
    p = plan()
    t = p["partition_types"]["T"]
    S.do_type("T", t)
    assert t["internal_stations"][0]["bit_sites_trim"] is True
    tiny = SCH.load(str(Path(__file__).with_name("examples") / "tiny_plan.json"))
    name = next(iter(tiny["partition_types"]))
    before = SCH.validate(copy.deepcopy(tiny))
    tiny["partition_types"][name]["internal_stations"] = t["internal_stations"]
    new = [e for e in SCH.validate(tiny) if e not in before and "internal_stations" in e]
    assert not [e for e in new if "bit_sites_trim" in e or "merged_entries" in e or "per_core_rows" in e], new


def test_a_rejected_bank_does_not_block_its_own_replacement():
    """KV hgi_v4 / hgi_v7: reserving a bank that is about to be replaced left its rank with no room"""
    p = plan()
    free = p["partition_types"]["T"]
    S.do_type("T", free)
    s1, s2 = free["ft_slots"][0]["bit_sites_um"]
    q = plan()
    t = q["partition_types"]["T"]
    dense = [list(s1[i // 3]) for i in range(len(s1))]          # over CAP per bin: rejected and seated again
    t["ft_slots"][0].update(bit_sites_um=[dense, copy.deepcopy(s2)], bit_site_cell_um=list(S.CELL))
    rows, fail = S.do_type("T", t)
    assert not fail and t["ft_slots"][0]["bit_sites_um"] == [s1, s2]

@pytest.mark.parametrize("kind", ["clock_soft_bank", "soft_bank", "face_bank", "relay", "reserved_rect", "channel_keepout", "die_island", "tap_reserved_um", "band_keepout_um"])
def test_other_firm_sites_are_not_overlapped(kind):
    """S81 t316: strips landed on clock.soft_reg_banks sites (2500 cell pairs in 21 leaf types)"""
    w, h = S.CELL
    p = plan()
    free = p["partition_types"]["T"]
    S.do_type("T", free)
    old = [free["ft_slots"][0]["bit_sites_um"][0][i] for i in (0, 500, 1055)]   # where a strip goes if nothing is there
    q = plan()
    t = q["partition_types"]["T"]
    bank = dict(id="cs", bit_sites_um=copy.deepcopy(old), bit_site_cell_um=[w, h])
    if kind == "clock_soft_bank":
        t["clock"] = dict(soft_reg_banks=[bank])
    elif kind == "soft_bank":
        t["soft_reg_banks"] = [bank]
    elif kind == "face_bank":
        t["buses"].append(dict(name="o_y", width=2, dir="out"))           # narrow: its point blob does not push strips off
        t["internal_stations"].append(dict(conn="bus:o_y", bits=2, regs_um=[[200.0, 200.0]], face_bit_sites_um=old))
    elif kind == "relay":
        t["relay_sites"] = {f"u{i}/q": xy for i, xy in enumerate(old)}
    elif kind in ("reserved_rect", "channel_keepout"):
        k = "die_clock_tree" if kind == "reserved_rect" else kind
        t["clock"] = dict(reserved_sites_um=[dict(rect_um=[x, y, x + w, y + h], kind=k) for x, y in old])
    elif kind.endswith("_um"):
        t["clock"] = {kind: [[x, y, x + w, y + h] for x, y in old]}
    else:
        t["clock"] = dict(die_islands_um=[[x, y, x + w, y + h] for x, y in old])
    rows, fail = S.do_type("T", t)
    new = [c for e in t["ft_slots"] + t["internal_stations"] for b in e.get("bit_sites_um") or [] for c in b]
    assert not fail and not [(a, b) for a in old for b in new if abs(a[0] - b[0]) < w - 1e-6 and abs(a[1] - b[1]) < h - 1e-6]

def test_channel_keepout_is_used_only_when_there_is_no_other_room():
    """KV pc_v1 clones: the station point sits between a channel keepout and a core, within the hop limit"""
    p = plan()
    t = p["partition_types"]["T"]
    t["clock"] = dict(reserved_sites_um=[dict(rect_um=[0.0, 0.0, 1000.0, 500.0], kind="channel_keepout")])
    rows, fail = S.do_type("T", t)
    assert not fail and all("in_channel_keepout" in r[6] for r in rows if r[3] == "SEAT")

@pytest.mark.parametrize("kind", ["contents_lef", "physical_part", "avoid"])
def test_macros_outside_hard_cores_are_not_seated_on(kind):
    """KV pv_v1: a bank landed on a pad RAM; contents macros with a view were not seen either"""
    w, h = S.CELL
    p = plan()
    free = p["partition_types"]["T"]
    S.do_type("T", free)
    x, y = free["ft_slots"][0]["bit_sites_um"][0][0]                  # where a strip goes if nothing is there
    box = dict(inst="m", lef="m.lef", origin_um=[x, y], outline_um=[20.0, 20.0])
    q = plan()
    t = q["partition_types"]["T"]
    avoid = ()
    if kind == "contents_lef":
        t["contents"] = [box]
    elif kind == "physical_part":
        t["contents"] = [dict(inst="c", physical_parts=[box])]
    else:
        avoid = [[x, y, x + 20.0, y + 20.0]]
    rows, fail = S.do_type("T", t, avoid=avoid)
    new = [c for e in t["ft_slots"] + t["internal_stations"] for b in e.get("bit_sites_um") or [] for c in b]
    assert not fail and not [c for c in new if c[0] < x + 20 and x < c[0] + w and c[1] < y + 20 and y < c[1] + h]

@pytest.mark.parametrize("owner", ["ft_small", "bus_small"])
def test_existing_sites_of_a_skipped_rank_are_not_overlapped(owner):
    """KV n30w8r3: a width-2 ft slot with exact sites was skipped as small, and the next strip was seated on top"""
    w, h = S.CELL

    def hits(t, old):
        new = [q for e in t["ft_slots"] + t["internal_stations"] if e.get("width") != 2 and e.get("conn") != "bus:o_y"
               for b in e["bit_sites_um"] for q in b]
        return [(a, b) for a in old for b in new if abs(a[0] - b[0]) < w - 1e-6 and abs(a[1] - b[1]) < h - 1e-6]

    p = plan()
    free = p["partition_types"]["T"]
    S.do_type("T", free)
    old = [free["ft_slots"][0]["bit_sites_um"][0][i] for i in (0, 500, 1055)]   # where a strip goes if nothing is there
    q = plan()
    t = q["partition_types"]["T"]
    e = dict(regs_um=[[200.0, 0.0], [200.0, 200.0]], bit_sites_um=[copy.deepcopy(old)], bit_site_cell_um=[w, h])
    if owner == "ft_small":
        t["ft_slots"].append(dict(e, name="s", width=2, stations=2, in_face="S", out_face="N"))
    else:
        t["buses"].append(dict(name="o_y", width=2, dir="out"))
        t["internal_stations"].append(dict(e, conn="bus:o_y", bits=2, regs_um=e["regs_um"][1:]))
    rows, fail = S.do_type("T", t)
    assert not fail and not hits(t, old)



def test_depths_writes_one_bank_per_bound_stage():
    ist = dict(conn="bus:o_x", regs_um=[[500.0, 100.0], [500.0, 200.0]], from_um=[500.0, 0.0], to_um=[500.0, 460.0], bits=64)
    t = dict(outline_um=[1000.0, 500.0], buses=[dict(name="o_x", width=64, dir="out")], internal_stations=[ist])
    plain = copy.deepcopy(t)
    S.do_type("T", plain)
    rows, fail = S.do_type("T", t, depths={"o_x": 3})
    e = t["internal_stations"][0]
    assert not fail and e["regs_um"] == ist["regs_um"]
    assert len(e["bit_sites_um"]) == 2 and len(e["bit_sites_deep_um"]) == 3
    # the extra bank sits on the longest hop (200 -> 460) and the planned banks are two of the three
    assert all(b in e["bit_sites_deep_um"] for b in e["bit_sites_um"])
    extra = [b for b in e["bit_sites_deep_um"] if b not in e["bit_sites_um"]][0]
    assert 300 < sum(p[1] for p in extra) / len(extra) < 360
    assert "bit_sites_deep_um" not in plain["internal_stations"][0]


@pytest.mark.parametrize("second_depths", [{"o_x": 3}, None])
def test_deep_banks_are_reserved_on_a_rerun(second_depths):
    ist = dict(conn="bus:o_x", regs_um=[[500.0, 100.0], [500.0, 200.0]], from_um=[500.0, 0.0], to_um=[500.0, 460.0], bits=64)
    t = dict(outline_um=[1000.0, 500.0], buses=[dict(name="o_x", width=64, dir="out")], internal_stations=[ist])
    S.do_type("T", t, depths={"o_x": 3})
    first = copy.deepcopy(t["internal_stations"][0])
    extra = [b for b in first["bit_sites_deep_um"] if b not in first["bit_sites_um"]][0]
    at = [round(sum(p[i] for p in extra) / len(extra), 3) for i in (0, 1)]
    t["buses"].append(dict(name="o_y", width=64, dir="out"))
    t["internal_stations"].append(dict(conn="bus:o_y", regs_um=[at], from_um=[at[0], 0.0], to_um=[at[0], 460.0], bits=64))
    rows, fail = S.do_type("T", t, depths=second_depths)
    assert not fail
    e, other = t["internal_stations"]
    assert e["bit_sites_deep_um"] == first["bit_sites_deep_um"] and e["bit_sites_um"] == first["bit_sites_um"]
    w, h = S.CELL
    hit = [(a, b) for bank in other["bit_sites_um"] for a in bank for d in e["bit_sites_deep_um"] for b in d
           if abs(a[0] - b[0]) < w - 1e-6 and abs(a[1] - b[1]) < h - 1e-6]
    assert not hit


def test_stale_deep_banks_are_removed():
    ist = dict(conn="bus:o_x", regs_um=[[500.0, 100.0], [500.0, 200.0]], from_um=[500.0, 0.0], to_um=[500.0, 460.0], bits=64)
    t = dict(outline_um=[1000.0, 500.0], buses=[dict(name="o_x", width=64, dir="out")], internal_stations=[ist])
    S.do_type("T", t, depths={"o_x": 3})
    e = t["internal_stations"][0]
    e["bit_sites_um"] = [[[x - 100.0, y] for x, y in bank] for bank in e["bit_sites_um"]]      # moved by another tool
    S.do_type("T", t)
    assert "bit_sites_deep_um" not in t["internal_stations"][0]

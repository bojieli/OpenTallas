"""hd_lep0N bank-side seats tied to the macro sites (HEAD-LEP0N 2026-12-22, tools/s81_head/head_lep0n_bankseat_delta.py).

Fixture = the hd_lep0N row of the plan the counted 12-08 kit was generated from, and the die spot list of that kit.
The checks below recompute the rule from the result (they do not read the tool's receipt): a seat named for a bank
lies at that bank, no tap is inside a macro clearance, no seat is on a macro.  The input plan fails the same checks,
so they are not vacuous.
"""
import copy
import gzip
import importlib.util
import json
import os
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
DATA = HERE / "testdata" / "lep0n_bankseat"
sp = importlib.util.spec_from_file_location("head_lep0n_bankseat_delta", HERE / "head_lep0n_bankseat_delta.py")
D = importlib.util.module_from_spec(sp)
sp.loader.exec_module(D)

RAW = json.loads(gzip.open(DATA / "kit_plan_row.json.gz").read())
SPOTS = D.read_spots(DATA / "die_spots_v8.tsv")
T = "hd_lep0N"


def row(plan):
    return plan["partition_types"][T]


def rect(h):
    o, s = h["origin_um"], h["outline_um"]
    return [o[0], o[1], o[0] + s[0], o[1] + s[1]]


def gap(a, b):
    return max(a[0] - b[2], b[0] - a[2], 0.0) + max(a[1] - b[3], b[1] - a[3], 0.0)


def bank_of(prefix):
    """(macro instance, bank index) a seat row is named for, from its own regex; None for a row with no bank"""
    p = prefix.replace("\\", "")
    m = re.match(r"u_core\.u\.u_lep\.u\.g_rx\[(\d)\]\.(?:dq|g_sa\.g_true_sram\.u_rx_mem\.(?:wdata|prevdata))\[", p) or \
        re.match(r"u_core\.u\.u_lep\.u\.g_rxh\.g_l\[(\d)\]\.g_p\[0\]\.u_sp\[/\.\]d_o\[", p)
    tx = re.match(r"u_rg(\d)\.u_txl\.g_tx\[\d\]\.(?:g_safe_write\.u_m\.wdata|g_rp\.odr)\[", p)
    if not (m or tx):
        return None
    bits = [int(x) for x in re.findall(r"(\d+)\]\$", p[(m or tx).end() - 1:].replace("[5(?:", "[").replace("(?:", ""))]
    first = int(re.search(r"\[(5?)\(\?:(\d+)\]", p).expand(r"\1\2"))
    b = first // 128
    if m:
        return "u_core.u.u_lep.u.g_rx[%s].g_sa.g_true_sram.u_rx_mem.g_bank[%d].u_m" % (m.group(1), b), b
    return "u_rg%s.u_txl.g_tx[%s].g_safe_write.u_m.g_bank[%d].u_m" % (tx.group(1), tx.group(1), b), b


def bank_gaps(plan):
    t = row(plan)
    mac = {h["inst"]: rect(h) for h in t["hard_cores"]}
    out = []
    for g in t["clock"]["landing_contract"]["native_stage_groups"]["groups"]:
        k = bank_of(g["prefix"])
        if k:
            out.append((g["tag"], gap(g["rect_um"], mac[k[0]])))
    return out


def taps_covered(plan):
    t = row(plan)
    taps = [(q["name"], float(q["xy"][0]), float(q["xy"][1])) for q in t["clock"]["taps"] if q.get("kind") != "core"]
    return [(n, h["inst"]) for h in t["hard_cores"] for n, x, y in taps
            if rect(h)[0] - 8.64 < x < rect(h)[2] + 8.64 and rect(h)[1] - 8.64 < y < rect(h)[3] + 8.64]


@pytest.fixture(scope="module", params=["A", "B"])
def out(request):
    return request.param, D.apply(RAW, request.param, SPOTS)


def test_input_plan_breaks_the_rule():
    g = bank_gaps(RAW)
    assert len(g) == 20 * 3 + 10 + 10                      # RX dq / wdata / prevdata, TX wdata, TX odr
    assert max(x for _, x in g) > 500 and sum(1 for _, x in g if x > 12.0) > 60


def test_every_bank_row_sits_at_its_bank(out):
    arm, (plan, _) = out
    g = bank_gaps(plan)
    assert len(g) == 20 * 3 + 10 + 10 + (20 if arm == "B" else 0)
    assert max(x for _, x in g) <= 12.0, sorted(g, key=lambda r: -r[1])[:3]


def test_as_built_sites_alone_cover_ten_taps_and_the_result_none(out):
    _, (plan, rec) = out
    hand = copy.deepcopy(RAW)
    for h in row(hand)["hard_cores"]:
        if h["inst"] in D.ASBUILT_SITES:
            h["origin_um"] = list(D.ASBUILT_SITES[h["inst"]])
    assert not taps_covered(RAW) and len({n for n, _ in taps_covered(hand)}) == 10
    assert not taps_covered(plan) and len(rec["tap_sites"]) == 4


def test_macros_and_seats_are_legal(out):
    _, (plan, _) = out
    t = row(plan)
    mac = [rect(h) for h in t["hard_cores"]]
    for i, a in enumerate(mac):
        assert not any(D.hit(a, b, 0.0) for b in mac[i + 1:])
        assert not any(D.hit(a, s, 0.0) for s in SPOTS)     # no macro on a die clock spot
        assert D.inside(a)
    moved = {g["tag"] for g in t["clock"]["landing_contract"]["native_stage_groups"]["groups"]} - \
            {g["tag"] for g in row(RAW)["clock"]["landing_contract"]["native_stage_groups"]["groups"]
             if g in t["clock"]["landing_contract"]["native_stage_groups"]["groups"]}
    assert len(moved) >= 32
    for g in t["clock"]["landing_contract"]["native_stage_groups"]["groups"]:
        if g["tag"] in moved:
            assert not any(D.hit(g["rect_um"], m, 0.0) for m in mac), g["tag"]
            assert D.inside(g["rect_um"])


def test_arm_a_changes_no_parameter_and_nothing_outside_sites_and_seats():
    plan, _ = D.apply(RAW, "A", SPOTS)
    a, b = row(RAW), row(plan)
    assert a["contents"] == b["contents"] and a["outline_um"] == b["outline_um"] 
    assert [x for x in a["clock"]["taps"] if x.get("kind") != "core"] == [x for x in b["clock"]["taps"] if x.get("kind") != "core"]
    assert a["clock"]["landing_contract"].get("pins") == b["clock"]["landing_contract"].get("pins")
    assert a["clock"]["landing_contract"]["native_stage_groups"]["contents"] == b["clock"]["landing_contract"]["native_stage_groups"]["contents"]
    assert [g["prefix"] for g in a["clock"]["landing_contract"]["native_stage_groups"]["groups"]] == \
           [g["prefix"] for g in b["clock"]["landing_contract"]["native_stage_groups"]["groups"]]
    assert [(h["inst"], h["outline_um"], h["orient"]) for h in a["hard_cores"]] == [(h["inst"], h["outline_um"], h["orient"]) for h in b["hard_cores"]]


def test_arm_b_is_rxh_2_everywhere_with_pre_rank_seats():
    plan, rec = D.apply(RAW, "B", SPOTS)
    t = row(plan)
    nsg = t["clock"]["landing_contract"]["native_stage_groups"]
    assert [c["params"]["RXH"] for c in t["contents"] if "RXH" in c["params"]] == [2, 2, 2]
    assert [c["params"]["RXH"] for c in nsg["contents"] if "RXH" in c["params"]] == [2, 2, 2]
    name = r"u_core.u.u_lep.u.g_rxh.g_l\[3\].g_p\[0\].u_sp/d_o\[300\]$_DFF_P_"      # OpenDB name of lane 3 bit 300 (bank 2)
    hits = [g for g in nsg["groups"] if re.fullmatch(g["prefix"], name)]
    assert len(hits) == 1 and hits[0]["tag"] == "stage:rxbank_l3b2"
    last = r"u_core.u.u_lep.u.g_rxh.g_l\[3\].u_st/d_o\[300\]$_DFF_P_"
    assert [g["tag"] for g in nsg["groups"] if re.fullmatch(g["prefix"], last)] == ["stage:rxh_l3"]
    cp = r"u_core.u.u_lep.u.g_rxh.g_cp\[0\].u_cp/d_o\[7\]$_DFF_PN0_"
    assert [g["tag"] for g in nsg["groups"] if re.fullmatch(g["prefix"], cp)] == ["stage:rxh_cp0"]
    assert rec["rxh"] == 2


def test_refuses_another_outline_a_missing_row_and_a_wrong_rxh():
    bad = copy.deepcopy(RAW)
    row(bad)["outline_um"] = [1071.36, 1408.32]
    with pytest.raises(D.Refused):
        D.apply(bad, "A", SPOTS)
    bad = copy.deepcopy(RAW)
    g = row(bad)["clock"]["landing_contract"]["native_stage_groups"]["groups"]
    row(bad)["clock"]["landing_contract"]["native_stage_groups"]["groups"] = [x for x in g if x["tag"] != "stage:txwd_l3b4"]
    with pytest.raises(D.Refused):
        D.apply(bad, "A", SPOTS)
    bad = copy.deepcopy(RAW)
    row(bad)["contents"][0]["params"]["RXH"] = 0
    with pytest.raises(D.Refused):
        D.apply(bad, "B", SPOTS)


def test_no_free_seat_is_a_refusal_not_a_far_seat():
    """a bank walled in by spots-sized blocks: the tool must refuse, never seat the rows far away"""
    fl = D.Floor({"m": [100.0, 100.0, 150.0, 120.0], "wall": [20.0, 20.0, 400.0, 99.0], "wall2": [20.0, 121.0, 400.0, 300.0],
                  "wall3": [20.0, 99.0, 99.0, 121.0], "wall4": [151.0, 99.0, 400.0, 121.0]}, {})
    with pytest.raises(D.Refused):
        fl.beside([100.0, 100.0, 150.0, 120.0], 384, "t")


def test_cli_never_writes_in_place(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(RAW))
    assert D.main([str(p), "--arm", "A", "--spots", str(DATA / "die_spots_v8.tsv"), "--out", str(p)]) == 1
    assert D.main([str(p), "--arm", "A", "--spots", str(DATA / "die_spots_v8.tsv"), "--out", str(tmp_path / "o.json"), "--receipt", str(tmp_path / "r.json")]) == 0
    assert json.loads((tmp_path / "r.json").read_text())["arm"] == "A" and json.loads(p.read_text()) == RAW


def test_no_seat_lies_on_a_macro_and_the_input_has_seven_that_do():
    """12-22: landing_placement.tcl refused stage:wdq_bank0 (84 % under a landing SRAM) at global placement."""
    def on_macro(plan):
        t = row(plan)
        ms = [rect(h) for h in t["hard_cores"]]
        return sorted({g["tag"] for g in t["clock"]["landing_contract"]["native_stage_groups"]["groups"]
                       if any(min(g["rect_um"][2], m[2]) > max(g["rect_um"][0], m[0]) and min(g["rect_um"][3], m[3]) > max(g["rect_um"][1], m[1])
                              for m in ms)})
    assert "stage:wdq_bank0" in on_macro(RAW)
    for arm in "AB":
        p, rec = D.apply(RAW, arm, SPOTS)
        assert on_macro(p) == []
        moved = [s for s in rec["seats"] if s["why"] == "kept seat was on a macro"]
        assert {s["tag"] for s in moved} >= {"stage:wdq_bank0", "stage:wdq_bank1"}
        for s in moved:                      # the same rectangle, moved a short way
            for a, b in ((0, 2), (1, 3)):    # snapped to the site grid: within one grid step of the old size
                assert abs((s["new"][b] - s["new"][a]) - (s["old"][b] - s["old"][a])) <= 0.3, s
            assert s["moved_um"] <= 60.0, s


def test_seat_legal_area_gate_names_the_seat_the_flow_refused_and_passes_the_result(tmp_path, capsys):
    """COORD 12-22: the flow refused stage:wdq_bank0 25 min in (256 cells reserve 138.1 um2 > 40.5 um2 legal); the plan knows."""
    bad = {b["tag"]: b for b in D.seat_gate(row(RAW))}
    w = bad["stage:wdq_bank0"]
    assert w["cells"] == 256 and abs(w["need_um2"] - 138.1) < 0.05 and w["legal_um2"] < w["need_um2"] and abs(w["legal_um2"] - 40.5) < 6.0, w
    for arm in "AB":
        p, _ = D.apply(RAW, arm, SPOTS)
        assert D.seat_gate(row(p)) == []
        # the gate judges the result, not the route to it: put one seat back under its macro
        q = copy.deepcopy(p)
        g = [x for x in row(q)["clock"]["landing_contract"]["native_stage_groups"]["groups"] if x["tag"] == "stage:wdq_bank0"][0]
        g["rect_um"] = [27.2, 298.2, 34.2, 337.6]
        assert [b["tag"] for b in D.seat_gate(row(q))] == ["stage:wdq_bank0"]
    f = tmp_path / "raw.json"
    f.write_text(json.dumps(RAW))
    assert D.main([str(f), "--check"]) == 1 and "SEAT-LEGAL-AREA FAIL stage:wdq_bank0" in capsys.readouterr().out
    f.write_text(json.dumps(D.apply(RAW, "A", SPOTS)[0]))
    assert D.main([str(f), "--check"]) == 0


def test_a_seat_partly_under_a_macro_passes_only_while_its_cells_fit():
    t = copy.deepcopy(row(D.apply(RAW, "A", SPOTS)[0]))
    m = rect([h for h in t["hard_cores"] if h["inst"].endswith("u_land.g_sram.g_t[0].g_128.u_m")][0])
    g = [x for x in t["clock"]["landing_contract"]["native_stage_groups"]["groups"] if x["tag"] == "stage:wdq_bank0"][0]
    need_um2 = 256 * D.RESERVE_UM2
    h = 39.42
    g["rect_um"] = [m[0] - need_um2 / h - 0.5, m[1] + 1.0, m[0] + 5.0, m[1] + 1.0 + h]      # just enough outside the macro
    assert D.seat_gate(t) == []
    g["rect_um"][0] += 1.0                                                                     # 39 um2 less: no longer
    assert [b["tag"] for b in D.seat_gate(t)] == ["stage:wdq_bank0"]


def test_core_tap_pins_are_the_as_built_ones_and_no_other_tap_moves():
    """Interface freeze 12-22: clk_c0 / clk_c1 of the counted database sit at (544.35, 1097.50) / (527.01, 518.18)."""
    old = {x["name"]: x["xy"] for x in row(RAW)["clock"]["taps"]}
    for arm in "AB":
        new = {x["name"]: x["xy"] for x in row(D.apply(RAW, arm, SPOTS)[0])["clock"]["taps"]}
        assert new["u_rg0.u_pair.clk"] == [544.352, 1097.504] and new["u_rg3.u_pair.clk"] == [527.008, 518.176]
        assert {k for k in old if old[k] != new[k]} == {"u_rg0.u_pair.clk", "u_rg3.u_pair.clk"} and set(old) == set(new)
        # each core tap within 60 um of its pair (the plan sites were 450 um away)
        t = row(D.apply(RAW, arm, SPOTS)[0])
        for h in t["hard_cores"]:
            if h["inst"].endswith("u_pair"):
                assert gap(rect(h), new[h["inst"] + ".clk"] * 2) <= 60.0


def test_cli_write_guard_is_by_inode_and_never_overwrites(tmp_path):
    """PR-REVIEW 12-22: --receipt on the plan, a hard link of the plan, --receipt equal to --out, --out on the spot list,
    an existing --out: each one is refused and every input keeps its bytes"""
    p, sp, link, o = tmp_path / "plan.json", tmp_path / "spots.tsv", tmp_path / "link.json", tmp_path / "o.json"
    p.write_text(json.dumps(RAW))
    sp.write_bytes((DATA / "die_spots_v8.tsv").read_bytes())
    os.link(p, link)
    (tmp_path / "sub").mkdir()
    before = (p.read_bytes(), sp.read_bytes())
    base = [str(p), "--arm", "A", "--spots", str(sp)]
    for extra in (["--out", str(o), "--receipt", str(p)], ["--out", str(link)], ["--out", str(o), "--receipt", str(link)],
                  ["--out", str(o), "--receipt", str(o)], ["--out", str(sp)], ["--out", str(o), "--receipt", str(sp)],
                  ["--out", str(tmp_path / "sub" / ".." / "plan.json")]):
        assert D.main(base + extra) == 1, extra
        assert (p.read_bytes(), sp.read_bytes()) == before and not o.exists(), extra
    assert D.main(base + ["--out", str(o), "--receipt", str(tmp_path / "r.json")]) == 0
    first = o.read_bytes()
    assert D.main(base + ["--out", str(o)]) == 1 and o.read_bytes() == first        # an existing --out is never overwritten


def bits_named(prefix):
    """flops a bank row names, counted here from its regex (not with the tool): the bit alternatives ending in $_DFF_P_"""
    return len(re.findall(r"\d+\\+\]\\+\$_DFF_P_", prefix))


def written_seats(plan):
    """{rectangle: rows} of the seats the tool wrote (rows whose rectangle the input plan does not have for that prefix)"""
    old = {g["prefix"]: g["rect_um"] for g in row(RAW)["clock"]["landing_contract"]["native_stage_groups"]["groups"]}
    seats, kept = {}, []
    for g in row(plan)["clock"]["landing_contract"]["native_stage_groups"]["groups"]:
        if old.get(g["prefix"]) == g["rect_um"]:
            kept.append(g)
        else:
            seats.setdefault(tuple(g["rect_um"]), []).append(g)
    return seats, kept


def test_every_bank_seat_holds_all_flops_of_its_rows_at_the_fill_the_tool_promises(out):
    """seat area: rows that share a rectangle share its area; n flops need n x 0.2916 um2 / 0.2 fill.
    Red when area_for is cut, a row is left out of the count, or a seat is shrunk."""
    arm, (plan, _) = out
    seats, _ = written_seats(plan)
    n = 0
    for r, rows in seats.items():
        if not all(bank_of(g["prefix"]) for g in rows):
            continue
        flops = sum(bits_named(g["prefix"]) for g in rows)
        assert flops in (2 * 128, 2 * 41, 3 * 128, 3 * 41, 4 * 128, 4 * 41), (rows[0]["tag"], flops)
        assert (r[2] - r[0]) * (r[3] - r[1]) >= flops * 0.2916 / 0.2 - 1e-6, (rows[0]["tag"], flops)
        n += 1
    assert n == 20 + 10


def test_no_seat_the_tool_wrote_overlaps_another_seat(out):
    """seat overlap: two different rectangles never share area, tool-written against tool-written and against kept seats.
    Red when Floor.free stops looking at the seats already given."""
    _, (plan, _) = out
    seats, kept = written_seats(plan)
    rs = list(seats)
    assert len(rs) >= 30
    for i, a in enumerate(rs):
        for b in rs[i + 1:]:
            assert not D.hit(list(a), list(b), 0.0), (seats[a][0]["tag"], seats[b][0]["tag"])
        for g in kept:
            assert not D.hit(list(a), g["rect_um"], 0.0), (seats[a][0]["tag"], g["tag"])


def test_die_tap_gate_passes_the_die_row_itself_and_names_every_moved_tap(tmp_path, capsys):
    """DIE-TAPS (COORD 12-22: the die is fixed at its plan, the taps follow it): 218 grid taps within 0.5 um + the two
    die points; core taps are not compared (DIE-HEAD 12-22)."""
    die = copy.deepcopy(RAW)
    t = row(die)
    assert D.die_tap_gate(row(RAW), t) == []
    grid = [q for q in t["clock"]["taps"] if q.get("kind") != "core"]
    assert len(grid) == 218
    grid[7]["xy"] = [grid[7]["xy"][0], grid[7]["xy"][1] + 0.4]          # inside the tolerance
    assert D.die_tap_gate(row(RAW), t) == []
    grid[7]["xy"] = [grid[7]["xy"][0], grid[7]["xy"][1] + 0.2]          # 0.6 um: outside
    grid[9]["xy"] = [grid[9]["xy"][0] - 129.6, grid[9]["xy"][1]]
    t["clock"]["start_capture_um"] = [688.32, 760.32]
    [q for q in t["clock"]["taps"] if q.get("kind") == "core"][0]["xy"] = [1.0, 1.0]   # core tap: not compared
    bad = D.die_tap_gate(row(RAW), t)
    assert sorted(b["name"] for b in bad) == sorted([grid[7]["name"], grid[9]["name"], "start_capture_um"])
    p, dp = tmp_path / "p.json", tmp_path / "die.json"
    p.write_text(json.dumps(RAW))
    dp.write_text(json.dumps(die))
    assert D.main([str(p), "--check", "--die-plan", str(dp)]) == 1 and "DIE-TAPS FAIL" in capsys.readouterr().out
    D.main([str(p), "--check", "--die-plan", str(p)])
    assert "DIE-TAPS PASS: 0 difference(s)" in capsys.readouterr().out
    gone = grid.pop()["name"]                                           # a tap the die has not
    t["clock"]["taps"] = [q for q in t["clock"]["taps"] if q["name"] != gone]
    assert any("missing" in b.get("why", "") for b in D.die_tap_gate(row(RAW), t))

"""STREET-LEG: a landed lane through a street = leg block -> street (0 cycles, no ring, own clock region) + ring street -> block."""
import copy
import re

import pytest

import count_align_bind as CAB
from clock_landings import Landings, LandingError, network_lane_cycles

STATIONS = 3
RING_LAT = 2


def pin(name, direction, layer="M8"):
    return dict(name=name, dir=direction, width=1, face="E", window_um=[1, 2], layers=[layer])


def plain():
    """a -> b, count-aligned strap form, no street"""
    p = dict(
        partitions=[dict(name="a", type="A", origin_um=[0, 0]), dict(name="b", type="B", origin_um=[20, 0])],
        partition_types={
            "A": dict(module="a_mod", outline_um=[10, 10], buses=[pin("fclk_out_x", "out"), pin("cland_fstart_out_x", "out"),
                                                                    pin("cland_tstart_out", "out")]),
            "B": dict(module="b_mod", outline_um=[10, 10],
                      buses=[pin("y", "in"), pin("fclk_in_y", "in"), pin("cland_fstart_in_y", "in"), pin("cland_tstart_in", "in"),
                             pin("landing_ready_y", "out"), pin("landing_fault_y", "out")],
                      count_straps=[dict(name="strap_ca_k_y", width=6), dict(name="strap_ca_pad", width=1),
                                    dict(name="strap_ca_efall", width=1)])},
        lanes=[dict(id="L", ports=["P"])],
        ports=[dict(id="P", width=4, kind="data", src=dict(part="a", bus="x"), dst=dict(part="b", bus="y"))],
        clock=dict(landing_network=dict(data_cycles_per_crossing="count_aligned", count_aligned_cycles={"P": RING_LAT}, edges=[
            dict(id="cland_clk__P", kind="clock", src=dict(part="a", bus="fclk_out_x"), dst=dict(part="b", bus="fclk_in_y"))])))
    t = dict(regions=[dict(tag="r0", box_um=[0, 0, 10, 10]), dict(tag="r1", box_um=[20, 0, 30, 10])],
             ports=[dict(port="P", width=4, src="a", dst="b", src_region="r0", dst_region="r1", lane="L", added_cycles=RING_LAT)],
             count_aligned=dict(schema="opentallas.count_align_bind.v2", period_ps=833.0, root="r0", pad=0, root_settle_cycles=40,
                                strap_form=True, ports={"P": dict(K=-2, depth=4, sched_lat=RING_LAT, tree=False)},
                                start_tree="clock", start_ports={"start:r0->r1": dict(src="r0", dst="r1", src_part="a", dst_part="b")},
                                regions={"r0": dict(parent=None, tree_port=None, edge_fall=False, pad=0),
                                         "r1": dict(parent="r0", tree_port="start:r0->r1", edge_fall=False, pad=0)}))
    return p, t


def street():
    """the same lane with a street of three stations between a and b"""
    p, t = plain()
    p["partitions"].append(dict(name="s", type="S", origin_um=[10, 0]))
    p["partition_types"]["S"] = dict(
        module="s_mod", outline_um=[10, 10],
        buses=[pin("fclk_in_ft0_i", "in"), pin("cland_fstart_in_ft0_i", "in"), pin("fclk_out_ft0_o", "out"),
               pin("cland_fstart_out_ft0_o", "out")],
        ft_slots=[dict(name="ft0", width=4, stations=STATIONS, regs_um=[[1, 5], [5, 5], [9, 5]])])
    p["ports"] = [dict(id="P_sr", width=4, kind="data", src=dict(part="a", bus="x"), dst=dict(part="s", bus="ft0_i")),
                  dict(id="P", width=4, kind="data", src=dict(part="s", bus="ft0_o"), dst=dict(part="b", bus="y"))]
    p["lanes"][0]["ports"] = ["P_sr", "P"]
    n = p["clock"]["landing_network"]
    n["count_aligned_cycles"] = {"P": RING_LAT, "P_sr": 0}
    n["edges"] = [dict(id="cland_clk__P_sr", kind="clock", src=dict(part="a", bus="fclk_out_x"), dst=dict(part="s", bus="fclk_in_ft0_i")),
                  dict(id="cland_clk__P", kind="clock", src=dict(part="s", bus="fclk_out_ft0_o"), dst=dict(part="b", bus="fclk_in_y"))]
    t["regions"].append(dict(tag="rs", box_um=[10, 0, 20, 10]))
    t["ports"][0].update(src="s", src_region="rs")
    t["ports"].append(dict(port="P_sr", width=4, src="a", dst="s", src_region="r0", dst_region="rs", lane="L", added_cycles=0,
                           form="street_leg"))
    t["count_aligned"]["ports"]["P_sr"] = dict(form="street_leg", sched_lat=0, ring="P", start_stages=STATIONS)
    return p, t


A = ("module a_mod (\n input wire clk,\n output wire [4:0] x\n);\n wire rr_parent, rst_n_t0;\n"
     " ot_dp_rrelay u_rrl_0 (.clk(clk), .d(rr_parent), .q(rst_n_t0));\n assign x = 0;\nendmodule\n")
B = ("module b_mod (\n input wire clk,\n input wire [4:0] y // whole bundle\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
     " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n wire [4:0] y_q;\n assign y_q = y;\nendmodule\n")
S = ("module s_mod (\n input wire clk,\n input wire [4:0] ft0_i,\n output wire [4:0] ft0_o\n);\n wire rr_parent, rst_n_t0;\n"
     " ot_dp_rrelay u_rrl_0 (.clk(clk), .d(rr_parent), .q(rst_n_t0));\n reg [4:0] ft0_0, ft0_1, ft0_2;\n"
     " always @(posedge clk) begin ft0_0 <= ft0_i; ft0_1 <= ft0_0; ft0_2 <= ft0_1; end\n assign ft0_o = ft0_2;\nendmodule\n")
BODY = dict(A=A, B=B, S=S)


def bound(p, t):
    c = Landings(p, t)
    types = [q["type"] for q in p["partitions"]]
    rtl = {tn: c.type_rtl(tn, BODY[tn]) for tn in types}
    top = "module die_bound_top (rst_n, clk_core);\n input wire rst_n;\n input wire clk_core;\n" + "".join(
        f"    {q['type'].lower()}_mod {q['name']} (\n        .clk(clk_core)\n    );\n" for q in p["partitions"]) + "endmodule\n"
    return c, rtl, c.top_rtl(top)


def strap_k(top):
    n, v = re.search(r"\.strap_ca_k_y\((\d+)'b([01]+)\)", top).groups()
    v = int(v, 2)
    return v - (1 << int(n)) if v >> (int(n) - 1) else v


def netlist_lane_cycles(rtl, top):
    """landing cycles of the lane from the bound netlist: ring K (strap) with the start relays the netlist holds, + 1 read register,
    + origin b - origin a (2 for this start tree: K + 1 + 3 = 2)"""
    relays = len(re.findall(r"ot_dp_landing_relay u_cland_leg_", rtl.get("S", "")))
    rings = sum(len(re.findall(r"\bot_dp_clk_landing\w* #", x)) for x in rtl.values())
    assert rings == 1
    return strap_k(top) - relays + 1 + 3


def test_leg_has_no_ring_and_the_street_passes_clock_and_start():
    p, t = street()
    c, rtl, top = bound(p, t)
    s = rtl["S"]
    assert "ot_dp_clk_landing" not in s and "ot_dp_landing_origin" not in s and "ot_dp_landing_root" not in s
    assert "assign fclk_out_ft0_o = clk;" in s and "ft0_0 <= ft0_i" in s          # data captured on the street's own clock
    assert len(re.findall(r"ot_dp_landing_relay u_cland_leg_ft0_\d+ \(\.clk\(clk\), \.rst_raw_n\(rst_n_t0\)", s)) == STATIONS
    assert "assign cland_leg_ft0[0] = cland_fstart_in_ft0_i;" in s and "assign cland_fstart_out_ft0_o = cland_leg_ft0[3];" in s
    assert ".fclk_in_ft0_i(clock_landing_fwd_a__x)" in top and ".cland_fstart_in_ft0_i(clock_landing_start_a__x)" in top
    assert ".fclk_in_y(clock_landing_fwd_s__ft0_o)" in top and ".cland_fstart_in_y(clock_landing_start_s__ft0_o)" in top
    m = c.manifest()
    assert m["implemented"] and m["crossings"] == 1 and m["lane_added_cycles"] == {"L": RING_LAT}
    assert [v["leg"] for v in m["street_legs"]["legs"]] == ["P_sr"] and len(m["street_legs"]["relays"]["S"]) == STATIONS
    assert c.land_slots("S")["buses"] == {"cland_fstart_in_ft0_i": {"form": "origin_start", "origin": "u_cland_leg_ft0_0"}}


def test_end_blocks_do_not_change():
    """the sender and the receiver are the same netlist with and without the street; only the K strap on the die moves"""
    _, r0, top0 = bound(*plain())
    _, r1, top1 = bound(*street())
    assert r0["A"] == r1["A"] and r0["B"] == r1["B"]
    assert strap_k(top1) - strap_k(top0) == STATIONS


def test_lane_cycles_of_the_netlist_equal_the_plan():
    for make in (plain, street):
        p, t = make()
        _, rtl, top = bound(p, t)
        assert netlist_lane_cycles(rtl, top) == RING_LAT == network_lane_cycles(p)["L"]


def test_street_joins_no_clock_region_and_no_count_region():
    p, t = street()
    c = Landings(p, t)
    assert (c.region["a"], c.region["s"], c.region["b"]) == ("r0", "rs", "r1")
    q, u = plain()
    assert len(t["count_aligned"]["regions"]) == len(u["count_aligned"]["regions"]) == 2
    assert set(c.ca_part_role) == {"a", "b"} and set(c.strap["instances"]) == {"a", "b"}


def test_die_without_legs_is_not_checked():
    p, t = plain()
    p["clock"]["landing_network"]["count_aligned_cycles"] = {}      # earlier dies: a difference is the plan gate's matter
    assert CAB.street_legs(t["count_aligned"], p, t["ports"]) == {}
    c = Landings(p, t)
    assert not c.leg_rows and "street_legs" not in c.manifest()


def long_street(k=36, stations=41, start=None):
    """the street with `stations` data stations and, opt-in, only `start` start relays; k = the ring's own K without the street"""
    p, t = street()
    f = p["partition_types"]["S"]["ft_slots"][0]
    f.update(stations=stations, regs_um=[[round(1 + 8 * i / (stations - 1), 3), 5] for i in range(stations)])
    if start is not None:
        f["start_stations"] = start
    t["count_aligned"]["ports"]["P_sr"]["start_stages"] = stations if start is None else start
    t["count_aligned"]["ports"]["P"]["K"] = k
    return p, t


def test_start_stations_moves_start_and_strap_only():
    """START-STATIONS: n relays and K + n, at places of the data stations (first and last included)"""
    p, t = long_street(start=8)
    c, rtl, top = bound(p, t)
    s, sites = rtl["S"], p["partition_types"]["S"]["ft_slots"][0]["regs_um"]
    assert len(re.findall(r"ot_dp_landing_relay u_cland_leg_ft0_", s)) == 8 and "assign cland_fstart_out_ft0_o = cland_leg_ft0[8];" in s
    assert (strap_k(top) - 36 - 8) % 64 == 0
    xy = [r["xy_um"] for r in c.leg_sites["S"]]
    assert len(xy) == 8 and all(q in sites for q in xy) and xy == sorted(xy) and (xy[0], xy[-1]) == (sites[0], sites[-1])


def test_start_stations_equal_to_stations_changes_nothing():
    (_, r0, t0), (_, r1, t1) = bound(*long_street()), bound(*long_street(start=41))
    assert r0 == r1 and t0 == t1


@pytest.mark.parametrize("start, table, text", [
    (0, 0, "must be 1..41"), (42, 42, "must be 1..41"), (8, 41, "start_stages 41 != 8 start_stations"), (None, 8, r"start_stages 8 != 41 station\(s\)")])
def test_wrong_start_stations_stop(start, table, text):
    p, t = long_street(start=start)
    t["count_aligned"]["ports"]["P_sr"]["start_stages"] = table
    with pytest.raises((LandingError, CAB.BindError), match=text):
        Landings(p, t)


def test_ring_k_limit_is_the_timeout_of_the_rtl():
    """read from the RTL text, so a changed ARM or TIMEOUT default turns this red"""
    from pathlib import Path
    src = (Path(CAB.__file__).resolve().parents[2] / "rtl/common/ot_dp_clk_landing_ca.sv").read_text()
    cas = src.split("module ot_dp_clk_landing_cas #(")[1].split("endmodule")[0]
    arm = re.search(r"parameter integer ARM\s*=\s*([^,]+),", cas)[1].replace("DEPTH", "D")
    tmo = re.search(r"parameter integer TIMEOUT\s*=\s*([^\n]+?),\n", cas)[1].replace("$clog2(DEPTH)", "L").replace("DEPTH", "D")
    for d, want in ((4, 77), (8, 149)):
        env = dict(D=d, L=d.bit_length() - 1)
        env["ARM"] = eval(arm, {}, env)
        assert eval(tmo, {}, env) - env["ARM"] - 2 == want == CAB.ring_k_limit(d)


def test_ring_above_the_ready_timeout_stops_the_bind():
    """RING-K-LIMIT: 36 + 41 = 77 binds, 37 + 41 = 78 stops (not taken modulo 64); with 8 start stations up to 69 bind"""
    Landings(*long_street(36))
    with pytest.raises((LandingError, CAB.BindError), match=r"P -> b.y: K 78 > 77 \(depth 4\)"):
        Landings(*long_street(37))
    Landings(*long_street(69, start=8))
    with pytest.raises((LandingError, CAB.BindError), match="K 78 > 77"):
        Landings(*long_street(70, start=8))


def leg(t):
    return t["count_aligned"]["ports"]["P_sr"]


def row(t):
    return next(r for r in t["ports"] if r["port"] == "P_sr")


BAD = {
    "cycle in the entry": (lambda p, t: leg(t).update(sched_lat=1), "sched_lat 1, must be 0"),
    "cycle in the row": (lambda p, t: row(t).update(added_cycles=1), "added_cycles 1, must be 0"),
    "cycle in the plan": (lambda p, t: p["clock"]["landing_network"]["count_aligned_cycles"].update(P_sr=1), "plan prices it with 1"),
    "ring fields": (lambda p, t: leg(t).update(K=0, depth=4), "ring fields"),
    "entry missing": (lambda p, t: t["count_aligned"]["ports"].pop("P_sr"), "without a row in count_aligned.ports"),
    "row missing": (lambda p, t: t["ports"].remove(row(t)), r"without a row in ports\[\]"),
    "both missing": (lambda p, t: (t["count_aligned"]["ports"].pop("P_sr"), t["ports"].remove(row(t))), "without a row"),
    "plan entry missing": (lambda p, t: p["clock"]["landing_network"]["count_aligned_cycles"].pop("P_sr"), "without a plan"),
    "not marked": (lambda p, t: (leg(t).pop("form"), row(t).pop("form")), "not marked"),
    "no ring behind": (lambda p, t: (t["count_aligned"]["ports"].pop("P"), t["ports"].pop(0),
                                     p["clock"]["landing_network"]["count_aligned_cycles"].pop("P")), "exactly one landed ring"),
    "wrong ring named": (lambda p, t: leg(t).update(ring="Q"), "names ring"),
    "start count": (lambda p, t: leg(t).update(start_stages=STATIONS - 1), "start_stages 2 != 3"),
    "street as origin": (lambda p, t: t["count_aligned"].update(parts=dict(s=dict(region="rs", role="origin"))), "no count origin"),
}


@pytest.mark.parametrize("case", sorted(BAD))
def test_wrong_rows_stop(case):
    change, text = BAD[case]
    p, t = street()
    Landings(copy.deepcopy(p), copy.deepcopy(t))
    change(p, t)
    with pytest.raises((LandingError, CAB.BindError), match=text):
        Landings(p, t)


def tapped(port="clk_t3", optin=True):
    """the street of street() at real size, its forwarded clock leaves on another planned tap than clk"""
    p, t = street()
    p["die"] = dict(name="tapdie", outline_um=[1610, 800], reach_um=405)
    p["partition_types"]["S"]["outline_um"] = [800, 800]
    p["partitions"][1]["origin_um"] = [820, 0]
    for r in t["regions"]:
        r["box_um"] = dict(rs=[10, 0, 810, 800], r1=[820, 0, 830, 10]).get(r["tag"], r["box_um"])
    p["partition_types"]["S"]["clock"] = dict(landing_contract=dict(forwarded_clock_only_inputs=optin, pins=[
        dict(name="fclk_out_ft0_o", dir="out", kind="clock", layer="M8", xy_um=[799, 1.5], source_clock_port=port)]))
    return p, t


def test_forwarded_clock_leaves_on_a_planned_tap_the_leaf_does_not_have():
    """T28 trial bind 12-25: 'forwarded clock source clk_t5 of ft0_o is not an input of the street' on a street whose plan has the tap"""
    c, rtl, top = bound(*tapped())
    s = rtl["S"]
    assert s.count("input wire clk_t3") == 1 and "assign fclk_out_ft0_o = clk_t3;" in s
    assert "ot_dp_landing_relay u_cland_leg_ft0_0 (.clk(clk)," in s          # data and start relays stay on the street's clock
    assert re.search(r"s_mod s \([^;]*\.clk_t3\(clk_region_\w+\)", top)
    assert c.manifest()["forwarded_clock_only_inputs"] == {"S": ["clk_t3"]}


def test_forwarded_clock_port_already_there_is_not_doubled(monkeypatch):
    monkeypatch.setitem(BODY, "S", S.replace(" input wire clk,", " input wire clk,\n input wire clk_t3,"))
    c, rtl, _ = bound(*tapped())
    assert rtl["S"].count("input wire clk_t3") == 1 and c.forwarded_clock_only_inputs == {}


@pytest.mark.parametrize("arg, text", [(dict(port="clk_t99"), "not a planned physical tap"), (dict(optin=False), "not an input port")])
def test_forwarded_clock_from_an_unknown_or_undeclared_tap_stops(arg, text):
    p, t = tapped(**arg)
    with pytest.raises(LandingError, match=text):
        Landings(p, t).type_rtl("S", S)

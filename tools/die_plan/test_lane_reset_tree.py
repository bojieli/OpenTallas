"""KV-RESET 12-06: reset.lane_trees (reset_port_relays.apply_lane_trees) and its planner lane_reset_tree.py.
Static proof of fan-out / depth / hop on the planned rows, fail-closed apply, and an iverilog same-edge bench with mutants."""
import copy
import random
import re
import shutil
import subprocess

import pytest

import lane_reset_tree as L
import reset_port_relays as R

NET = "i_host_hbm_rst_n_q[0]"
SRC = (1046.0, 1307.0)


def make_rtl(n=10, extra=""):
    lines = ["module part (input wire clk, input wire d, output wire [%d:0] o);" % (n - 1),
             "    wire [0:0] i_host_hbm_rst_n_q;",
             "    wire kept_o;",
             "    ot_dp_st #(.W(1)) u_bin_i_host_hbm_rst_n (.clk(clk), .rst_n(1'b1), .d(d), .ea(1'b1), .q(i_host_hbm_rst_n_q), .eq());"]
    for k in range(n):
        lines.append(f"    cons u_c{k} (.clk(clk), .hbm_rst_n({NET}), .q(o[{k}]));")
    lines.append(f"    cons u_keep (.clk(clk), .hbm_rst_n({NET}), .q(kept_o));")
    lines.append(extra + "endmodule")
    return "\n".join(lines) + "\n"


def positions(n=10, seed=1):
    random.seed(seed)
    return {f"u_c{k}": (random.uniform(100, 1100), random.uniform(500, 1300)) for k in range(n)}


def planned(n=10, seed=1, hop=250.0, fan=4):
    pos = positions(n, seed)
    cons = [(f"u_c{k}", "hbm_rst_n", pos[f"u_c{k}"]) for k in range(n)]
    rows, sites, rep = L.build("hb", SRC, cons, hop, fan)
    return pos, rows, sites, rep


def test_planner_static_proof():
    for seed in range(8):
        pos, rows, sites, _ = planned(10, seed)
        v = L.verify("hb", rows, sites, SRC, pos)
        assert v["errors"] == [], v
        assert v["max_hop_um"] <= 251 and v["max_fanout"] <= 8 and v["sinks"] == 10
        assert v["depth"] >= 2


def test_every_sink_same_depth_even_when_one_is_near_the_source():
    pos = positions(10, 3)
    pos["u_c0"] = (SRC[0] - 20, SRC[1] - 10)            # one consumer next to the source, the rest ~1 mm away
    cons = [(f"u_c{k}", "hbm_rst_n", pos[f"u_c{k}"]) for k in range(10)]
    rows, sites, _ = L.build("hb", SRC, cons)
    v = L.verify("hb", rows, sites, SRC, pos)
    assert v["errors"] == [] and v["depth"] >= 4


def test_verify_catches_mutants():
    pos, rows, sites, _ = planned()
    # a: a long edge (a pad removed -> its child now hangs 2 hops from its parent)
    pads = [r for r in rows if r["id"].startswith("p")]
    assert pads
    m = copy.deepcopy(rows)
    victim = next(r for r in m if r["id"] == pads[0]["id"])
    child = next(r for r in m if r["parent"] == victim["id"])
    child["parent"] = victim["parent"]
    m = [r for r in m if r["id"] != victim["id"]]
    assert any("hop" in e or "unequal" in e for e in L.verify("hb", m, sites, SRC, pos)["errors"])
    # b: one sink moved one level up (unequal depth)
    m = copy.deepcopy(rows)
    leaf = next(r for r in m if r["sinks"])
    par = next(r for r in m if r["id"] == leaf["parent"])
    par["sinks"] = par["sinks"] + [leaf["sinks"].pop()]
    assert any("unequal" in e or "fan-out" in e or "child relays" in e for e in L.verify("hb", m, sites, SRC, pos)["errors"])
    # c: relay site far from its sink
    s2 = dict(sites)
    lid = next(r["id"] for r in rows if r["sinks"])
    s2[lid] = (sites[lid][0] + 600, sites[lid][1])
    assert L.verify("hb", rows, s2, SRC, pos)["errors"]
    # d: a fan-out of 6 children
    m = copy.deepcopy(rows)
    top = m[0]
    extra = []
    for k in range(6):
        extra.append(dict(id=f"x{k}", parent=top["id"], sinks=[]))
    assert L.verify("hb", m + extra, {**sites, **{e["id"]: sites[top["id"]] for e in extra}}, SRC, pos)["errors"]


def row_of(rows, name="hb"):
    return dict(name=name, net=NET, nodes=rows)


def test_apply_moves_only_named_ports_and_declares_before_use():
    pos, rows, sites, _ = planned()
    txt = make_rtl()
    out, rec = R.apply_lane_trees(txt, [row_of(rows)])
    assert out.index("u_lrt_hb_") > out.index("wire [0:0] i_host_hbm_rst_n_q;")
    assert out.index("u_lrt_hb_") < out.index("cons u_c0")
    assert f"u_keep (.clk(clk), .hbm_rst_n({NET})" in out           # not named: stays on the lane net
    for k in range(10):
        assert not re.search(rf"u_c{k} \(.*\.hbm_rst_n\({re.escape(NET)}\)", out)
    assert rec[0]["moved"] == 10 and rec[0]["cycles_added"] == rec[0]["depth"] >= 2
    assert R.apply_lane_trees(txt, [])[0] == txt


@pytest.mark.parametrize("mut,msg", [
    (lambda rows: rows[1].update(parent="nope"), "not an earlier node"),
    (lambda rows: rows[0].update(id=rows[1]["id"]), "duplicate node id"),
    (lambda rows: next(r for r in rows if r["sinks"])["sinks"].append(["u_nope", "hbm_rst_n"]), "not an emitted instance"),
    (lambda rows: next(r for r in rows if r["sinks"])["sinks"].append(["u_keep", "bad_port"]), "not the lane net"),
    (lambda rows: rows.append(dict(id="zz", parent=None, sinks=[["u_keep", "hbm_rst_n"]])), "unequal leaf depths"),
    (lambda rows: next(r for r in rows if r["sinks"])["sinks"].append(next(r for r in rows if r["sinks"])["sinks"][0]), "duplicate sink"),
])
def test_apply_fails_closed(mut, msg):
    _, rows, _, _ = planned()
    rows = copy.deepcopy(rows)
    mut(rows)
    with pytest.raises(R.PortRelayError, match=msg):
        R.apply_lane_trees(make_rtl(), [row_of(rows)])


def test_apply_rejects_fanout_and_clash_and_missing_decl():
    _, rows, _, _ = planned()
    r2 = copy.deepcopy(rows)
    leaf = next(r for r in r2 if r["sinks"])
    leaf["sinks"] = leaf["sinks"] * 1
    big = dict(id="b", parent=None, sinks=[[f"u_c{k}", "hbm_rst_n"] for k in range(10)])
    with pytest.raises(R.PortRelayError, match="fan-out"):
        R.apply_lane_trees(make_rtl(), [row_of([big])])
    with pytest.raises(R.PortRelayError, match="already exists"):
        R.apply_lane_trees(make_rtl(extra="wire lrt_hb_%s;\n" % rows[0]["id"]), [row_of(rows)])
    with pytest.raises(R.PortRelayError, match="declared exactly once"):
        R.apply_lane_trees(make_rtl().replace("wire [0:0] i_host_hbm_rst_n_q;", ""), [row_of(rows)])


def test_plan_lane_writes_rows_sites_and_report():
    pos = positions()
    plan = dict(partition_types=dict(T=dict(reset={}, relay_sites={})))
    t = plan["partition_types"]["T"]
    rep = L.plan_lane("T", t, make_rtl(), dict(name="hb", net=NET, ports=["hbm_rst_n"], src_xy=list(SRC), keep=["u_keep"]), pos)
    assert rep["consumers"] == 10 and rep["kept_on_net"] == [["u_keep", "hbm_rst_n"]]
    assert t["reset"]["lane_trees"][0]["name"] == "hb"
    assert len([k for k in t["relay_sites"] if k.startswith("u_lrt_hb_")]) == rep["flops"]
    assert rep["proof"]["errors"] == [] and rep["added_reset_cycles"] == rep["proof"]["depth"]
    # fail closed on a consumer without position
    pos2 = dict(pos); pos2.pop("u_c3")
    with pytest.raises(L.LaneTreeError, match="without a position"):
        L.plan_lane("T", copy.deepcopy(t) | {"reset": {}}, make_rtl(), dict(name="h2", net=NET, ports=["hbm_rst_n"], src_xy=list(SRC), keep=["u_keep"]), pos2)


def test_schema_knows_lane_trees():
    import schema
    assert "lane_trees" in schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reset"]["properties"]


SIM = shutil.which("iverilog")


@pytest.mark.skipif(SIM is None, reason="iverilog not installed")
def test_same_edge_bench(tmp_path):
    """every moved consumer's async reset releases exactly D clocks after the lane net, all on the same edge; the kept one at 0"""
    pos, rows, sites, _ = planned()
    out, rec = R.apply_lane_trees(make_rtl(), [row_of(rows)])
    D = rec[0]["depth"]
    cells = ("module ot_dp_st #(parameter W=1)(input clk,input rst_n,input [W-1:0] d,input ea,output [W-1:0] q,output eq);"
             " reg [W-1:0] r; always @(posedge clk) r<=d; assign q=r; assign eq=1'b0; endmodule\n"
             "module ot_dp_rrelay(input clk,input d,output reg q); always @(posedge clk) q<=d; endmodule\n"
             "module cons(input clk,input hbm_rst_n,output q); reg r; always @(posedge clk or negedge hbm_rst_n)"
             " if(!hbm_rst_n) r<=0; else r<=1; assign q=r; endmodule\n")
    # the lane source is the u_bin register fed by d: d low asserts, d high releases; each consumer's reset-pin RISE time is measured
    tb = ["module tb; reg clk=0,d=0; wire [9:0] o; part p(.clk(clk),.d(d),.o(o)); always #5 clk=~clk;",
          "time ts=0; time tk=0; time t[0:9]; integer k; integer ev=0;",
          "always @(posedge p.i_host_hbm_rst_n_q[0]) ts=$time;",
          "always @(posedge p.u_keep.hbm_rst_n) tk=$time;"]
    for k in range(10):
        tb.append(f"always @(posedge p.u_c{k}.hbm_rst_n) t[{k}]=$time;")
    tb.append("initial begin for(k=0;k<10;k=k+1) t[k]=0; #25 d=1; #800 begin "
              "for(k=0;k<10;k=k+1) $display(\"REL %0d %0d\", k, (t[k]-ts)/10); $display(\"KEPT %0d\", (tk-ts)/10); $finish; end end endmodule")
    tb = "\n".join(tb) + "\n"
    (tmp_path / "t.v").write_text(cells + out + tb)
    r = subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "t.vvp"), str(tmp_path / "t.v")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    r = subprocess.run(["vvp", str(tmp_path / "t.vvp")], capture_output=True, text=True)
    rels = [int(x) for x in re.findall(r"REL \d+ (-?\d+)", r.stdout)]
    kept = int(re.search(r"KEPT (-?\d+)", r.stdout)[1])
    assert len(rels) == 10 and len(set(rels)) == 1, r.stdout          # all consumers on the SAME edge
    assert kept == 0 and rels[0] == D, (rels, kept, D, r.stdout)       # D clocks after the lane net; the unmoved consumer at 0


MUTANTS = {
    "no_equal_depth": ('if len(leaf_depths) != 1:', 'if False:'),
    "no_port_check": ('if pn != net:\n                    raise PortRelayError(f"{name}: sink {s[0]}.{s[1]} is {pn!r}, not the lane net {net!r}")', 'pass'),
    "no_fanout_cap": ('> LANE_MAX_FANOUT:', '> 10**9:'),
    "no_dup_sink": ('if tuple(s) in seen:', 'if False:'),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_apply_mutants_are_caught(tmp_path, name):
    """each safety check of apply_lane_trees is load-bearing: the mutant module must let one of the bad inputs through"""
    import importlib.util
    a, b = MUTANTS[name]
    src = (R.__file__ and open(R.__file__).read())
    assert src.count(a) == 1, name
    f = tmp_path / "reset_port_relays_mut.py"
    f.write_text(src.replace(a, b))
    spec = importlib.util.spec_from_file_location("reset_port_relays_mut", f)
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    _, rows, _, _ = planned()
    bad = []
    r = copy.deepcopy(rows); r.append(dict(id="zz", parent=None, sinks=[["u_keep", "hbm_rst_n"]])); bad.append(r)              # unequal depth
    r = copy.deepcopy(rows); next(x for x in r if x["sinks"])["sinks"].append(["u_keep", "q"]); bad.append(r)                      # port is not the net
    r = [dict(id="b", parent=None, sinks=[[f"u_c{k}", "hbm_rst_n"] for k in range(10)])]; bad.append(r)                            # fan-out 10
    r = copy.deepcopy(rows); lf = next(x for x in r if x["sinks"]); lf["sinks"].append(lf["sinks"][0]); bad.append(r)             # duplicate sink
    survived = 0
    for r in bad:
        try:
            M.apply_lane_trees(make_rtl(), [dict(name="hb", net=NET, nodes=r)])
            survived += 1
        except M.PortRelayError:
            pass
    assert survived >= 1, f"mutant {name} survived"

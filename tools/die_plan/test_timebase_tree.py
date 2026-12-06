"""KV-RESET 12-06: timebase_trees (timebase_tree.py): apply / prove / plan / dry gate, iverilog all-taps-equal bench, mutants."""
import copy
import random
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import lane_reset_tree as L
import timebase_tree as T

HERE = Path(__file__).resolve().parent
CELLS = HERE.parent.parent / "rtl" / "lib" / "ot_li_timebase.sv"
SRC = (600.0, 700.0)


def make_rtl(n=4, tie=False):
    lines = ["module part (input wire clk, input wire hclk, input wire hrst_n, input wire [7:0] li_tb_i, output wire [%d:0] o);" % (n - 1)]
    for k in range(n):
        pin = ", .li_tb(7'b0)" if tie else ""
        lines.append(f"    pcc u_kvpc{k} (.ck(clk), .hck(hclk), .q(o[{k}]){pin});")
    lines.append("endmodule")
    return "\n".join(lines) + "\n"


def positions(n=4, seed=1):
    random.seed(seed)
    return {f"u_kvpc{k}": (random.uniform(50, 1200), random.uniform(100, 1300)) for k in range(n)}


def planned(n=4, seed=1, src="root"):
    pos = positions(n, seed)
    t = dict(reset={}, relay_sites={})
    spec = dict(name="tb", bus="li_tb", clk="hclk", P=144, W=8, taps=[[f"u_kvpc{k}", "li_tb"] for k in range(n)], src_xy=list(SRC),
                src={"root": {"clk": "hclk", "rst_n": "hrst_n"}} if src == "root" else {"port": "li_tb_i"})
    rep = T.plan_timebase("T", t, make_rtl(n), spec, pos)
    return t, rep, pos


def test_plan_writes_rows_sites_and_seat():
    t, rep, pos = planned()
    row = t["timebase_trees"][0]
    assert row["bus"] == "li_tb" and row["clk"] == "hclk" and rep["cls"] == "timebase"
    assert rep["max_hop_um"] <= 251 and rep["max_fanout"] <= 4
    keys = set(t["relay_sites"])
    assert "u_ltb_tb_root.q" in keys and len([k for k in keys if k.startswith("u_ltb_tb_")]) == rep["relays"] + 1


def test_apply_adds_pin_root_relays_and_proves():
    t, _, _ = planned()
    rows = t["timebase_trees"]
    out, rec = T.apply(make_rtl(), rows)
    assert out.count("ot_li_tb_root") == 1 and out.count("ot_li_tb_relay") == len(rows[0]["nodes"])
    assert len(re.findall(r"\.li_tb\(ltb_tb_\w+\)", out)) == 4
    assert out.index("u_ltb_tb_root") < out.index("pcc u_kvpc0")           # declared before use
    pr = T.prove(out, rows)
    assert pr["ok"] and pr["taps"] == 4 and all(v >= 1 for v in pr["stages"].values()), pr
    assert rec[0]["cls"] == "timebase" and "u_ltb_tb_root" not in rec[0]["relays"]
    assert T.apply(make_rtl(), [])[0] == make_rtl()


def test_tie_off_pin_is_replaced_and_port_source_works():
    t, _, _ = planned(src="port")
    out, _ = T.apply(make_rtl(tie=True), t["timebase_trees"])
    assert "7'b0" not in out and "ot_li_tb_root" not in out and ".d(li_tb_i)" in out
    assert T.prove(out, t["timebase_trees"])["ok"]


def test_depths_need_not_be_equal():
    # hand tree: tap A one relay deep, tap B three relays deep: legal for a timebase (illegal for a lane tree)
    rows = [dict(name="tb", bus="li_tb", clk="hclk", P=144, W=8, src={"root": {"clk": "hclk", "rst_n": "hrst_n"}}, nodes=[
        dict(id="a", parent=None, sinks=[["u_kvpc0", "li_tb"]]) | {},
    ])]
    rows[0]["nodes"] = [dict(id="a", parent=None, sinks=[["u_kvpc0", "li_tb"]]), dict(id="b", parent="a", sinks=[]),
                        dict(id="c", parent="b", sinks=[]), dict(id="d", parent="c", sinks=[["u_kvpc1", "li_tb"]])]
    out, rec = T.apply(make_rtl(2), rows)
    pr = T.prove(out, rows)
    assert pr["ok"] and sorted(pr["stages"].values()) == [1, 4] and rec[0]["depth_max"] == 4


@pytest.mark.parametrize("mut,msg", [
    (lambda r: r.update(src={"root": {"clk": "hclk", "rst_n": "nope"}}), "reset net nope"),
    (lambda r: r.update(clk="nope_clk"), "does not occur"),
    (lambda r: r.update(src={"port": "missing_port"}), "not a declared input"),
    (lambda r: r["nodes"][0]["sinks"].append(["u_nope", "li_tb"]), "not an emitted instance"),
    (lambda r: (lambda n: n["sinks"].append(n["sinks"][0]))(next(x for x in r["nodes"] if x["sinks"])), "duplicate sink"),
    (lambda r: r["nodes"][0].update(parent="zz"), "not an earlier node"),
    (lambda r: r.update(P=1), "bad P/W"),
])
def test_apply_fails_closed(mut, msg):
    t, _, _ = planned(2)
    rows = copy.deepcopy(t["timebase_trees"])
    mut(rows[0])
    with pytest.raises(T.TimebaseError, match=msg):
        T.apply(make_rtl(2), rows)


def test_one_root_per_module_and_pin_must_be_absent_or_tie():
    t, _, _ = planned(2)
    rows = t["timebase_trees"]
    with pytest.raises(T.TimebaseError, match="one root"):
        T.apply(make_rtl(2).replace("endmodule", "    ot_li_tb_root u_other (.clk(hclk), .rst_n(hrst_n), .q());\nendmodule"), rows)
    with pytest.raises(T.TimebaseError, match="not absent / a tie-off"):
        T.apply(make_rtl(2).replace(".q(o[0])", ".q(o[0]), .li_tb(some_other_net)"), rows)


def test_prove_catches_a_plain_stage_and_wrong_clock():
    t, _, _ = planned()
    rows = t["timebase_trees"]
    out, _ = T.apply(make_rtl(), rows)
    victim = re.search(r"ot_li_tb_relay #\(\.P\(144\), \.W\(8\)\) (u_ltb_tb_\w+)", out)[1]
    bad = out.replace(f"ot_li_tb_relay #(.P(144), .W(8)) {victim}", f"ot_dp_rrelay {victim}")          # a plain flop stage
    pr = T.prove(bad, rows)
    assert not pr["ok"] and any("ot_dp_rrelay" in e for e in pr["errors"])
    bad2 = out.replace(f"{victim} (.clk(hclk)", f"{victim} (.clk(clk)")
    pr2 = T.prove(bad2, rows)
    assert not pr2["ok"] and any("clock" in e for e in pr2["errors"])


def test_dry_gate():
    t, _, _ = planned()
    g = T.gate(make_rtl(), t["timebase_trees"])
    assert g["ok"] and g["taps"] == 4
    g2 = T.gate(make_rtl().replace("pcc u_kvpc3", "pcc u_other3"), t["timebase_trees"])
    assert not g2["ok"] and "not an emitted instance" in g2["errors"][0]


def test_schema_knows_timebase_trees():
    import schema
    assert "timebase_trees" in schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]


@pytest.mark.skipif(shutil.which("iverilog") is None or not CELLS.exists(), reason="iverilog / cells missing")
@pytest.mark.parametrize("plain", [False, True])
def test_every_tap_sees_the_same_count_at_any_depth(tmp_path, plain):
    """bench: with only ot_li_tb_relay stages every pcc tap shows the root's value on every edge at ANY depth; one plain
    flop stage (mutant) makes that tap one edge late"""
    t, _, _ = planned(4, 2)
    rows = t["timebase_trees"]
    out, _ = T.apply(make_rtl(4), rows)
    # make the part's taps observable: pcc echoes li_tb to q[0]
    pcc = ("module pcc(input ck, input hck, input [7:0] li_tb, output q); reg [7:0] r; always @(posedge hck) r<=li_tb; assign q=r[0]; endmodule\n"
           "module ot_dp_rrelay(input clk,input d,output reg q); always @(posedge clk) q<=d; endmodule\n")
    extra = ""
    if plain:
        # mutant: a PLAIN register stage (no +1) in place of one relay: every tap behind it lags one edge
        victim = re.search(r"ot_li_tb_relay #\(\.P\(144\), \.W\(8\)\) (u_ltb_tb_t\w+) ", out)
        out = out.replace(victim[0], f"ltb_plain {victim[1]} ", 1)
        extra = "module ltb_plain(input clk, input [7:0] d, output reg [7:0] q); always @(posedge clk) q <= d; endmodule\n"
    n = len(rows[0]["nodes"])
    tb = ["module tb; reg hclk=0, clk=0, hrst_n=0; reg [7:0] li=0; wire [3:0] o; part p(.clk(clk),.hclk(hclk),.hrst_n(hrst_n),.li_tb_i(li),.o(o));",
          "always #5 hclk=~hclk; integer bad=0, k, n=0;"]
    taps = " ".join(f"p.u_kvpc{k}.r" for k in range(4))
    tb.append("always @(posedge hclk) if (n > 200) begin " + " ".join(
        f"if (p.u_kvpc{k}.r !== p.ltb_tb_root_q) bad=bad+1;" for k in range(4)) + " end")
    tb.append("always @(posedge hclk) n=n+1;")
    tb.append("initial begin #12 hrst_n=1; #4000 $display(\"BAD %0d\", bad); $finish; end endmodule")
    # the pcc registers li_tb once (own pin flop), so each tap lags the bus by exactly one edge: compare against the bus value
    # seen by that pin one relay-depth earlier via the root +1 per stage: with every stage a relay the pin flop equals root + 1
    f = tmp_path / "t.v"
    cells = CELLS.read_text().replace("W'(P - 1)", "(P - 1)")       # older iverilog: no sized-cast of a parameter
    f.write_text(cells + extra + pcc + out + "\n".join(tb).replace("!== p.ltb_tb_root_q", "!== ((p.ltb_tb_root_q + 143) % 144)") + "\n")
    r = subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "t.vvp"), str(f)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]
    r = subprocess.run(["vvp", str(tmp_path / "t.vvp")], capture_output=True, text=True)
    bad = int(re.search(r"BAD (\d+)", r.stdout)[1])
    assert (bad > 0) == plain, (bad, plain, r.stdout[-300:])


MUTANTS = {
    "prove_any_module": ('if mod != CELL_RELAY:', 'if False:'),
    "prove_any_clock": ('if clk != row["clk"]:', 'if False:'),
    "apply_many_roots": ('if re.search(rf"\\b{CELL_ROOT}\\b", text):', 'if False:'),
    "apply_any_pin": ('if cur is not None and not TIE.match(cur[0].replace(" ", "")):', 'if False:'),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_mutants_are_caught(tmp_path, name):
    import importlib.util
    a, b = MUTANTS[name]
    src = Path(T.__file__).read_text()
    assert src.count(a) == 1, name
    f = tmp_path / "timebase_tree_mut.py"
    f.write_text(src.replace(a, b))
    spec = importlib.util.spec_from_file_location("timebase_tree_mut", f)
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    t, _, _ = planned(2)
    rows = t["timebase_trees"]
    caught = 0
    out, _ = T.apply(make_rtl(2), rows)
    victim = re.search(r"ot_li_tb_relay #\(\.P\(144\), \.W\(8\)\) (u_ltb_tb_\w+)", out)[1]
    bad = out.replace(f"ot_li_tb_relay #(.P(144), .W(8)) {victim}", f"ot_dp_rrelay {victim}")
    caught += (not M.prove(bad, rows)["ok"]) is False                                  # mutant prove still ok on a plain stage
    bad2 = out.replace(f"{victim} (.clk(hclk)", f"{victim} (.clk(clk)")
    caught += (not M.prove(bad2, rows)["ok"]) is False
    try:
        M.apply(make_rtl(2).replace("endmodule", "    ot_li_tb_root u_other (.clk(hclk), .rst_n(hrst_n), .q());\nendmodule"), rows)
        caught += 1
    except M.TimebaseError:
        pass
    try:
        M.apply(make_rtl(2).replace(".q(o[0])", ".q(o[0]), .li_tb(some_other_net)"), rows)
        caught += 1
    except M.TimebaseError:
        pass
    assert caught >= 1, f"mutant {name} survived"


# ---------------------------------------------------------------- add_port + die-top root
def port_rtl(n=2, header_comment=True):
    h = ("module part (\n    input wire clk,\n    input wire hrst_n,\n    output wire [%d:0] o" % (n - 1)) + (" // last port with a comment" if header_comment else "") + "\n);\n"
    return h + "\n".join(f"    pcc u_kvpc{k} (.ck(clk), .q(o[{k}]));" for k in range(n)) + "\nendmodule\n"


def port_rows(n=2, add=True):
    nodes = [dict(id="a", parent=None, sinks=[["u_kvpc0", "li_tb"]]), dict(id="b", parent="a", sinks=[]), dict(id="c", parent="b", sinks=[["u_kvpc1", "li_tb"]])]
    return [dict(name="tb", bus="li_tb", clk="clk", P=144, W=8, src={"port": "li_tb_i", "add_port": True} if add else {"port": "li_tb_i"}, nodes=nodes)]


def test_add_port_declares_the_input_and_keeps_the_comment():
    out, rec = T.apply(port_rtl(), port_rows())
    assert "output wire [1:0] o, // last port with a comment\n    input wire [7:0] li_tb_i\n);" in out
    assert ".d(li_tb_i)" in out and T.prove(out, port_rows())["ok"]
    out2, _ = T.apply(port_rtl(header_comment=False), port_rows())
    assert "o,\n    input wire [7:0] li_tb_i\n);" in out2


def test_add_port_fails_closed():
    with pytest.raises(T.TimebaseError, match="already occurs"):
        T.apply(port_rtl().replace("input wire clk,", "input wire clk,\n    input wire [7:0] li_tb_i,"), port_rows())
    with pytest.raises(T.TimebaseError, match="not a declared input"):
        T.apply(port_rtl(), port_rows(add=False))
    rows = port_rows()
    rows[0]["src"] = {"port": "li_tb_i", "add_port": False}
    with pytest.raises(T.TimebaseError, match="not a declared input"):
        T.apply(port_rtl(), rows)
    with pytest.raises(T.TimebaseError, match="ANSI port list"):
        T.apply("module part;\n    pcc u_kvpc0 (.ck(clk));\n    pcc u_kvpc1 (.ck(clk));\nendmodule\n", port_rows())


TYPES = {"ta": {"timebase_trees": port_rows()}, "ts": {}}
PARTS = {"A0": "ta", "A1": "ta", "S": "ts"}
DROW = dict(name="d", port="li_tb_i", clk_domain="core", rst_n="rst_n", parts=["A0", "A1"], P=144, W=8)
DPORTS = {"clk_core", "rst_n", "x"}


def test_die_wiring_root_and_part_connections():
    wires, conn = T.die_wiring([DROW], PARTS, TYPES, DPORTS)
    txt = "\n".join(wires)
    assert txt.count("ot_li_tb_root") == 1 and ".clk(clk_core)" in txt and ".rst_n(rst_n)" in txt
    assert conn == {"A0": [("li_tb_i", "ltb_die_d")], "A1": [("li_tb_i", "ltb_die_d")]}
    assert T.die_wiring([], PARTS, TYPES, DPORTS) == ([], {})


@pytest.mark.parametrize("mut,msg", [
    (lambda r, p, t, d: r.update(clk_domain="nope"), "must be die-top ports"),
    (lambda r, p, t, d: r.update(parts=["A0"]), "would float"),
    (lambda r, p, t, d: r.update(parts=["A0", "A1", "S"]), "has no timebase_trees row"),
    (lambda r, p, t, d: r.update(parts=["A0", "ZZ"]), "unknown partition"),
    (lambda r, p, t, d: r.update(P=118), "has no timebase_trees row"),
    (lambda r, p, t, d: r.update(port="other"), "has no timebase_trees row"),
    (lambda r, p, t, d: r.update(parts=["A0", "A0"]), "without duplicates"),
])
def test_die_wiring_fails_closed(mut, msg):
    r, p, t, d = dict(DROW), dict(PARTS), copy.deepcopy(TYPES), set(DPORTS)
    mut(r, p, t, d)
    with pytest.raises(T.TimebaseError, match=msg):
        T.die_wiring([r], p, t, d)
    with pytest.raises(T.TimebaseError, match="duplicate name"):
        T.die_wiring([DROW, DROW], PARTS, TYPES, DPORTS)


def test_bind_wires_the_hooks():
    src = (HERE / "bind.py").read_text()
    assert "timebase_tree.apply(f.read_text(), timebase_trees)" in src and "timebase_tree.die_wiring(" in src
    import schema
    assert "timebase" in schema.SCHEMA["properties"]["die"]["properties"]

"""reset_hold_check (QC-RSTCNT 11-24): needed reset hold of a bound die vs root counter + host contract."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reset_hold_check as RHC  # noqa: E402
import reset_tree as RT  # noqa: E402

SRC = """module p_src (input wire clk, input wire rst_n, output wire [0:0] o_x);
  wire a;
  core_a u_core (.clk(clk), .rst_n(rst_n), .y(a));
  ot_dp_dly #(.D(5)) u_d (.clk(clk), .d(a), .q(o_x));
endmodule
"""
CONS = """module p_cons (input wire clk, input wire rst_n, input wire [0:0] i_x);
  core_b u_core (.clk(clk), .rst_n(rst_n), .x(i_x));
endmodule
"""
TOP = """module top (input wire clk, input wire rst_n);
  wire [0:0] w;
  p_src s0 (.clk(clk), .rst_n(rst_n), .o_x(w));
  p_cons c0 (.clk(clk), .rst_n(rst_n), .i_x(w));
endmodule
"""


def bind_dir(tmp_path, rel_src=10, rel_cons=4):
    d = tmp_path / "bind"
    (d / "rtl").mkdir(parents=True)
    (d / "rtl" / "p_src.sv").write_text(SRC)
    (d / "rtl" / "p_cons.sv").write_text(CONS)
    (d / "rtl" / "top.sv").write_text(TOP)
    (d / "bind_reset.json").write_text(json.dumps({"parts": {"s0": {"release": rel_src}, "c0": {"release": rel_cons}}}))
    return d


def test_need_is_transport_minus_release_gap(tmp_path):
    d = bind_dir(tmp_path)
    rows = RHC.measure(str(d / "rtl"), "top.sv", str(d / "bind_reset.json"), log=lambda *a: None)
    wave = [r for r in rows if r["cls"] == "wave"]
    # core_a released at 10, 5-cycle reset-less delay line, core_b released at 4 + 1: needs 10 + 5 - 5 = 10 clk of hold
    assert [(r["inst"], r["pin"], r["need_hold"]) for r in wave] == [("c0", "u_core.x", 10)]
    assert RHC.short_at(rows, 9)["pins"] == 1 and RHC.short_at(rows, 10)["pins"] == 0


def test_uniform_shift_leaves_need_unchanged(tmp_path):
    a = bind_dir(tmp_path / "a")
    b = bind_dir(tmp_path / "b", 10 + 259, 4 + 259)
    na = RHC.summary(RHC.measure(str(a / "rtl"), "top.sv", str(a / "bind_reset.json"), log=lambda *x: None))["need"]
    nb = RHC.summary(RHC.measure(str(b / "rtl"), "top.sv", str(b / "bind_reset.json"), log=lambda *x: None))["need"]
    assert na == nb == 10


def test_main_report_only_and_enforce(tmp_path, capsys):
    d = bind_dir(tmp_path)
    out = tmp_path / "o.json"
    assert RHC.main([str(d), "--top", "top.sv", "--counter", "5", "--json", str(out)]) == 0      # report-only
    r = json.loads(out.read_text())
    assert r["verdict"] == "SHORT" and r["need"] == 10 and r["short"]["pins"] == 1
    assert RHC.main([str(d), "--top", "top.sv", "--counter", "5", "--enforce"]) == 1
    assert RHC.main([str(d), "--top", "top.sv", "--counter", "5", "--host-contract", "5", "--enforce"]) == 0
    assert "RESET-HOLD PASS" in capsys.readouterr().out


def test_provided_reads_the_plan_counter(tmp_path):
    from test_reset_hold import hold_plan
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(hold_plan(256)))
    assert RHC.provided(str(p), 128) == dict(counter=256 + RT.LOCKQ_EXTRA, host_contract=128, total=256 + RT.LOCKQ_EXTRA + 128)


STRAPPED = """module p_src (input wire clk, input wire rst_n, input wire [6:0] strap_a, output wire [0:0] o_x);
  wire a;
  core_a u_core (.clk(clk), .rst_n(rst_n), .y(a));
  %s
endmodule
"""


@pytest.mark.parametrize("cell,at0,top", [("ot_dp_dly_ram_cnt #(.W(1))", 4, 126), ("ot_dp_dly_cnt #(.W(1), .DMAX(9))", 0, 9)])
@pytest.mark.parametrize("pin,ties,value", [("strap_a", ["7'd5"], 5), ("strap_a[6:0]", ["7'd5"], 5), ("7'd3", ["7'd5"], 3),
                                            ("strap_a", ["7'd2", "7'd8"], 8), ("strap_a", ["some_net"], None)])
def test_strapped_line_counts_its_tied_depth(tmp_path, cell, at0, top, pin, ties, value):
    """a delay line with a strapped depth has no parameter D: its cycles come from the tie (largest over the instances); unreadable = longest"""
    d = bind_dir(tmp_path)
    (d / "rtl" / "p_src.sv").write_text(STRAPPED % f"{cell} u_d (.clk(clk), .strap_cnt({pin}), .d(a), .q(o_x));")
    names = [f"s{i}" for i in range(len(ties))]
    body = "".join(f"  wire [0:0] w{i};\n  p_src {n} (.clk(clk), .rst_n(rst_n), .strap_a({t}), .o_x(w{i}));\n" for i, (n, t) in enumerate(zip(names, ties)))
    (d / "rtl" / "top.sv").write_text(f"module top (input wire clk, input wire rst_n);\n{body}"
                                      "  p_cons c0 (.clk(clk), .rst_n(rst_n), .i_x(w0));\nendmodule\n")
    (d / "bind_reset.json").write_text(json.dumps({"parts": {**{n: {"release": 10} for n in names}, "c0": {"release": 4}}}))
    rows = RHC.measure(str(d / "rtl"), "top.sv", str(d / "bind_reset.json"), log=lambda *a: None)
    cycles = at0 + (top if value is None else value)
    assert [r["need_hold"] for r in rows if r["cls"] == "wave"] == [10 + cycles - 5]


@pytest.mark.parametrize("net,args,warn", [("ri_g0", [], True), ("die_rst_n", [], True), ("ri_g0", ["--spine-re", "ri_|die_rst"], False), ("rib_x", [], False),
                                           ("x; // ri_g0", [], False)])
def test_empty_spine_pattern_is_named(tmp_path, capsys, net, args, warn):
    d = bind_dir(tmp_path)
    f = next(p for p in sorted((d / "rtl").iterdir()) if p.name != "top.sv")
    f.write_text(f.read_text().replace(");", f");\n  wire {net};\n", 1))
    RHC.main([str(d), "--top", "top.sv", "--counter", "64", *args])
    assert ("--spine-re is empty" in capsys.readouterr().out) == warn


# 12-26: the QC result lanes end on a bus pin named rs_s of a module without a reset pin; the check took the pin for a reset and saw no path
RESULT = """module p_cons (input wire clk, input wire rst_n, input wire [3:0] i_x);
  wire [3:0] r;  wire [1:0] a, b;
  ot_dp_dly #(.D(2)) u_pad (.clk(clk), .d(i_x), .q(r));
  %s
  core_b u_core (.clk(clk), .rst_n(rst_n), .x(a), .z(b));
endmodule
"""


def result_lane(tmp_path, stations, fan, **kw):
    d = bind_dir(tmp_path)
    (d / "rtl" / "p_src.sv").write_text(SRC.replace("[0:0] o_x", "[3:0] o_x").replace("wire a;", "wire [3:0] a;").replace(".D(5)", f".D({stations})"))
    (d / "rtl" / "p_cons.sv").write_text(RESULT % fan)
    (d / "rtl" / "top.sv").write_text(TOP.replace("[0:0] w", "[3:0] w"))
    rows = RHC.measure(str(d / "rtl"), "top.sv", str(d / "bind_reset.json"), log=lambda *a: None, **kw)
    return RHC.summary(rows)["need"]


@pytest.mark.parametrize("bus", ["{r[3:2], r[1:0]}", "r[3:0]", "r", "{r[1], r[0]}"])
@pytest.mark.parametrize("pin", ["rs_s", "rs_n"])
def test_result_bus_on_a_reset_like_pin_is_counted(tmp_path, bus, pin):
    fan = f"qfd_dv_s8_frs u_f (.ck(clk), .{pin}({bus}), .r0(a), .r1(b));"
    # released at 10, stations + 2 clocks of lane pad, 0 through the wiring block, core_b released at 4 + 1
    assert result_lane(tmp_path / "a", 5, fan, pass_clocks={'qfd_dv_s8_frs': 0}) == 10 + 5 + 2 - 5
    assert result_lane(tmp_path / "b", 1005, fan, pass_clocks={'qfd_dv_s8_frs': 0}) == 10 + 1005 + 2 - 5          # 1,000 more stations raise the need by 1,000


@pytest.mark.parametrize("order", [1, -1])
def test_modules_without_reset_in_series(tmp_path, order):
    fan = ["some_table u_t (.ck(clk), .a(r), .q0(m));", "some_wires u_w (.i(m), .r0(a), .r1(b));"][::order]
    unknown = {}
    assert result_lane(tmp_path / "a", 5, "wire [3:0] m;\n" + "\n".join(fan), pass_clocks={"some_table": 8}, unknown=unknown) == 10 + 5 + 2 + 8 - 5
    assert unknown == {}                                                                # no clock pin = no register: nothing to declare


def test_clocks_of_a_module_fed_straight_by_a_core(tmp_path):
    """core -> table without reset -> reset-less line: the table's own clocks count even though no old data come from outside"""
    d = bind_dir(tmp_path)
    (d / "rtl" / "p_src.sv").write_text(SRC.replace("  ot_dp_dly", "  wire t;\n  some_table u_t (.ck(clk), .a(a), .q0(t));\n  ot_dp_dly").replace(".d(a)", ".d(t)"))
    rows = RHC.measure(str(d / "rtl"), "top.sv", str(d / "bind_reset.json"), log=lambda *a: None, pass_clocks={"some_table": 7})
    assert RHC.summary(rows)["need"] == 10 + 7


def test_unknown_module_without_reset_gives_no_pass(tmp_path, capsys):
    """a module with a clock, without a reset pin and without a declared depth is named and the verdict is not PASS"""
    result_lane(tmp_path, 5, "some_table u_t (.ck(clk), .a(r), .q0(a), .q1(b));")
    args = [str(tmp_path / "bind"), "--top", "top.sv", "--counter", "100", "--json", str(tmp_path / "o.json")]
    assert RHC.main(args) == 0 and RHC.main(args + ["--enforce"]) == 1
    out = capsys.readouterr().out
    assert "RESET-HOLD NOT CHECKED: module some_table (x1, e.g. p_cons.u_t)" in out and "RESET-HOLD PASS" not in out
    assert json.loads((tmp_path / "o.json").read_text())["verdict"] == "NOT CHECKED"
    assert RHC.main(args + ["--enforce", "--pass-clocks", "some_table=3"]) == 0
    out = capsys.readouterr().out
    assert "RESET-HOLD PASS: need 15 clk" in out and "NOT CHECKED" not in out
    assert RHC.main(args[:4] + ["12", "--enforce", "--pass-clocks", "some_table=3"]) == 1                 # a known shortage stays SHORT


GAPS = [{"part": "gap__s0__c0", "lanes": [["net_a__0", 41]]}]


@pytest.mark.parametrize("gaps,line,need,verdict", [
    (None, "GAP LANES: not included", 10, "PASS"),
    (GAPS, "GAP LANES: 1 lane(s) with 41 station(s) included from ", 51, "PASS"),
    ([{"part": "gap__s0__c0", "lanes": [["net_a__1", 41]]}], "1 not placed: net_a__1", 10, "NOT CHECKED"),          # no such hop
    ([{"part": "gap__s7__c7", "lanes": [["net_a__0", 41]]}], "1 not placed: net_a__0", 10, "NOT CHECKED"),          # wire of other parts
    ([{"part": "s0", "lanes": [["net_a__0", 41]]}], "1 already in the netlist", 10, "PASS")])                        # not counted twice
def test_gap_lanes_are_named_and_counted(tmp_path, capsys, gaps, line, need, verdict):
    d = bind_dir(tmp_path)
    (d / "rtl" / "top.sv").write_text(TOP.replace("wire [0:0] w;", "wire [0:0] w;  // lane net_a"))
    args = [str(d), "--top", "top.sv", "--counter", "100"]
    if gaps is not None:
        (tmp_path / "gaps.json").write_text(json.dumps(gaps))
        args += ["--gap-lanes", str(tmp_path / "gaps.json")]
        line = line + (str(tmp_path / "gaps.json") if line.endswith("from ") else "")
    RHC.main(args)
    out = capsys.readouterr().out
    assert line in out and f"RESET-HOLD {verdict}: need {need} clk" in out


@pytest.mark.parametrize("rs", ["rst_n", "rx", "rv[1]", "{rst_a, rr_b}"])
def test_one_bit_or_reset_nets_on_rs_stay_a_reset(tmp_path, rs):
    """a real reset on a short pin name: the core is still a wavefront core, not a module that passes old data on"""
    d = bind_dir(tmp_path)
    (d / "rtl" / "p_cons.sv").write_text(CONS.replace(".rst_n(rst_n)", f".rs_n({rs})").replace("  core_b", "  wire rx, rst_a, rr_b; wire [1:0] rv;\n  core_b"))
    rows = RHC.measure(str(d / "rtl"), "top.sv", str(d / "bind_reset.json"), log=lambda *a: None)
    assert [(r["pin"], r["need_hold"]) for r in rows if r["cls"] == "wave"] == [("u_core.x", 10)]


def test_counter_row_is_refused_on_an_incomplete_need(tmp_path):
    """reset_hold_row sizes the root counter from the same measurement: an unknown module must stop it, a declared one must not"""
    import reset_hold_row as ROW
    from test_reset_hold import unique_root_plan
    result_lane(tmp_path, 5, "some_table u_t (.ck(clk), .a(r), .q0(a), .q1(b));")
    (tmp_path / "plan.json").write_text(json.dumps(unique_root_plan()))
    args = [str(tmp_path / "plan.json"), str(tmp_path / "out.json"), "--bind", str(tmp_path / "bind"), "--top", "top.sv", "--report", str(tmp_path / "r.json")]
    with pytest.raises(SystemExit, match="REFUSE: the measured need is not complete"):
        ROW.main(args)
    assert not (tmp_path / "out.json").exists()
    assert ROW.main(args + ["--pass-clocks", "some_table=3"]) == 0
    assert json.loads((tmp_path / "r.json").read_text())["need"] == 15

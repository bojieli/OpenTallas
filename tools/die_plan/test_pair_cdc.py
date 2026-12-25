"""pair_cdc: text form, refusals, and the bind / schema hooks."""
import json
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_cdc as P

T = """module t_part (
    input  wire clk,
    input  wire arst_n,
    output wire [1:0] y
);
    wire e, r;
    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));
    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o2 (.clk(clk), .d(a), .q(r));
endmodule
"""


def test_absent_is_identical():
    assert P.apply(T, None) is T and P.apply(T, {}) is T and P.die_ports({"a": {}}, ["a"]) == []


def test_cells_change_only_the_named_line():
    o = P.apply(T, {"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_strobe_rx"}]})
    diff = [(a, b) for a, b in zip(T.split("\n"), o.split("\n")) if a != b]
    assert diff == [("    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));",
                     "    ot_pair_strobe_rx #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));")]


@pytest.mark.parametrize("row,msg", [
    ({"cells": [{"inst": "u_nope", "cell": "ot_pair_rst_rx"}]}, "0 ot_dp_dly"),
    ({"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_dp_st"}]}, "unknown cell"),
    ({"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_rst_rx"}] * 2}, "named twice")])
def test_refusals(row, msg):
    with pytest.raises(P.PairCdcError, match=msg):
        P.apply(T, row)


def test_too_shallow():
    with pytest.raises(P.PairCdcError, match="below the 4"):
        P.apply(T.replace(".D(5)", ".D(3)"), {"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_strobe_rx"}]})


def test_ckrst_ports_and_single_receiver():
    row = {"ckrst": {"inst": "u_kv_ckrst", "flush": 512}}
    o = P.apply(T, row)
    assert o.count("u_kv_ckrst") == 1 and o.index("bump_kv_ck_pad_i,") < o.index("    input  wire clk")
    with pytest.raises(P.PairCdcError, match="already used"):
        P.apply(o, row)
    assert len(P.die_ports({"a": {"pair_cdc": row}, "b": {}}, ["a", "b"])) == 4
    with pytest.raises(P.PairCdcError, match="more than one"):
        P.die_ports({"a": {"pair_cdc": row}, "b": {"pair_cdc": row}}, ["a", "b"])


def test_schema_takes_the_row_and_refuses_a_typo():
    import jsonschema
    import schema
    s = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pair_cdc"]
    jsonschema.validate({"elastic_depth": 16, "cells": [{"inst": "u_a", "cell": "ot_pair_strobe_tx"}], "ckrst": {"inst": "u_b"}}, s)
    for bad in ({"elastic_depth": 16, "cells": [{"inst": "u_a", "cell": "ot_pair_strobe"}]}, {"ckrst": {"inst": "u_b"}}):
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(bad, s)


ROOT = Path(__file__).resolve().parents[2]
ON = ["OT_PAIR_ELASTIC"]


def test_store_depth_is_the_same_everywhere_in_the_tree():
    assert P.check_store({"elastic_depth": 16}, ON, ["-DOT_PAIR_ELASTIC"], ROOT) == 16
    assert P.check_store(None, [], [], ROOT) is None


@pytest.mark.parametrize("depth,td,ab,msg", [
    (64, ON, ON, "depth differs"), (16, ON, ON + ["OT_PAIR_ELASTIC_DEPTH=64"], "depth differs"),
    (16, [], ON, "missing in the type"), (16, ON + ["OT_PAIR_ELASTIC_DEPTH=64"], [], "depth differs"),
    (16, ON + ["OT_PAIR_ELASTIC_DEPTH=64"], ON + ["OT_PAIR_ELASTIC_DEPTH=16"], "depth differs")])
def test_store_check_stops(depth, td, ab, msg):
    with pytest.raises(P.PairCdcError, match=msg):
        P.check_store({"elastic_depth": depth}, td, ab, ROOT)


@pytest.mark.parametrize("tool,name", [("rows_pair_elastic", "ENTRIES"), ("pair_link_latency", "DEPTH")])
def test_a_tool_with_another_depth_stops(monkeypatch, tool, name):
    P.check_store({"elastic_depth": 16}, ON, ON, ROOT)
    monkeypatch.setattr(sys.modules[tool], name, 64)
    with pytest.raises(P.PairCdcError, match="depth differs"):
        P.check_store({"elastic_depth": 16}, ON, ON, ROOT)


def test_the_type_define_alone_is_enough():
    assert P.check_store({"elastic_depth": 16}, ON, [], ROOT, ["ot_x"]) == 16


def _tree(tmp_path, body):
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl/link.sv").write_text("module link(input clk);\n ctl u_c(.clk(clk));\nendmodule\nmodule ctl(input clk);\n" + body + "endmodule\n")
    (tmp_path / "rtl/land.sv").write_text("module ot_qwen_slot_land(input clk);\nendmodule\n")
    (tmp_path / "rtl/other.sv").write_text("module other(input clk);\n`ifdef OT_PAIR_ELASTIC\n ot_qwen_slot_land u(.clk(clk));\n`endif\nendmodule\n")
    return P.store_users("module part(input clk);\n link u_l(.clk(clk));\nendmodule\n", tmp_path)


def test_users_are_looked_up_below_the_type(tmp_path):
    assert _tree(tmp_path, "`ifdef OT_PAIR_ELASTIC\n ot_qwen_slot_land u(.clk(clk));\n`else\n reg q;\n`endif\n") == ["ctl"]


def test_a_tree_with_old_link_sources_stops(tmp_path):
    """`other` reads the define, but this type does not use it: the define would be on and select nothing"""
    users = _tree(tmp_path, " reg q;\n")
    assert users == []
    with pytest.raises(P.PairCdcError, match="selects nothing"):
        P.check_store({"elastic_depth": 16}, ON, ON, ROOT, users)


def test_rtl_with_another_default_stops(tmp_path):
    f = tmp_path / P.LAND_FILE
    f.parent.mkdir(parents=True)
    f.write_text((ROOT / P.LAND_FILE).read_text().replace("OT_PAIR_ELASTIC_DEPTH 16", "OT_PAIR_ELASTIC_DEPTH 64"))
    with pytest.raises(P.PairCdcError, match="depth differs"):
        P.check_store({"elastic_depth": 16}, ON, ON, tmp_path)


def test_port_form_equals_the_bump_ports():
    """gen_phys writes a pad pin as `name[0]`: the port must be a one-bit vector, exactly as bind.py writes bump ports."""
    src = (Path(__file__).resolve().parent / "bind.py").read_text()
    form = """f"    {b['dir']:6} wire [{b['width'] - 1}:0] {b['dport']}\""""
    assert src.count(form) == 1 and "pair_cdc.port_text(d, n)" in src
    o = P.apply(T, {"ckrst": {"inst": "u_kv_ckrst"}})
    for d, n in P.CKRST_PORTS:
        b = dict(dir=d, width=1, dport=n)
        assert eval(form) == "    " + P.port_text(d, n) and eval(form) + "," in o.split("\n")


B = """module kv_part (
    input  wire clk
);
    wire [0:0] boot_q;
    wire [0:0] link_q;
    wire [0:0] die_q;
    ot_other #(.W(2)) u_other (.host_boot_begin(boot_q[0]), .clk(clk));
    qkd_link #(.EPOCH_LRST(1), .NL(2), .RECOVER_BY_RESET(1), .TXDP(5)) u_d2d_kv (
        .ck(clk),
        .host_boot_begin(boot_q[0]),
        .rst_n(link_q[0])
    );
endmodule
"""
BH = {"inst": "u_pair_boot_hold", "link": "u_d2d_kv", "rst_n": "link_q[0]", "rom_rst_n": "die_q[0]"}


def test_boot_hold_sits_only_in_front_of_the_named_link():
    o = P.apply(B, {"boot_hold": BH})
    assert o.count("u_pair_boot_hold_go") == 3 and ".req_i(boot_q[0])" in o and "u_other (.host_boot_begin(boot_q[0])" in o
    assert "        .host_boot_begin(u_pair_boot_hold_go),\n" in o and "#(.HOLD(2048))" in o
    assert ".rst_n(link_q[0]), .rom_rst_n(die_q[0])" in o       # swapped, the hold would protect nothing
    keep = [x for x in o.split("\n") if "u_pair_boot_hold" not in x]
    assert keep == [x for i, x in enumerate(B.split("\n")) if i != 9]


@pytest.mark.parametrize("chg,msg", [({"link": "u_none"}, "0 instance"), ({"rst_n": "nope_q[0]"}, "no signal"),
                                     ({"rom_rst_n": "nope"}, "no signal"), ({"inst": "u_other"}, "already used")])
def test_boot_hold_refusals(chg, msg):
    with pytest.raises(P.PairCdcError, match=msg):
        P.apply(B, {"boot_hold": {**BH, **chg}})


def test_boot_hold_outlasts_the_rom_reset():
    """default HOLD >= receiver FLUSH + synchroniser + twice the longest spine (149 stages), read from the RTL"""
    r = P.Path(__file__).resolve().parents[2] / "rtl/qwen_split"
    num = lambda f, n: int(P.re.search(r"\b" + n + r" = (\d+)", (r / f).read_text()).group(1))
    assert num("ot_pair_boot_hold.sv", "HOLD") == 2048 >= num("ot_pair_ckrst_rx.sv", "FLUSH") + num("ot_pair_ckrst_rx.sv", "SYNC") + 2 * (149 + 259)


def test_the_schema_keeps_the_hold_longer_than_any_allowed_flush():
    import schema
    row = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pair_cdc"]["properties"]
    assert row["boot_hold"]["properties"]["hold"]["minimum"] >= row["ckrst"]["properties"]["flush"]["maximum"] + 3 + 2 * (149 + 259)


def test_the_binder_call_stops_when_the_define_selects_nothing(tmp_path):
    """bind.py has one call, bind_text; it looks the store's users up itself"""
    src = (P.Path(__file__).resolve().parent / "bind.py").read_text()
    assert src.count("pair_cdc.bind_text(text, t, self.ab, self.base)") == 1 and "pair_cdc.check_store" not in src and "pair_cdc.apply" not in src
    (tmp_path / "rtl").mkdir()
    (tmp_path / P.LAND_FILE).parent.mkdir(parents=True)
    (tmp_path / P.LAND_FILE).write_text((P.Path(__file__).resolve().parents[2] / P.LAND_FILE).read_text())
    ports = "(input wire ck, input wire host_boot_begin, input wire rst_n)"
    t = {"verilog_defines": [P.DEFINE], "pair_cdc": {"elastic_depth": 16, "boot_hold": BH}}
    leaf = tmp_path / "rtl" / "link.sv"
    leaf.write_text(f"module ot_other (input wire host_boot_begin, input wire clk);\nendmodule\nmodule qkd_link {ports};\nendmodule\n")
    with pytest.raises(P.PairCdcError, match="selects nothing"):
        P.bind_text(B, t, {"rtl_roots": ["rtl"]}, tmp_path)
    leaf.write_text(leaf.read_text().replace(f"qkd_link {ports};", f"qkd_link {ports};\n`ifdef {P.DEFINE}\n    {P.Path(P.LAND_FILE).stem} u_l (.ck(ck));\n`endif"))
    assert "ot_pair_boot_hold" in P.bind_text(B, t, {"rtl_roots": ["rtl"]}, tmp_path)


def test_a_kv_link_without_the_hold_stops():
    with pytest.raises(P.PairCdcError, match="u_d2d_kv .*without ot_pair_boot_hold"):
        P.require_hold("qwen_kvsys", "kv3_sys_c", B, {})
    held = P.apply(B.replace("    ot_other #(.W(2)) u_other (.host_boot_begin(boot_q[0]), .clk(clk));\n", ""), {"boot_hold": BH})
    assert P.require_hold("qwen_kvsys", "kv3_sys_c", held, {}) is None
    # held by name only: the hold drives another net than the one the link takes
    with pytest.raises(P.PairCdcError):
        P.require_hold("qwen_kvsys", "kv3_sys_c", held.replace(".host_boot_begin(u_pair_boot_hold_go)", ".host_boot_begin(boot_q[0])"), {})
    # commented out
    with pytest.raises(P.PairCdcError):
        P.require_hold("qwen_kvsys", "kv3_sys_c", "\n".join("// " + x if "ot_pair_boot_hold #" in x else x for x in held.split("\n")), {})


def test_the_hold_check_leaves_other_dies_constants_and_named_trials_alone():
    assert P.require_hold("qwen_compute", "t", B, {}) is None and P.require_hold("qwen_kvsys", "t", T, {}) is None
    assert P.unheld_links(B.replace("boot_q[0])", "1'b0)")) == []
    assert "DO_NOT_COUNT" in P.require_hold("qwen_kvsys", "t", B, {"OT_PAIR_NO_HOLD_TRIAL": "1"})
    assert len(P.unheld_links(B)) == 2


def test_the_binder_runs_the_hold_check_on_every_type():
    """outside the `if t.get("pair_cdc")` branch: the missing row is exactly the case to catch"""
    src = (P.Path(__file__).resolve().parent / "bind.py").read_text()
    at = src.index('pair_cdc.require_hold(self.plan["die"]["name"], tn, text)')
    assert src.count("pair_cdc.require_hold(") == 1 and src.rindex("\n        try:", 0, at) > src.rindex('if t.get("pair_cdc"):', 0, at)


CAL = B.replace("endmodule", """    qkd_d2d_cal_seq_pin_bc4 #(.EP_SKEW(3), .MUT(0)) u_dcal (
        .ck(clk),
        .fault(w_dcal_fault)
    );
    qkd_other #(.N(1)) u_other_unit (.fault(w_other_fault), .ck(clk));
endmodule""").replace("    ot_other #(.W(2)) u_other (.host_boot_begin(boot_q[0]), .clk(clk));\n", "")


def test_the_start_is_dropped_while_the_calendar_reports_a_fault():
    o = P.apply(CAL, {"boot_hold": {**BH, "cal": "u_dcal"}})
    assert ".host_boot_begin(u_pair_boot_hold_go && !w_dcal_fault),\n" in o and ".req_i(boot_q[0])" in o
    assert P.unheld_links(o) == [] and P.require_hold("qwen_kvsys", "kv3_sys_c", o, {}) is None
    # without "cal" the text is the one of the plain hold
    assert P.apply(CAL, {"boot_hold": BH}) == o.replace("u_pair_boot_hold_go && !w_dcal_fault)", "u_pair_boot_hold_go)")
    for cal in ("u_none", "u_other_unit"):
        with pytest.raises(P.PairCdcError, match="no calendar sequencer"):
            P.apply(CAL, {"boot_hold": {**BH, "cal": cal}})


@pytest.mark.parametrize("gate", ["boot_q[0] && !w_dcal_fault",                    # not the hold's net
                                  "u_pair_boot_hold_go && !w_other_fault",         # another unit's fault
                                  "u_pair_boot_hold_go && w_dcal_fault",           # not inverted
                                  "u_pair_boot_hold_go || !w_dcal_fault",
                                  "u_pair_boot_hold_go && !w_dcal_fault || boot_q[0]"])
def test_any_other_gate_behind_the_hold_stops(gate):
    o = P.apply(CAL, {"boot_hold": {**BH, "cal": "u_dcal"}}).replace("u_pair_boot_hold_go && !w_dcal_fault", gate)
    assert gate in o
    with pytest.raises(P.PairCdcError, match="without ot_pair_boot_hold"):
        P.require_hold("qwen_kvsys", "kv3_sys_c", o, {})


@pytest.mark.parametrize("a,b,names", [(".EPOCH_LRST(1), ", "", "EPOCH_LRST"), (".RECOVER_BY_RESET(1), ", "", "RECOVER_BY_RESET"),
                                       (".RECOVER_BY_RESET(1)", ".RECOVER_BY_RESET(0)", "RECOVER_BY_RESET"),
                                       (".EPOCH_LRST(1)", ".EPOCH_LRST(1'b0)", "EPOCH_LRST"),
                                       (".RECOVER_BY_RESET(1)", "/* .RECOVER_BY_RESET(1) */ .MUT(0)", "RECOVER_BY_RESET"),
                                       (".RECOVER_BY_RESET(1)", ".RECOVER_BY_RESET(10)", "RECOVER_BY_RESET")])
def test_a_kv_link_that_could_reset_alone_stops(a, b, names):
    o = P.apply(CAL, {"boot_hold": BH})
    assert P.half_reset_links(o) == [] and P.require_hold("qwen_kvsys", "kv3_sys_c", o, {}) is None
    assert P.half_reset_links(o.replace(a, a.replace("(1)", "(1'b1)"))) == []
    m = o.replace(a, b)
    assert m != o and P.half_reset_links(m) == [f"u_d2d_kv ({names})"] and P.unheld_links(m) == []
    with pytest.raises(P.PairCdcError, match="link never resets alone"):
        P.require_hold("qwen_kvsys", "kv3_sys_c", m, {})
    assert P.require_hold("qwen_compute", "t", m, {}) is None
    assert "DO_NOT_COUNT" in P.require_hold("qwen_kvsys", "kv3_sys_c", m, {"OT_PAIR_NO_HOLD_TRIAL": "1"})


def test_the_link_has_the_two_parameters():
    """the names the check asks for exist at the KV link and reach the recovery block"""
    src = (Path(__file__).resolve().parents[2] / "rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_sfm.sv").read_text()
    for p in P.LINK_PARAMS:
        assert src.count(f"parameter integer {p} = 0") == 3 and src.count(f".{p}({p})") == 2

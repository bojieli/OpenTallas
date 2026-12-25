"""REG-LEAF-SPLIT 11-19 (reg_leaf_split.py, plan partition_types[T].reg_leaf_split): kept copies of a pure registered leaf."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reg_leaf_split as R  # noqa: E402
import schema  # noqa: E402

PART = """module part (input wire clk, input wire [9:0] a, input wire [1:0] e, output wire [5:0] o0, output wire [5:0] o1);
    wire [1:0] w_t1_e_b;
    wire [9:0] w_t1_ti_b;
    wire [1:0] w_t2_e_b;
    wire [9:0] w_t2_ti_b;
    wire [5:0] w_o0, w_o1;
    assign o0 = w_o0;
    assign o1 = w_o1;
    qkh_head_tstage u_t1 (
        .ck(clk),
        .e_a(e),
        .e_b(w_t1_e_b),
        .ti_a(a),
        .ti_b(w_t1_ti_b)
    );
    cons u_c0 (
        .x(w_t2_ti_b[1:0]),
        .y(w_t2_e_b[1:0]),
        .r(w_t2_ti_b[5:2]),
        .o(w_o0)
    );
    cons u_c1 (
        .x(w_t2_ti_b[1:0]),
        .y(w_t2_e_b[1:0]),
        .r(w_t2_ti_b[9:6]),
        .o(w_o1)
    );
    qkh_head_gather_stage #(.MUT(0)) u_t2 (
        .ck(clk),
        .e_a(w_t1_e_b[1:0]),
        .e_b(w_t2_e_b),
        .ti_a(w_t1_ti_b[9:0]),
        .ti_b(w_t2_ti_b)
    );
endmodule
"""
ROW = {"leaf": "u_t2", "copies": [{"name": "a", "pins": ["u_c0.*"], "site_um": [10, 20]},
                                  {"name": "b", "pins": ["u_c1.*"], "site_um": [30.5, 40]}]}


def test_absent_is_nothing(tmp_path):
    (tmp_path / "p.sv").write_text(PART)
    assert R.apply(tmp_path, "t", {}) == (None, None)
    assert (tmp_path / "p.sv").read_text() == PART and not (tmp_path / "reg_leaf_split_cells.sv").exists()


def test_split_maps_every_pin_bit_to_its_old_source():
    new, rec = R.split_text(PART, ROW)
    assert [(c["inst"], c["bits"]) for c in rec["copies"]] == [("u_t2_rls_a", 8), ("u_t2_rls_b", 8)]
    assert rec["bits"] == 12 and rec["flops_added"] == 16
    assert "#(.MUT(0)) u_t2 (" not in new and "w_t2_ti_b" not in new and "w_t2_e_b" not in new
    # wires declared where the leaf outputs were, before any use
    assert new.index("wire [7:0] w_t2_rls_a_q;") < new.index(".x(w_t2_rls_a_q")
    # copy a: ti[1:0], ti[5:2] then e[1:0] (out port order) -> d = {e, ti[5:2], ti[1:0]} in run form
    assert "ot_dp_dly_keep #(.W(8), .D(1)) u_t2_rls_a (.clk(clk), .d({w_t1_e_b[1:0], w_t1_ti_b[5:0]}), .q(w_t2_rls_a_q));" in new
    assert ".r(w_t2_rls_b_q[5:2])" in new and ".y(w_t2_rls_b_q[7:6])" in new


def _sim(tmp_path, text):
    """iverilog: 40 random cycles of the part, outputs per cycle"""
    tb = """module tb; reg clk = 0; reg [9:0] a; reg [1:0] e; wire [5:0] o0, o1; integer i;
    part dut(.clk(clk), .a(a), .e(e), .o0(o0), .o1(o1));
    initial begin a = 0; e = 0; for (i = 0; i < 40; i = i + 1) begin a = $random; e = $random; #1 clk = 1; #1 clk = 0;
    $display("%h %h", o0, o1); end $finish; end endmodule
    module cons (input wire [1:0] x, input wire [1:0] y, input wire [3:0] r, output wire [5:0] o); assign o = {x ^ y, r}; endmodule
    module qkh_head_tstage (input wire ck, input wire [9:0] ti_a, input wire [1:0] e_a, output reg [9:0] ti_b, output reg [1:0] e_b);
    always @(posedge ck) begin ti_b <= ti_a; e_b <= e_a; end endmodule
    module qkh_head_gather_stage #(parameter integer MUT = 0) (input wire ck, input wire [9:0] ti_a, input wire [1:0] e_a,
    output wire [9:0] ti_b, output wire [1:0] e_b);
    qkh_head_tstage u_reg(.ck(ck), .ti_a(ti_a), .e_a(e_a), .ti_b(ti_b), .e_b(e_b)); endmodule
    """
    import bind_pad_tail_split as TS
    d = tmp_path / str(abs(hash(text)))
    d.mkdir()
    (d / "a.sv").write_text(text + tb + TS.KEEP_CELL)
    subprocess.run(["iverilog", "-g2012", "-o", str(d / "x"), str(d / "a.sv")], check=True)
    out = subprocess.run(["vvp", "-n", str(d / "x")], check=True, capture_output=True, text=True).stdout
    out = "\n".join(l for l in out.splitlines() if "$finish" not in l)
    return out


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog not installed")
def test_split_is_cycle_equivalent(tmp_path):
    new, _ = R.split_text(PART, ROW)
    ref = _sim(tmp_path, PART)
    assert ref.count("\n") >= 39 and "xx" not in ref.splitlines()[-1] and _sim(tmp_path, new) == ref


@pytest.mark.skipif(not shutil.which("iverilog"), reason="iverilog not installed")
def test_cascade_preserves_packed_consumers_and_mutant_changes_outputs(tmp_path):
    part = PART.replace(".ti_a(a)", ".ti_a(a[9:0])").replace(".e_a(e)", ".e_a(e[1:0])")
    first, _ = R.split_text(part, ROW)
    upstream = {"leaf": "u_t1", "copies": [
        {"name": "a", "pins": ["u_t2_rls_a.d"], "site_um": [7, 10]},
        {"name": "b", "pins": ["u_t2_rls_b.d"], "site_um": [11, 10]},
    ]}
    new, receipt = R.split_text(first, upstream)
    assert [(c["inst"], c["bits"]) for c in receipt["copies"]] == [("u_t1_rls_a", 8), ("u_t1_rls_b", 8)]
    assert "u_t2_rls_a (.clk(clk), .d(w_t1_rls_a_q[7:0]), .q(" in new
    ref = _sim(tmp_path, PART)
    assert _sim(tmp_path, new) == ref
    mutant = new.replace(".W(8), .D(1)) u_t1_rls_a", ".W(8), .D(2)) u_t1_rls_a")
    assert mutant != new and _sim(tmp_path, mutant) != ref


@pytest.mark.parametrize("row,msg", [
    (dict(ROW, copies=[dict(ROW["copies"][0], pins=["u_c0.x"]), ROW["copies"][1]]), "matches 0 copies"),
    (dict(ROW, copies=[dict(ROW["copies"][0], pins=["u_c*"]), ROW["copies"][1]]), "matches 2 copies"),
    (dict(ROW, copies=ROW["copies"] + [{"name": "c", "pins": ["u_zz.*"], "site_um": [0, 0]}]), "match no consumer pin"),
    (dict(ROW, leaf="u_nope"), "found 0 instance"),
    (dict(ROW, leaf="u_c0"), "not a known pure"),
])
def test_fail_closed(row, msg):
    with pytest.raises(ValueError, match=msg):
        R.split_text(PART, row)


def test_fail_closed_on_impure_param_and_stray_use():
    with pytest.raises(ValueError, match="parameter MUT=43"):
        R.split_text(PART.replace("#(.MUT(0))", "#(.MUT(43))"), ROW)
    with pytest.raises(ValueError, match="outside a port connection"):
        R.split_text(PART.replace("    assign o1 = w_o1;", "    assign o1 = w_o1 ^ w_t2_ti_b[5:0];"), ROW)


def test_config_rejects_bad_rows():
    for bad in ([{"leaf": "u_t2", "copies": []}],
                [{"leaf": "u_t2", "copies": [ROW["copies"][0], dict(ROW["copies"][1], name="a")]}],
                [dict(ROW, extra=1)],
                [{"leaf": "u_t2", "copies": [ROW["copies"][0], dict(ROW["copies"][1], site_um=[1])]}]):
        with pytest.raises(ValueError):
            R.config({"reg_leaf_split": bad})


def test_apply_and_install_write_kit_files(tmp_path):
    rtl = tmp_path / "rtl"
    rtl.mkdir()
    (rtl / "p_bound.sv").write_text(PART)
    rec, extra = R.apply(rtl, "t", {"reg_leaf_split": [ROW]})
    assert extra == rtl / "reg_leaf_split_cells.sv" and "module ot_dp_dly_keep" in extra.read_text()
    assert "u_t2_rls_b" in (rtl / "p_bound.sv").read_text()
    assert rec["flops_removed"] == 12 and rec["flops_added"] == 16 and rec["leaves"][0]["file"] == "p_bound.sv"
    (tmp_path / "istations.tcl").write_text("set is_n 0\nis_place {*x*} 1 2 a\nclose $is_fh\nputs done\n")
    R.install(tmp_path, rec)
    ist = (tmp_path / "istations.tcl").read_text().split("\n")
    assert ist[2:5] == ["is_place {*u_t2_rls_a[./]*} 10.0 20.0 rls:u_t2_rls_a",
                        "is_place {*u_t2_rls_b[./]*} 30.5 40.0 rls:u_t2_rls_b", "close $is_fh"]
    assert json.loads((tmp_path / "reg_leaf_split.json").read_text())["leaves"][0]["leaf"] == "u_t2"


def test_install_without_istations_writes_full_form(tmp_path):
    _, rec = R.split_text(PART, ROW)
    R.install(tmp_path, dict(type="t", leaves=[rec]))
    s = (tmp_path / "istations.tcl").read_text()
    assert "proc is_place" in s and "is_place {*u_t2_rls_a[./]*} 10.0 20.0" in s and "is_coverage_gate" not in s


def test_existing_keep_cell_not_duplicated(tmp_path):
    import bind_pad_tail_split as TS
    (tmp_path / "p.sv").write_text(PART)
    (tmp_path / "bind_cells.sv").write_text(TS.KEEP_CELL)
    _, extra = R.apply(tmp_path, "t", {"reg_leaf_split": [ROW]})
    assert extra is None


def test_schema_accepts_row():
    sub = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reg_leaf_split"]
    assert sub["items"]["required"] == ["leaf", "copies"]


# KV-PLAN-R1 11-20: a bind core-input lockup latch between the leaf output and a core pin is seen through.
PART_LK = PART.replace("""    wire [5:0] w_o0, w_o1;""", """    wire [5:0] w_o0, w_o1;
    wire [3:0] lk_u_c1_r;""").replace("""    cons u_c1 (
        .x(w_t2_ti_b[1:0]),
        .y(w_t2_e_b[1:0]),
        .r(w_t2_ti_b[9:6]),""", """    ot_dp_lk #(.W(4)) u_lk_nk_u_c1_r (.clk(clk), .d(w_t2_ti_b[9:6]), .q(lk_u_c1_r));  // core_input_lockup (NK hold class)
    cons u_c1 (
        .x(w_t2_ti_b[1:0]),
        .y(w_t2_e_b[1:0]),
        .r(lk_u_c1_r),""")


def test_core_input_lockup_latch_is_seen_through():
    assert "u_lk_nk_u_c1_r" in PART_LK and ".r(lk_u_c1_r)" in PART_LK
    new, rec = R.split_text(PART_LK, ROW)
    b = [c for c in rec["copies"] if c["name"] == "b"][0]
    assert b["via_latch"] == ["u_lk_nk_u_c1_r->u_c1.r"]
    lk = [l for l in new.split("\n") if "u_lk_nk_u_c1_r" in l][0]
    assert ".d(w_t2_rls_b_q[" in lk and ".q(lk_u_c1_r)" in lk and "w_t2_ti_b" not in lk
    assert ".r(lk_u_c1_r)" in new          # the core pin keeps its latch
    assert "qkh_head_gather_stage #(.MUT(0)) u_t2 (" not in new


def test_core_input_lockup_latch_pattern_on_latch_name_does_not_match():
    row = {"leaf": "u_t2", "copies": [{"name": "a", "pins": ["u_c0.*", "u_lk_nk_u_c1_r.d"], "site_um": [10, 20]},
                                      {"name": "b", "pins": ["u_c1.x", "u_c1.y"], "site_um": [30.5, 40]}]}
    with pytest.raises(ValueError, match="matches 0 copies"):
        R.split_text(PART_LK, row)


def test_core_input_lockup_latch_with_two_readers_fails_closed():
    bad = PART_LK.replace("""        .o(w_o1)
    );""", """        .o(w_o1)
    );
    cons u_c2 (
        .x(lk_u_c1_r[1:0]),
        .y(w_t1_e_b[1:0]),
        .r(w_t1_ti_b[3:0]),
        .o()
    );""")
    with pytest.raises(ValueError, match="not exactly one whole core port"):
        R.split_text(bad, ROW)


def test_one_copy_resites_whole_leaf_and_chains(tmp_path):
    """HEAD-WGATE 11-25: a one-copy row re-sites a whole stage; it applies before the split of the leaf it feeds"""
    rows = [{"leaf": "u_t1", "copies": [{"name": "a", "pins": ["u_t2.*"], "site_um": [5, 6]}]}, ROW]
    assert R.config({"reg_leaf_split": rows}) == rows
    part = PART.replace("    wire [1:0] w_t1_e_b;", "    wire [1:0] w_e;\n    wire [9:0] w_a;\n    assign w_e = e;\n    assign w_a = a;\n    wire [1:0] w_t1_e_b;")
    part = part.replace(".e_a(e),", ".e_a(w_e),").replace(".ti_a(a),", ".ti_a(w_a),")
    (tmp_path / "part.sv").write_text(part)
    rec, _ = R.apply(tmp_path, "part", {"reg_leaf_split": rows})
    assert [lr["leaf"] for lr in rec["leaves"]] == ["u_t1", "u_t2"]
    assert [c["site_um"] for c in rec["leaves"][0]["copies"]] == [[5, 6]]
    assert rec["leaves"][0]["copies"][0]["bits"] == 12
    txt = (tmp_path / "part.sv").read_text()
    assert "qkh_head_tstage u_t1" not in txt and "u_t1_rls_a" in txt and "u_t2_rls_b" in txt


def test_schema_accepts_one_copy_row():
    sub = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reg_leaf_split"]
    assert sub["items"]["properties"]["copies"]["minItems"] == 1


def _seat_kit(tmp_path, seated):
    """a kit whose istations.tcl seats `seated` bits of copy u_t2_rls_a one by one (relay_sites), then installs the split"""
    seats = " ".join(f"{{u_t2_rls_a.q[{k}]}} {{{k}.0 7.0}}" for k in range(seated))
    # near-miss names of another register and another copy must not be taken for u_t2_rls_a
    other = " ".join(f"{{x_u_t2_rls_a.q[{k}]}} {{1.0 1.0}} {{u_t2_rls_ab.q[{k}]}} {{2.0 2.0}}" for k in range(8))
    (tmp_path / "istations.tcl").write_text(f"rs_place_all [dict create {seats} {other}]\nclose $is_fh\n")
    copies = [dict(name=n, inst=f"u_t2_rls_{n}", bits=4, pins=[], site_um=[10.0, 20.0]) for n in "ab"]
    R.install(tmp_path, dict(type="t", leaves=[dict(leaf="u_t2", bits=8, copies=copies)]))
    return [ln for ln in (tmp_path / "istations.tcl").read_text().split("\n") if ln.startswith("is_place")]


def test_copy_with_a_seat_for_every_bit_keeps_them(tmp_path):
    """RLS-SEAT 12-25: is_place after the relay_sites seats pulled 807 seated registers back onto one point (hop 607 um)"""
    lines = _seat_kit(tmp_path, 4)
    assert len(lines) == 1 and "u_t2_rls_b" in lines[0]


@pytest.mark.parametrize("seated", [0, 3])
def test_copy_without_a_seat_for_every_bit_is_placed_whole(tmp_path, capsys, seated):
    lines = _seat_kit(tmp_path, seated)
    assert len(lines) == 2 and "u_t2_rls_a" in lines[0]
    assert ("only 3 of 4 bits" in capsys.readouterr().out) == (seated == 3)

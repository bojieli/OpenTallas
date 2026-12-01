"""SEATMATCH-DEFINES-1129 (FABLE-FLOW-0447 4.13, QC st_a_v2 64 UNKNOWN): seat_match read every `ifdef with no macro defined and indexed only
the kit's rtl/ dir.  The st_a u_u_btab.u_bt.u_core.g_read[k].u_sel.m[j] keys seat the register m of qfd_dv_s5_btab_sel_copy_r2, which the
kit elaborates under its type defines (OT_BTAB_RQ / OT_BTAB_S4R -> qfd_dv_s5_btab_safe_r) from tree files named in rtl/kit_rtl.f."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seat_match as SM  # noqa: E402

S4 = """module qfd_dv_s5_btab_s4 (input wire ck);
`ifdef OT_BTAB_RQ
`ifndef OT_BTAB_S4R
 OT_BTAB_RQ_needs_OT_BTAB_S4R u_refuse();
`endif
 reg rq_re;
 qfd_dv_s5_btab_safe_r u_core(.ck(ck),.bt_re(rq_re));
`elsif OT_BTAB_S4R
 qfd_dv_s5_btab_safe_r u_core(.ck(ck),.bt_re(bt_re));
`else
 qfd_dv_s5_btab_safe u_core(.ck(ck),.bt_re(bt_re));
`endif
endmodule
"""
SAFE = """module qfd_dv_s5_btab_safe (input wire ck);
    generate for (g=0;g<16;g=g+1) begin : g_read
        qfd_dv_s5_btab_sel_copy #(.ID(g)) u_sel (.ck(ck),.d(bank_oh),.q(sel));
    end endgenerate
endmodule
module qfd_dv_s5_btab_safe_r (input wire ck);
    generate for (g=0;g<16;g=g+1) begin : g_read
        qfd_dv_s5_btab_sel_copy_r2 #(.ID(g)) u_sel (.ck(ck),.d(bank_oh),.q(sel));
    end endgenerate
endmodule
module qfd_dv_s5_btab_sel_copy #(parameter integer ID=0)(input wire ck,input wire [3:0] d,output reg [3:0] q);
    always @(posedge ck) q <= d;
endmodule
(* keep_hierarchy = 1 *)
module qfd_dv_s5_btab_sel_copy_r2 #(parameter integer ID=0)(input wire ck,input wire [3:0] d,output reg [3:0] q);
    reg [3:0] m;
    always @(posedge ck) begin m <= d; q <= m; end
endmodule
"""
LEAVES = """module qfd_dv_s6_btab (input wire ck);
    qfd_dv_s5_btab_s4 u_bt (.ck(ck));
endmodule
"""
BOUND = """module slw_st_a_v2_bound (input wire ck);
    qfd_dv_s6_btab u_u_btab (.ck(ck));
endmodule
"""
KEYS = [f"u_u_btab.u_bt.u_core.g_read[{k}].u_sel.m[{j}]" for k in range(16) for j in range(4)]


def _kit(tmp_path, type_defines):
    tree = tmp_path / "tree" / "rtl" / "qwen_dv"
    tree.mkdir(parents=True)
    files = []
    for n, t in (("qfd_dv_s6_leaves.sv", LEAVES), ("qfd_dv_s5_btab_s4.sv", S4), ("qfd_dv_s5_btab_safe.sv", SAFE)):
        (tree / n).write_text(t)
        files.append(str(tree / n))
    kit = tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    (kit / "rtl" / "slw_st_a_v2_bound.sv").write_text(BOUND)
    (kit / "rtl" / "kit_rtl.f").write_text("\n".join([str(kit / "rtl" / "slw_st_a_v2_bound.sv")] + files + ["/no/such/m_bb.v"]) + "\n")
    (kit / "rtl" / "kit_rtl.json").write_text(json.dumps({"defines": ["OT_QC_SRAM_MIF"], "type_defines": type_defines}))
    (kit / "istations.tcl").write_text("rs_place_all {" + " ".join("{%s} {1.0 2.0}" % k for k in KEYS) + "}\n")
    return kit


def test_preproc_evaluates_ifdef_elsif_else_and_define():
    assert SM.preproc(S4, {"OT_BTAB_RQ", "OT_BTAB_S4R"}).count("qfd_dv_s5_btab_safe_r u_core(.ck(ck),.bt_re(rq_re))") == 1
    assert "u_refuse" not in SM.preproc(S4, {"OT_BTAB_RQ", "OT_BTAB_S4R"})
    assert "u_refuse" in SM.preproc(S4, {"OT_BTAB_RQ"})
    assert "qfd_dv_s5_btab_safe_r u_core(.ck(ck),.bt_re(bt_re))" in SM.preproc(S4, {"-DOT_BTAB_S4R=1"})
    got = SM.preproc(S4)                                   # no macro: the old reading
    assert "qfd_dv_s5_btab_safe u_core" in got and "safe_r" not in got
    assert SM.preproc("`define A\n`ifdef A\nkeep\n`else\ndrop\n`endif\n").split() == ["`define", "A", "keep"]
    assert SM.preproc("`ifdef A\nx\n") == "`ifdef A\nx\n"     # unbalanced: as read


def test_kit_scan_uses_kit_defines_and_closure(tmp_path):
    kit = _kit(tmp_path, ["OT_QC_SWREG", "OT_QC_PINKEEP", "OT_BTAB_S4R", "OT_BTAB_RQ"])
    r = SM.kit_scan(kit)
    assert r["counts"] == {"OK": 64}
    assert SM.kit_lines(kit) == []


def test_kit_without_the_type_define_keeps_the_keys_unjudged(tmp_path):
    kit = _kit(tmp_path, [])                                 # the default-off RTL: sel_copy has no m
    r = SM.kit_scan(kit)
    assert r["counts"] == {"UNKNOWN": 64}
    assert SM.kit_lines(kit) and "64 UNKNOWN" in SM.kit_lines(kit)[0]


def test_generated_kit_reads_config_mk_defines(tmp_path):
    """a generated kit copies its RTL into rtl/ and records the synth defines in config.mk (QC-R3-SEATLINT slw_st_a_v2__clf4365a62)"""
    kit = _kit(tmp_path, [])
    for n, txt in (("qfd_dv_s6_leaves.sv", LEAVES), ("qfd_dv_s5_btab_s4.sv", S4), ("qfd_dv_s5_btab_safe.sv", SAFE)):
        (kit / "rtl" / n).write_text(txt)
    (kit / "rtl" / "kit_rtl.json").unlink()
    (kit / "rtl" / "kit_rtl.f").unlink()
    (kit / "config.mk").write_text("export VERILOG_FILES = /work/rtl/x.sv\n"
                                   "export VERILOG_DEFINES = -DSYNTHESIS -DOT_QC_SWREG -DOT_BTAB_S4R -DOT_BTAB_RQ -DOT_QC_SRAM_MIF\n")
    assert {"OT_BTAB_S4R", "OT_BTAB_RQ", "SYNTHESIS"} <= SM.kit_macros(kit)
    SM._MODCACHE.clear()
    assert SM.kit_scan(kit)["counts"] == {"OK": 64} and SM.kit_lines(kit) == []
    (kit / "config.mk").write_text("export VERILOG_DEFINES = -DSYNTHESIS\n")
    assert SM.kit_scan(kit)["counts"] == {"UNKNOWN": 64}


def test_plan_scan_takes_the_type_verilog_defines(tmp_path):
    kit = _kit(tmp_path, [])
    mods = SM.kit_modules(kit, {"OT_BTAB_RQ", "OT_BTAB_S4R"})
    rs = {k: [1.0, 2.0] for k in KEYS}
    assert set(SM.judge(rs, BOUND, modules=mods, macros={"OT_BTAB_RQ", "OT_BTAB_S4R"}).values()) == {"OK"}
    assert set(SM.judge(rs, BOUND, modules=SM.kit_modules(kit, ()), macros=()).values()) == {"UNKNOWN"}

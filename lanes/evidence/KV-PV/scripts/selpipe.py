import re
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv"; s = open(p).read()
a = """    genvar g;
    generate for (g = 0; g < 32; g = g + 1) begin : g_selcp
        qkd_pv16_selcp u_cp (.ck(ck), .d(sel_x), .q(selr[g]));
    end endgenerate
"""
assert s.count(a) == 1
s = s.replace(a, """    genvar g;
`ifdef OT_PV_VPORT_SELPIPE
    // KV-PV 12-08 (PD-LINT stage-missing legs): one more register on the select fan-out, 0 added cycles.  The slot line is a
    // plain shift register, so ss[sl_q] now equals ss[sl_q-1] one edge ago (sl_q static after the seal): 4 kept relay copies
    // take the tap one edge early and each feeds 8 of the 32 sel copies, so copy and relay can be placed along the wire.
    wire sel_early = (sl_ok && ss[(sl_q == 8'd0) ? 8'd0 : sl_q - 8'd1]) ^ ((MUT == 1) ? 1'b1 : 1'b0);
    wire [3:0] selm;
    generate for (g = 0; g < 4; g = g + 1) begin : g_selmid
        qkd_pv16_selcp u_mid (.ck(ck), .d(sel_early), .q(selm[g]));
    end endgenerate
    generate for (g = 0; g < 32; g = g + 1) begin : g_selcp
        qkd_pv16_selcp u_cp (.ck(ck), .d(selm[g / 8]), .q(selr[g]));
    end endgenerate
`else
    generate for (g = 0; g < 32; g = g + 1) begin : g_selcp
        qkd_pv16_selcp u_cp (.ck(ck), .d(sel_x), .q(selr[g]));
    end endgenerate
`endif
""")
a = "(plan type verilog_defines, default OFF = this\n"
b = "// kept-hierarchy flop (qkd_pv16_selcp) so synthesis cannot fold them back into one."
assert s.count(b) == 1
s = s.replace(b, "// OT_PV_VPORT_SELPIPE (default OFF, needs SELREP32) adds a register stage in front of the copies, see below.\n" + b)
open(p, "w").write(s)
if len(sys.argv) > 1:
    sys.exit(0)
t = "tools/die_plan/test_pvgen_vport_selrep.py"; s = open(t).read()
s = s.replace('@pytest.mark.parametrize("defines", [[], ["-DOT_PV_VPORT_SELREP32"]])',
              'PIPE = ["-DOT_PV_VPORT_SELREP32", "-DOT_PV_VPORT_SELPIPE"]\n\n\n@pytest.mark.parametrize("defines", [[], ["-DOT_PV_VPORT_SELREP32"], PIPE])')
s += '''

@pytest.mark.parametrize("mut", [1, 5])
def test_mutants_fail_with_selpipe(tmp_path, mut):
    assert "KVBA_VPORT FAIL" in run(tmp_path, PIPE, mut)
'''
open(t, "w").write(s)

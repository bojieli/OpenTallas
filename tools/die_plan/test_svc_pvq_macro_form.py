"""SVC-LO-PVQ (SVC-LO-RTL 12-22): the P.V buffer of dsdv_svc_att as generated macros is one kit define,
-DOT_SVC_PVQ_MACRO (cycle-exact, dsdv_svc_mem_ar).  Static contracts; the function is proven by
tools/s81_dv/svc_rs/run_att_mem.sh with FDEFS / MDEFS / MMDEFS (every wrapper output compared every cycle)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ATT = (ROOT / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv").read_text()


def test_off_by_default_keeps_the_flop_queue():
    # the declaration and the two as-built lines sit in the arms taken when the define is absent, byte for byte
    assert "`ifndef OT_SVC_PVQ_MACRO\n    reg [PVB-1:0] pvq [0:PVQ-1];\n`endif\n" in ATT
    i = ATT.index("u_pvq_mem (")
    arm = ATT[i:ATT.index("`endif", i)]
    assert arm.count("`else\n") == 1
    assert arm.split("`else\n")[1] == ("    always @(posedge clk) if (pv_v) pvq[pvw[PA-1:0]] <= {pv_c, pv_y, pv_f};\n"
                                        "    wire [PVB-1:0] pb = pvq[pvr[PA-1:0]];\n")
    assert ATT.count("u_pvq_mem (") == 1 and ATT.count("pvr_n") == 2


def test_macro_form_reads_the_next_pointer_and_keeps_depth_and_width():
    on = ATT[ATT.index("`ifdef OT_SVC_PVQ_MACRO\n    // SVC-LO-PVQ"):]
    on = on[:on.index("`else\n    always @(posedge clk) if (pv_v) pvq")]
    assert "reg [PVB-1:0] pvq" not in on
    # the macro address is the D input of pvr: pvr moves only at the last word of a drained beat
    assert "wire [PA:0] pvr_n = (pvown && dr_on && p_i == 3'd4) ? pvr + 1'b1 : pvr;" in on
    assert re.search(r"dsdv_svc_mem_ar #\(\.W\(PVB\), \.DEPTH\(PVQ\), \.AW\(PA\), \.MUT\(PVQ_MUT\)\) u_pvq_mem \(\s*"
                     r"\.clk\(clk\), \.ra_n\(pvr_n\[PA-1:0\]\), \.we\(pv_v\), \.wa\(pvw\[PA-1:0\]\), "
                     r"\.wd\(\{pv_c, pv_y, pv_f\}\), \.rd\(pb\)\);", on)
    # the pointer update the address mirrors is still the one in the control block
    assert re.search(r"if \(p_i == 3'd4\) begin\s*pvr <= pvr \+ 1'b1;", ATT)


def test_negative_controls_are_defines_of_their_own():
    assert "`ifdef OT_SVC_PVQ_MACRO_MUT\n    localparam integer PVQ_MUT = 2;" in ATT
    assert "`elsif OT_SVC_PVQ_MACRO_MUT1\n    localparam integer PVQ_MUT = 1;" in ATT
    # without a control define the macro form is the unmutated one
    assert "`elsif OT_SVC_PVQ_MACRO_MUT1\n    localparam integer PVQ_MUT = 1;\n`else\n    localparam integer PVQ_MUT = 0;\n`endif\n" in ATT
    assert ATT.count("localparam integer PVQ_MUT = ") == 3

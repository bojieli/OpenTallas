#!/usr/bin/env python3
"""LI-RESETORIGIN 12-06: derive a qkd_kvs_pcc core kit with OT_LI_HBM_TIMEBASE (li_tb[7:0]) from the archived signed kit.
   derive_pcc.py BASE_KIT OUT_KIT MAIN_WT
Edits only the copy: kit RTL (port carried top -> u_leaf -> u_pc -> u_pce -> u_path -> u_ctrl -> u_sched, strap block
from main, one plain pin flop at the face), io.tcl / pins.json +8 N-face M5 pins, config.mk define."""
import json, re, shutil, sys
from pathlib import Path
base, out, wt = map(Path, sys.argv[1:4])
assert not out.exists(), out
shutil.copytree(base, out, ignore=shutil.ignore_patterns('run', 'lec', 'lec_async.*', '*.log', 'resume.json', '__pycache__',
                                                          'clk_geom_diff.json.previous*', 'PRD*.json', 'prd_result.json', 'reset_contract'))
PORT = "`ifdef OT_LI_HBM_TIMEBASE\n    ,input wire [7:0] li_tb   // forwarded timebase -> PC scheduler (LI-RESETORIGIN 12-06)\n`endif\n"
CONN = "`ifdef OT_LI_HBM_TIMEBASE\n        ,.li_tb(li_tb)\n`endif\n"
def one(s, a, b, what):
    assert s.count(a) == 1, (what, s.count(a)); return s.replace(a, b)
def edit(name, fn):
    p = out / 'rtl' / name; s = p.read_text(); s2 = fn(s); assert s2 != s, name; p.write_text(s2)
main_nc = (wt / 'rtl/qwen_sys/static_kv_20261014/qkd_ctrl_pc_nc.sv').read_text()
i = main_nc.index("`ifdef OT_LI_HBM_TIMEBASE\n    // LI-RESETORIGIN 12-06 (verilog define OT_LI_HBM_TIMEBASE, opt-in")
j = main_nc.index("`endif\n", main_nc.index("        else dcnt <= dcnt + 7'd1;\n", i)) + len("`endif\n")
STRAP = main_nc[i:j]
OLD = ("    reg [6:0] dsel, dcnt;\n    reg       hgo;\n    always @(posedge hclk) begin pc_q <= pc; dsel <= dtab[pc_q]; end\n"
       "    always @(posedge hclk or negedge h_rn)\n        if (!h_rn) begin dcnt <= 7'd0; hgo <= 1'b0; end\n"
       "        else if (dcnt == dsel) hgo <= 1'b1;\n        else dcnt <= dcnt + 7'd1;\n")
assert OLD in STRAP
def f_nc(s):
    s = one(s, OLD, STRAP, 'strap')
    s = one(s, "    input  wire         native_observer_fault\n);\n    localparam integer LW  = CVL + 1;",
            "    input  wire         native_observer_fault\n" + PORT + ");\n    localparam integer LW  = CVL + 1;", 'sched port')
    s = one(s, "    output wire idle_core,idle_hbm,output wire drain_fault_core,drain_fault_hbm\n);\n",
            "    output wire idle_core,idle_hbm,output wire drain_fault_core,drain_fault_hbm\n" + PORT + ");\n", 'wrap port')
    k = s.index("u_sched ("); a = ".native_observer_fault(native_observer_fault));"; m = s.index(a, k)
    return s[:m] + ".native_observer_fault(native_observer_fault)\n" + CONN + "        );" + s[m + len(a):]
edit('qkd_ctrl_pc_nc.sv', f_nc)
def f_pn(s):
    s = one(s, "    output wire return_idle_core\n);\n", "    output wire return_idle_core\n" + PORT + ");\n", 'pn port')
    return one(s, "        .drain_fault_hbm(drain_fault_hbm)\n    );\n", "        .drain_fault_hbm(drain_fault_hbm)\n" + CONN + "    );\n", 'pn conn')
edit('qkd_static_kv_pc_path_nc.sv', f_pn)
def f_fb(s):
    assert s.count("    output wire hcompletion_we\n);\n") == 2
    s = s.replace("    output wire hcompletion_we\n);\n", "    output wire hcompletion_we\n" + PORT + ");\n")
    s = one(s, "        .return_idle_core(return_idle_core)\n    );\nendmodule", "        .return_idle_core(return_idle_core)\n" + CONN + "    );\nendmodule", 'emb conn')
    return one(s, "        .hcompletion_we(hcompletion_we)\n    );\nendmodule", "        .hcompletion_we(hcompletion_we)\n" + CONN + "    );\nendmodule", 'fan conn')
edit('qkd_static_kv_pc_path_fan_nc_b.sv', f_fb)
def f_leaf(s):
    s = one(s, "module qkd_kvs_pcc__leaf (\n", "module qkd_kvs_pcc__leaf (\n`ifdef OT_LI_HBM_TIMEBASE\n    input wire [7:0] li_tb,\n`endif\n", 'leaf port')
    return one(s, "qkd_static_kv_pc_path_fan_nc_b_sc #(.CORE_CLOCK(1), .MU(1)) u_pc (.pcf_x(pcf_x), ",
               "qkd_static_kv_pc_path_fan_nc_b_sc #(.CORE_CLOCK(1), .MU(1)) u_pc (\n`ifdef OT_LI_HBM_TIMEBASE\n        .li_tb(li_tb),\n`endif\n        .pcf_x(pcf_x), ", 'leaf conn')
edit('qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32__leaf.sv', f_leaf)
def f_top(s):
    s = one(s, "module qkd_kvs_pcc (\n", "module qkd_kvs_pcc (\n`ifdef OT_LI_HBM_TIMEBASE\n    input wire [7:0] li_tb,   // forwarded timebase (P 144), N face\n`endif\n", 'top port')
    return one(s, "    qkd_kvs_pcc__leaf u_leaf (\n        .pcf_x(pcf_x_d),\n",
               "`ifdef OT_LI_HBM_TIMEBASE\n    // face rule (core_preflight 'shared'): every input pin lands on its own flop, no logic.  So the pin stage is a PLAIN\n"
               "    // flop, not a forwarding relay; it is the same single stage in every pcc instance (like the scheduler's tb_q),\n"
               "    // i.e. a constant of the die timebase origin, not a per-tap difference.  Relays outside the macro stay ot_li_tb_relay.\n"
               "    (* keep *) reg [7:0] li_tb_r;\n    always @(posedge ck[0]) li_tb_r <= li_tb;\n`endif\n"
               "    qkd_kvs_pcc__leaf u_leaf (\n`ifdef OT_LI_HBM_TIMEBASE\n        .li_tb(li_tb_r),\n`endif\n        .pcf_x(pcf_x_d),\n", 'top conn')
edit('qkd_kvs_pcc.sv', f_top)
c = (out / 'config.mk').read_text()
c = one(c, "export VERILOG_DEFINES = -DSYNTHESIS\n", "export VERILOG_DEFINES = -DSYNTHESIS -DOT_LI_HBM_TIMEBASE\n", 'define')
(out / 'config.mk').write_text(c)
pins = json.loads((out / 'pins.json').read_text()); io = (out / 'io.tcl').read_text()
nx = sorted(p['x'] for p in pins if p['face'] == 'N')
add = []
for b in range(8):
    x = round(24.024 + 0.48 * b, 3)
    assert min(abs(x - v) for v in nx) > 1.0, x          # the 45.6-um free span of the N face (22.5 .. 68.1)
    pins.append(dict(bus='li_tb', bit=b, layer='M5', x=x, y=267.84, face='N')); add.append(x)
    io += "place_pin -pin_name {li_tb[%d]} -layer M5 -location {%.4f 267.7440} -pin_size {0.0240 0.1920}   ;# LI-RESETORIGIN timebase\n" % (b, x)
(out / 'pins.json').write_text(json.dumps(pins)); (out / 'io.tcl').write_text(io)
(out / 'LI_TIMEBASE_DERIVED.json').write_text(json.dumps(dict(base=str(base), define='OT_LI_HBM_TIMEBASE', pins=[['li_tb', b, 'N', 'M5', x] for b, x in enumerate(add)]), indent=1))
print('derived', out, 'li_tb x', add)

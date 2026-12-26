#!/usr/bin/env python3
"""KV-BRIDGE-PC 2026-12-25: static window for the KV memory controller cores (qkd_kvs_pcc, qkd_kvs_pcc_h_head_p).

usage: rf_kv4_static_window.py SRC_DIR OUT_DIR
SRC_DIR = results/kv_host_regen_1/rtl_rf3/<core>.  Copies every file and changes five (ports of the core: none):
  1. ot_qkd_static_kv_timing: a static word waits in the 4-place queue, without any row command, until its window;
     s_pending = a word waits.
  2. ot_qkd_static_ctrl_pc_emb: carries s_pending up.
  3. qkd_ctrl_pc_nc: a calendar entry with mask 2 OPENS the static window (it reserves no column, so an empty window
     is legal); the first command of the next calendar CLOSES it (close wins; both on one edge = an image error, fault).  A word still waiting at the close, or waiting
     16,383 edges (no window in the image, or the last layer), raises the existing sticky command fault.
  4. A late static write (12-26): a K / V word that arrives after its layer ended would be written in the next layer's window without
     any sign.  qkd_controller_hbm_calendar and qkd_static_kv_pc_path_nc carry the running layer and, with MU, its user to qkd_ctrl_pc_nc;
     a static write whose row names another layer or user raises the existing sticky command fault.  Reads are not checked, nor is
     anything before the first layer go (the calendar does not own the controller yet: boot).
Also in 1: the idle order of the per-bank refresh (parameters only), so that a round cannot end on the K banks during the K pass.
The image must start the K reads late enough after the layer go for a bank refresh that began just before it.
"""
import json
import os
import shutil
import sys

EDITS = {
    'qkd_controller_hbm_calendar.sv': [
        ("output wire static_cmd_owner,", "output wire static_cmd_owner,output wire [5:0] static_layer,"),
        (" assign static_cmd_owner=active_row[6];\n",
         " assign static_cmd_owner=active_row[6];\n assign static_layer=active_row[5:0];   // RF4: the running layer\n"),
    ],
    'qkd_static_kv_pc_path_nc.sv': [
        ("    wire static_cmd_owner;\n",
         "    wire static_cmd_owner;\n    wire [5:0] static_layer;\n    wire [15:0] static_epoch;\n"
         "    wire [8:0] static_tag = {MU != 0, (MU != 0) ? static_epoch[1:0] : 2'd0, static_layer};   // RF4: {check the user, user, layer}\n"),
        ("    wire reserved_write_col;\n    wire [15:0] static_epoch;\n", "    wire reserved_write_col;\n"),
        ("        .static_cmd_owner(static_cmd_owner),\n        .static_cmd(static_cmd_mu),",
         "        .static_cmd_owner(static_cmd_owner), .static_tag(static_tag),\n        .static_cmd(static_cmd_mu),"),
        ("        .static_cmd_owner(static_cmd_owner),\n        .static_cmd(static_cmd),",
         "        .static_cmd_owner(static_cmd_owner), .static_layer(static_layer),\n        .static_cmd(static_cmd),"),
    ],
    'qkd_ctrl_pc_nc.sv': [
        ("input wire static_cmd_owner,", "input wire static_cmd_owner,input wire [8:0] static_tag,", 2),
        ("        .static_cmd_owner(static_cmd_owner), .static_cmd(static_cmd),",
         "        .static_cmd_owner(static_cmd_owner), .static_tag(static_tag), .static_cmd(static_cmd),"),
        ("    reg         f_cmd, f_early;\n",
         "    reg         f_cmd, f_early;\n"
         "    // RF4: a static write for another layer or user than the running one came too late (its window is over)\n"
         "    (* keep *) reg [8:0] lw_tag; reg [8:0] lw_run, lw_row; reg lw_v, lw_bad;\n"
         "    always @(posedge hclk) begin lw_tag <= static_tag; lw_run <= lw_tag; lw_row <= {c_d[265:264], c_d[262:256]}; end\n"
         "    always @(posedge hclk or negedge h_rn)\n"
         "      if (!h_rn) begin lw_v <= 1'b0; lw_bad <= 1'b0; end\n"
         "      else begin\n"
         "        lw_v <= c_v && c_d[285] && static_owner_q;\n"
         "        lw_bad <= lw_v && (lw_row[6:0] != {1'b1, lw_run[5:0]} || (lw_run[8] && lw_row[8:7] != lw_run[7:6]));\n"
         "      end\n"),
        ("else if (static_owner_q) boot_win <= 1'b0;",
         "else if (static_v_q || (static_owner_q && !static_owner_d)) boot_win <= 1'b0; else if (srslot_q) boot_win <= 1'b1;   // RF4: close wins"),
        ("            if((static_owner_q&&tc_v)||",
         "            if(static_owner_d&&boot_win&&static_v_q&&(s_pending||c_v))f_cmd<=1'b1;   // RF4: a static word was not served in its window\n"
         "            if(srslot_q&&static_v_q)f_cmd<=1'b1;                                     // RF4: image error, a window opens on the edge of a calendar command\n"
         "            if(lw_bad)f_cmd<=1'b1;                                                   // RF4: a static write came after its layer\n"
         "            if(&s_age)f_cmd<=1'b1;                                                   // RF4: a static word found no window at all\n"
         "            if((static_owner_q&&tc_v)||"),
        (".reserved_static_col(srslot_q)", ".reserved_static_col(1'b0),.s_pending(s_pending)"),
        ("expected_sr_pipe<={expected_sr_pipe[1:0],reserved_static_col}", "expected_sr_pipe<=3'd0"),
        ("    reg boot_win;\n",
         "    reg boot_win; wire s_pending;\n"
         "    reg [13:0] s_age;   // RF4: edges a static word has waited (about two layers at full count)\n"
         "    always @(posedge hclk or negedge h_rn)\n"
         "      if (!h_rn) s_age <= 14'd0; else if (!s_pending) s_age <= 14'd0; else if (!(&s_age)) s_age <= s_age + 14'd1;\n"),
    ],
    'ot_qkd_static_ctrl_pc_emb.sv': [
        ("output wire phase_idle,", "output wire phase_idle,output wire s_pending,"),
        (" assign phase_idle=", " wire core_sq;assign s_pending=core_sq||s_v_q;\n assign phase_idle="),
        (".phase_idle(core_idle)", ".phase_idle(core_idle),.s_pending(core_sq)"),
    ],
    'ot_qkd_static_kv_timing.sv': [
        ("  parameter integer IDLE0 = 3, IDLE1 = 4, IDLE2 = 2, IDLE3 = 5,\n  parameter integer IDLE4 = 1, IDLE5 = 6, IDLE6 = 0, IDLE7 = 7,",
         "  // RF4: the banks a layer reads come first in each refresh round (K sets 0 1, V sets 4 5); with K set 0 last, a round that ended in\n"
         "  // the K pass had only banks in use left to refresh\n"
         "  parameter integer IDLE0 = 0, IDLE1 = 1, IDLE2 = 4, IDLE3 = 5,\n  parameter integer IDLE4 = 2, IDLE5 = 3, IDLE6 = 6, IDLE7 = 7,"),
        ("      wire wset = W && S == last && !open[b];",
         "      wire wset = W && streaming && S == last && !open[b];   // RF4: idle follows the idle order alone (after reset last = 0 = the K banks)"),
        ("  output wire phase_idle,", "  output wire phase_idle,output wire s_pending,"),
        ("assign phase_idle=1;", "assign phase_idle=1;assign s_pending=0;"),
        ("    wire sq_ne = S && sq_n != 0;",
         "    wire sq_ne = S && sq_n != 0 && boot_static_col;   // RF4: a static word waits, without a row command, until its window"),
        ("    assign phase_idle = !streaming && !wq_ne && !sq_ne;",
         "    assign s_pending = S && sq_n != 0;\n    assign phase_idle = !streaming && !wq_ne && !s_pending;"),
    ],
}


def main(src, out):
    if os.path.exists(out):
        sys.exit(f'{out} exists')
    shutil.copytree(src, out)
    os.chmod(out, 0o755)
    for f, pairs in EDITS.items():
        p = os.path.join(out, f)
        os.chmod(p, 0o644)
        s = open(p).read()
        for a, b, *n in pairs:
            if s.count(a) != (n[0] if n else 1):
                sys.exit(f'{f}: anchor found {s.count(a)} times: {a[:70]}')
            s = s.replace(a, b)
        open(p, 'w').write(s)
    # the core json names every source file; a kit follows that list, so it must name the files of this folder
    c = os.path.basename(os.path.normpath(src))
    p = os.path.join(out, f'{c}_core.json')
    os.chmod(p, 0o644)
    s = open(p).read()
    a, b = (f'results/kv_host_regen_1/{r}/{c}/' for r in ('rtl_rf3', 'rtl_rf4'))
    if a not in s:
        sys.exit(f'{p}: no source file under {a}')
    s = s.replace(a, b)
    # shared library files (memory macros, standard cells of the die) keep their own path
    missing = [f for f in json.loads(s)['files'] if f.startswith('results/kv_host_regen_1/') and not (
        f.startswith(b) and os.path.isfile(os.path.join(out, os.path.basename(f))))]
    if missing:
        sys.exit(f'{p}: files outside this core folder: {missing[:3]}')
    open(p, 'w').write(s)


if __name__ == '__main__':
    main(*sys.argv[1:3])

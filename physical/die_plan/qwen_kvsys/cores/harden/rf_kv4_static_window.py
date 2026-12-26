#!/usr/bin/env python3
"""KV-BRIDGE-PC 2026-12-25: static window for the KV memory controller cores (qkd_kvs_pcc, qkd_kvs_pcc_h_head_p).

usage: rf_kv4_static_window.py SRC_DIR OUT_DIR
SRC_DIR = results/kv_host_regen_1/rtl_rf3/<core>.  Copies every file and changes three (ports of the core: none):
  1. ot_qkd_static_kv_timing: a static word waits in the 4-place queue, without any row command, until its window;
     s_pending = a word waits.
  2. ot_qkd_static_ctrl_pc_emb: carries s_pending up.
  3. qkd_ctrl_pc_nc: a calendar entry with mask 2 OPENS the static window (it reserves no column, so an empty window
     is legal); the first command of the next calendar CLOSES it (close wins; both on one edge = an image error, fault).  A word still waiting at the close, or waiting
     16,383 edges (no window in the image, or the last layer), raises the existing sticky command fault.
Also in 1: the idle order of the per-bank refresh (parameters only), so that a round cannot end on the K banks during the K pass.
The image must start the K reads late enough after the layer go for a bank refresh that began just before it.
"""
import json
import os
import shutil
import sys

EDITS = {
    'qkd_ctrl_pc_nc.sv': [
        ("else if (static_owner_q) boot_win <= 1'b0;",
         "else if (static_v_q || (static_owner_q && !static_owner_d)) boot_win <= 1'b0; else if (srslot_q) boot_win <= 1'b1;   // RF4: close wins"),
        ("            if((static_owner_q&&tc_v)||",
         "            if(static_owner_d&&boot_win&&static_v_q&&(s_pending||c_v))f_cmd<=1'b1;   // RF4: a static word was not served in its window\n"
         "            if(srslot_q&&static_v_q)f_cmd<=1'b1;                                     // RF4: image error, a window opens on the edge of a calendar command\n"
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
        for a, b in pairs:
            if s.count(a) != 1:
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

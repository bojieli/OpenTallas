#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: the KV PC cores read only the rows of the running context (qkd_kvs_pcc, qkd_kvs_pcf and their head forms).

usage: rf_kv5_context.py [OUT_ROOT]      (default results/kv_host_regen_1/rtl_rf5)
Sources: rtl_rf4 for pcc, rtl_rf3 for pcf.  Ports of the cores: none added, removed or moved.
Fault cured: a core always read 256 K and 256 V rows a layer while the landing group pops only the rows of the context, in the
order of the context; every context the image was not built for ended in a landing fault or in wrong rows.
  pcc  1. the PC calendar is qkd_controller_context_calendar with its context descriptors on: row counts and K order follow the
          context of the pass, which the landing group puts on the idle boot data lines (qkd_static_kv_boot_cdc_ctx).
       2. the counts are registered: go is used CTX_LATE = 2 edges later, so an event's first pin edge is go + start + 4
          (compiler: pin_edges 4).
       3. the pause between two K segments on one bank group follows the clock: 4 edges at 833 ps (3 at 1024 ps).
  both 5. register copies for timing, no edge added (rf_kv5_copies.py).
  pcc  6. the embedding endpoint holds two reads (rf_kv5_two_reads.py).
       7. a second set of register copies, no edge added (rf_kv5_copies2.py).
  pcf  4. the front releases a last block of fewer than 8 rows once nothing has landed for 4 edges.
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rf_kv5_copies as COPIES  # noqa: E402
import rf_kv5_two_reads as TWO_READS  # noqa: E402
import rf_kv5_copies2 as COPIES2  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
REGEN = 'results/kv_host_regen_1'
LEAF = 'rtl/qwen_sys/static_kv_20261014'
SRC = dict(qkd_kvs_pcc='rtl_rf4', qkd_kvs_pcc_h_head_p='rtl_rf4', qkd_kvs_pcf='rtl_rf3', qkd_kvs_pcf_h_head_p='rtl_rf3')
GROUP_OF_PC = (4, 5, 0, 1, 2, 3, 6, 7)          # kv_static_die.ORDER: landing group of pc[4:2]

CALENDAR = [
    ('#(parameter integer REFRESH_ROOTS=0,CONTEXT_DESC=1,N=16, ROW0=64, MUT=0)(',
     '#(parameter integer REFRESH_ROOTS=0,CONTEXT_DESC=1,N=16, ROW0=64, MUT=0,CORE_CLOCK=0)('),
    ('output reg static_cmd_owner,', 'output wire static_cmd_owner,output wire [5:0] static_layer,'),
    (' (* keep *) reg rn;\n',
     ' initial if(ROW0!=64)$fatal(1,"static_cmd_owner reads active_row[6]: ROW0 must be 64");\n'
     ' assign static_cmd_owner=active_row[6];   // as in the rf4 calendar: same reset, same load\n'
     ' assign static_layer=active_row[5:0];   // the running layer, for the check of late static writes (rf4)\n'
     ' (* keep *) reg rn;\n'),
    (' reg [13:0] ctx_q;reg [1:0] stack_q;reg [2:0] group_q;\n',
     ' // RF5: ctx_t arrives one edge after go; ctx_q one edge later, counts one more: go is used CTX_LATE edges after its capture.\n'
     ' // epoch, layer and context hold for the whole pass, so they need no delay of their own.\n'
     ' reg [13:0] ctx_q;reg [1:0] stack_q;reg [2:0] group_q;reg go_c,go_n;\n'),
    (' wire [8:0] nk,nv;wire [7:0] k0;wire kb;\n',
     ' wire [8:0] nk_c,nv_c;wire [7:0] k0_c;wire kb_c;reg [8:0] nk,nv;reg [7:0] k0;reg kb;reg ctx_bad;\n'
     ' always @(posedge hck)begin nk<=nk_c;nv<=nv_c;k0<=k0_c;kb<=kb_c;ctx_bad<=ctx_q==0||ctx_q>8192;end\n'),
    ('.count(nk),.k_count0(k0),.k_order_b(kb)', '.count(nk_c),.k_count0(k0_c),.k_order_b(kb_c)'),
    ('.count(nv),', '.count(nv_c),'),
    ('if(!rn)begin we_q<=0;seal_q<=0;go_q<=0;end', 'if(!rn)begin we_q<=0;seal_q<=0;go_c<=0;go_n<=0;go_q<=0;end'),
    ('seal_q<=seal;go_q<=go;end', 'seal_q<=seal;go_c<=go;go_n<=go_c;go_q<=go_n;end'),
    ('qkd_static_kv_return_calendar raw_calendar(', 'qkd_static_kv_return_calendar #(.CORE_CLOCK(CORE_CLOCK)) raw_calendar('),
    (' static_cmd_owner<=0;static_cmd<=0;', ' static_cmd<=0;'),
    ('{13\'b0,layer_q};static_cmd_owner<=1;', '{13\'b0,layer_q};'),
    ('idle<=!(|live);', 'idle<=!(|live)&&!go_c&&!go_n;'),
    ('(ctx_q==0 || ctx_q>8192)', 'ctx_bad'),
    (' // Partial order-B K segments can repeat a bank group before tCCDL=3.\n',
     ' // Partial order-B K segments can repeat a bank group before tCCDL (3 edges at 1024 ps, 4 at 833 ps).\n'),
    ('bank_gap=active_k0[1:0]==1?2:active_k0[1:0]==2?1:0;',
     "bank_gap=active_k0[1:0]==0?0:CORE_CLOCK!=0?2'd0-active_k0[1:0]:active_k0[1:0]==1?2:active_k0[1:0]==2?1:0;"),
]

FRONT = [
    ('    wire ready = (MUT == 3) ? 1\'b1 : (MUT == 2) ? (filled >= C_BLK1) : (filled >= C_BLK);\n',
     '    // RF5: the last block of a pass may hold fewer than BLK rows.  It is released once no row has landed for 4 edges (rows of\n'
     '    // one block land at most 3 edges apart), so a block still landing waits as before.\n'
     '    reg [1:0] quiet;\n'
     '    always @(posedge pll_hbm or negedge hr) if (!hr) quiet <= 2\'d0; else quiet <= land_v ? 2\'d0 : (&quiet) ? quiet : quiet + 2\'d1;\n'
     '    wire full = filled >= C_BLK;\n'
     '    wire part = filled != 0 && (&quiet) && !land_v;\n'
     '    wire ready = (MUT == 3) ? 1\'b1 : (MUT == 2) ? (filled >= C_BLK1) : (full || part);\n'
     '    wire [AW:0] blen = (full || MUT != 0) ? C_BLK : filled;\n'
     '    reg [BW-1:0] clast;                     // last row of the running block\n'),
    ('sc == C_S1 && cnt == C_B1;', 'sc == C_S1 && cnt == clast;'),
    ('bs <= bs + C_BLK; end', "bs <= bs + blen; clast <= blen[BW-1:0] - 1'b1; end"),
    ('pending <= 0; emitting <= 0; cnt <= 0;', 'pending <= 0; emitting <= 0; cnt <= 0; clast <= C_B1;'),
]


def edit(text, pairs, name):
    for a, b in pairs:
        if text.count(a) != 1:
            sys.exit(f'{name}: anchor found {text.count(a)} times: {a[:80]}')
        text = text.replace(a, b)
    return text


def path_pcc(s):
    """the calendar instance of the PC path"""
    s = edit(s, [('qkd_controller_hbm_calendar #(.CORE_CLOCK(CORE_CLOCK),.N(16), .ROW0(64), .MUT(0)) u_calendar (',
                  'qkd_controller_context_calendar #(.CORE_CLOCK(CORE_CLOCK),.CONTEXT_DESC(1),.N(16), .ROW0(64), .MUT(0)) u_calendar (\n'
                  '        .ctx_t(cal_cfg_data[13:0]),     // RF5: idle boot data lines, the context of the pass from the landing group\n'
                  '        .cfg_stack(cfg_stack),\n'
                  '        .cfg_group(ctx_group),'),
                 ('qkd_ctrl_pc_host_static_nc #(.CORE_CLOCK(CORE_CLOCK),', 'qkd_ctrl_pc_host_static_nc #(.CONTEXT_DESC(1),.CORE_CLOCK(CORE_CLOCK),')],
             'qkd_static_kv_pc_path_nc.sv')
    i = s.index('    qkd_controller_context_calendar #(')
    pick = ' : '.join(f"pc[4:2] == 3'd{p} ? 3'd{g}" for p, g in enumerate(GROUP_OF_PC[:-1])) + f" : 3'd{GROUP_OF_PC[-1]}"
    return s[:i] + f'    wire [2:0] ctx_group = {pick};   // landing group of this PC (kv_static_die.ORDER)\n' + s[i:]


def path_pcf(s):
    i = s.index('module qkd_kv_hbm_elastic_front_mc_nc #(')
    j = s.index('endmodule', i)
    return s[:i] + edit(s[i:j], FRONT, 'qkd_kv_hbm_elastic_front_mc_nc') + s[j:]


def core(name, out):
    src = ROOT / REGEN / SRC[name] / name
    if out.exists():
        sys.exit(f'{out} exists')
    out.mkdir(parents=True)
    pcc = '_pcc' in name
    for f in sorted(src.iterdir()):
        if pcc and f.name == 'qkd_controller_hbm_calendar.sv':
            continue
        shutil.copyfile(f, out / f.name)
    p = out / 'qkd_static_kv_pc_path_nc.sv'
    p.write_text((path_pcc if pcc else path_pcf)(p.read_text()))
    if pcc:
        cal = (ROOT / LEAF / 'qkd_controller_context_calendar.sv').read_text()
        (out / 'qkd_controller_context_calendar.sv').write_text(edit(cal, CALENDAR, 'qkd_controller_context_calendar.sv'))
        shutil.copyfile(ROOT / LEAF / 'qkd_kv_context_shape.sv', out / 'qkd_kv_context_shape.sv')
    COPIES.apply(out, pcc)
    if pcc:
        TWO_READS.apply(out)
        COPIES2.apply(out)
    # the core json names every source file; a kit follows that list, so it must name the files of this folder
    j = out / f'{name}_core.json'
    a, b = f'{REGEN}/{SRC[name]}/{name}/', f'{REGEN}/rtl_rf5/{name}/'
    s = j.read_text().replace(a, b)
    if pcc:
        s = edit(s, [(f'  "{b}qkd_controller_hbm_calendar.sv",\n',
                      f'  "{b}qkd_controller_context_calendar.sv",\n  "{b}qkd_kv_context_shape.sv",\n')], j.name)
    j.write_text(s)
    missing = [f for f in json.loads(s)['files'] if f.startswith(REGEN) and not (f.startswith(b) and (out / Path(f).name).is_file())]
    if missing:
        sys.exit(f'{j}: files outside this core folder: {missing[:3]}')


def main(root):
    for name in SRC:
        core(name, Path(root) / name)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / REGEN / 'rtl_rf5')

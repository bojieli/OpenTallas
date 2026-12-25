#!/usr/bin/env python3
"""S81-RTL-MAIN 2026-12-25: QC glue, cure of the setup groups arm D left open (stage 5, on top of mk_glue_repair.py --all, mk_glue_cal23.py and
mk_glue_armd.py in OUT_DIR, before mk_glue_start_out.py).  One switch per group, all off by default; every edit is an `ifdef, so without
a switch the preprocessed text is arm D's (run_glue_stages.sh checks that).  Data, token and calendar cycles: unchanged with every switch.
  OT_QC_GS_REC   record checks that depend on the received word alone are registered with the word (qfd_sf_rx_pre, qfd_sf_rx_img), the record
                 port is qfd_sys_face_record_port_n32p, the boot FSM has its own copies of BEGIN / AUTH.                     0 cycles
  OT_QC_GS_HEAD  descriptor owner decode registered with the descriptor: qfd_mu_head_context_tx_lctx32p.                       0 cycles
  OT_QC_GS_GO    first-token count == 1 and the token calendar's END pre-decoded (0 cycles); the token start reads the face fault from one
                 register: a fault blocks a token start ONE CYCLE LATER than before.
  OT_QC_GS_EMB   row-header slot pre-decoded in the E calendar, header / reserved checks registered with the word (0 cycles); emb_fault
                 (sticky) is set ONE CYCLE LATER.
OT_QC_GS_LINK and OT_QC_GS_MUF are in the shared link / observer sources, not here.
usage: mk_glue_stages.py OUT_DIR"""
import os
import re
import sys

O = sys.argv[1]


def rd(n):
    return open(os.path.join(O, n)).read()


def wr(n, s):
    open(os.path.join(O, n), 'w').write(s)


def sub(s, a, b):
    if s.count(a) != 1:
        raise SystemExit(f'mk_glue_stages: {s.count(a)} x {a[:80]!r}')
    return s.replace(a, b, 1)


def alt(s, a, sw, new):
    """`ifdef sw / new / `else / a / `endif, whole lines"""
    assert a.endswith('\n') and new.endswith('\n')
    if s.count('\n' + a) != 1:
        raise SystemExit(f'mk_glue_stages: line not unique: {a[:80]!r}')
    return s.replace('\n' + a, f'\n`ifdef {sw}\n{new}`else\n{a}`endif\n', 1)


def add(s, a, sw, new):
    """the block `ifdef sw / new / `endif before line a"""
    if s.count('\n' + a) != 1:
        raise SystemExit(f'mk_glue_stages: line not unique: {a[:80]!r}')
    return s.replace('\n' + a, f'\n`ifdef {sw}\n{new}`endif\n{a}', 1)


# ------------------------------------------------------------------------------------------------------------------- calendars
m = rd('ot_qwen_d2d_cal_sysface32_rr2.sv')
m = sub(m, '  output wire [2:0] ev_res_r\n', '''`ifdef OT_QC_GS_GO
  output wire [1:0] ev_end_r,
`endif
`ifdef OT_QC_GS_EMB
  output wire [9:0] ev_hdr_r,
`endif
  output wire [2:0] ev_res_r
''')
m = add(m, 'endmodule\n(* keep_hierarchy="yes" *)\nmodule ot_qwen_evres_ff', 'OT_QC_GS_GO',
        '''  // S81-RTL-MAIN 12-25: ev_end_r[k] == (ev_v && ev_port==3'd1 && ev_beat[2]) every cycle (same edge and reset as ev_v)
  genvar gend;
  generate for(gend=0;gend<2;gend=gend+1) begin: g_evend
    ot_qwen_evdec_ff #(.PORT(3'd1),.M(9'h004),.V(9'h004)) u_ff(.ck(ck),.rst_n(rst_n[0]),.fire(!halt_k[5]&&!start_k[5]&&fire),.port(cur[16:14]),.arg({cur[13:10],bcur}),.q(ev_end_r[gend]));
  end endgenerate
''')
m = add(m, 'endmodule\n(* keep_hierarchy="yes" *)\nmodule ot_qwen_evres_ff', 'OT_QC_GS_EMB',
        '''  // S81-RTL-MAIN 12-25: ev_hdr_r[k] == (ev_v && ev_port==3'd6 && ev_kind[1] && {ev_kind[0],ev_beat}==0) every cycle: the row header's slot
  genvar ghdr;
  generate for(ghdr=0;ghdr<10;ghdr=ghdr+1) begin: g_evhdr
    ot_qwen_evdec_ff #(.PORT(3'd6),.M(9'h07f),.V(9'h040)) u_ff(.ck(ck),.rst_n(rst_n[0]),.fire(!halt_k[5]&&!start_k[5]&&fire),.port(cur[16:14]),.arg({cur[13:10],bcur}),.q(ev_hdr_r[ghdr]));
  end endgenerate
''')
DEC = '''(* keep_hierarchy="yes" *)
module ot_qwen_evdec_ff #(parameter [2:0] PORT=0, parameter [8:0] M=0, V=0)(input wire ck,rst_n,fire,input wire [2:0] port,input wire [8:0] arg,output reg q);
  always @(posedge ck or negedge rst_n)
    if(!rst_n) q<=1'b0; else q<=fire&&port==PORT&&((arg&M)==V);
endmodule
'''
m = m.rstrip('\n') + '\n`ifdef OT_QC_GS_GO\n `define OT_QC_GS_EVDEC\n`endif\n`ifdef OT_QC_GS_EMB\n `define OT_QC_GS_EVDEC\n`endif\n`ifdef OT_QC_GS_EVDEC\n' + DEC + '`endif\n'
wr('ot_qwen_d2d_cal_sysface32_rr2.sv', m)

s = rd('qfd_syscal_lctx3_rr2.sv')
s = sub(s, ' output wire running,fault,output wire[2:0]ev_res_r\n', '''`ifdef OT_QC_GS_GO
 output wire[1:0]ev_end_r,
`endif
`ifdef OT_QC_GS_EMB
 output wire[9:0]ev_hdr_r,
`endif
 output wire running,fault,output wire[2:0]ev_res_r
''')
s = add(s, ' .ck(ck),.rst_n(rst_n),.cfg_we(cfg_we)', 'OT_QC_GS_GO', ' .ev_end_r(ev_end_r),\n')
s = add(s, ' .ck(ck),.rst_n(rst_n),.cfg_we(cfg_we)', 'OT_QC_GS_EMB', ' .ev_hdr_r(ev_hdr_r),\n')
wr('qfd_syscal_lctx3_rr2.sv', s)

# ------------------------------------------------------------------------------------------------------------------- face core
c = rd('qfd_sys_face_lctx3_core.sv')
c = add(c, '    input wire [44:0] input_source_copies,\n', 'OT_QC_GS_REC', '''    // registered by the wrapper on the edge of rx_payload: {CONTEXT, 3 x AUTH, BEGIN} of qfd_sf_rx_pre, 3 copies of prog_rx_v, qfd_sf_rx_img
    input wire [4:0] gs_pre, input wire [2:0] gs_rxv, input wire gs_img,
    output wire gs_pn_sel, output wire [79:0] gs_pn, gs_prog,
''')
c = add(c, '    input wire [44:0] input_source_copies,\n', 'OT_QC_GS_HEAD', '    input wire [11:0] gs_desc_we,         // registered with the descriptor: descriptor_v && owner == u, three copies per user\n')
c = add(c, '    input wire [44:0] input_source_copies,\n', 'OT_QC_GS_EMB', '    input wire [1:0] gs_emb,              // registered with rx_payload: [0] reserved bits set, [1] not a row header\n')
# record port
c = alt(c, '    wire[38:0]record_copies;\n', 'OT_QC_GS_REC', '''    wire[47:0]record_copies;
    assign record_copies[47:39]={gs_img,gs_rxv,gs_pre};
    wire [15:0] gs_pn_e; wire [63:0] gs_pn_d;
    assign gs_pn = {gs_pn_d, gs_pn_e};
    assign gs_prog = {rp_program_digest, rp_program_epoch};
''')
c = alt(c, '    qfd_sys_face_record_port_n32 u_record (\n', 'OT_QC_GS_REC', '''    qfd_sys_face_record_port_n32p u_record (
        .rx_pre({gs_pre[4], gs_pre[1], gs_pre[0]}), .rx_img(gs_img), .pn_sel(gs_pn_sel), .pn_epoch(gs_pn_e), .pn_digest(gs_pn_d),
''')
# boot FSM: own copies of BEGIN / AUTH
i = c.index('    wire        boot_row = dq_boot && st == S_BOOT;\n')
j = c.index("            if (dq_prog && rom_qr[71:64] != 8'd0) prog_fault <= 1'b1;\n", i)
fsm = c[i:j]
if len(re.findall(r'\bbegin_v\b', fsm)) != 4 or len(re.findall(r'\brp_auth_v\b', fsm)) != 3:
    raise SystemExit('mk_glue_stages: boot FSM changed')
fsm = re.sub(r'\brp_auth_v\b', '`OT_QC_FSM_AUTH', re.sub(r'\bbegin_v\b', '`OT_QC_FSM_BEGIN', fsm))
c = c[:i] + '''`ifdef OT_QC_GS_REC
`define OT_QC_FSM_BEGIN fsm_begin_v
`define OT_QC_FSM_AUTH fsm_auth_v
    // own copies of the record port's begin_v / auth_v: same D, same edge, same reset age (its receive side has no other gate)
    wire fsm_begin_v, fsm_auth_v;
    ot_qc_gs_ff u_gs_begin(.ck(ck), .rst_n(rst_boot), .d(prog_auth_slot & prog_rx_v & gs_pre[0]), .q(fsm_begin_v));
    ot_qc_gs_ff u_gs_auth(.ck(ck), .rst_n(rst_boot), .d(prog_auth_slot & prog_rx_v & gs_pre[1]), .q(fsm_auth_v));
`else
`define OT_QC_FSM_BEGIN begin_v
`define OT_QC_FSM_AUTH rp_auth_v
`endif
''' + fsm + c[j:]
# head context transmitter
c = alt(c, '    qfd_mu_head_context_tx_lctx32 u_head_tx(.source_copies(head_copies),.rst_leaf(rst_forest[120+:40]),.tx_v_pub(head_tx_pub),\n',
        'OT_QC_GS_HEAD', '    qfd_mu_head_context_tx_lctx32p u_head_tx(.desc_we(gs_desc_we),.source_copies(head_copies),.rst_leaf(rst_forest[120+:40]),.tx_v_pub(head_tx_pub),\n')
# calendars' new outputs
c = add(c, '    qfd_syscal_lctx3_rr2 #(.NE(64)) u_cal_t (', 'OT_QC_GS_GO', '    wire [1:0] t_end_r;\n')
c = add(c, '    qfd_syscal_lctx3_rr2 #(.NE(64)) u_cal_t (', 'OT_QC_GS_EMB', '    wire [9:0] e_hdr_r;\n')
T = re.search(r'        \.start\(t_go\), \.start_seg.*\.ev_res_r\(t_res_r\)\);\n', c)[0]
c = alt(c, T, 'OT_QC_GS_GO', T.replace('        .start(t_go)', '        .ev_end_r(t_end_r), .start(t_go)'))
E = re.search(r'        \.start\(ecal_go\), \.start_seg.*\.fault\(e_cf\)\);\n', c)[0]
c = alt(c, E, 'OT_QC_GS_EMB', E.replace('        .start(ecal_go)', '        .ev_hdr_r(e_hdr_r), .start(ecal_go)'))
# token start
a = "    wire        e_go = ewait && ecnt == 32'd1;\n    wire        loop_go = ev_end && !halt;\n    assign t_go = (e_go || loop_go) && !face_fault_go;\n"
c = alt(c, a, 'OT_QC_GS_GO', '''    // e_go_q == (ewait && ecnt == 1), gs_end == ev_end: pre-decoded, same cycle.  gs_ff = face fault one register later (two copies)
    wire        gs_ewait_d1, e_go_q; wire [1:0] gs_ff;
    wire        gs_fault_now = face_fault_go_e | face_fault_go_l;
    assign gs_ewait_d1 = (fwd_epoch && !fe_q) ? first_ofs == 32'd1 : (ewait && ecnt == 32'd2);
    ot_qc_gs_ff u_gs_ego(.ck(ck), .rst_n(rst_loop), .d(gs_ewait_d1), .q(e_go_q));
    ot_qc_gs_ff u_gs_ff0(.ck(ck), .rst_n(rst_loop), .d(gs_fault_now), .q(gs_ff[0]));
    ot_qc_gs_ff u_gs_ff1(.ck(ck), .rst_n(rst_loop), .d(gs_fault_now), .q(gs_ff[1]));
    wire        e_go = e_go_q;
    wire        loop_go = ((MUT == 1) ? ev_end : t_end_r[0]) && !halt;
    wire        loop_go1 = ((MUT == 1) ? ev_end : t_end_r[1]) && !halt;
    assign t_go = (e_go || loop_go) && !gs_ff[0];
''')
a = re.search(r"    assign tcyc_go0  = .*\n    assign tcyc_d    = .*\n", c)[0]
c = alt(c, a, 'OT_QC_GS_GO', "    assign tcyc_go0  = tcyc_hold;\n    assign tcyc_d    = ((e_go || loop_go1) && !gs_ff[1]) ? 32'd0 : tcyc_hold;\n")
# embedding receive
a = '''            emb_word_v <= emb_rx_v;
            if (emb_rx_v !== emb_rx_slot) emb_fault <= 1'b1;
'''
b = '''            if (emb_fill_begin) row_v <= 1'b0;
        end
'''
i = c.index(a)
j = c.index(b, i)
old = c[i:j]
c = c[:i] + '''`ifdef OT_QC_GS_EMB
            emb_word_v <= emb_rx_v;
            gs_emb_bad <= (emb_rx_v !== emb_rx_slot) || (emb_rx_v && (gs_emb[0] ||
                          (e_hdr_r[9] ? (is_rope || gs_emb[1]) : (!row_v || r_tok != row_tok || (is_rope && r_word >= 8)))));
            if (gs_emb_bad) emb_fault <= 1'b1;
            if (emb_rx_v) begin
                if (e_hdr_r[8]) begin
                    row_v <= 1'b1; row_tok <= r_tok; row_ep <= rx_payload[47:32];
                    emb_word_scale <= 1'b1; emb_word_index <= 6'd0; emb_word_token <= r_tok; emb_word_epoch <= rx_payload[47:32];
                end else begin
                    emb_word_scale <= is_rope;
                    emb_word_index <= is_rope ? r_word + 6'd1 : ((MUT == 2) ? r_word + 6'd1 : r_word);
                    emb_word_token <= r_tok; emb_word_epoch <= row_ep;
                end
            end
`else
''' + old + '`endif\n' + c[j:]
a = "            row_v <= 1'b0; row_tok <= 18'd0; row_ep <= 16'd0; emb_fault <= 1'b0;\n"
c = sub(c, a, a + "`ifdef OT_QC_GS_EMB\n            gs_emb_bad <= 1'b0;\n`endif\n")
c = add(c, '    always @(posedge ck or negedge rst_emb) begin\n        if (!rst_emb) begin\n            emb_word_v', 'OT_QC_GS_EMB',
        "    reg gs_emb_bad;                               // this word or slot is bad; emb_fault follows one cycle later (needs ROPE 1: the wrapper checks it)\n")
a = '        ot_qc_ishdr #(.ROPE(ROPE)) u (.ev_embw(ev_embw), .ea6(ea[6]), .ea50(ea[5:0]), .y(is_hdr_c[gh]));\n'
c = alt(c, a, 'OT_QC_GS_EMB', '        assign is_hdr_c[gh] = e_hdr_r[gh];\n')
c = c.rstrip('\n') + '''
`ifdef OT_QC_GS_REC
 `define OT_QC_GS_FF
`endif
`ifdef OT_QC_GS_GO
 `define OT_QC_GS_FF
`endif
`ifdef OT_QC_GS_HEAD
 `define OT_QC_GS_FF
`endif
`ifdef OT_QC_GS_FF
// one register behind its own boundary: synthesis must not merge equal copies
(* keep_hierarchy = "yes" *)
module ot_qc_gs_ff(input wire ck, rst_n, d, output reg q);
    always @(posedge ck or negedge rst_n) if (!rst_n) q <= 1'b0; else q <= d;
endmodule
(* keep_hierarchy = "yes" *)
module ot_qc_gs_cp(input wire ck, d, output reg q);
    always @(posedge ck) q <= d;
endmodule
`endif
'''
# face_fault_go of arm D is unused with OT_QC_GS_GO (synthesis drops it); it stays for the default form
wr('qfd_sys_face_lctx3_core.sv', c)

# ------------------------------------------------------------------------------------------------------------------- wrapper
w = rd('qfd_sys_face_lctx3_wrapped.sv')
k = w.index('  qfd_sys_face_lctx3_core #(')
inst = re.search(r'  qfd_sys_face_lctx3_core #\((?:[^()]|\([^()]*\))*\) *u_ot_pr_core *\(', w[k:])
if not inst:
    raise SystemExit('mk_glue_stages: wrapper instance not found')
e = k + inst.end()
w = w[:k] + '''`ifdef OT_QC_GS_REC
 `define OT_QC_GS_PRE
`endif
`ifdef OT_QC_GS_EMB
 `define OT_QC_GS_PRE
`endif
`ifdef OT_QC_GS_PRE
  // S81-RTL-MAIN 12-25: terms of the received word alone, registered on the edge of rx_payload__ot_q from the same word (0 cycles)
  wire [4:0] gs_pre_d;
  qfd_sf_rx_pre u_gs_pre(.rx(rx_payload), .pre(gs_pre_d));
`endif
`ifdef OT_QC_GS_REC
  // equal registers stand each in its own kept module (ot_qc_gs_cp): a keep attribute on the register alone does not stop the merge
  wire [4:0] gs_pre_q;      // {CONTEXT, 3 x AUTH, BEGIN}: the copies qfd_sys_face_record_port_n32p loads
  wire [2:0] gs_rxv_q;
  ot_qc_gs_cp u_gs_pre_q[4:0](.ck(ck), .d({gs_pre_d[2],{3{gs_pre_d[1]}},gs_pre_d[0]}), .q(gs_pre_q));
  ot_qc_gs_cp u_gs_rxv_q[2:0](.ck(ck), .d({3{prog_rx_v}}), .q(gs_rxv_q));
  // the received record names the installed image: compared one register earlier with the held and with the arriving image
  wire [79:0] gs_pn, gs_prog; wire gs_pn_sel, gs_hold_d, gs_new_d;
  qfd_sf_rx_img u_gs_hold(.rx(rx_payload), .epoch(gs_prog[15:0]), .digest(gs_prog[79:16]), .img(gs_hold_d));
  qfd_sf_rx_img u_gs_new(.rx(rx_payload), .epoch(gs_pn[15:0]), .digest(gs_pn[79:16]), .img(gs_new_d));
  wire gs_hold_q, gs_new_q, gs_sel_q;
  ot_qc_gs_cp u_gs_hold_q(.ck(ck), .d(gs_hold_d), .q(gs_hold_q));
  ot_qc_gs_cp u_gs_new_q(.ck(ck), .d(gs_new_d), .q(gs_new_q));
  ot_qc_gs_cp u_gs_sel_q(.ck(ck), .d(gs_pn_sel), .q(gs_sel_q));
  wire gs_img = gs_sel_q ? gs_new_q : gs_hold_q;
`endif
`ifdef OT_QC_GS_EMB
  (* keep="true",dont_touch="true" *) reg [1:0] gs_emb_q;
  always @(posedge ck) gs_emb_q <= gs_pre_d[4:3];
`endif
`ifdef OT_QC_GS_HEAD
  wire [11:0] gs_desc_we_q;
  wire [3:0]  gs_desc_we_d = head_descriptor_v ? (4'd1 << head_descriptor_tag[44:43]) : 4'd0;
  ot_qc_gs_cp u_gs_desc_we_q[11:0](.ck(ck), .d({{3{gs_desc_we_d[3]}},{3{gs_desc_we_d[2]}},{3{gs_desc_we_d[1]}},{3{gs_desc_we_d[0]}}}), .q(gs_desc_we_q));
`endif
''' + w[k:e] + '''
`ifdef OT_QC_GS_REC
    .gs_pre(gs_pre_q),.gs_rxv(gs_rxv_q),.gs_img(gs_img),.gs_pn_sel(gs_pn_sel),.gs_pn(gs_pn),.gs_prog(gs_prog),
`endif
`ifdef OT_QC_GS_HEAD
    .gs_desc_we(gs_desc_we_q),
`endif
`ifdef OT_QC_GS_EMB
    .gs_emb(gs_emb_q),
`endif
    ''' + w[e:]
wr('qfd_sys_face_lctx3_wrapped.sv', w)
print('stages ok')

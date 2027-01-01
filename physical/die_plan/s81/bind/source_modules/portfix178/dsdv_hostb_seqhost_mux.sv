`timescale 1ns/1ps
`default_nettype none
// Exact interface of selected50a9 HWINmux→f873MU47→8afseqhost.
// All realMU/status pins preserved. Source-only, no physical/wholeprogrammeclaim.
//
// S81/PORTFIX-FLT 10-25 (S81 DECISION 4: each unit has ONE 1-bit sticky fault; detail status codes are dropped; the
// faults are reported to the host).  Port changes: t_mf[3:0], hostb_fault[2:0] and hb_job_active (= t_host[65], still
// in t_host) are no longer outputs; + the two 1-bit DIE FAULT RINGS (ot_s81_frs stops in the ring partitions):
//   sid_ro -> 16 C slice stops -> sid_ri        vid_ro -> 16 svc stops -> vid_ri
// The ring heads sid_ro / vid_ro launch this unit's own sticky fault (flop outputs).
// Own sticky fault own_f = OR of the former t_mf (MU hslot slot collision / off-calendar / RL return / config + hwin RX
// tag / late event / window config + static KS6 starter faults) and hostb_fault (HOSTB landing select / KS-HBE source
// faults); ring returns land in pin flops and latch sticky (sid_f, vid_f).
// DIE FAULT WORD -> HOST, in band on the existing host return t_host (-> s_7N lep THOST frames; also sampled whole into
// the s_0N HBC return record), 0 new lanes, 0 new frame kinds:
//   t_host = {alive [76], st 11 = {fault [75], wf 4 [74:71], sseq 6 [70:65]}, t_v [64], t_d 64 [63:0]}
//   [75] fault = core fault (sh_lk: ingest / host-sd / lane / issuer / wf) | sid_f | vid_f | own_f
//   [74] sid_f = sid ring (any C slice stop, or own_f via the ring head)
//   [73] vid_f = vid ring (any svc stop: irg / svc entries / pvso / etap / iqf / eng / phy_hbm feeders, or own_f)
//   [72] own_f = this unit's own fault (MU slot / window / KS starter / HOSTB source)
//   [71] core wf = OR of the former wf {rg_f, rg_drop, svc_f, vf} (the detail bits are dropped)
//   alive, sseq, t_v, t_d unchanged.  The lep sends a THOST frame on every change of t_host[76:65] (status-only
//   change merges into a pending t_v frame), so every newly set fault bit reaches the host as a frame; the bits are
//   sticky until the die reset (OWNER DECISION 13 wavefront: fault = control state, cleared by reset).
// Timing: [75:71] leave this wrapper's register one edge after the core's t_host register (fault / status bits only;
// t_v / t_d / sseq / alive keep their edges): 0 cycles on every data / host-return path.
module dsdv_hostb_seqhost_mux #(parameter integer HOSTB_ENABLE=0, STATIC_KS6=0,
 parameter integer STATIC_KS_SPAN=0, parameter [31:0] STATIC_KS_GRAPH_TAG=0,
 parameter integer FMUT=0) (   // FMUT (bench negative controls only): 1 ring heads not driven, 2 own bit dropped, 3 sid/vid swapped
    input  wire          ck,
    input  wire          rst_n,
    input  wire [7:0]    tap_k, sink_k,
    input  wire [275:0]  vi_s, output wire [275:0] vo_s,
    input  wire [275:0]  vi_n, output wire [275:0] vo_n,
    input wire select_hbe,input wire [514:0] hbe_f_host,input wire [52:0] starter_f_ks,
    input wire [2:0] hbe_ks_slot,
    output wire [52:0] engram_f_ks,
    output wire hb_starter_armed,
    input  wire [514:0]  f_host, output wire [76:0] t_host, input wire [3:0] f_lf,
`ifdef OT_S81_INBAND_HOST
    output wire [76:0]   r_host, output wire [53:0] r_kd,   // status and KIT for the s_0N return record, see IN-BAND HOST below
`endif
    input  wire [52:0]   f_ks,   output wire [53:0] t_kd,
    input  wire          sid_ri, vid_ri,   // fault ring ends (last C slice stop / last svc stop)
    output wire          sid_ro, vid_ro,   // fault ring heads (own sticky fault, registered)
    output wire [32:0]   s_j,    input  wire [1:0]  s_jd_w, s_jd_e,
    output wire [291:0]  s_hw_w, s_hw_e, input wire [8:0] s_hc_w, s_hc_e,
    input  wire [1:0]    st_rg_w, st_rg_e,
    output wire          cw_v, output wire [9:0] cw_a, output wire [255:0] cw_d,
    output wire [33:0]   mu_c_7n, mu_c_7s, mu_c_0n, mu_c_0s,
    output wire [10:0]   mu_rc_7n, mu_rc_7s, mu_rc_0n, mu_rc_0s,
    input  wire [31:0]   mu_rt_7n, mu_rt_0n
);
 wire [514:0] issue_host;wire [52:0] issue_ks;
 wire [53:0] kd;wire [76:0] t_core,t_st;wire [3:0] t_mf;wire [2:0] hostb_fault;   // former outputs, internal (bench taps)
 dsdv_hostb_source #(.HOSTB_ENABLE(HOSTB_ENABLE),.STATIC_KS6(STATIC_KS6),
 .STATIC_KS_SPAN(STATIC_KS_SPAN),.STATIC_KS_GRAPH_TAG(STATIC_KS_GRAPH_TAG)) u_source(
 .ck(ck),.rst_n(rst_n),.select_hbe(select_hbe),.upstream_fault(|t_mf),
 .f_host(f_host),.hbe_f_host(hbe_f_host),.f_ks(f_ks),.starter_f_ks(starter_f_ks),
 .hbe_ks_slot(hbe_ks_slot),.issue_host(issue_host),.issue_ks(issue_ks),
 .engram_f_ks(engram_f_ks),.hostb_fault(hostb_fault),.hb_starter_armed(hb_starter_armed));
 dsdv_seq_host_mux u_seqhost(.ck(ck),.rst_n(rst_n),.tap_k(tap_k),.sink_k(sink_k),.vi_s(vi_s),.vo_s(vo_s),.vi_n(vi_n),.vo_n(vo_n),
 .f_host(issue_host),.t_host(t_core),.f_lf(f_lf),.f_ks(issue_ks),.t_kd(kd),.t_mf(t_mf),.s_j(s_j),
 .s_jd_w(s_jd_w),.s_jd_e(s_jd_e),.s_hw_w(s_hw_w),.s_hw_e(s_hw_e),.s_hc_w(s_hc_w),.s_hc_e(s_hc_e),
 .st_rg_w(st_rg_w),.st_rg_e(st_rg_e),.cw_v(cw_v),.cw_a(cw_a),.cw_d(cw_d),
 .mu_c_7n(mu_c_7n),.mu_c_7s(mu_c_7s),.mu_c_0n(mu_c_0n),.mu_c_0s(mu_c_0s),
 .mu_rc_7n(mu_rc_7n),.mu_rc_7s(mu_rc_7s),.mu_rc_0n(mu_rc_0n),.mu_rc_0s(mu_rc_0s),.mu_rt_7n(mu_rt_7n),.mu_rt_0n(mu_rt_0n));
 // ---- die fault word (control state: one relayed reset leaf, cleared by the die reset wavefront)
`ifdef S81_HOSTB_LAND_OBS
 // S81-UNBLOCK-3 10-27 (opt-in, off by default): the SAME die fault-word register as its own leaf dsdv_hostb_dstat, so
 // that the clock-landing collector root (partition seqhost) binds the die's ACTUAL observer inputs (no new IO):
 //   vid_ri  (fault ring end, 1 bit)  -> pin flop -> sticky vid_f -> t_host[75] fault / [73] -> host THOST frame
 //   alive_i (= core t_host[76], 1 bit) -> t_host[76] alive, the die status the host waits on before it starts the
 //           stream (every change of t_host[76:65] is sent as a THOST frame) = the S81 START gate.
 // Without a collector both inputs carry their old nets and the register is the inline form below, bit-for-bit.
 dsdv_hostb_dstat #(.FMUT(FMUT)) u_dst(.ck(ck),.rst_n(rst_n),.sid_ri(sid_ri),.vid_ri(vid_ri),.alive_i(t_core[76]),
  .own_ev(|t_mf | (|hostb_fault)),.core_f(t_core[75]),.core_wf(|t_core[74:71]),.sid_ro(sid_ro),.vid_ro(vid_ro),
  .alive_o(t_st[76]),.st(t_st[75:71]));
 assign t_st[70:0]=t_core[70:0];
`else
 wire [0:0] frn;ot_rst_relay #(.REGIONS(1)) u_frr(.clk(ck),.rst_n_in(rst_n),.rst_n(frn));
 reg sid_q,vid_q,own_f,sid_f,vid_f,sid_h,vid_h;reg [4:0] st_q;
 always @(posedge ck or negedge frn[0])
  if(!frn[0])begin sid_q<=0;vid_q<=0;own_f<=0;sid_f<=0;vid_f<=0;sid_h<=0;vid_h<=0;st_q<=0;end
  else begin
   sid_q<=sid_ri;vid_q<=vid_ri;                                          // ring-end pin flops
   own_f<=own_f|(|t_mf)|(|hostb_fault);
   sid_f<=sid_f|sid_q;vid_f<=vid_f|vid_q;
   sid_h<=(FMUT==1)?1'b0:own_f;vid_h<=(FMUT==1)?1'b0:own_f;             // ring heads
   st_q<=(FMUT==3)?{t_core[75]|own_f|sid_f|vid_f,vid_f,sid_f,own_f,|t_core[74:71]}
                  :{t_core[75]|own_f|sid_f|vid_f,sid_f,vid_f,(FMUT==2)?1'b0:own_f,|t_core[74:71]};
  end
 assign sid_ro=sid_h;assign vid_ro=vid_h;
 assign t_st={t_core[76],st_q,t_core[70:0]};
`endif
 // IN-BAND HOST (S81-RTL-MAIN 12-26, off by default): OT_S81_INBAND_HOST, for a die whose host words come over the ring
 // (slice s_0N, hbe_f_host / starter_f_ks).  The die netlist sets HOSTB_ENABLE 1, select_hbe 1 and connects r_host / r_kd to
 // the s_0N return record (tools/s81_dv/host_receiver_id/set_sender.py); HOSTB_ENABLE 0 stops the elaboration.
 // The s_7N of such a die ends at ANOTHER s_7N, which takes any status / token / KIT frame as a sticky protocol fault, so
 // t_host and t_kd (to s_7N) stay 0.  r_host carries the same words at the same edges, and no status hold acts on it: the host
 // reads it only in the RETURN frame it asked for.  Host words and KS arrive one edge later (landing register).
 // r_kd holds the end report {1, token} of the last job, from one edge after t_kd would show it until the next start reaches the
 // sequencer.  t_kd is a pulse of one clock, and dsdv_hostb_return sends nothing if it samples without a valid report: the host
 // could not ask for the fault bits after a token.  A start in the same clock as a report wins: a missing RETURN frame is seen by
 // the host, a report of the job before would not be.
`ifdef OT_S81_INBAND_HOST
 assign t_host=77'd0;assign t_kd=54'd0;assign r_host=t_st;
 wire [0:0] krn;ot_rst_relay #(.REGIONS(1)) u_krr(.clk(ck),.rst_n_in(rst_n),.rst_n(krn));
 reg kh_v;reg [20:0] kh_t;
 always @(posedge ck or negedge krn[0])
  if(!krn[0])kh_v<=1'b0;else kh_v<=(kd[53]|kh_v)&~issue_ks[52];
 always @(posedge ck)if(kd[53])kh_t<=kd[52:32];
 assign r_kd={kh_v,kh_t,32'd0};
 generate if(HOSTB_ENABLE==0)begin:g_ib
  $error("dsdv_hostb_seqhost_mux: OT_S81_INBAND_HOST needs HOSTB_ENABLE 1, or no host word reaches the sequencer");
`ifndef YOSYS
  initial $fatal(1,"dsdv_hostb_seqhost_mux: OT_S81_INBAND_HOST with HOSTB_ENABLE 0");
`endif
 end endgenerate
`else
 assign t_kd=kd;
 // STATUS HOLD (S81-RTL-MAIN 12-25, off by default).  See dsdv_hostb_status_hold below.
 //   OT_S81_STATUS_HOLD_HOST     name only: t_host's status opens at the first host word that comes at least 8,000 clocks
 //                               after the reset release (ARM below), never by itself.  The die plan passes
 //                               define names without a value, so this is the form a plan row uses.
 //   OT_S81_STATUS_HOLD=<n>      with a value: 0 = the same, n >= 64 = after n clocks at the latest
 //   OT_S81_STATUS_HOLD without a value, or both names together: elaboration stops
`ifdef OT_S81_STATUS_HOLD_HOST
`ifdef OT_S81_STATUS_HOLD
 dsdv_hostb_status_hold #(.N(-2)) u_sthold(.ck(ck),.rst_n(rst_n),.host_v(f_host[0]),.d(t_st),.q(t_host));   // both names: stop
`else
 dsdv_hostb_status_hold #(.N(0),.ARM(8000)) u_sthold(.ck(ck),.rst_n(rst_n),.host_v(f_host[0]),.d(t_st),.q(t_host));
`endif
`elsif OT_S81_STATUS_HOLD
 dsdv_hostb_status_hold #(.N(`OT_S81_STATUS_HOLD)) u_sthold(.ck(ck),.rst_n(rst_n),.host_v(f_host[0]),.d(t_st),.q(t_host));
`else
 assign t_host=t_st;
`endif
`endif
endmodule

// S81-UNBLOCK-3 10-27: die fault-word register (moved unchanged from dsdv_hostb_seqhost_mux, opt-in S81_HOSTB_LAND_OBS).
// st = {fault, sid_f, vid_f, own_f, core wf} (FMUT 3: sid/vid swapped); alive_o = alive_i (0 cycles, as t_host[76]).
module dsdv_hostb_dstat #(parameter integer FMUT=0) (
    input  wire       ck, rst_n,
    input  wire       sid_ri, vid_ri,  // fault ring ends (vid_ri = clock-landing observer fault input)
    input  wire       alive_i,         // core alive (clock-landing observer ready input)
    input  wire       own_ev,          // this unit's fault events (|t_mf | |hostb_fault)
    input  wire       core_f, core_wf, // core t_host[75], |t_host[74:71]
    output wire       sid_ro, vid_ro,
    output wire       alive_o,
    output wire [4:0] st
);
 wire [0:0] frn;ot_rst_relay #(.REGIONS(1)) u_frr(.clk(ck),.rst_n_in(rst_n),.rst_n(frn));
 reg sid_q,vid_q,own_f,sid_f,vid_f,sid_h,vid_h;reg [4:0] st_q;
 always @(posedge ck or negedge frn[0])
  if(!frn[0])begin sid_q<=0;vid_q<=0;own_f<=0;sid_f<=0;vid_f<=0;sid_h<=0;vid_h<=0;st_q<=0;end
  else begin
   sid_q<=sid_ri;vid_q<=vid_ri;
   own_f<=own_f|own_ev;
   sid_f<=sid_f|sid_q;vid_f<=vid_f|vid_q;
   sid_h<=(FMUT==1)?1'b0:own_f;vid_h<=(FMUT==1)?1'b0:own_f;
   st_q<=(FMUT==3)?{core_f|own_f|sid_f|vid_f,vid_f,sid_f,own_f,core_wf}
                  :{core_f|own_f|sid_f|vid_f,sid_f,vid_f,(FMUT==2)?1'b0:own_f,core_wf};
  end
 assign sid_ro=sid_h;assign vid_ro=vid_h;assign alive_o=alive_i;assign st=st_q;
endmodule

// STATUS HOLD: without it the alive bit rises right after reset and the s_7N endpoint sends a status frame before any other
// die or the host has spoken.  In a start-up with two resets that frame crosses the links between the resets.
// Here the 12 status bits stay 0 until the host has sent a word OR N clocks have passed since this unit's reset release,
// then they follow their source (one edge later; t_v / t_d are not touched).  Bits set while held are sent at the end.
//  N > 0: time limit.  For a lane with a host at the other end: the host driver waits for the alive frame before it sends
//         (results/token_pass/ds_native_host_1106).  N has to be longer than the gap between the two resets.
//  N = 0: no limit, the host speaks first.  For a die whose s_7N pair A ends at ANOTHER s_7N (TP d+2 circuit, stage dies):
//         that end accepts ring / HOST / KS frames only and takes any status frame as a sticky protocol fault (perr).
//  ARM > 0: host words in the first ARM clocks after the release don't open it.  Until START (5,905 clocks after the release)
//         the landing rings show random words, and one with its valid bit set would open the lock.  With two resets the
//         first high time must be shorter than ARM (7,000, at most 7,500) and the host's first word later than ARM (9,000).
// N has no usable default: an empty value (.N() from a define without a value) stops the elaboration, and so does 1, which some
// tools give a define without a value.
module dsdv_hostb_status_hold #(parameter integer N=-1,ARM=0)(
    input  wire        ck, rst_n, host_v,
    input  wire [76:0] d,
    output wire [76:0] q
);
 localparam integer CW=N>0?$clog2(N+1):1;
 localparam integer AW=ARM>0?$clog2(ARM+1):1;
 generate if(N<0||(N>0&&N<64))begin:g_n
  $error("dsdv_hostb_status_hold: N must be 0 or >= 64; use OT_S81_STATUS_HOLD_HOST or OT_S81_STATUS_HOLD=<n>, not both");
`ifndef YOSYS
  initial $fatal(1,"dsdv_hostb_status_hold: bad N");   // simulators told to ignore elaboration errors stop here
`endif
 end endgenerate
 wire [0:0] rn;ot_rst_relay #(.REGIONS(1)) u_rr(.clk(ck),.rst_n_in(rst_n),.rst_n(rn));
 reg [CW-1:0] cnt;reg open_q;reg [11:0] st;
 wire armed;
 generate if(ARM>0)begin:g_arm
  reg [AW-1:0] acnt;reg armed_q;
  always @(posedge ck or negedge rn[0])
   if(!rn[0])begin acnt<=0;armed_q<=1'b0;end
   else if(!armed_q)begin acnt<=acnt+1'b1;armed_q<=acnt==AW'(ARM-1);end
  assign armed=armed_q;
 end else begin:g_noarm
  assign armed=1'b1;
 end endgenerate
 always @(posedge ck or negedge rn[0])
  if(!rn[0])begin cnt<=0;open_q<=1'b0;st<=12'd0;end
  else begin
   if(N>0&&!open_q)cnt<=cnt+1'b1;
   if((host_v&&armed)||(N>0&&cnt==CW'(N-1)))open_q<=1'b1;
   st<=open_q?d[76:65]:12'd0;
  end
 assign q={st,d[64:0]};
endmodule
`default_nettype wire

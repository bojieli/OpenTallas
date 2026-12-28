`timescale 1ns/1ps
// MU-QWEN-HOST 10-19: 4-user host plane, end to end (qkd_host_fullcontrol_observed MU 1: qkd_host_if_pins_observed
// MU_OUT 1 -> ot_host_if_pb2_observed, qkd_host_ctl_service_pins MU 1 -> qkd_host_ctl -> ot_qfd_pkgctl MU 1).
// Four requests (slots 0..3, different prompt and generation lengths) go through the real SQ DMA, prompt SRAM
// ({slot2, pos11}), step issue, the 8-die package controller and CQ DMA.  The die model answers every start (all 8
// dies, same word) a fixed 48 edges later, so steps of different users overlap.  Checks:
//   - every die start names its user on hc pos[17:16], the user's next position and the right input token (prompt
//     token, else that user's previous output), and a user never has two steps outstanding;
//   - at least 3 steps are outstanding at once (4 users, static issue, no credits);
//   - per user, the CQ entries are the generated tokens in order: slot, tag, position, token (FMT 1 split), tokens
//     generated, kind TOKEN then LAST with status LENGTH; 12 entries, 18 steps; no fault, no observer fault.
//
// Closed loop (DRC-FIX and KV-SIGN 12-25): the real token guard gets host_drained from this host's own host_idle.
//   +USERS=1|2|4  +MLAT=n edges of host memory latency  +SLOW 300 edges from host_idle to the guard  +CTRL host_drained tied to 1
//   +RSTMID power-on reset with steps open, then everything again   +CANCEL abort with a step stuck in the engine
// Fails if a step doesn't finish, or if host_idle is high while memory traffic is open or a finished token isn't committed.
module tb_host_idle_loop;
localparam D=8,NW=18,AW=24,NL=6,NU=4,LAT=48;
reg  ck_host, ck_csr, ck_rst, ck_ctl;
reg [2:0] die_id;
reg  por_n;
reg  s_awvalid; wire s_awready; reg [12:0] s_awaddr; reg s_wvalid; wire s_wready; reg [31:0] s_wdata; reg [3:0] s_wstrb;
wire s_bvalid; reg s_bready; wire [1:0] s_bresp; reg s_arvalid; wire s_arready; reg [12:0] s_araddr; wire s_rvalid;
reg  s_rready; wire [31:0] s_rdata; wire [1:0] s_rresp;
wire m_arvalid; reg m_arready; wire [63:0] m_araddr; wire [7:0] m_arlen; wire [2:0] m_arsize; reg m_rvalid; wire m_rready;
reg [63:0] m_rdata; reg [1:0] m_rresp; reg m_rlast; wire m_awvalid; reg m_awready; wire [63:0] m_awaddr; wire [7:0] m_awlen;
wire [2:0] m_awsize; wire m_wvalid; reg m_wready; wire [63:0] m_wdata; wire [7:0] m_wstrb; wire m_wlast; reg m_bvalid;
wire m_bready; reg [1:0] m_bresp;
wire irq;
reg [NL-1:0] link_up; reg [D-1:0] boot_done, boot_ok;
wire host_rst_n, link_rst_n, hbm_rst_n, boot_go, die_rst_n, sys_ready;
wire c_start; wire [NW-1:0] c_token, c_pos; wire [AW-1:0] c_kv_base; wire [1:0] c_gen;
reg [7:0] transport_fault, physical_fault; reg crom_fault; wire [31:0] fault_src;
wire pb_we, pb_re; wire [13:0] pb_waddr, pb_raddr; wire [17:0] pb_wdata; reg [17:0] pb_q; reg pb_fault;
reg [142:0] pr; wire [743:0] tk8; wire [92:0] ltk; assign tk8={8{ltk}}; reg [79:0] kst8; wire [181:0] hc;
reg service_abort=0, service_ready=1; reg [7:0] service_ready8=8'hff; reg [25:0] service_diag_raw=0; reg [31:0] service_status=0;
reg begin_tx_cr=0, begin_tx_available=0; reg [7:0] pending_ack8=0; reg [127:0] service_epoch8=0; reg service_fault=0;
reg ingest_permission=0;
wire begin_v; wire [15:0] begin_epoch; wire begin_available, begin_fault, epoch_busy, startup_allowed, package_abort;
wire cq_commit_v; wire [15:0] cq_client_tag; wire [7:0] cq_slot; wire [17:0] cq_pos, cq_token; wire [1:0] cq_kind; wire [3:0] cq_status;
wire step_issue_v; wire [15:0] step_client_tag; wire [7:0] step_slot; wire [17:0] step_pos;
wire step_retire_v, step_retire_cq; wire [15:0] step_retire_client_tag; wire [7:0] step_retire_slot; wire [17:0] step_retire_pos, step_retire_token;
wire host_idle, host_observer_fault;
reg peer_reset_request=0;
reg clk=0; always #0.4165 clk=~clk;
always @* begin ck_host=clk; ck_csr=clk; ck_rst=clk; ck_ctl=clk; end
qkd_host_fullcontrol_observed #(.T_LINK(200),.T_HBM(200),.WDOG(4000),.MU(1),.NSLOT(4),.PLB(11)) dut(.*);


integer nusr=4; initial if($value$plusargs("USERS=%d",nusr)); 
reg [299:0] hdly=0; always @(posedge clk) hdly<={hdly[298:0],host_idle};
wire hd = $test$plusargs("CTRL") ? 1'b1 : $test$plusargs("SLOW") ? hdly[299] : hdly[4];
reg stuck=0, cr_v=0; reg [58:0] cr_tag=0; reg [1:0] cr_gen=0; wire cr_done; integer crn=0, qk; always @(posedge clk) if(cr_done===1) crn<=crn+1; wire ctxo; wire rq_v; wire [58:0] rq_tag; wire [1:0] rq_gen; wire ep_fault; reg rs_v=0; reg [58:0] rs_tag=0; reg [1:0] rs_gen=0; reg [17:0] rs_tok=0; reg rq_cr=0;
reg [13:0] sq=0; always @(posedge clk) if(hc[38]) sq<=sq+1;
qkd_host_native_token_endpoint_cancel_mu #(.ENABLE_NATIVE(1),.MU(1)) u_ep(.ck(clk),.por_n(por_n),.rst_n(sys_ready),.hc(hc),.legacy_tk(93'd0),.image_ready(1'b1),
 .shared_epoch_valid(1'b1),.shared_epoch({sq,hc[17:16]}),.request_v(rq_v),.request_tag(rq_tag),.request_trace(),.request_gen(rq_gen),.request_token(),.request_pos(),.request_cr(rq_cr),.native_pr(),
 .result_v(rs_v),.result_tag(rs_tag),.result_gen(rs_gen),.result_done(1'b1),.result_fault(1'b0),.result_cause(4'd0),.result_token(rs_tok),.result_value(32'h3f800000),.result_cycles(32'd17),.result_cr(),
 .kv_drained(1'b1),.vm_drained(1'b1),.collective_drained(1'b1),.host_drained(hd),.collective_busy(1'b0),.kv_flush(1'b0),.recovery_clear(1'b0),
 .cancel_release_v(cr_v),.cancel_release_tag(cr_tag),.cancel_release_gen(cr_gen),.context_owned(ctxo),.cancel_released(cr_done),.local_tk(ltk),.protocol_fault(ep_fault));
always @(negedge clk) begin rq_cr=0; rs_v=0;
 if(rq_v===1) begin rq_cr=1; q_t[q_w%64]=cycles+LAT; q_u[q_w%64]=rq_tag[44:43]; q_g[q_w%64]=rq_gen; q_p[q_w%64]=rq_tag[18:6]; q_tag[q_w%64]=rq_tag; q_w=q_w+1; end
 else if(!stuck && q_r<q_w && q_t[q_r%64]<=cycles) begin rs_v=1; rs_tag=q_tag[q_r%64]; rs_tag[42:37]=6'd37; rs_gen=q_g[q_r%64]; rs_tok=otok(q_u[q_r%64],q_p[q_r%64]); q_r=q_r+1; end
end
reg [58:0] q_tag[0:63];
// per-user request
integer plen[0:NU-1], maxn[0:NU-1];
initial begin plen[0]=2; plen[1]=3; plen[2]=1; plen[3]=4; maxn[0]=3; maxn[1]=2; maxn[2]=4; maxn[3]=3; end
function automatic [17:0] ptok(input integer u, input integer i); ptok = 18'(256*(u+1) + i + 5); endfunction
function automatic [17:0] otok(input integer u, input integer p); otok = 18'(32'h20000 + u*4096 + p*5 + 3); endfunction

reg [63:0] mem[0:2047]; reg [17:0] prompt[0:8191];
integer mlat=1; initial if($value$plusargs("MLAT=%d",mlat)); reg rd_p=0; reg [63:0] rd_a; integer rd_t=0, wr_t=1;
// independent watch of host_idle, from pins and step events only
integer cq_pend=0, early_mem=0, early_cq=0, idle_run=0; reg hi_q=0; reg mem_q=0; reg mem_q2=0; reg mem_q3=0;
wire mem_open = m_arvalid||rd_p||m_rvalid||m_awvalid||m_wvalid||have_aw||have_w||m_bvalid;   // a request or answer is on its way at the pins
always @(posedge clk) if(!por_n) begin cq_pend<=0; mem_q<=0; mem_q2<=0; mem_q3<=0; end else begin
 mem_q<=mem_open; mem_q2<=mem_q; mem_q3<=mem_q2;
 cq_pend<=cq_pend+((step_retire_v&&step_retire_cq)?1:0)-(cq_commit_v?1:0);
 if(host_idle&&mem_open&&mem_q&&mem_q2&&mem_q3) early_mem=early_mem+1;     // open for 4 edges and still idle
 if(host_idle&&cq_pend>0) early_cq=early_cq+1;                             // a generated token is not yet committed
 if(host_idle&&outstanding>0) idle_run=idle_run+1;
end
reg [63:0] wa; reg have_aw=0, have_w=0; reg [63:0] wd;
integer cycles=0, starts=0, cq_writes=0, pb_writes=0, errors=0, d, outstanding=0, max_out=0, retires=0;
integer nxt[0:NU-1], busy[0:NU-1];
// die pipeline: report q[i] at t_rep[i]
integer q_t[0:63], q_u[0:63], q_p[0:63], q_g[0:63], q_w=0, q_r=0;
integer u, p;
always @(posedge clk) begin
 cycles<=cycles+1;
 if(pb_we) begin prompt[pb_waddr[12:0]]<=pb_wdata; pb_writes<=pb_writes+1; if(pb_waddr[13])begin errors=errors+1;$display("ERR prompt addr bit13");end end
 if(pb_re) pb_q<=prompt[pb_raddr[12:0]];
 if(m_rvalid && m_rready) m_rvalid<=0;
 if(m_arvalid && m_arready) begin rd_p<=1; rd_a<=m_araddr; rd_t<=1+($urandom%mlat); end
 else if(rd_p&&!m_rvalid) begin if(rd_t==0) begin m_rvalid<=1; m_rdata<=mem[rd_a>>3]; rd_p<=0; end else rd_t<=rd_t-1; end
 if(m_bvalid && m_bready) m_bvalid<=0;
 if(m_awvalid && m_awready) begin wa<=m_awaddr; have_aw<=1; end
 if(m_wvalid && m_wready) begin wd<=m_wdata; have_w<=1; end
 if(have_aw && have_w && wr_t!=0) wr_t<=wr_t-1;
 if(have_aw && have_w && wr_t==0) begin wr_t<=1+($urandom%mlat); mem[wa>>3]<=wd; have_aw<=0; have_w<=0; m_bvalid<=1; cq_writes<=cq_writes+1; end
end
// die model at the negedge (hc leaves pin flops)
always @(negedge clk) if (sys_ready) begin
 if (hc[38]) begin
  u = hc[17:16]; p = hc[15:0];
  if (busy[u] || p != nxt[u] || hc[35:18] !== ((p < plen[u]) ? ptok(u,p) : otok(u,p-1))) begin
   errors=errors+1; if(errors<6) $display("ERR start user %0d pos %0d/%0d busy %0d token %h", u, p, nxt[u], busy[u], hc[35:18]);
  end
  busy[u]=1; starts=starts+1; outstanding=outstanding+1; if(outstanding>max_out) max_out=outstanding;
 end
 if (step_retire_v) begin
  if (retires==0 || busy[step_retire_slot]==0 || cycles>3000) $display("  retire no %0d at cycle %0d, watchdog/abort %0d fault_src %h", retires+1, cycles, package_abort, fault_src);
  u = step_retire_slot;
  if (!busy[u] || step_retire_pos != nxt[u] || step_retire_token !== otok(u, nxt[u])) begin
   errors=errors+1; if(errors<6) $display("ERR retire slot %0d pos %0d/%0d token %h", u, step_retire_pos, nxt[u], step_retire_token);
  end
  busy[u]=0; nxt[u]=nxt[u]+1; outstanding=outstanding-1; retires=retires+1;
 end
 if (host_observer_fault || package_abort) begin errors=errors+1; if(errors<6) $display("ERR fault observer %0d abort %0d", host_observer_fault, package_abort); end
end
task tick; begin @(negedge clk); end endtask
task wr(input [12:0] a, input [31:0] v); integer n; begin
 tick; s_awaddr=a; s_wdata=v; s_awvalid=1; s_wvalid=1; n=0;
 while(!(s_awready && s_wready) && n<100) begin tick; n=n+1; end
 if(n==100) $fatal(1,"write timeout %h",a); tick; s_awvalid=0; s_wvalid=0;
 n=0; while(!s_bvalid && n<100) begin tick; n=n+1; end
 if(n==100) $fatal(1,"b timeout"); tick;
end endtask
task rd(input [12:0] a, output [31:0] v); integer n; begin
 tick; s_araddr=a; s_arvalid=1; n=0; while(!s_arready && n<100) begin tick; n=n+1; end
 tick; s_arvalid=0; n=0; while(!s_rvalid && n<100) begin tick; n=n+1; end
 if(n==100) $fatal(1,"read timeout"); v=s_rdata; tick;
end endtask
integer i, n, e, nent, steps_exp, ngen[0:NU-1], ent_seen[0:NU-1]; reg [31:0] v; reg [63:0] w0, w1; reg [17:0] tk;
integer again=0;
initial begin
 por_n=0; die_id=0; s_awvalid=0; s_awaddr=0; s_wvalid=0; s_wdata=0; s_wstrb=15; s_bready=1;
 s_arvalid=0; s_araddr=0; s_rready=1; m_arready=1; m_rvalid=0; m_rdata=0; m_rresp=0; m_rlast=1;
 m_awready=1; m_wready=1; m_bvalid=0; m_bresp=0; link_up=0; boot_done=0; boot_ok=0;
 transport_fault=0; physical_fault=0; crom_fault=0; pb_q=0; pb_fault=0; pr=0; kst8=0;
 for(i=0;i<2048;i=i+1) mem[i]=0;
 for(u=0;u<NU;u=u+1) begin nxt[u]=0; busy[u]=0; ngen[u]=0; ent_seen[u]=0; end
 repeat(8) tick; por_n=1; repeat(12) tick; link_up=63; repeat(15) tick;
 boot_done=255; boot_ok=255; repeat(12) tick; for(n=0;n<3000&&!sys_ready;n=n+1) tick; $display("boot ready after %0d more edges",n); if(!sys_ready) $fatal(1,"boot did not ready");
 rd(13'h0004,v); $display("CAPS %h", v);
 // SQ at 0x100 (32 B entries), prompts at 0x400 + 0x40*u, CQ at 0x800 (16 B entries)
 for(u=0;u<NU;u=u+1) begin
  mem[32+4*u]   = {16'(maxn[u]), 16'(plen[u]), 16'(16'hA0 + u), 8'h01, 8'h01};
  mem[32+4*u+1] = 64'(32'h400 + 32'h40*u);
  mem[32+4*u+2] = 64'(u);
  mem[32+4*u+3] = 64'h0003ffff_0003ffff;
  for(i=0;i<plen[u];i=i+1)
   if(i%2==0) mem[128+8*u+i/2][31:0] = 32'(ptok(u,i)); else mem[128+8*u+i/2][63:32] = 32'(ptok(u,i));
 end
 wr(13'h010,32'h100); wr(13'h014,0); wr(13'h018,3); wr(13'h024,32'h800); wr(13'h028,0); wr(13'h02c,5); wr(13'h008,1); wr(13'h01c,nusr);
 if($test$plusargs("RSTMID")) begin n=0; while(starts<3&&n<3000) begin tick; n=n+1; end repeat(10) tick; $display("reset with %0d steps open",outstanding);
  por_n=0; link_up=0; boot_done=0; boot_ok=0; repeat(8) tick; m_rvalid=0; m_bvalid=0; have_aw=0; have_w=0; rd_p=0; for(i=256;i<400;i=i+1) mem[i]=0;
  starts=0; retires=0; outstanding=0; max_out=0; cq_writes=0; q_w=0; q_r=0; for(u=0;u<NU;u=u+1) begin nxt[u]=0; busy[u]=0; end
  por_n=1; repeat(12) tick; link_up=63; repeat(15) tick; boot_done=255; boot_ok=255; for(n=0;n<3000&&!sys_ready;n=n+1) tick;
  wr(13'h010,32'h100); wr(13'h014,0); wr(13'h018,3); wr(13'h024,32'h800); wr(13'h028,0); wr(13'h02c,5); wr(13'h008,1); wr(13'h01c,nusr); end
 if($test$plusargs("ABORT")) begin n=0; while(starts<3&&n<3000) begin tick; n=n+1; end repeat(10) tick; $display("abort with %0d steps open, idle %0d",outstanding,host_idle); service_abort=1; tick; service_abort=0; repeat(6000) tick;
  $display("ABORT users %0d: after 6000 cycles host_idle %0d, steps open %0d, guard still owns a step %0d, package_abort %0d, fault_src %h",nusr,host_idle,outstanding,ctxo,package_abort,fault_src); $finish; end
 if($test$plusargs("CANCEL")) begin n=0; while((q_w-q_r)<1&&n<3000) begin tick; n=n+1; end stuck=1; service_abort=1; repeat(200) tick;
  $display("  aborted: steps issued without result %0d, package_abort %0d, host_idle %0d, host in flight %0d", q_w-q_r, package_abort, host_idle, outstanding);
  for(qk=q_r;qk<q_w;qk=qk+1) begin cr_tag=q_tag[qk%64]; cr_tag[42:37]=6'd37; cr_gen=q_g[qk%64]; cr_v=1; tick; cr_v=0; n=0; i=crn; while(crn==i&&n<2000) begin tick; n=n+1; end end
  $display("CANCEL users %0d: released %0d of %0d, guard still owns a step %0d, guard fault %0d",nusr,crn,q_w-q_r,ctxo,ep_fault);
  if(crn!=q_w-q_r||ctxo!=0||ep_fault) $fatal(1,"FAIL cancel"); $display("PASS cancel"); $finish; end
 nent=0; steps_exp=0; for(u=0;u<nusr;u=u+1) begin nent=nent+maxn[u]; steps_exp=steps_exp+plen[u]+maxn[u]-1; end
 n=0; while(cq_writes<2*nent && n<20000) begin tick; n=n+1; end
 repeat(40) tick;
 $display("WATCH host_idle high: with memory traffic open %0d, with a token not committed %0d, with a step running %0d (cycles)", early_mem, early_cq, idle_run);
 $display("RESULT users %0d: steps started %0d retired %0d expected %0d, max outstanding %0d, guard fault %0d, end cycle %0d", nusr, starts, retires, steps_exp, max_out, ep_fault, cycles);
 if(cq_writes!=2*nent || starts!=steps_exp || retires!=steps_exp || outstanding!=0) begin
  errors=errors+1; $display("ERR counts cq_writes %0d/%0d starts %0d retires %0d / %0d outstanding %0d", cq_writes, 2*nent, starts, retires, steps_exp, outstanding);
 end
 if(early_mem!=0||early_cq!=0) begin errors=errors+1; $display("ERR EARLY host_idle"); end
 if(nusr>2&&mlat<=20&&!$test$plusargs("SLOW")&&max_out < 3) begin errors=errors+1; $display("ERR max outstanding %0d < 3", max_out); end
 // CQ: per user, generated positions plen-1 .. plen+max-2 in order
 for(e=0;e<nent;e=e+1) begin
  w0=mem[256+2*e]; w1=mem[256+2*e+1]; u=w0[11:4]; // slot8 at [15:8]? decode below
  u=w0[15:8];
  if(u>=NU) begin errors=errors+1; $display("ERR CQ %0d slot %0d", e, u); end
  else begin
   p=plen[u]-1+ent_seen[u]; tk={w1[49:48], w0[63:48]};
   if(w0[31:16]!==16'(16'hA0+u) || w0[47:32]!==16'(p) || tk!==otok(u,p) || w1[47:32]!==16'(ent_seen[u]+1) ||
      w0[2:1]!==((ent_seen[u]==maxn[u]-1)?2'd2:2'd1) || w0[7:4]!==((ent_seen[u]==maxn[u]-1)?4'd2:4'd0) || w0[0]!==1'b1) begin
    errors=errors+1; $display("ERR CQ %0d w0 %h w1 %h user %0d expect pos %0d token %h", e, w0, w1, u, p, otok(u,p));
   end
   ent_seen[u]=ent_seen[u]+1;
  end
 end
 for(u=0;u<nusr;u=u+1) if(ent_seen[u]!=maxn[u]) begin errors=errors+1; $display("ERR user %0d entries %0d/%0d", u, ent_seen[u], maxn[u]); end
 rd(13'h00c,v); if(v[1]) begin errors=errors+1; $display("ERR STATUS fault %h", v); end
 if(errors) begin $display("FAIL host MU_OUT errors=%0d starts %0d max_outstanding %0d", errors, starts, max_out); $fatal(1); end
 $display("PASS host MU_OUT users4 steps%0d CQ entries%0d per-user in order (slot/tag/pos/token/ngen/kind), hc user=pos[17:16], max outstanding %0d, no fault", starts, nent, max_out);
 $finish;
end
initial begin #1000000; $fatal(1,"timeout"); end
endmodule

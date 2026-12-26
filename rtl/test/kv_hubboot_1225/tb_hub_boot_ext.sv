`timescale 1ns/1ps
// CASE 0 clean | 1 image without the fields | 2 image 10 loaded twice | 3 functional reset while loading, then loaded again (today's core
// faults too) | 4 power-on reset while loading, then loaded again | 5 / 9 value out of range | 6 parity | 7 image 10 never loaded |
// 8 one field missing | 10 a field of the reserve used | 12 a 97th word (address 96) after the seal | 13 reserve bits without present.
// KV-HG 2026-12-25: complete KV boot (image 10, functional reset, images 1..9, 11, 12, 13, 0) through the real host loader,
// boot dispatcher and die configuration leaf, twice: A = today's image on the bare core, B = the image with the hub_C fields
// through qkd_kv_hub_boot_ext.  B must equal A one edge later at the core face and in every core output.
module tb_hub_boot_ext #(parameter integer MUT=0, parameter integer CASE=0);
 localparam integer NRST=43,NF=67,NW=95; localparam [63:0] SEAL=64'h514b5644_43464731;
 `include "kv_hub_boot_fields.svh"
 function automatic [10*NF-1:0] lim(input integer hi); lim=hi?KVHB_MAX:KVHB_MIN; endfunction
 localparam [NF-1:0] SG=KVHB_SGN;
 initial if(KVHB_NF!=NF)$fatal(1,"NF");
 reg ck=0,por_n=0,hrst=0,rst_n=0; always #1 ck=~ck;
 reg bi=0,wv=0,wd=0,sl=0,av=0; reg[3:0]tg=0; reg[10:0]pw=0; reg[3:0]dw=0; reg[9:0]wa=0; reg[63:0]da=0,db=0;
 wire[142:0]pa,pb,pc; wire[63:0]ga,gb,gc; wire[15:0]ea,eb,ec; wire[3:0]ta,tb,tc; wire ra,rb,fa,fb,rc,fc;
 qkd_host_program_loader_target #(.MU(1),.AGES(1)) la(.ck(ck),.rst_n(hrst),.begin_image(bi),.image_epoch(16'h77),.image_target(tg),.auth_target(tg),.replay_target(ta),.pw_count(pw),.dw_count(dw),
  .word_v(wv),.word_desc(wd),.word_addr(wa),.word_data(da),.seal(sl),.auth_v(av),.auth_epoch(16'h77),.auth_digest(ga),.execution_active(1'b0),.pr(pa),.program_ready(ra),.fault(fa),.digest(ga),.program_epoch(ea),.authorized_footer_valid(),.authorized_footer());
 qkd_host_program_loader_target #(.MU(1),.AGES(1)) lb(.ck(ck),.rst_n(hrst),.begin_image(bi),.image_epoch(16'h77),.image_target(tg),.auth_target(tg),.replay_target(tb),.pw_count(pw),.dw_count(dw),
  .word_v(wv),.word_desc(wd),.word_addr(wa),.word_data(db),.seal(sl),.auth_v(av),.auth_epoch(16'h77),.auth_digest(gb),.execution_active(1'b0),.pr(pb),.program_ready(rb),.fault(fb),.digest(gb),.program_epoch(eb),.authorized_footer_valid(),.authorized_footer());
 reg inj=0; wire[10*NF-1:0]f; wire ok,bad;
 qkd_kv_hub_boot_ext #(.MUT(MUT),.NF(NF),.FMIN(lim(0)),.FMAX(lim(1)),.FSGN(SG)) x(.ck(ck),.por_n(por_n),.i_pr(inj?{68'd0,1'b1,10'd96,64'd0}:pb),.i_target(tb),.i_ready(rb&&!bi),.i_fault(fb),.i_epoch(eb),.i_digest(gb),
  .o_pr(pc),.o_target(tc),.o_ready(rc),.o_fault(fc),.o_epoch(ec),.o_digest(gc),.f(f),.ok(ok),.bad(bad));
 reg[142:0]pa1; reg[3:0]ta1; reg ra1,fa1; reg[15:0]ea1; reg[63:0]ga1;
 always @(posedge ck)begin pa1<=pa;ta1<=ta;ra1<=ra&&!bi;fa1<=fa;ea1<=ea;ga1<=ga;end
 localparam integer CW=1+9+64+1+8+64+1+2+32+32+32+8+64+128+8+64+128+32+1+8+64+1+1+6+32+1+8+64+1+1+8+16+64; localparam integer DW=160*3+344+1+32+16+256+2;
 wire[CW-1:0]co[0:1]; wire[DW-1:0]dc[0:1]; wire[1:0]sr,cf;
 genvar g; generate for(g=0;g<2;g=g+1)begin:s
  wire dwe,dsl,dfl;wire[7:0]dad;wire[63:0]ddt;
  qkd_static_kv_boot_dispatch_mu_nc32 #(.DIECFG(1),.NRST(43),.LINKCFG(1),.ESCFG(1),.DIECAP(1),.AGES(1),.MU(1),.SRQ(2),.DSTG(1)) d(.ck(ck),.rst_n(rst_n),.boot_pr(g?pc:pa1),.boot_image_target(g?tc:ta1),.boot_image_ready(g?rc:ra1),.boot_image_fault(g?fc:fa1),
   .boot_image_epoch(g?ec:ea1),.boot_image_digest(g?gc:ga1),.execution_active(1'b0),.sink_applied({160{1'b1}}),.local_configured(3'b111),.sink_fault(1'b0),.diecfg_sealed(dsl),.diecfg_fault(dfl),
   .layer_we(co[g][0]),.layer_addr(co[g][1+:9]),.layer_data(co[g][10+:64]),.writer_we(co[g][74]),.writer_addr(co[g][75+:8]),.writer_data(co[g][83+:64]),.ownership_we(co[g][147]),.ownership_addr(co[g][148+:2]),.ownership_data(co[g][150+:32]),
   .landing_we(co[g][182+:32]),.front_we(co[g][214+:32]),.group_addr(co[g][246+:8]),.group_data(co[g][254+:64]),.controller_we(co[g][318+:128]),.controller_addr(co[g][446+:8]),.controller_data(co[g][454+:64]),.controller_last(co[g][518+:128]),.front_last(co[g][646+:32]),
   .diecfg_we(dwe),.diecfg_addr(dad),.diecfg_data(ddt),.link_cfg_tx_we(co[g][751]),.link_cfg_rx_we(co[g][752]),.link_cfg_addr(co[g][753+:6]),.link_cfg_data(co[g][759+:32]),.es_cfg_we(co[g][791]),.es_cfg_addr(co[g][792+:8]),.es_cfg_data(co[g][800+:64]),
   .setup_ready(sr[g]),.fault(cf[g]),.fault_code(co[g][866+:8]),.installed_epoch(co[g][874+:16]),.installed_isa_digest(co[g][890+:64]));
  assign co[g][678]=dwe;assign co[g][679+:8]=dad;assign co[g][687+:64]=ddt;assign co[g][864]=sr[g];assign co[g][865]=cf[g];
  qkd_kv_die_cfg_a_c32 #(.NRST(43),.CAP(1),.AGES(1)) c(.ck(ck),.por_n(por_n),.cfg_we(dwe),.cfg_addr(dad),.cfg_data(ddt),.ectl_a_cfg(dc[g][0+:160]),.ectl_b_cfg(dc[g][160+:160]),.ectl_c_cfg(dc[g][320+:160]),.rst_dly(dc[g][480+:344]),
   .fused_program_capability(dc[g][824]),.age_attn(dc[g][825+:32]),.age_pv(dc[g][857+:16]),.age_vport(dc[g][873+:256]),.sealed(dsl),.fault(dfl));
  assign dc[g][1129]=dsl;assign dc[g][1130]=dfl;
 end endgenerate
 integer diff_face=0,diff_core=0,diff_cfg=0,chg=0,cyc=0; reg[10*NF-1:0]fq;reg okq=0; reg cmp=0;
 always @(negedge ck)if(cmp&&rst_n)begin cyc=cyc+1;
  if({pc,tc,rc,ec}!=={pa1,ta1,ra1,ea1}||(tc!=10&&gc!==ga1)||fc!==fa1)diff_face=diff_face+1;
  if(co[0]!==co[1])diff_core=diff_core+1; if(dc[0]!==dc[1])diff_cfg=diff_cfg+1;
  if(okq&&f!==fq)chg=chg+1; fq=f;okq=ok; end
 reg[9:0]val[0:NF-1]; reg[63:0]ia[0:1023]; reg[23:0]up[0:NW-1]; integer i,k; reg[11:0]t;
 function automatic [11:0] enc(input[9:0]v); reg[10:0]a; begin a={1'b1,v};enc={~^a,a};end endfunction
 function automatic integer words(input integer q); case(q)0:words=1024;1:words=471;2:words=181;3:words=4;4,5:words=192;6,7,8,9,12:words=1024;10:words=96;11:words=66;default:words=8;endcase endfunction
 task load(input integer q,input integer stop); integer n; begin n=words(q); @(negedge ck);bi=1;tg=q;pw=n;dw=(q==0)?1:0;@(negedge ck);bi=0;
  for(i=0;i<n&&i<stop;i=i+1)begin da={$urandom,$urandom};
   if(q==10)da=(i<32)?($urandom&32'h7fff):(i<75)?($urandom&255):(i==75)?1:(i==76)?$urandom:(i<79)?($urandom&255):(i<95)?($urandom&65535):SEAL;
   if(q==11||q==3)da=da&64'hffffffff; if(q==12)da={46'd0,2'(i>>8),da[15:0]}; if(q==13)da={2'd1,38'd0,da[23:0]};
   db=da; if(q==10&&i<NW&&CASE!=1)db[63:40]=up[i]; wv=1;wd=0;wa=i;@(negedge ck);end
  wv=0; if(stop>=n)begin if(q==0)begin wv=1;wd=1;wa=0;da=64'h5;db=da;@(negedge ck);wv=0;wd=0;end sl=1;@(negedge ck);sl=0;repeat(2)@(negedge ck);av=1;@(negedge ck);av=0;
   k=0;while(!(ra&&rb)&&!(fa||fb)&&k<1200)begin @(negedge ck);k=k+1;end repeat(20)@(negedge ck);end end endtask
 task frst; begin rst_n=0;hrst=0;repeat(6)@(negedge ck);rst_n=1;hrst=1;repeat(12)@(negedge ck);end endtask
 integer q; initial begin
  for(i=0;i<NW;i=i+1)up[i]=0;
  for(i=0;i<NF;i=i+1)begin val[i]=lim(0)>>(10*i); t=(lim(1)>>(10*i)); val[i]=val[i]+($urandom%(((t[9:0]-val[i])&10'h3ff)+1)); if(CASE==5&&i==20)val[i]=64;
   if(CASE==9&&i==9)val[i]=-10'sd129; up[i/2][12*(i%2)+:12]=enc(val[i]); end
  if(CASE==6)up[7][3]=~up[7][3]; if(CASE==8)up[12][12+:12]=0; if(CASE==14)up[27][12+:12]=0;if(CASE==15)up[33][0+:12]=0;   /* 15: an image made before SERVICE_PAD got bit 10 (field 66 missing) */   /* 14: only D_RL_ADD (field 55) missing */ if(CASE==10)up[60][0+:12]=enc(5); if(CASE==13)up[60][0+:12]=12'h805;
  repeat(4)@(negedge ck);por_n=1;frst;cmp=1;
  if(CASE==4)begin load(10,40);cmp=0;por_n=0;frst;por_n=1;repeat(6)@(negedge ck);frst;cmp=1;end
  if(CASE==3)begin load(10,1024);frst;load(10,1024);end
  else if(CASE==11)begin @(negedge ck);load(10,1024);cmp=0;por_n=0;repeat(4)@(negedge ck);por_n=1;repeat(6)@(negedge ck);cmp=1;end
  else if(CASE!=7)load(10,1024);
  if(CASE==2)load(10,1024);
  if(CASE==12)begin @(negedge ck);inj=1;@(negedge ck);inj=0;repeat(10)@(negedge ck);end
  cmp=0;frst;cmp=1;
  for(q=1;q<=9;q=q+1)load(q,1024); load(11,1024);load(12,1024);load(13,1024);load(0,1024);
  repeat(50)@(negedge ck); k=0; for(i=0;i<NF;i=i+1)if(f[10*i+:10]!==val[i])k=k+1;
  $display("RESULT case=%0d mut=%0d cycles=%0d A(setup=%0d fault=%0d) B(setup=%0d fault=%0d ok=%0d bad=%0d hostfault=%0d) diff face=%0d core=%0d cfg=%0d wrong_fields=%0d changed_after_ok=%0d",CASE,MUT,cyc,sr[0],cf[0],sr[1],cf[1],ok,bad,fb,diff_face,diff_core,diff_cfg,k,chg);
  $finish; end
endmodule

`timescale 1ns/1ps
`default_nettype none
// S81 in-band host path, boot form with ONE netlist for every die (S81-RTL-MAIN 2026-12-25; COORD: same form as HEAD #1430,
// ot_s81hd_boot_ctx.sv, plus forwarding).  Selected by dsdv_hostb_stage_hbc #(.ID_RECORD(1)); 0 keeps dsdv_hbc1_loader.
//
// Differences to dsdv_hbc1_loader:
//  1. Stage and rank are not parameters.  The first complete record set (LOAD header, 512-bit body, COMMIT) that arrives after
//     reset sets them; they are held until the next reset.
//  2. No boot-clock dates.  The three records are accepted by order inside a window of 4,000 clocks each.  The date fields
//     [289:242] of LOAD and COMMIT are not compared.  The receiver epoch starts at the COMMIT that arrived, as before:
//     receiver_edge = seed + COMMIT_DELTA + 1 on the edge after the COMMIT (counted on until the set is decided).
//     The body check takes 4 clocks; a COMMIT that comes earlier waits.  The host leaves at least 4 clocks between two frames.
//  3. Once the identity is set, every host frame (kind 6) for ANOTHER die goes on to the next die, header and body, without a
//     book: LOAD / COMMIT records and HBE frames alike.  RETURN frames always go on.  One clock from ring_i to fwd_ring.
//  4. Before the identity is set nothing is accepted and nothing is sent on.  At any time an incomplete, foreign or damaged set
//     is dropped as a whole, boot_err is 1 until the next LOAD header (without identity: until a complete set) and the host can
//     send the set again.  While no set is active every HBE frame for this die is a fault in dsdv_hostb_rx (not configured).
//  5. A repeated set for this die with the same CRC and programme is dropped without effect (dup_seen).
//
//  6. LOAD and COMMIT carry the distance in header bits [297:290] (1 = the die that receives it).  Each die that sends a record on
//     lowers it by one.  A die takes only distance 1, so a die whose own set was lost cannot take the next die's.  0 is kept for the
//     head die's own set (ot_s81hd_boot_ctx refuses every other value, and does not count down); here 0 is a fault.
//  7. While records are being loaded (no HBE header since the last LOAD) a loose frame does not stop this die either: boot_err.
//     Once HBE headers have passed, a loose frame is fault 7.
//  boot_err reaches the die fault only after REPORT_WAIT clocks, so that a set sent again in time leaves no trace.
//
//  8. HOP_ALL 1 (T30 form, default 0 = unchanged): EVERY host frame carries distance and copy bit, job words a running number:
//       LOAD, COMMIT        distance [297:290]  copy [298]
//       HBE op 0..3         distance [412:405]  copy [413]   op 0 also: number [417:414] (0 for the first word after a COMMIT, +1 per word)
//     The copy bit is part of the die's identity (set by the first record set) and is compared in every die, so a word for copy B never
//     starts anything in its copy A twin and the other way round.  A frame is taken only at distance 1 and sent on only above 1, so every
//     frame ends after at most 255 dies.  A RETURN frame starts at 255; one that comes back to its own die is not sent on.
//     A job word with the number of the last one is dropped with its body (dup_seen); any other wrong number is fault 7.
//
// A body frame has no marker, so the frame after a LOAD header or an HBE op-0 header is that header's body.
// fault (sticky, only once the identity is set): 0 malformed LOAD  4 COMMIT without LOAD between jobs
//  6 LOAD of other content while a job runs or before the old context has ended  7 loose frame between jobs or wrong distance
module dsdv_hbc1_loader_id #(parameter integer BODY_WIN=4000, COMMIT_WIN=4000, COMMIT_DELTA=6, VARIABLE_WORDS=1, REPORT_WAIT=8191, HOP_ALL=0)(
 input wire ck,rst_n,input wire[1103:0]ring_i,input wire job_active,
 output wire[1103:0]local_ring,output reg[1103:0]fwd_ring,
 output wire[511:0]active_fields,output wire context_valid,context_valid_bk,
 output wire[47:0]receiver_edge,receiver_edge_bk,
 output wire[7:0]stage_id,output wire[1:0]rank_id,output wire copy_id,output wire id_set,boot_err,dup_seen,output wire[7:0]fault);
 localparam[1:0]IDLE=0,BODY=1,COMMIT=2;
 wire rn;(* keep_hierarchy="yes" *)ot_reset_sync #(.ASYNC_STAGES(2)) u_reset(.clk(ck),.async_rst_n(rst_n),.sync_rst_n(rn));
 reg[1:0]st;reg[7:0]f;reg valid,idv,berr,dups,dup_set,fpend,rpend,fskip,jobs,bout;reg[12:0]bw;reg[11:0]win;reg[2:0]chk;
 (* keep="true" *)reg[7:0]stage,c_stage;(* keep="true" *)reg[1:0]rank,c_rank;(* keep="true" *)reg[63:0]c_ident;
 wire hv=ring_i[0]&&ring_i[3:1]==3'd6;
 wire[511:0]p=ring_i[532:21];
 wire hbc=p[31:0]==32'h31434248&&p[35:32]==4'd1,hbe=p[31:0]==32'h31454248&&p[35:32]==4'd2;
 wire[3:0]op=p[39:36];
 reg copyb,c_copy;reg[3:0]num;reg numv;wire copyq=HOP_ALL!=0&&copyb;
 wire[7:0]hop=HOP_ALL!=0&&!hbc?p[412:405]:p[297:290];
 wire cpy=HOP_ALL!=0&&(hbc?p[298]:p[413]);
 wire hbc_rest=HOP_ALL!=0?|p[511:299]:|p[511:298];
 wire mine=p[47:40]==stage&&p[49:48]==rank&&cpy==copyq;
 wire raw=fpend||rpend||(st==BODY);                                  // this frame is a body, whatever it holds
 wire hdr=hv&&!raw;
 wire other=idv&&(hbc||hbe)&&(!mine||(hbe&&op==4'd3));
 wire own=hdr&&hbc&&!other;
 wire load=own&&op==4'd0,commit=own&&op==4'd1;
 wire hop_bad=HOP_ALL!=0?hdr&&other&&(hop<=1||mine):hdr&&other&&hbc&&hop<=1;                                   // host counted wrong: not sent on, reported
 wire fwd=hv&&(fpend||(hdr&&other));
 // own HBE frames that may not reach the receiver: wrong distance, or a job word with a wrong number
 wire own_hbe=HOP_ALL!=0&&hdr&&idv&&hbe&&!other;
 wire again=own_hbe&&hop==1&&op==4'd0&&numv&&p[417:414]==num-4'd1;
 wire refuse=own_hbe&&(hop!=1||(op==4'd0&&!again&&p[417:414]!=num));
 wire to_rx=hv&&idv&&(rpend||(hdr&&hbe&&!other&&!again&&!refuse));
 wire junk=hdr&&!own&&!(idv&&(other||hbe));
 assign local_ring={ring_i[1103:1],ring_i[0]&&(!hv||to_rx)};
 always@(posedge ck)begin
  fwd_ring[1103:1]<={571'd0,ring_i[532:1]};
  if(!fpend&&hbc)fwd_ring[21+290+:8]<=hop-8'd1;
  else if(!fpend&&HOP_ALL!=0)fwd_ring[21+405+:8]<=hop-8'd1;
 end
 // record banks
 (* keep="true" *)reg[95:0]expected,act_id;reg[511:0]shadow,active;
 wire[63:0]prog_in=p[241:178];
 wire load_shape=!hbc_rest&&hop==1&&p[65:50]==0&&p[81:66]==16'd512&&p[47:40]<8'd241&&(|p[177:114]);
 wire retire=valid&&!job_active&&st==IDLE&&receiver_edge>=active[393:346]+48'd3;
 wire same=valid&&{prog_in,p[113:82]}==act_id;
 wire start=load&&st==IDLE&&load_shape&&f==0&&(!valid||retire||same);
 always@(posedge ck)begin
  if(start)begin expected<={prog_in,p[113:82]};c_stage<=p[47:40];c_rank<=p[49:48];c_ident<=p[177:114];c_copy<=cpy;end
  if(hv&&st==BODY)shadow<=p;
 end
 // body and COMMIT checks, registered
 wire[31:0]crc_w;dsdv_hostb_crc512 u_crc(.d(shadow),.q(crc_w));
 reg[31:0]crc_q;reg crc_ok,shape_ok,prog_ok,who_ok;
 wire[47:0]seed=shadow[211:164],first_header=shadow[259:212],ks_capture=shadow[345:298],prev_input=shadow[393:346];
 wire[47:0]status_sample=shadow[441:394],return_send=shadow[489:442];wire[9:0]words=shadow[281:272];
 wire[13:0]span={(VARIABLE_WORDS!=0?words:10'd417)-10'd1,4'd0};
 reg[48:0]end_hdr,min_hdr;
 always@(posedge ck)begin
  end_hdr<={1'b0,first_header}+{35'd0,span}+49'd4;min_hdr<={1'b0,seed}+COMMIT_DELTA+49'd4;
  crc_q<=crc_w;crc_ok<=crc_q==expected[31:0];prog_ok<=shadow[163:100]==expected[95:32];
  // the identity must be the same in header and body; the body names the stage of its data stream, so only its range is checked
  who_ok<=shadow[497:490]<8'd241;
  shape_ok<=shadow[511:500]==0&&(VARIABLE_WORDS!=0?words!=0:words==10'd417)&&shadow[271:260]==12'd16&&shadow[289:282]==8'd4&&
   shadow[297:290]==8'd4&&!end_hdr[48]&&!min_hdr[48]&&{1'b0,first_header}>min_hdr&&{1'b0,ks_capture}>end_hdr&&
   prev_input>ks_capture&&status_sample<return_send&&return_send<prev_input;
 end
 wire body_ok=crc_ok&&prog_ok&&shape_ok&&who_ok;
 // COMMIT: compared when it arrives, decided when the body check is done as well
 reg cs,c_ok;reg[2:0]cwait;
 always@(posedge ck)if(commit&&st==COMMIT&&!cs)c_ok<=!hbc_rest&&(HOP_ALL==0||cpy==c_copy)&&hop==1&&p[65:50]==16'd1&&p[81:66]==0&&{prog_in,p[113:82]}==expected&&
   p[47:40]==c_stage&&p[49:48]==c_rank&&p[177:114]==c_ident;
 wire decide=st==COMMIT&&cs&&chk[2];
 wire good=decide&&c_ok&&body_ok&&f==0;
 wire act=good&&!dup_set;
 wire late_b=st==BODY&&!hv&&win==12'(BODY_WIN),late_c=st==COMMIT&&!cs&&!hv&&win==12'(COMMIT_WIN);
 wire pend_late=(fpend||rpend)&&!hv&&win==12'(BODY_WIN);
 wire stray=own&&st!=IDLE&&!(commit&&!cs);                             // another own record inside an open set
 wire drop=late_b||late_c||(decide&&!good)||stray;
 always@(posedge ck or negedge rn)
  if(!rn)begin st<=IDLE;f<=0;valid<=0;idv<=0;berr<=0;dups<=0;dup_set<=0;fskip<=0;jobs<=0;bout<=0;bw<=0;fpend<=0;rpend<=0;win<=0;chk<=0;cs<=0;cwait<=0;fwd_ring[0]<=0;num<=0;numv<=0;copyb<=0;end
  else begin
   bw<=berr?(bw+13'(!(&bw))):13'd0;bout<=berr&&bw==13'(REPORT_WAIT);
   fwd_ring[0]<=fwd&&!hop_bad&&!(fpend&&fskip);
   if(st!=COMMIT)begin cs<=0;cwait<=0;end else if(commit)cs<=1;else if(cs)cwait<=cwait+3'd1;
   chk<=st==COMMIT?{chk[1:0],1'b1}:3'd0;
   win<=((st==IDLE&&!fpend&&!rpend)||hv)?12'd0:(&win)?win:win+1'b1;
   if(hdr&&idv)begin if(hbe)jobs<=1;else if(hbc&&op==0)begin jobs<=0;berr<=0;end end
   if(fpend)begin if(hv||pend_late)fpend<=0;end else if(hdr&&(other||again||refuse)&&op==0)begin fpend<=1;fskip<=hop_bad||(HOP_ALL!=0&&!other);end
   if(rpend)begin if(hv||pend_late)rpend<=0;end else if(to_rx&&hdr&&op==0)rpend<=1;
   case(st)
    IDLE:if(start)begin st<=BODY;dup_set<=same&&!retire;if(retire)valid<=0;end
    BODY:if(hv)st<=COMMIT;
    default:;
   endcase
   if(good)st<=IDLE;
   if(good||drop)dup_set<=0;
   if(act)begin valid<=1;idv<=1;berr<=0;if(!idv)copyb<=c_copy;end
   if(HOP_ALL!=0)begin
    if(act)begin num<=0;numv<=0;end else if(own_hbe&&op==4'd0&&!again&&!refuse)begin num<=num+4'd1;numv<=1;end
    if(again)dups<=1;
   end
   if(good&&dup_set)dups<=1;
   if(drop)begin st<=IDLE;if(!idv)berr<=1;end
   if(!idv&&((junk&&st==IDLE)||(own&&st==IDLE&&!start)))berr<=1;
   if(idv&&(drop||(pend_late&&!jobs)||(junk&&!jobs)))berr<=1;
   if(idv)begin
    if(load&&st==IDLE&&!start)f[same||load_shape?6:0]<=1;
    if(hop_bad||refuse||(junk&&jobs)||(pend_late&&jobs))f[7]<=1;
    if(commit&&st==IDLE)begin if(jobs)f[4]<=1;else berr<=1;end
   end
  end
 always@(posedge ck)if(act)begin active<=shadow;act_id<=expected;if(!idv)begin stage<=c_stage;rank<=c_rank;end end
 // epoch: two kept copies as in dsdv_hbc1_loader (one for the receiver, one for the book)
 (* keep="true" *)reg[47:0]ep_a,ep_b;
 always@(posedge ck)if(act)begin ep_a<=seed+48'(COMMIT_DELTA+2)+48'(cwait);ep_b<=seed+48'(COMMIT_DELTA+2)+48'(cwait);end
  else if(valid&&f==0)begin ep_a<=ep_a+1'b1;ep_b<=ep_b+1'b1;end
 (* keep="true" *)reg cx_a,cx_b;
 wire ctx=(act||(valid&&!(start&&retire)))&&f==0;
 always@(posedge ck or negedge rn)if(!rn)begin cx_a<=0;cx_b<=0;end else begin cx_a<=ctx;cx_b<=ctx;end
 assign context_valid=cx_a,context_valid_bk=cx_b,receiver_edge=ep_a,receiver_edge_bk=ep_b;
 assign active_fields=active,stage_id=stage,rank_id=rank,copy_id=copyq,id_set=idv,boot_err=bout,dup_seen=dups,fault=f;
endmodule
`default_nettype wire

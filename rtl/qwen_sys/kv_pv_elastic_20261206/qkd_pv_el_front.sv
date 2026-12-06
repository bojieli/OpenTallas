`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: LATENCY-INSENSITIVE P.V BANK FRONT (classical multi-lane deskew: source valid + per-lane elastic
// FIFO + join at the sink).  One per bank, in the pv parent, in front of the UNCHANGED hardened bank tile
// ot_qwen_tp8_pv_slice_t (its pins pv2 / pe2 / bc are driven by this leaf's output registers; no bank re-harden).
//
// Old form: the bank takes on the pair control tile's calendar command (bc take / swap / a / first) and V / E must be at
// the bank pins on exactly that edge, so every relay-depth difference between a V half, its E half and the command is a
// functional error (KV PV receiver, CODEX2-PVALIGN / KV-PVALIGN: crossing halves 1-2, intra halves 21-74, E 14-129).
// This form: every V half lane and every E half lane carries its own valid (2 bits per lane: row for the low / the high
// bank of the port, bit HI is this bank's), loaded at the source on the same register as the word, so a lane's valid and
// word stay together at ANY depth.  Per half a V FIFO and an E FIFO are written by their own valid; a row is taken when
// the half whose turn it is has both a V word and an E word (join on arrival).  The order is the walk's, kept locally:
// 16 rows of the first half (bank l < 4: PA = stack PAIR, step 0; l >= 4: PB), then 16 of the other, alternating; a short
// block is always the last of a command; the next command's init (init_c = 0) restarts the order.  a = row count in the
// block, first = first block of the command, swap = 0 (the word is always put on the low half).  So each chain still adds
// its rows in increasing t with >= 16 edges between two rows of one chain (>= the 11-edge slice loop): bit-identical sums.
// The command's take / swap / a / first bits are ignored; every other bc bit passes through (2 registers).
//
// EDEPTH > DEPTH: E may additionally be EARLY against V by up to EDEPTH - 2 edges (16-b words: cheap).
// A lane may be early or late against any other lane of the bank by up to DEPTH - 2 edges (FIFO occupancy of a lane =
// the latest lane's lateness - its own + 1); beyond that the FIFO overflows -> sticky fault (fail closed, never a wrong
// row).  A word left in a FIFO, or arriving, at a command's init also faults.  sf = bank fault | this fault (registered).
// Requirements left to the compile: init reaches the bank before its first row, the tree commands after its last commit
// (pair control EL_DRAIN), join_go after the last tree sum (EL_JGO).  Nothing per half.
// bcx (LC bank tiles ot_qwen_tp8_pv_slice_lc_t: copy pins of the reduce issue / capture command bits) passes through with
// the SAME two registers as bc, so the copies still equal bc[17] / bc[18] on every edge at the bank pins.
// MUT (bench negative controls): 4 = bcx one register short (copies one edge ahead of bc); 2 = order rule off (pops whichever half is ready, PA first); 3 = E not joined (E is read
// from the E pin register on the pop edge, as the calendar form does).
module qkd_pv_el_front #(parameter integer DEPTH=8, parameter integer HI=0, parameter integer MUT=0,
 parameter integer EDEPTH=0   // E FIFO depth (0 = DEPTH): a deep 16-b E FIFO lets E be launched early by one die-wide constant
)(
 input wire clk,rst_n,
 input wire[255:0] pv2,input wire[3:0] pvt2,      // {PB, PA} V half lanes and their valid pairs {hi, lo}
 input wire[31:0] pe2,input wire[3:0] pet2,       // {PB, PA} E half lanes and their valid pairs {hi, lo}
 input wire[22:0] bc,input wire bank_fault,       // the bank's command word; the bank tile's fault pin
 input wire[5:0] bcx,output reg[5:0] o_bcx,       // LC bank copy pins (tie 0 / leave open on plain bank tiles)
 output reg[255:0] o_pv2,output reg[31:0] o_pe2,output reg[22:0] o_bc,   // -> bank tile pins pv2 / pe2 / bc
 output reg sf                                    // -> join sf
);
 localparam integer AW=$clog2(DEPTH);
 localparam integer ED=(EDEPTH==0)?DEPTH:EDEPTH,EAW=$clog2(ED);
 generate if(DEPTH<2||DEPTH>256||(1<<AW)!=DEPTH||ED<2||ED>256||(1<<EAW)!=ED||HI<0||HI>1)begin:g_bad
  initial $fatal(1,"qkd_pv_el_front: DEPTH %0d (power of two 2..256) HI %0d",DEPTH,HI);
 end endgenerate
 (* keep *)reg rst_q;
 always @(posedge clk)rst_q<=rst_n;
 // ---- pin registers (valid bits reset, data unreset) ----
 reg[255:0] v_r;reg[31:0] e_r;reg[1:0] vv_r,ev_r;reg[22:0] c_r;reg bf_r;reg[5:0] cx_r;
 always @(posedge clk)begin v_r<=pv2;e_r<=pe2;end
 always @(posedge clk or negedge rst_q)
  if(!rst_q)begin vv_r<=0;ev_r<=0;c_r<=0;bf_r<=0;cx_r<=0;end
  else begin vv_r<={pvt2[2+HI],pvt2[HI]};ev_r<={pet2[2+HI],pet2[HI]};c_r<=bc;bf_r<=bank_fault;cx_r<=bcx;end
 wire init0=c_r[7]&&c_r[11:8]==4'd0;              // first init edge of a command: restart the order, FIFOs must be empty
 // ---- per half: V FIFO, E FIFO ----
 reg turn;reg[3:0] cnt;reg blk;
 wire[1:0] v_ne,e_ne,ovf;wire[127:0] vh[0:1];wire[15:0] eh[0:1];
 wire sel=(MUT==2)?!(v_ne[0]&&e_ne[0]):turn;
 wire e_ok=(MUT==3)?1'b1:e_ne[sel];
 wire pop=v_ne[sel]&&e_ok&&!init0;
 genvar h;
 generate for(h=0;h<2;h=h+1)begin:g_half
  reg[127:0] vm[0:DEPTH-1];reg[15:0] em[0:ED-1];
  reg[AW:0] vw,vr;reg[EAW:0] ew,er;
  wire[AW:0] vn=vw-vr;wire[EAW:0] en=ew-er;
  assign v_ne[h]=vn!=0;assign e_ne[h]=en!=0;
  assign vh[h]=vm[vr[AW-1:0]];assign eh[h]=(MUT==3)?e_r[16*h+:16]:em[er[EAW-1:0]];
  assign ovf[h]=(vv_r[h]&&vn==(AW+1)'(DEPTH))||(ev_r[h]&&en==(EAW+1)'(ED))||(init0&&(v_ne[h]||e_ne[h]||vv_r[h]||ev_r[h]));
  always @(posedge clk)begin
   if(vv_r[h])vm[vw[AW-1:0]]<=v_r[128*h+:128];
   if(ev_r[h])em[ew[EAW-1:0]]<=e_r[16*h+:16];
  end
  always @(posedge clk or negedge rst_q)
   if(!rst_q)begin vw<=0;vr<=0;ew<=0;er<=0;end
   else if(init0)begin vw<=0;vr<=0;ew<=0;er<=0;end
   else begin
    if(vv_r[h])vw<=vw+1'b1;
    if(ev_r[h])ew<=ew+1'b1;
    if(pop&&sel==h)begin vr<=vr+1'b1;er<=er+1'b1;end
   end
 end endgenerate
 // ---- order + output registers ----
 reg fault_s;
 always @(posedge clk or negedge rst_q)
  if(!rst_q)begin turn<=1'(HI);cnt<=0;blk<=0;fault_s<=0;sf<=0;end
  else begin
   if(init0)begin turn<=1'(HI);cnt<=0;blk<=0;end
   else if(pop)begin cnt<=cnt+1'b1;if(cnt==4'd15)begin turn<=!turn;blk<=1'b1;end end
   if(|ovf)fault_s<=1'b1;
   sf<=fault_s||(|ovf)||bf_r;
  end
 always @(posedge clk or negedge rst_q)
  if(!rst_q)begin o_bc<=0;o_bcx<=0;end
  else begin o_bc<={c_r[22:7],pop?cnt:4'd0,pop&&!blk,pop,1'b0};o_bcx<=(MUT==4)?bcx:cx_r;end
 always @(posedge clk)begin o_pv2<={128'd0,vh[sel]};o_pe2<={16'd0,eh[sel]};end
endmodule

// Elastic bank = front + the unchanged bank tile (convenience wrapper for benches / a flat parent; in the die plan the
// front is a soft leaf of the pv parent and the bank tile stays its own hardened core).
module ot_qwen_tp8_pv_slice_el_t #(parameter integer RESET_PIN=0,parameter integer DEPTH=8,parameter integer HI=0,parameter integer MUT=0,parameter integer EDEPTH=0,
 parameter integer LC=0   // 1 = the bank tile is ot_qwen_tp8_pv_slice_lc_t (G=4, the die's form); bcx = its copy pins
)(
 input wire clk,rst_n,input wire[255:0] pv2,input wire[3:0] pvt2,input wire[31:0] pe2,input wire[3:0] pet2,input wire[22:0] bc,
 input wire[5:0] bcx,
 output wire[511:0] ts,output wire fault
);
 wire[255:0] v;wire[31:0] e;wire[22:0] c;wire bf;wire[5:0] cx;
 qkd_pv_el_front #(.DEPTH(DEPTH),.HI(HI),.MUT(MUT),.EDEPTH(EDEPTH)) u_front(.clk(clk),.rst_n(rst_n),.pv2(pv2),.pvt2(pvt2),.pe2(pe2),.pet2(pet2),
  .bc(bc),.bank_fault(bf),.bcx(bcx),.o_bcx(cx),.o_pv2(v),.o_pe2(e),.o_bc(c),.sf(fault));
 generate if(LC)begin:g_lc
  ot_qwen_tp8_pv_slice_lc_t #(.RESET_PIN(RESET_PIN),.G(4)) u_bank(.clk(clk),.rst_n(rst_n),.pv2(v),.pe2(e),.bc(c),.bcx(cx),.ts(ts),.fault(bf));
 end else begin:g_t
  ot_qwen_tp8_pv_slice_t #(.RESET_PIN(RESET_PIN)) u_bank(.clk(clk),.rst_n(rst_n),.pv2(v),.pe2(e),.bc(c),.ts(ts),.fault(bf));
 end endgenerate
endmodule

`timescale 1ns/1ps
// hbm_cmd_chk: independent check of the HBM commands of one pseudo channel, read from the PHY pins only (no signal of the controller):
//   po[0] row valid, po[3:1] op (0 PRE, 1 ACT, 6 REFpb), po[8:4] bank, po[27:9] row; po[28] column valid, po[29] write, po[34:30] bank, po[39:35] column.
// Limits in ps from rtl/hdc/kv/ot_hdc_hbm_model.sv (Ramulator 2 HBM3 preset, JESD238 refresh), tRFCpb 200 ns and tRREFD 8 ns from the same file.
// Not taken from the controller.  Write to read / write to precharge count from the command: CWL + burst + tWTR / tWR.
// An edge distance n is legal when n * CK_PS >= limit.  The product is 64 bits wide: in 32 bits it goes negative above 2,578,011 edges (a frame of five long tokens).
module hbm_cmd_chk #(parameter integer PC=0, CK_PS=833, SHOW=8)(input wire ck, input wire [327:0] po);
 localparam integer CWL=6250,BL=1024, NR=22;
 function automatic integer lim(input integer r); case(r) 0:lim=16250; 1:lim=28125+16250; 2:lim=200000; 3:lim=8000; 4:lim=2500; 5:lim=3125; 6:lim=15000; 7:lim=28125; 8:lim=5625; 9:lim=CWL+BL+20625; 10:lim=16250;
   11:lim=1024; 12:lim=2560; 13:lim=9375; 14:lim=9948; 15:lim=19375; 16:lim=CWL+BL+4375; 17:lim=CWL+BL+6250; 18:lim=3125; 19:lim=8000; 20:lim=200000; default:lim=0; endcase endfunction
 function automatic string nm(input integer r); case(r) 0:nm="PRE-ACT"; 1:nm="ACT-ACT_bank"; 2:nm="REF-ACT_bank"; 3:nm="REF-ACT_any"; 4:nm="ACT-ACT_any"; 5:nm="ACT-ACT_group"; 6:nm="four_ACT"; 7:nm="ACT-PRE"; 8:nm="RD-PRE"; 9:nm="WR-PRE"; 10:nm="PRE-REF";
   11:nm="COL-COL_any"; 12:nm="COL-COL_group"; 13:nm="ACT-WR"; 14:nm="RD-WR"; 15:nm="ACT-RD"; 16:nm="WR-RD_any"; 17:nm="WR-RD_group"; 18:nm="ACT-REF_any"; 19:nm="REF-REF_any"; 20:nm="REF-REF_bank"; 21:nm="bank_state"; default:nm="?"; endcase endfunction
 localparam integer LONG=-999999;
 integer e=0,bad=0,cn[0:NR-1],mn[0:NR-1],nc[0:3]; reg [31:0] open=0;
 integer act[0:31],pre[0:31],rd[0:31],wr[0:31],rf[0:31],ag[0:3],cg[0:3],wg[0:3],fa[0:3],la=LONG,lr=LONG,lw=LONG,lrf=LONG,lc=LONG,i,b;
 initial begin for(i=0;i<32;i=i+1) begin act[i]=LONG;pre[i]=LONG;rd[i]=LONG;wr[i]=LONG;rf[i]=LONG; end for(i=0;i<4;i=i+1) begin ag[i]=LONG;cg[i]=LONG;wg[i]=LONG;fa[i]=LONG;nc[i]=0; end for(i=0;i<NR;i=i+1) begin cn[i]=0; mn[i]=999999; end end
 task v(input integer r,input integer from); begin if(e-from<mn[r]) mn[r]=e-from; if(longint'(e-from)*CK_PS<lim(r)) begin bad=bad+1;cn[r]=cn[r]+1; if(bad<=SHOW) $display("HBMCHK pc=%0d edge=%0d bank=%0d %s: %0d edges = %0d ps, needs %0d ps",PC,e,b,nm(r),e-from,(e-from)*CK_PS,lim(r)); end end endtask
 task s(input string what); begin bad=bad+1;cn[21]=cn[21]+1; if(bad<=SHOW) $display("HBMCHK pc=%0d edge=%0d bank=%0d %s",PC,e,b,what); end endtask
 always @(posedge ck) begin e=e+1;
  if(po[28]) begin b=po[34:30]; if(!open[b]) s("column command on a closed bank"); v(11,lc); v(12,cg[b%4]);   // the column first: a PRE on the same edge closes the bank after it
   if(po[29]) begin v(13,act[b]); v(14,lr); wr[b]=e;lw=e;wg[b%4]=e;nc[1]=nc[1]+1; end else begin v(15,act[b]); v(16,lw); v(17,wg[b%4]); rd[b]=e;lr=e;nc[0]=nc[0]+1; end cg[b%4]=e;lc=e; end
  if(po[0]) begin b=po[8:4];
   case(po[3:1])
    3'd1: begin if(open[b]) s("ACT on an open bank"); v(0,pre[b]); v(1,act[b]); v(2,rf[b]); v(3,lrf); v(4,la); v(5,ag[b%4]); v(6,fa[3]); fa[3]=fa[2];fa[2]=fa[1];fa[1]=fa[0];fa[0]=e; act[b]=e;la=e;ag[b%4]=e;open[b]=1;nc[2]=nc[2]+1; end
    3'd0: begin if(open[b]) begin v(7,act[b]); v(8,rd[b]); v(9,wr[b]); end pre[b]=e; open[b]=0; end
    3'd6: begin if(open[b]) s("REF on an open bank"); v(10,pre[b]); v(18,la); v(19,lrf); v(20,rf[b]); rf[b]=e;lrf=e;nc[3]=nc[3]+1; end
    default: s("unexpected row command"); endcase end end
 task report; begin $write("HBMSUM pc=%0d edges=%0d violations=%0d act=%0d ref=%0d rd=%0d wr=%0d | smallest edges/limit:",PC,e,bad,nc[2],nc[3],nc[0],nc[1]); for(i=0;i<21;i=i+1) if(mn[i]<900000) $write(" %s=%0d/%0d",nm(i),mn[i],(lim(i)+CK_PS-1)/CK_PS); $write(" | bad by rule:"); for(i=0;i<NR;i=i+1) if(cn[i]>0) $write(" %s=%0d",nm(i),cn[i]); $display(""); end endtask
endmodule

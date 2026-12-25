`timescale 1ns/1ps
module tb_pv_so_program_h8;
 reg clk=0;always #0.4165 clk=~clk;reg rn=0;reg[514:0]q=0;wire[514:0]qp,q0;
 wire cv,pv,lv,f;wire[19:0]owner,po;wire[20:0]pos,pp;wire[7:0]se,so;wire[15:0]lf,pf,lf1,pf1;wire[2:0]pr;wire[511:0]pd;
 dsdv_pv_so_program_h8 #(.ENABLE(1))dut(.clk(clk),.rst_n(rn),.q(q),.q_pass(qp),.cfg_v(cv),.owner(owner),.position(pos),.se_jid(se),.so_jid(so),.local_first(lf),.peer_first(pf),.local_first1(lf1),.peer_first1(pf1),.param_v(pv),.param_row(pr),.param_owner(po),.param_position(pp),.param_d(pd),.launch(lv),.fault(f));
 dsdv_pv_so_program_h8 off(.clk(clk),.rst_n(rn),.q(q),.q_pass(q0));
 wire [514:0] portfix_q;
 wire pf_cv,pf_pv,pf_lv,pf_fault;
 wire [19:0] pf_owner,pf_po;
 wire [20:0] pf_pos,pf_pp;
 wire [7:0] pf_se,pf_so;
 wire [15:0] pf_lf,pf_pf,pf_lf1,pf_pf1;
 wire [2:0] pf_pr;
 wire [511:0] pf_pd;
 dsdv_pv_so_program_h8 #(.ENABLE(1),.TF(0)) portfix (
     .clk(clk),.rst_n(rn),.q(q),.q_pass(portfix_q),.cfg_v(pf_cv),.owner(pf_owner),.position(pf_pos),
     .se_jid(pf_se),.so_jid(pf_so),.local_first(pf_lf),.peer_first(pf_pf),.local_first1(pf_lf1),.peer_first1(pf_pf1),
     .param_v(pf_pv),.param_row(pf_pr),.param_owner(pf_po),.param_position(pf_pp),.param_d(pf_pd),
     .launch(pf_lv),.fault(pf_fault));
 function automatic[511:0]header(input integer subop,len);
 reg[511:0]x;begin x=0;x[511:508]=15;x[503]=1;x[502:495]=8'h45;x[491:480]=12'(len);x[479:459]=777;x[458:449]=10'h123;x[447:444]=4'(subop);x[19:0]=20'h92345;x[27:20]=8'h31;x[35:28]=8'h67;x[51:36]=16'd100;x[67:52]=16'd425;x[83:68]=16'd1000;x[99:84]=16'd1325;header=x;end endfunction
 integer mut=0,nc=0,np=0,nl=0;
 always @(negedge clk)if(rn)begin
 if(q0!==q)$fatal(1,"H8_PROGRAM_DEFAULT_CHANGED");
 if(portfix_q!=={2'd0,qp[512:0]})$fatal(1,"H8_PROGRAM_PORTFIX_Q");
 if({pf_cv,pf_owner,pf_pos,pf_se,pf_so,pf_lf,pf_pf,pf_lf1,pf_pf1,
     pf_pv,pf_pr,pf_po,pf_pp,pf_pd,pf_lv}!==
    {cv,owner,pos,se,so,lf,pf,lf1,pf1,pv,pr,po,pp,pd,lv})
     $fatal(1,"H8_PROGRAM_PORTFIX_CALENDAR");
 if(mut!=3 && pf_fault!==f)$fatal(1,"H8_PROGRAM_PORTFIX_FAULT");
 if(cv)begin nc=nc+1;if(owner!=20'h92345 || pos!=777 || se!=8'h31 || so!=8'h67 || lf!=100 || pf!=425 || lf1!=1000 || pf1!=1325)$fatal(1,"H8_PROGRAM_CONFIG");end
 if(pv)begin if(pr!==3'(np) || po!=20'h92345 || pp!=777 || pd!==512'(1000+np))$fatal(1,"H8_PROGRAM_PARAM %0d",np);np=np+1;end
 if(lv)nl=nl+1;
 end
 task tick;@(negedge clk);#0.01;endtask
 task send(input[511:0]w,input bit private_);begin q={2'd0,w,1'b1};if(mut==3)q[514]=1;#0.1;if(private_ && qp!==0)$fatal(1,"H8_PROGRAM_PRIVATE_LEAK");if(!private_ && qp!==q)$fatal(1,"H8_PROGRAM_PUBLIC_CHANGED");tick();end endtask
 reg[511:0]h;
 initial begin
 if($value$plusargs("mut=%d",mut));repeat(4)tick();rn=1;repeat(3)tick();
 h=header(0,0);if(mut==1)h[502:495]=8'h46;send(h,1);q=0;tick();
 send(header(1,5),1);for(integer k=0;k<5;k=k+1)send(512'(1000+k),1);q=0;tick();
 h=header(2,0);if(mut==2)h[479:459]=778;send(h,1);q=0;tick();
 // The compiler's public type-15 IK_ROW uses this header shape. A key
 // payload can itself look like a PVSO header and must still pass unchanged.
 h=header(0,1);h[448:64]='0;h[63:0]=64'h2c3e56780f014000;
 send(h,0);send(header(0,0),0);q=0;tick();
 // A normal framed payload whose high bits look private must pass unchanged.
 h=header(0,1);h[511:508]=9;send(h,0);send(header(0,0),0);q=0;repeat(3)tick();
 if(mut==0)begin if(f || nc!=1 || np!=5 || nl!=1)$fatal(1,"H8_PROGRAM_COUNTS %0d %0d %0d fault%0d",nc,np,nl,f);$display("H8_PROGRAM_PASS currentq cfg1 params5 launch1 passthrough default0");end
 else begin if(!f)$fatal(1,"H8_PROGRAM_NEGATIVE_ESCAPED");$display("H8_PROGRAM_CAUGHT mut%0d",mut);end
 if(mut==3 && pf_fault)$fatal(1,"H8_PROGRAM_PORTFIX_HIGH_BIT_LEAK");
 $display("H8_PROGRAM_PORTFIX_LOCKSTEP mut%0d",mut);
 $finish;
 end
endmodule

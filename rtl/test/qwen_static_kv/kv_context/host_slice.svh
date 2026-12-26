 // ---- boot writes into channel 0 as the die sends them: the unchanged slice of the HOST (ingest station, static port arbiter, start-up memory test) in
 // front of the core; the root's side is modelled: four words may be on their way, a credit comes back on co, an acknowledge on ao ----
 //   +BW=n words, at least +BG edges apart, bank +BB then +BS further each time; +TR the refreshes from the last word on for +TL edges, all times
 //   absolute; +D=d +B1 +B2 the two embedding reads of a token d edges after the last boot write
 integer BW=0,BG=2,BB=0,BS=1,cred=4,nack=0,laa=0,t0=0; reg bgo=0,sbad=0,bt=0; reg [290:0] fi=0; reg [287:0] les=0; wire [287:0] ses;
 initial begin void'($value$plusargs("BW=%d",BW)); void'($value$plusargs("BG=%d",BG)); void'($value$plusargs("BB=%d",BB)); void'($value$plusargs("BS=%d",BS)); end
 wire [31:0] sco,sao; wire sfo,bdone,bok,bflt; wire [4:0] slpc=5'(4*ORD[grp]); assign bes=ses;
 qkd_host_pc_slice u_slice(.ck_station(ck),.ck_static(ck),.ck_boot(ck),.ck_boot_test(ck),.host_rst_n(rst_n),.hbm_rst_n(rst_n),.boot_go(bgo),.lpc(slpc),
  .fi(fi),.fo(),.ci(32'b0),.co(sco),.ai(32'b0),.ao(sao),.fault_i(1'b0),.fault_o(sfo),.land_es(les),.land_er(),.ctrl_es(ses),.ctrl_er(her[0]),
  .ctrl_completion_v(hcv[0]),.ctrl_completion_we(hcw[0]),.all_ack(),.boot_done(bdone),.boot_ok(bok),.boot_fault(bflt));
 always @(posedge ck) if(rst_n) begin cred<=cred-(fi[0]?1:0)+(sco[slpc]?1:0); if(sao[slpc]) nack<=nack+1; if(sfo||bflt) sbad<=1; end
 always @(posedge ck) if(run&&t1<0&&po[0][28]) laa=en;
 // an embedding read as the die sends it: into the slice's landing port, so that the slice expects its completion; timed from the core's static port on
 task land(input integer b,input [18:0] rw); les={1'b0,1'b0,5'(b),5'd3,rw,256'h0,1'b1}; tick; les=0; tick; endtask
 always @(negedge ck) if(bt&&D>=0&&`C.es[0]===1'b1&&`C.es[286]===1'b0) begin if(t1<0) t1=en; else if(t2<0) t2=en; end
 task host_boot; integer is;
  bgo=1; tick; bgo=0; for(integer i=0;i<30000&&!bdone;i++) tick; repeat(20) tick; t0=en;
  for(integer i=0;i<BW;i++) begin for(integer w=0;w<30000&&cred==0;w++) tick; if(i==BW-1) bt=1;
   fi={256'(i+1),19'(24427+i%149),5'd3,5'(BB+i*BS),slpc,1'b1}; tick; fi=0; repeat(BG-1) tick; end
  for(integer i=0;i<60000&&nack<BW;i++) tick;
  $display("LAST %0d",laa);
  if(D>=0) begin while(en-laa<D) tick; is=en-laa; land(B1,19'd24430); repeat(6) tick; land(B2,19'd24575); repeat(1500) tick;
   $display("PAIR issue %0d banks %0d %0d answers %0d after %0d %0d",is,B1,B2,nr,l1,l2); end
  repeat(TL) tick;
  $display("BOOT %s fault %0d slice %b test %b%b writes %0d acks %0d sent in %0d",(ffc[0]<0&&!sbad&&bdone&&bok&&wr[0]==BW+2&&nack==BW)?"PASS":"FAIL",ffc[0],sbad,bdone,bok,wr[0]-2,nack,laa-t0); $finish;
 endtask

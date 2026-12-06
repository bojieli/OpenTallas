 `timescale 1ps/100fs
module tb;
 reg clk=0; always #416.5 clk=~clk;
 reg rst=0; reg [1103:0] bus=0; integer cycle,mode;
 wire [1103:0] w_fwd,e_ri; wire [1103:0] dl[2]; wire [1:0] ev; wire [512:0] bo[2]; wire [512:0] split,win[2]; wire [1:0] fault,rf; wire [4:0] cv[2];
 reg [32:0] job=0; reg [511:0] gold[0:1]; reg [1103:0] program_rom[0:4400];integer mut;integer exp_q[0:1];
 ot_s81sl_rstop wstop(.clk(clk),.rst_n(rst),.sid(4'd6),.ri_w(bus),.ri_e(1104'd0),.ro_e(w_fwd),.vi(276'd0),.xf_v(5'd0),.xf_s(5'd0),.xf(1380'd0),.nx_eo(173'd0),.nx_wo(173'd0),.ci_dir(3'd0),.ci_b(1104'd0),.dl_ev(ev[0]),.dl_e(dl[0]),.fault(rf[0]));
 ot_dp_dly #(.W(1104),.D(8)) ring(.clk(clk),.d(w_fwd),.q(e_ri));
 ot_s81sl_rstopt_xo estop(.clk(clk),.rst_n(rst),.sid(4'd8),.ri_w(e_ri),.ri_e(1104'd0),.vi(276'd0),.xf_v(5'd0),.xf_s(5'd0),.xf(1380'd0),.nx_eo(173'd0),.nx_wo(173'd0),.ci_dir(3'd0),.ci_b(1104'd0),.dl_ev(ev[1]),.dl_e(dl[1]),.fault(rf[1]));
 dsdv_idx_bsplit ws(.ck(clk),.rst_n(rst),.i(bo[0]),.o_s(split));
 ot_dp_dly #(.W(513),.D(24)) qw(.clk(clk),.d(split),.q(win[0]));
 ot_dp_dly #(.W(513),.D(31)) qe(.clk(clk),.d(bo[1]),.q(win[1]));
 integer e_bo[2],e_q[2],e_cs[2],n[2];
 if(1)begin:side0
 wire[3:0] sid=0?4'd8:4'd6;
 wire[159:0] cd;
 wire [4:0] swv;wire [49:0] swa;wire [39:0] swm;wire [1279:0] swd;
 wire c_vp,sw_vp;wire [159:0] cdp;wire [9:0] ap;wire [7:0] mp;wire [255:0] dp;
 wire rawlv,lv;wire [255:0] rawld,ld;wire vf;
 ot_dp_dly #(.W(436),.D(0?11:13)) down(.clk(clk),.d({cv[0][0],cd,swv[0],swa[9:0],swm[7:0],swd[255:0]}),.q({c_vp,cdp,sw_vp,ap,mp,dp}));
 ot_s81sl_vp #(.XR(1),.CS_HI_D(2),.CS_HO_D(2),.CS_H_G(4),.CFR(1)) vp(
 .clk(clk),.rst_n(rst),.c_v(c_vp),.c_d(cdp),.sw_v(sw_vp),.sw_a(ap),.sw_m(mp),.sw_d(dp),
 .cw_v(2'd0),.cw_a(24'd0),.cw_d(64'd0),.lo_v(rawlv),.lo_d(rawld),.x_rv(1'b0),.x_ra(10'd0),.x_wv(1'b0),.x_wa(10'd0),.x_wm(8'd0),.x_wd(256'd0),.hq_v(1'b0),.hq_d(256'd0),.fault(vf));
 ot_dp_dly #(.W(257),.D(10)) up(.clk(clk),.d({rawlv,rawld}),.q({lv,ld}));
 ot_s81sl_xrt3 xr(.clk(clk),.rst_n(rst),.sid(sid),.dl_ev(ev[0]),.dl_e(dl[0][1075:1]),.dl_wv(1'b0),.dl_w(1075'd0),.dl_vv(1'b0),.dl_vb(275'd0),.bo(bo[0]),.bi(1046'd0),.lo_v({4'd0,lv}),.lo_d({1024'd0,ld}),.c_v(cv[0]),.c_d(cd),.sw_v(swv),.sw_a(swa),.sw_m(swm),.sw_d(swd),.p_v(5'd0),.p_d(160'd0),.e_v(5'd0),.e_c(10'd0),.e_d(480'd0),.eg_v(1'b0),.eg_c(2'd0),.eg_d(32'd0),.x_rbv(1'b0),.x_rbd(32'd0),.fault(fault[0]));
 wire[512:0] cs;
 entry ent(.ck(clk),.rn(rst),.sid(0?4'd11:4'd5),.q({2'b0,win[0]}),.j(job),.seen(cs));
 always @(negedge clk)begin
 if(rst && cycle>50 && vf)$fatal(1,"VP fault side %d cycle %d",0,cycle);
 if(rst&&rawlv)$display("VP_LO side=%0d edge=%0d word=%h",0,cycle,rawld);
 if(xr.u.ce || xr.u.tg || cv[0][0] || lv || xr.u.pk_go) $display("STAGE s=%d c=%d ce=%b tg=%h sd=%h np=%d cv=%b lv=%b pk=%b",0,cycle,xr.u.ce,xr.u.tg,xr.u.s_dir,xr.u.s_np,cv[0][0],lv,xr.u.pk_go);
 if(rst && ev[0])$display("CTL side=%0d cycle=%0d mask=%h target=%d",0,cycle,dl[0][36:21],dl[0][41:37]);
 if(rst && bo[0][0])begin e_bo[0]=cycle; n[0]=n[0]+1; if(bo[0][512:1]!==gold[n[0]-1])$fatal(1,"wrong bo");end
 if(rst && win[0][0])e_q[0]=cycle;
 if(rst && cs[0])begin if(cs[512:1]!==gold[n[0]-1])$fatal(1,"wrong cs");e_cs[0]=cycle;
 $display("ISSUED fixture=%0d side=0 bo=%0d q=%0d cs=%0d mut=%0d",n[0]-1,e_bo[0],e_q[0],cycle,mut);
 if(e_q[0]!==exp_q[n[0]-1]+mut || cycle!==e_q[0]+3)$fatal(1,"bad schedule");end
 end
 end
 if(1)begin:side1
 wire[3:0] sid=1?4'd8:4'd6;
 wire[159:0] cd;
 wire [4:0] swv;wire [49:0] swa;wire [39:0] swm;wire [1279:0] swd;
 wire c_vp,sw_vp;wire [159:0] cdp;wire [9:0] ap;wire [7:0] mp;wire [255:0] dp;
 wire rawlv,lv;wire [255:0] rawld,ld;wire vf;
 ot_dp_dly #(.W(436),.D(1?11:13)) down(.clk(clk),.d({cv[1][0],cd,swv[0],swa[9:0],swm[7:0],swd[255:0]}),.q({c_vp,cdp,sw_vp,ap,mp,dp}));
 ot_s81sl_vp #(.XR(1),.CS_HI_D(2),.CS_HO_D(2),.CS_H_G(4),.CFR(1)) vp(
 .clk(clk),.rst_n(rst),.c_v(c_vp),.c_d(cdp),.sw_v(sw_vp),.sw_a(ap),.sw_m(mp),.sw_d(dp),
 .cw_v(2'd0),.cw_a(24'd0),.cw_d(64'd0),.lo_v(rawlv),.lo_d(rawld),.x_rv(1'b0),.x_ra(10'd0),.x_wv(1'b0),.x_wa(10'd0),.x_wm(8'd0),.x_wd(256'd0),.hq_v(1'b0),.hq_d(256'd0),.fault(vf));
 ot_dp_dly #(.W(257),.D(10)) up(.clk(clk),.d({rawlv,rawld}),.q({lv,ld}));
 ot_s81sl_xrt3 xr(.clk(clk),.rst_n(rst),.sid(sid),.dl_ev(ev[1]),.dl_e(dl[1][1075:1]),.dl_wv(1'b0),.dl_w(1075'd0),.dl_vv(1'b0),.dl_vb(275'd0),.bo(bo[1]),.bi(1046'd0),.lo_v({4'd0,lv}),.lo_d({1024'd0,ld}),.c_v(cv[1]),.c_d(cd),.sw_v(swv),.sw_a(swa),.sw_m(swm),.sw_d(swd),.p_v(5'd0),.p_d(160'd0),.e_v(5'd0),.e_c(10'd0),.e_d(480'd0),.eg_v(1'b0),.eg_c(2'd0),.eg_d(32'd0),.x_rbv(1'b0),.x_rbd(32'd0),.fault(fault[1]));
 wire[512:0] cs;
 entry ent(.ck(clk),.rn(rst),.sid(1?4'd11:4'd5),.q({2'b0,win[1]}),.j(job),.seen(cs));
 always @(negedge clk)begin
 if(rst && cycle>50 && vf)$fatal(1,"VP fault side %d cycle %d",1,cycle);
 if(rst&&rawlv)$display("VP_LO side=%0d edge=%0d word=%h",1,cycle,rawld);
 if(xr.u.ce || xr.u.tg || cv[1][0] || lv || xr.u.pk_go) $display("STAGE s=%d c=%d ce=%b tg=%h sd=%h np=%d cv=%b lv=%b pk=%b",1,cycle,xr.u.ce,xr.u.tg,xr.u.s_dir,xr.u.s_np,cv[1][0],lv,xr.u.pk_go);
 if(rst && ev[1])$display("CTL side=%0d cycle=%0d mask=%h target=%d",1,cycle,dl[1][36:21],dl[1][41:37]);
 if(rst && bo[1][0])begin e_bo[1]=cycle; n[1]=n[1]+1; if(bo[1][512:1]!==gold[n[1]-1])$fatal(1,"wrong bo");end
 if(rst && win[1][0])e_q[1]=cycle;
 if(rst && cs[0])begin if(cs[512:1]!==gold[n[1]-1])$fatal(1,"wrong cs");e_cs[1]=cycle;
 $display("ISSUED fixture=%0d side=1 bo=%0d q=%0d cs=%0d mut=%0d",n[1]-1,e_bo[1],e_q[1],cycle,mut);
 if(e_q[1]!==exp_q[n[1]-1]+0 || cycle!==e_q[1]+3)$fatal(1,"bad schedule");end
 end
 end
 initial begin
 if(!$value$plusargs("MUT=%d",mut))mut=0;
 for(int i=0;i<=4400;i++)program_rom[i]=0;
 $readmemh($sformatf("ctl_%0d.hex",mut),program_rom);
 $readmemh("fixture-gold.hex",gold);
 exp_q[0]=3133;exp_q[1]=4174;
 n[0]=0;n[1]=0;e_cs[0]=-1;e_cs[1]=-1;
 for(cycle=0;cycle<4200;cycle++)begin @(negedge clk);#5;bus=program_rom[cycle];job=0;
 if(cycle==9)rst=1;
 if(cycle==21)job={1'b1,24'd257,8'h21};end
 if(n[0]!=2 || n[1]!=2 || rf!==0 || fault!==0)$fatal(1,"missing GO or fault");
 $display("FIXTURE_PASS mut=%0d",mut);$finish;end
endmodule

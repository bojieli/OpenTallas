// Counter origins are driven at the two ring cutpoints. The bench requires
// both real guarded rings to arm and independently measures their path depth.
reg [31:0] age=0;
always @(posedge clk) age<=age+1;
assign rst_n=1;
assign rst_n_t155=1;
assign cland_fstart_in_i_vport_ES_N_vo_d2=age>=90;
assign cland_reader_start_i_vport_ES_N_vo_d2_0=age>=55;
assign cland_fstart_in_i_pvw__u_ctl_cmd=age>=60;
assign cland_reader_start_i_pvw__u_ctl_cmd_6=age>=94;
assign i_vport_E_N_vo_d2_p_q=0;
assign w_vport_W_out_t=0;
assign w_vport_W_out_epoch=0;
function automatic [127:0] tag(input integer t);
    tag={32'h8453ac90 ^ (t*32'd7039),32'h93821ad ^ (t*32'd16001),
         32'hbec0ae2f ^ (t*32'd38011),32'h12349876 ^ (t*32'd19927)};
endfunction
assign w_vport_W_out_v_hi={tag(age),384'b0};
assign w_vport_W_out_valid=age==200;
function automatic active(input integer n);
    active=(n>=240 && n<688 && (n-240)%7==0);
endfunction
assign w_pvS_u_ctl_cmd=((age==210 || active(age-4))?32'h100:0);
wire [127:0] padded, mutant;
ot_dp_dly #(.W(128),.D(19)) fix19(.clk(clk),.d(vword),.q(padded));
ot_dp_dly #(.W(128),.D(18)) mut18(.clk(clk),.d(vword),.q(mutant));
integer count=0,bad=0,fixed_bad=0,mut_bad=0,h=-1,c=-1;
always @(negedge clk) begin
    if (age>180 && i_vport_ES_N_vo_d2_q[30]) h=age-200;
    if (age>210 && age<270 && take) c=age-210;
    if (age>280 && take) begin
        count=count+1;
        if (vword !== tag(240+7*(count-1))) bad=bad+1;
        if (padded !== tag(240+7*(count-1))) fixed_bad=fixed_bad+1;
        if (mutant !== tag(240+7*(count-1))) mut_bad=mut_bad+1;
        if(count==1) $display("first source=%0d capture=%0d gold=%032h bound=%032h padded=%032h",240,age,tag(240),vword,padded);
    end
    if (age==790) begin
        $display("H=%0d C=%0d h_ready=%b c_ready=%b h_fault=%b c_fault=%b comparisons=%0d bad=%0d fixed_bad=%0d mutant_bad=%0d",h,c,landing_ready_i_vport_ES_N_vo_d2,landing_ready_i_pvw__u_ctl_cmd,landing_fault_i_vport_ES_N_vo_d2,landing_fault_i_pvw__u_ctl_cmd,count,bad,fixed_bad,mut_bad);
        if({landing_ready_i_vport_ES_N_vo_d2,landing_ready_i_pvw__u_ctl_cmd,landing_fault_i_vport_ES_N_vo_d2,landing_fault_i_pvw__u_ctl_cmd}!==4'b1100 || h!=6 || c!=50 || count!=64 || bad!=64 || fixed_bad!=0 || mut_bad!=64) $fatal(1);
        $finish;
    end
end
endmodule

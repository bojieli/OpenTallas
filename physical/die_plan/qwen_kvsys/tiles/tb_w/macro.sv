module kv_cland_w1057_ew_94a44 (input wire clk, fclk, rst_n, t_rst_n, input wire [34:0] rst_xn, input wire [5:0] strap_k, input wire [1056:0] d, output wire [1056:0] q, output wire ready, fault);
  ot_dp_clk_landing_cas #(.W(1057), .DEPTH(4), .CONTROL_STATUS_COPY(1), .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(8), .RSTREP(35)) u (.fclk(fclk), .t_rst_n(t_rst_n), .clk(clk), .rst_n(rst_n), .strap_k(strap_k), .rst_xn(rst_xn), .d(d), .q(q), .ready(ready), .fault(fault));
endmodule

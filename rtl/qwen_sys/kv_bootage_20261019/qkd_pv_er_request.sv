`timescale 1ps/1ps
// The ASTK lookup depends only on the PV row address. This tap is placed
// next to the Vport and uses the original V request before its V-only wait.
// The two registers are the input capture and the ASTK launch face.
module qkd_pv_er_request (
    input wire ck,
    input wire rst_n,
    input wire pr_valid,
    input wire [13:0] pr_t,
    output reg er_valid,
    output reg [10:0] er_addr
);
    reg valid_q;
    reg [10:0] addr_q;
    (* keep *) reg rst_q;
    always @(posedge ck) rst_q <= rst_n;

    always @(posedge ck) begin
        if (!rst_q) begin
            valid_q <= 1'b0;
            er_valid <= 1'b0;
        end else begin
            valid_q <= pr_valid;
            er_valid <= valid_q;
        end
        addr_q <= {pr_t[12:9], pr_t[6:0]};
        er_addr <= addr_q;
    end
endmodule

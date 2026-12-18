// Reduced negative/positive control for apply_service_reset.py.
// Compile with cells_used.v, ot_hdc_v41x_kreg.sv and dsfd_svc_pc.sv.
// Run in both the default and OT_SVC_BCAST configurations, PCPIPE disabled.
// This isolates the polarity at the service port and excludes die wiring.
`timescale 1ns/1ps
module tb_service_reset;
    reg clk = 0, rst_n = 0, traffic = 0;
    always #5 clk = ~clk;
    wire [1:0] service_reset;
    INVx2_ASAP7_75t_R original (.A(rst_n), .Y(service_reset[0]));
    BUFx8_ASAP7_75t_R repaired (.A(rst_n), .Y(service_reset[1]));

    wire [3:0] control [0:1];
    for (genvar i = 0; i < 2; i++) begin : arms
        wire [340:0] rq;
        wire qrk, qwd, qrv;
        dsfd_svc_pc pc (
            .ck(clk), .rst(service_reset[i]), .qrq({340'b0, traffic}), .rq(rq),
            .rk(traffic), .qrk(qrk), .wd(traffic), .qwd(qwd), .rv(traffic),
            .r_data(256'b0), .r_tag(17'b0), .r_beat(4'b0), .qrv(qrv),
            .qr_data(), .qr_tag(), .qr_beat()
        );
        assign control[i] = {rq[0], qrk, qwd, qrv};
    end

    initial begin
        repeat (3) begin
            rst_n = 0;
            traffic = 1;
            repeat (8) @(negedge clk);
            if (control[0] !== 4'hf || control[1] !== 4'h0)
                $fatal(1, "expected only the original PC to pass traffic during reset");
            rst_n = 1;
            traffic = 0;
            repeat (8) @(negedge clk);
            for (int k = 0; k < 512; k++) begin
                traffic = (k % 3 == 1);
                @(negedge clk);
                if (control[0] !== 4'h0 || control[1] !== {4{traffic}})
                    $fatal(1, "original and repaired PC polarity check failed at %0d", k);
            end
        end
        $display("SERVICE_RESET_PASS original_stuck_low resets=3 cycles=1536");
        $finish;
    end
endmodule

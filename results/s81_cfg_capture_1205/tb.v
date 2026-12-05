module tb;
    localparam [47:0] RISE = 48'hfbffe0000000;
    reg clk = 0;
    reg [47:0] d = 0, rising, falling;
    wire [47:0] probe;
    integer n, errors = 0;
    slice dut(clk, d, probe);
    task check;
        reg [47:0] expected;
        begin
            // Both ASAP7 QN outputs are complemented.
            expected = ~((rising & RISE) | (falling & ~RISE));
            if (probe !== expected) errors = errors + 1;
        end
    endtask
    initial begin
        for (n = 0; n < 96; n = n + 1) begin
            d = (48'h1 << (n % 48)) ^ {48{n >= 48}};
            #5; rising = d; clk = 1; #5;
            if (n > 0) check;
            d = ~d;
            #5; falling = d; clk = 0; #5; check;
        end
        $display("samples=191 errors=%0d", errors);
        if (errors != 0) $fatal(1, "edge mismatch");
        $finish;
    end
endmodule

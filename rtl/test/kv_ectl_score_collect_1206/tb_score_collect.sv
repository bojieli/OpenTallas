`timescale 1ns/1ps
module tb_score_collect;
    localparam integer DEPTH = 8;
    reg clk = 0;
    always #0.4165 clk = ~clk;

    reg rst_n = 0, begin_context = 0, issue_valid = 0;
    reg [11:0] issue_tag = 0;
    reg [3:0] return_valid = 0, return_faults = 0;
    reg [127:0] return_scores = 0;
    wire out_valid, transport_fault;
    wire [11:0] out_tag;
    wire [127:0] out_scores;
    wire [3:0] out_faults;

    ot_qkd_score_collect #(.DEPTH(DEPTH)) dut (.*);
    integer checked = 0;
    bit mutate;

    function automatic bit issued(input integer edge_id);
        return edge_id >= 0 && edge_id < 84 && edge_id % 7 != 5;
    endfunction

    function automatic [11:0] row_tag(input integer edge_id);
        return 12'(12'hc00 + 5 * edge_id);
    endfunction

    function automatic [31:0] score(input integer edge_id, head);
        return 32'ha0740000 ^ (32'(edge_id) << 6) ^ (32'h23d * 32'(head + 1));
    endfunction

    function automatic bit score_fault(input integer edge_id, head);
        return (edge_id + head) % 11 == 0;
    endfunction

    task automatic reset();
        @(negedge clk);
        rst_n = 0;
        begin_context = 0;
        issue_valid = 0;
        return_valid = 0;
        repeat (3) @(negedge clk);
        rst_n = 1;
    endtask

    task automatic tick();
        @(posedge clk);
        #0.01;
    endtask

    task automatic stream(input bit skew);
        integer delays[4];
        integer last_arrival, issued_row, returned_row;
        bit expected_valid;
        delays = skew ? '{1, 4, 6, 2} : '{3, 3, 3, 3};
        last_arrival = skew ? 6 : 3;
        for (integer cycle = 0; cycle < 94; cycle = cycle + 1) begin
            @(negedge clk);
            begin_context = cycle == 0;
            issue_valid = issued(cycle);
            issue_tag = row_tag(cycle);
            for (integer head = 0; head < 4; head = head + 1) begin
                returned_row = cycle - delays[head];
                return_valid[head] = issued(returned_row);
                return_faults[head] = score_fault(returned_row, head);
                return_scores[32*head +: 32] = score(returned_row, head);
                if (mutate && skew && head == 2 && returned_row == 7)
                    return_scores[32*head +: 32] = score(returned_row + 1, head);
            end
            tick();
            issued_row = cycle - last_arrival - 1;
            expected_valid = issued(issued_row);
            if (transport_fault || out_valid !== expected_valid)
                $fatal(1, "control mismatch cycle=%0d skew=%0d fault=%b valid=%b expected=%b",
                       cycle, skew, transport_fault, out_valid, expected_valid);
            if (expected_valid) begin
                if (out_tag !== row_tag(issued_row))
                    $fatal(1, "tag mismatch row=%0d", issued_row);
                for (integer head = 0; head < 4; head = head + 1) begin
                    if (out_scores[32*head +: 32] !== score(issued_row, head) ||
                        out_faults[head] !== score_fault(issued_row, head))
                        $fatal(1, "score mismatch row=%0d head=%0d", issued_row, head);
                end
                checked = checked + 1;
            end
        end
    endtask

    initial begin
        mutate = $test$plusargs("mutate");
        reset();
        stream(0);
        stream(1);

        reset();
        @(negedge clk);
        issue_valid = 1;
        for (integer i = 0; i < DEPTH; i = i + 1) begin
            tick();
            if (transport_fault || out_valid) $fatal(1, "unexpected output or early full fault");
            @(negedge clk);
        end
        tick();
        if (!transport_fault || out_valid) $fatal(1, "missing issue overflow fault");
        @(negedge clk);
        issue_valid = 0;
        return_valid = 4'b1111;
        tick();
        if (!transport_fault || out_valid) $fatal(1, "output after overflow fault");

        reset();
        @(negedge clk);
        return_valid = 4'b0010;
        tick();
        if (!transport_fault || out_valid) $fatal(1, "missing orphan return fault");

        reset();
        @(negedge clk);
        issue_valid = 1;
        tick();
        @(negedge clk);
        issue_valid = 0;
        begin_context = 1;
        tick();
        if (!transport_fault || out_valid) $fatal(1, "missing overlapping context fault");

        $display("ECTL_SCORE_COLLECT PASS checked=%0d overflow=1 orphan=1 context=1", checked);
        $finish;
    end
endmodule

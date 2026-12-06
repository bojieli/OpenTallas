`timescale 1ps/1fs
module tb_receiver_calendar #(
  parameter integer BASE_SERVICE_END = 1817,
  parameter integer NEW_SERVICE_END = 2148,
  parameter integer START_EXTRA = 99,
  parameter integer PAIR_EXTRA = 123,
  parameter integer D_RL = 206,
  parameter integer ZB_ADD = 97
);

  reg clk = 1'b0;
  always #416.5 clk = ~clk;
  reg rst_n = 1'b0;
  reg go = 1'b0;
  reg [13:0] ctx = 14'd0;
  wire [175:0] base_cal, new_cal, mutant_cal;
  wire base_done, new_done, mutant_done;
  wire base_fault, new_fault;
  wire [15:0] base_tx, new_tx, base_end, new_end;
  wire [15:0] base_epoch, new_epoch;

  qkd_attn_cal_gen_r17 #(.SERVICE_END(BASE_SERVICE_END), .ZB_ADD(ZB_ADD), .STATUS_DELAY(213))
  baseline (
    .ck(clk), .rst_n(rst_n), .cfg_cal({8'd1, 8'(D_RL), 8'd3}), .go(go), .ctx_t(ctx),
    .epoch({2'b0, ctx}), .cal(base_cal), .rx_cmd(), .tx_first(base_tx), .end_age(base_end),
    .cal_epoch(base_epoch), .done(base_done), .valid(), .fault(base_fault)
  );

  qkd_attn_cal_gen_r17 #(.SERVICE_END(NEW_SERVICE_END), .ZB_ADD(ZB_ADD), .STATUS_DELAY(213),
                      .PV_START_EXTRA(START_EXTRA), .PV_RESULT_EXTRA(PAIR_EXTRA))
  repair (
    .ck(clk), .rst_n(rst_n), .cfg_cal({8'd55, 8'(D_RL), 8'd3}), .go(go), .ctx_t(ctx),
    .epoch({2'b0, ctx}), .cal(new_cal), .rx_cmd(), .tx_first(new_tx), .end_age(new_end),
    .cal_epoch(new_epoch), .done(new_done), .valid(), .fault(new_fault)
  );

  qkd_attn_cal_gen_r17 #(.SERVICE_END(NEW_SERVICE_END), .ZB_ADD(ZB_ADD), .STATUS_DELAY(213),
                      .PV_START_EXTRA(START_EXTRA-1), .PV_RESULT_EXTRA(PAIR_EXTRA))
  one_early (
    .ck(clk), .rst_n(rst_n), .cfg_cal({8'd55, 8'(D_RL), 8'd3}), .go(go), .ctx_t(ctx),
    .epoch({2'b0, ctx}), .cal(mutant_cal), .rx_cmd(), .tx_first(), .end_age(),
    .cal_epoch(), .done(mutant_done), .valid(), .fault()
  );

  integer count = 0;
  integer rejected = 0;
  integer min_service_end = 0;
  integer first_native_fault = 0;
  integer first_base_fault = 0;
  reg [175:0] expected [1:8192];
  string expected_path;
  integer service_need;
  always @(negedge clk) begin
    if (base_done !== new_done || base_done !== mutant_done)
      $fatal(1, "calendar response valid mismatch");
    if (base_done) begin
      count = count + 1;
      if (base_epoch !== 16'(count) || new_epoch !== base_epoch)
        $fatal(1, "calendar response identity failed at context %0d", count);
      service_need = int'(new_cal[127:112]) + int'(new_cal[143:128]) + 48 + 55;
      if (service_need > min_service_end) min_service_end = service_need;
      if (base_fault && first_base_fault == 0) first_base_fault = count;
      if (new_fault && first_native_fault == 0) first_native_fault = count;
      if (new_cal !== expected[count])
        $fatal(1, "native compiler calendar mismatch at context %0d: expected=%h got=%h",
               count, expected[count], new_cal);
      if (new_cal[111:0] !== base_cal[111:0] ||
          new_cal[127:112] !== base_cal[127:112] + 16'(START_EXTRA) ||
          new_cal[143:128] !== base_cal[143:128] + 16'(PAIR_EXTRA) ||
          new_cal[159:144] !== new_cal[143:128] ||
          new_cal[175:160] !== base_cal[175:160] +
            16'(NEW_SERVICE_END - BASE_SERVICE_END - (55 - 1) - START_EXTRA) ||
          new_tx !== base_tx + 16'(NEW_SERVICE_END - BASE_SERVICE_END) ||
          new_end !== base_end + 16'(NEW_SERVICE_END - BASE_SERVICE_END))
        $fatal(1, "calendar phase differs at context %0d", count);
      if (mutant_cal !== new_cal &&
          mutant_cal[127:112] === new_cal[127:112] - 16'd1)
        rejected = rejected + 1;
    end
  end

  initial begin
    if (!$value$plusargs("expected=%s", expected_path)) $fatal(1, "missing comparison calendar");
    $readmemh(expected_path, expected);
    repeat (4) @(negedge clk);
    rst_n = 1'b1;
    repeat (4) @(negedge clk);
    for (integer i = 1; i <= 8192; i = i + 1) begin
      go = 1'b1;
      ctx = 14'(i);
      @(negedge clk);
    end
    go = 1'b0;
    repeat (16) @(negedge clk);
    if (count != 8192 || rejected != count)
      $fatal(1, "expected 8192 exact calendars and rejected mutants, got %0d/%0d", count, rejected);
    $display("calendar minimum service end=%0d baseline first fault=%0d",
             min_service_end, first_base_fault);
    if (first_native_fault != 0)
      $fatal(1, "calendar service end fault first context %0d", first_native_fault);
    $display("KV_PV_RECEIVER_CALENDAR PASS contexts=%0d negative=%0d 833ps", count, rejected);
    $finish;
  end
endmodule

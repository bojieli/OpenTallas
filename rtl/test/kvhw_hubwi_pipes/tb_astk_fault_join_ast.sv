// FUND-KVHUB: fault-report timing of qkd_astk_fault_join_ast.  Reference = the unchanged join fed with `a` delayed by N
// edges (reset-cleared); both close their sticky loop (b = q) as hub_Wo does.  Checked every cycle: q equal, and the
// first assertion of q exactly N edges after the unstaged join's.  Random one-cycle pulses and resets.
`timescale 1ns/1ps
module tb_astk_fault_join_ast #(parameter integer N = 4, parameter integer MUT = 0);
  reg ck = 0; always #5 ck = ~ck;
  reg rst_n = 0, a = 0;
  wire q_dut, q_ref, q_now;
  reg [N-1:0] d = 0;
  always @(posedge ck or negedge rst_n) if (!rst_n) d <= 0; else d <= {d[N-2:0], a};
  qkd_astk_fault_join_ast #(.A_STAGES(N), .MUT(MUT)) dut (.ck(ck), .rst_n(rst_n), .a(a), .b(q_dut), .q(q_dut));
  qkd_astk_fault_join ref_ (.ck(ck), .rst_n(rst_n), .a(d[N-1]), .b(q_ref), .q(q_ref));
  qkd_astk_fault_join now_ (.ck(ck), .rst_n(rst_n), .a(a), .b(q_now), .q(q_now));
  integer ep, i, errors = 0, reports = 0, t_now, t_dut, width;
  initial begin
    for (ep = 0; ep < 400; ep++) begin
      @(negedge ck); rst_n = 0; a = 0;
      repeat (2) @(negedge ck); rst_n = 1;
      width = $urandom_range(1, 3); t_now = -1; t_dut = -1;
      repeat ($urandom_range(1, 6)) @(negedge ck);
      for (i = 0; i < 24; i++) begin
        a = i < width;
        @(posedge ck); #1;
        if (q_dut !== q_ref) errors++;
        if (q_now && t_now < 0) t_now = i;
        if (q_dut && t_dut < 0) t_dut = i;
        @(negedge ck);
      end
      if (t_now < 0 || t_dut != t_now + N) errors++; else reports++;
    end
    if (errors == 0) $display("PASS N %0d reports %0d each +%0d edges", N, reports, N);
    else $display("FAIL errors %0d reports %0d", errors, reports);
    $finish;
  end
endmodule

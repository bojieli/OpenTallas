"""Add high-phase, nonvacuity and fault coverage to the whole-parent differential test."""
from pathlib import Path
import re
p=Path("/dev/shm/CODEX-C/hier_parent/bench/tb.sv")
s=p.read_text()
s=s.replace("reg [1055:0] delayed6[0:2]", """integer live_ft6=0, changing_ft6=0, high_clock_checks=0;
reg [1055:0] prior_ft6;
always @(posedge clk) begin
    #1;
    if (cycle>65) begin
        if ({g_fclk_out_ft0_o,g_fclk_out_ft2_o,g_fclk_out_ft5_o,g_fclk_out_ft6_o,g_fclk_out_o_hst_Q_N_N_sN_s_b,g_fclk_out_o_head_Q_N_N__u_fts_s_b,g_fclk_out_cland_up} !== 7'h7f ||
            {d_fclk_out_ft0_o,d_fclk_out_ft2_o,d_fclk_out_ft5_o,d_fclk_out_ft6_o,d_fclk_out_o_hst_Q_N_N_sN_s_b,d_fclk_out_o_head_Q_N_N__u_fts_s_b,d_fclk_out_cland_up} !== 7'h7f)
            $fatal(1,"forwarded clocks missed a rising edge");
        high_clock_checks++;
    end
end
reg [1055:0] delayed6[0:2]""")
s=s.replace("if (cycle>64) begin","""if (cycle>64) begin
        if (d_ft6_o[1056]===1'b1 && (^d_ft6_o[1055:0] !== 1'bx)) begin
            live_ft6++;
            if (d_ft6_o[1055:0] !== prior_ft6) changing_ft6++;
        end
        prior_ft6=d_ft6_o[1055:0];""")
s=s.replace("g.cland_reader_start_ft2_i_4;", "g.cland_reader_start_ft2_i_4 && !(cycle>=288 && cycle<350);")
s=s.replace('        $display("TOTAL', '''        $display("COVER live_ft6=%0d changing_ft6=%0d high_clock=%0d ready=%0d fault=%0d",live_ft6,changing_ft6,high_clock_checks,active_cland_up_ready,active_cland_up_fault);
        if (live_ft6<100 || changing_ft6<100 || high_clock_checks<800 || active_cland_up_fault<1) $fatal(1,"coverage");
        $display("TOTAL''')
p.write_text(s)

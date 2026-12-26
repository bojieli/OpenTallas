#!/bin/bash
# eq0.sh GOLD GATE "<chparam -set ...>" OUT : same netlist with all stage parameters at 0?  columns, tail and memories are cells with free outputs, matched by instance name (GOLD / GATE: absolute paths; module name dsdv_idx_rg3)
ROOT=$(cd "$(dirname "$0")/../../.." && pwd); O=${WORK:?set WORK to a scratch folder}/eq_$4; mkdir -p $O; cd $ROOT
# stand-ins: a register takes EVERY input of the cell, the outputs are bits of it; so each input is a proof obligation of its own
cat > $O/bb_m1k.sv <<'X'
module dsdv_idx_rg2_m1k #(parameter bit SRAM_MACRO = 0) (input wire ck, input wire re, input wire [9:0] ra, output wire [255:0] rd, input wire we, input wire [9:0] wa, input wire [255:0] wd);
    (* keep *) reg [277:0] ibb; always @(posedge ck) ibb <= {re, ra, we, wa, wd}; assign rd = ibb[255:0] ^ {8{ibb[277:246]}}; endmodule
module dsdv_idx_fit_mem #(parameter bit SRAM_MACRO = 0, parameter integer WORDS = 1024, BITS = 256) (input wire ck, input wire re, input wire [9:0] ra, output wire [255:0] rd, input wire we, input wire [9:0] wa, input wire [255:0] wd);
    (* keep *) reg [277:0] ibb; always @(posedge ck) ibb <= {re, ra, we, wa, wd}; assign rd = ibb[255:0] ^ {8{ibb[277:246]}}; endmodule
module dsdv_idx_rg2_chunk #(parameter integer PR = 0) (input wire clk, input wire rst_n, input wire [7:0] hb, input wire ql_v, input wire [7:0] ql_head, input wire [511:0] ql_codes,
    input wire [31:0] ql_sc, input wire [15:0] ql_w, input wire [543:0] k_key, output wire [31:0] c_sum, output wire c_fault);
    (* keep *) reg [1121:0] ibb; always @(posedge clk) ibb <= {rst_n, hb, ql_v, ql_head, ql_codes, ql_sc, ql_w, k_key}; assign c_sum = ibb[31:0]; assign c_fault = ibb[33]; endmodule
module dsdv_idx_rg2_tail (input wire clk, input wire [127:0] i_sum, input wire [3:0] i_fault, output wire [15:0] o_score, output wire o_fault);
    (* keep *) reg [131:0] ibb; always @(posedge clk) ibb <= {i_sum, i_fault}; assign o_score = ibb[15:0]; assign o_fault = ibb[17]; endmodule
X
P="-set EL 140 -set PR 1 -set SRAM_MACRO 1"
cat > $O/eq.ys <<X
read_verilog -sv $O/bb_m1k.sv
read_verilog -sv rtl/lib/ot_rst_relay.sv rtl/hdc/ot_hdc_prefix.sv $1
chparam $P dsdv_idx_rg3
hierarchy -top dsdv_idx_rg3
proc; flatten; opt_clean; rename dsdv_idx_rg3 gold
design -stash gold
read_verilog -sv $O/bb_m1k.sv
read_verilog -sv rtl/lib/ot_rst_relay.sv rtl/hdc/ot_hdc_prefix.sv $2
chparam $P $3 dsdv_idx_rg3
hierarchy -top dsdv_idx_rg3
proc; flatten; opt_clean; rename dsdv_idx_rg3 gate
design -stash gate
design -copy-from gold -as gold gold
design -copy-from gate -as gate gate
select -count gold/t:*dff* gold/t:*dffe*
select -count gate/t:*dff* gate/t:*dffe*
equiv_make gold gate eq
hierarchy -top eq
async2sync; opt_clean
equiv_simple -seq 1
equiv_simple -seq 16
equiv_induct -seq 4
equiv_status -assert
X
"${YOSYS:-yosys}" -ql $O/eq.log $O/eq.ys; echo "EQ $4 rc $?"; grep -aE "Found|proven|Unproven|selected|objects|ERROR" $O/eq.log | tail -8

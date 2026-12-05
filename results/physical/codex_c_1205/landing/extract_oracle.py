"""Extract the corresponding statements without changing their RTL or connectivity."""
import hashlib
import re
import sys
from pathlib import Path

src = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest() == "7d8b4da0ec7d14a7c30e0bcbf7e22a609bb87f5a6d8d7fede0b2de74d86adc10"
text = src.decode()
def statement(name):
    pattern = r"^\s*(?:(?:\(\*[^\n]*?\*\))\s*)?\w+\s+(?:#\([^;\n]*\)\s+)?" + name + r"\s*\([^;]+?\);"
    matches = re.findall(pattern, text, re.M)
    assert len(matches) == 1, name
    return matches[0].strip()
def port(instance, formal):
    return re.search(r"\." + formal + r"\(([^)]+)\)", statement(instance))[1]

lines = ["""`timescale 1ns/1ps
`default_nettype none
module oracle(
  input wire clk, cland_start, cland_reader_start_ft6_i_1,
  input wire rr_t2, rr_t6, rr_t12, rr_t13, rr_t14, rr_t19, rr_t21, rr_t23, rst_n_t21, rst_n,
  input wire [1558:0] i_ectl_Q_N_tN_q,
  input wire [32:0] i_ectl_Q_N_eN, input wire [1:0] ft0_i, input wire [48:0] ft2_i, input wire [15:0] ft5_i,
  input wire [3:0] fclk, wr, input wire [5:0] k0,k2,k5,ke,
  output wire [1:0] ft0_o, output wire [48:0] ft2_o, output wire [15:0] ft5_o,
  output wire [1558:0] bt, output wire [31:0] be, output wire i_ectl_Q_N_eN_eq,
  output wire cland_r_rst_n_t2,cland_f_rst_n_t2,cland_r_rst_n_t12,cland_f_rst_n_t12,
  output wire cland_r_rst_n_t21,cland_f_rst_n_t21, output wire [3:0] reader);
  wire [31:0] i_ectl_Q_N_eN_q;"""]
for j, (lane, width, ranks, k, starts) in enumerate((
    ("ft0_i", 2, 5, "k0", range(5)), ("ft2_i", 49, 6, "k2", [4]),
    ("ft5_i", 16, 4, "k5", range(5)), ("i_ectl_Q_N_eN", 33, 0, "ke", range(2, 5))
)):
    lines.extend([f"wire [{width-1}:0] cland_{lane};",
                  f"wire landing_ready_{lane}, landing_fault_{lane};",
                  f"wire fclk_in_{lane}=fclk[{j}], cland_fstart_in_{lane}=wr[{j}];",
                  f"wire [5:0] strap_ca_k_{lane}={k};"])
    for stage in starts:
        net = f"cland_reader_start_{lane}_{stage}"
        lines.extend([f"wire {net};",statement("u_"+net)])
    lines.extend([statement("u_cland_"+lane),f"assign reader[{j}]=cland_reader_start_{lane}_4;"])
    if ranks:
        out = lane.replace("_i","_o")
        lines.extend(f"wire [{width-1}:0] {out}_s{i};" for i in range(ranks-1))
        lines.extend(statement(f"u_ft_{out}_{i}") for i in range(ranks))
    else:
        lines.append(statement("u_bin_"+lane))
lines.extend(statement(f"u_cland_collect_rst_n_t{i}") for i in (2,12,21))
assert port("u_hst2_g","ti_a")==port("u_hst3_g","ti_a")
lines.append("assign bt="+port("u_hst2_g","ti_a")+";")
lines.append("assign be={"+port("u_hst3_g","e_a")+","+port("u_hst2_g","e_a")+"};")
print("\n".join(lines)+"\nendmodule\n`default_nettype wire")

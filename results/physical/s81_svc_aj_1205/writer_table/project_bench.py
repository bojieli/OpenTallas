"""Connect the projected writer to each active read column of the landed SRAM model."""
from pathlib import Path
import argparse
import hashlib

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('input', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
if hashlib.sha256(args.input.read_bytes()).hexdigest() != '124d9bd0719acf248ff1fe2ffa47e7a21e6998e67b9101292a86d037203cfa9c':
    parser.error('expected the high t1 landed read/write memory model')
s = args.input.read_text()
old = '                reg [1:0] rd_writer;'
assert s.count(old) == 1
s = s.replace(old, old + '''
                wire [1:0] selected_writer;
                if (MUT) begin : g_reverse_priority
                    assign selected_writer = writer[ra_row];
                end else begin : g_pipe
                    aj_writer_table live(.RD_ADDR(ra_row), .RD_DATA(selected_writer),
                        .WR_ADDR({wa[29:22], wa[19:12], wa[9:2]}), .WR_CLK({3{clk}}),
                        .WR_EN({{2{bank_we[2]}}, {2{bank_we[1]}}, {2{bank_we[0]}}}));
                end''')
old = 'rd_writer <= writer[ra_row];'
assert s.count(old) == 1
args.output.write_text(s.replace(old, 'rd_writer <= selected_writer;'))

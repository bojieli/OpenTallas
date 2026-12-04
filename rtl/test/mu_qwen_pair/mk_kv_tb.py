#!/usr/bin/env python3
"""derive tb_mu_pair_kv from rtl/test/mu_qwen_1018/tb_mu_kv_boot.sv (the proven KV control bench): external clock, the run
base given by the pair bench (KV frame time 0 = frame_base), no $finish at the end of the event list. Every check stays.
usage: mk_kv_tb.py SRC OUT"""
import sys
s = open(sys.argv[1]).read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
sub('module tb_mu_kv_boot;', 'module tb_mu_pair_kv(input wire ck, input wire go_v, input wire [31:0] frame_base, output reg done);\n initial done=0;')
sub('reg ck=0;always #1 ck=~ck;', '')
sub('#0.1;end endtask', '#0.1;end endtask')
sub('  base=cyc+10;\n', '  wait(go_v);base=frame_base;\n')
i = s.rindex('$finish;\n end\nendmodule')
s = s[:i] + 'done=1;\n end\nendmodule' + s[i + len('$finish;\n end\nendmodule'):]
open(sys.argv[2], 'w').write(s)

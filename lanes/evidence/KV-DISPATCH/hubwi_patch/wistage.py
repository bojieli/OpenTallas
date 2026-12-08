#!/usr/bin/env python3
"""wistage.py BOUND.sv : kv3_hub_Wi long feed-forward buses (PD-LINT-LEGS, cause STAGE) get extra ot_dp_st stations, data and
epoch together: serdes E/W rx flit +2 (both the same: the E/W join stays aligned), host chain_f outputs +4 (all four),
record_tx output +3. Added die-lane latency; equivalence PENDING. The stages are movable and are spread by legreseat."""
import re, sys
p = sys.argv[1]; s = open(p).read()
assert "u_ot_" not in s, "already patched"
plan = [("u_bin_i_serdes_E_rx_flit", 2), ("u_bin_i_serdes_W_rx_flit", 2), ("u_bout_o_host_chfN", 4), ("u_bout_o_host_chfN_d1", 4),
        ("u_bout_o_host_chfN_d2", 4), ("u_bout_o_host_chfN_d3", 4), ("u_bout_o_host_rec_tx", 3)]
for name, n in plan:
    rx = re.compile(r"^(\s*)ot_dp_st #\(\.W\((\d+)\)\) %s \(\.clk\(clk\), \.rst_n\(rst_n\), \.d\((.*?)\), \.ea\((.*?)\), \.q\((.*?)\), \.eq\((.*?)\)\);$" % name, re.M)
    m = rx.search(s)
    assert m, name
    ind, W, d, ea, q, eq = m.groups()
    out = []
    for k in range(1, n + 1):
        sq, se = "ot_%s_q%d" % (name, k), "ot_%s_e%d" % (name, k)
        out.append("%swire [%d:0] %s; wire %s;" % (ind, int(W) - 1, sq, se))
        out.append("%sot_dp_st #(.W(%s)) u_ot_%s_%d (.clk(clk), .rst_n(rst_n), .d(%s), .ea(%s), .q(%s), .eq(%s));" % (ind, W, name, k, d, ea, sq, se))
        d, ea = sq, se
    out.append("%sot_dp_st #(.W(%s)) %s (.clk(clk), .rst_n(rst_n), .d(%s), .ea(%s), .q(%s), .eq(%s));" % (ind, W, name, d, ea, q, eq))
    s = s[:m.start()] + "\n".join(out) + s[m.end():]
    print(name, "+%d x %s b" % (n, W))
open(p, "w").write(s)

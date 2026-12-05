"""Verify the t26 experiment's seed against the LEAF-GATE CTS timing dumps."""
import argparse
from pathlib import Path


def rows(path):
    with path.open() as stream:
        for line in stream:
            yield line.rstrip("\n").split("\t")


def check(directory):
    latch = "u_bound.u_lk_xd_u_vp_u_rr_rst_n_in_0_1/q$_DLATCH_N_"
    setup = [(s, e, float(v)) for s, e, v in rows(directory / "pairs_TT_max.tsv")
             if float(v) < -42]
    hold = [(s, e, float(v)) for s, e, v in rows(directory / "pairs_FF_min.tsv")
            if float(v) < 0]
    assert len(setup) == 9 and min(v for _, _, v in setup) == -159.61
    assert all(s == latch + "/Q" and e.endswith("/RESETN") for s, e, _ in setup)
    assert len(hold) == 439 and min(v for _, _, v in hold) == -33.29
    assert sum("/" not in s for s, _, _ in hold) == 211
    assert sum("/" not in e for _, e, _ in hold) == 228
    clock = next(row for row in rows(directory / "sinks_TT.tsv") if row[0] == latch + "/CLK")
    parent = {cell: upstream for cell, upstream, *_ in rows(directory / "chain_TT.tsv")}
    leaf = clock[1]
    assert leaf == "clkbuf_leaf_38_clk_t31"
    for _ in range(4):
        leaf = parent[leaf]
    assert leaf == "clkbuf_2_3_0_clk_t31"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dump", type=Path)
    check(parser.parse_args().dump)

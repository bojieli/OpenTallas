"""QC-IDLE-5 12-24 OT_TP8S_FSPIPE (coll_core fold-source relay, +1 cycle on the reduce path, opt-in): wiring contract of the relay.

The cycle behaviour is proven by the verilator bench (PASS 14/14 with `--fs-pipe`, mutants OT_TP8S_MUT_FSEN and OT_TP8S_MUT_FSX FAIL):
    python3 tools/qwen_coll_tp8_static_bench.py --out OUT --fs-pipe [--mutant-define OT_TP8S_MUT_FSEN|OT_TP8S_MUT_FSX]
These tests pin the structure the bench relies on, so a refactor cannot silently drop the relay, the delayed enable, the delayed red_in or the
longer token delay."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "rtl/rom/ot_coll_tp8_static.sv"
BENCH = ROOT / "tools/qwen_coll_tp8_static_bench.py"

if not SRC.is_file() or not BENCH.is_file():
    pytest.skip(f"rtl/rom or tools is not in this sparse checkout ({ROOT})", allow_module_level=True)

S = SRC.read_text()


def block(start, end):
    i = S.index(start)
    return S[i:S.index(end, i)]


def test_fspipe_implies_fsrep_and_is_off_by_default():
    assert "`ifdef OT_TP8S_FSPIPE\n`ifndef OT_TP8S_FSREP\n`define OT_TP8S_FSREP" in S
    assert "wire [NS-1:0] red_f = red_s;" in S and "localparam integer FSX = 0;" in S        # off: the old nets, no extra cycle


def test_relay_registers_take_lo_hi_unconditionally_and_the_copy_loads_from_them_with_the_delayed_enable():
    g = block("`ifdef OT_TP8S_FSPIPE\n        // QC-IDLE-5", "`else\n        ot_coll_rep_en_reg")
    assert re.search(r"u_rlo \(\.clk\(clk\), \.rst_n\(1'b1\), \.d\(lo\[gr\*128 \+: 128\]\), \.q\(lo_rl\)\)", g)
    assert re.search(r"u_rhi \(\.clk\(clk\), \.rst_n\(1'b1\), \.d\(hi\[gr\*128 \+: 128\]\), \.q\(hi_rl\)\)", g)
    assert re.search(r"u_ren \(\.clk\(clk\), \.rst_n\(rs_p\), \.d\(tbv_r\[gr\]\), \.q\(tbv_x\)\)", g)
    assert "wire fs_en = tbv_x;" in g
    assert ".en(fs_en), .d(lo_rl), .q(lo_f[gr*128 +: 128])" in g and ".en(fs_en), .d(hi_rl), .q(hi_f[gr*128 +: 128])" in g
    assert "ifdef OT_TP8S_MUT_FSEN" in g and "wire fs_en = tbv_r[gr];" in g                  # mutant: enable not delayed


def test_red_in_and_token_follow_the_data_by_one_cycle():
    assert ".red_in(red_f[gs])" in S and ".red_in(red_s[gs])" not in S
    assert re.search(r"u_rf \(\.clk\(clk\), \.rst_n\(rs_p\), \.d\(red_s\[gr\]\), \.q\(red_f\[gr\]\)\)", S)
    assert "localparam integer DBC = SL + 2 + PFX + FSX, TBW" in S
    m = block("`ifdef OT_TP8S_MUT_FSX", "`else")
    assert "localparam integer FSX = 0;" in m                                                   # mutant: token not delayed
    assert re.search(r"`else\n    localparam integer FSX = 1;", S)


def test_only_u_fs_reads_the_relayed_copy_and_gather_keeps_lo_q_hi_q():
    assert S.count("lo_f[") == S.count("lo_f[gs*128 +: 128]") + 2 and S.count("hi_rl") >= 2
    assert "hi_q[gr*128 +: 128] : lo_q[gr*128 +: 128]" in S


def test_bench_driver_prices_the_extra_cycle_with_the_define():
    b = BENCH.read_text()
    assert '--fs-pipe' in b and 'defines += ("OT_TP8S_FSPIPE",)' in b
    assert re.search(r'if a\.fs_pipe:\n\s+defines \+= \("OT_TP8S_FSPIPE",\)\n\s+PF_EXTRA \+= 1', b)

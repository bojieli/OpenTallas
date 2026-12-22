"""HEAD-LEP0N 12-22: RXH 2..3 pre-ranks (tools/s81_head/head_lep_rxhn.py).

The rewrite is one text edit taken by three holders of the RXH block: the generator (knob rxhn), its committed output
and the tree-only split form.  The functional proof is the two transaction benches (head_lepk_stages_bench.sh cases
nf15f_rxh2 / rxh2_only / nf15f_rxh3 and four mutants, head_lep_c0hoist_bench.sh cases w14a_rxh2 ... on the split
pieces); these tests hold the text contract: same block everywhere, RXH 1 structure untouched, fail-closed anchors.
"""
import importlib.util
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NR = ROOT / "rtl/dsrom_sys/s81_head/generated/ot_s81hd_lep_nr.sv"
SPLIT = ROOT / "rtl/dsrom_sys/s81_head/ot_s81hd_lep0N_split_tx_io_stages.sv"


def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


RX = _load("head_lep_rxhn", HERE / "head_lep_rxhn.py")
GEN = _load("head_lep_nr_sources", HERE / "head_lep_nr_sources.py")


def block(text):
    a = text.index("    generate if (RXH == 0) begin : g_rxh0\n")
    return text[a:text.index("    end endgenerate\n", a)]


def test_generator_constant_takes_the_rewrite_once():
    new = RX.apply(GEN.RXH_DECL)
    assert RX.has_block(new) and not RX.has_block(GEN.RXH_DECL)
    with pytest.raises(RX.Changed):
        RX.apply(new)                                   # already rewritten: refused, never applied twice


@pytest.mark.parametrize("path", [NR, SPLIT])
def test_committed_files_hold_exactly_the_generator_block(path):
    text = path.read_text()
    assert RX.has_block(text)
    assert text.count(RX.apply(GEN.RXH_DECL).lstrip("\n")) == 1      # byte-for-byte the generator's block
    assert RX.apply(GEN.RXH_DECL).count(block(text)) == 1


def test_both_forms_carry_the_same_block():
    assert block(NR.read_text()) == block(SPLIT.read_text())


def test_rxh1_structure_is_the_old_one():
    """With RXH = 1 the pre-rank loops have no iteration: u_st / u_ctl read the same nets, under the same names."""
    b = block(NR.read_text())
    assert "u_st(.clk(clk), .d_i(hp[(RXH-1)*H+:H]), .d_o(hq));" in b and "assign hp[0+:H] = rhd[t*(H+1)+:H];" in b
    assert "u_ctl(.clk(clk), .rn(rnx), .d_i(cp[(RXH-1)*44+:44]), .d_o(cq));" in b and "assign cp[0+:44] = cd;" in b
    assert b.count("r < RXH - 1") == 2                  # the only two pre-rank loops
    assert len(re.findall(r"\bu_st\(", b)) == 1 and len(re.findall(r"\bu_ctl\(", b)) == 1
    # the delivery still reads only the last rank
    assert "= cq;" in b and "assign rhd_h[t*(H+1)+:H] = hq;" in b


def test_data_and_control_have_the_same_number_of_ranks():
    b = block(SPLIT.read_text())
    data = re.search(r"for \(genvar r = 0; r < (.+?); r = r \+ 1\) begin : g_p\n", b).group(1)
    ctl = re.search(r"for \(genvar r = 0; r < (.+?); r = r \+ 1\) begin : g_cp\n", b).group(1)
    assert data == ctl == "RXH - 1"


def test_guard_allows_1_to_max_only():
    b = block(NR.read_text())
    assert "RXH < 1 || RXH > %d ||" % RX.RXH_MAX in b and "RXH != 1" not in b


@pytest.mark.parametrize("k", range(len(RX.EDITS)))
def test_fails_closed_on_a_changed_anchor(k):
    old = RX.EDITS[k][0]
    with pytest.raises(RX.Changed):
        RX.apply(GEN.RXH_DECL.replace(old, old[:-1] + " \n"))       # one byte differs: the anchor is gone
    with pytest.raises(RX.Changed):
        RX.apply(GEN.RXH_DECL + old)                    # repeated anchor


def test_has_block_rejects_a_half_rewritten_text():
    text = GEN.RXH_DECL
    for old, new in RX.EDITS[:-1]:
        text = text.replace(old, new)
    assert not RX.has_block(text)                       # control ranks missing: data and control would skew


def test_generator_knob_default_is_off():
    import inspect
    assert inspect.signature(GEN.derive).parameters["rxhn"].default is False

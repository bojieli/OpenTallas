"""LEP-PERR-ST text edit: off = unchanged, on = one gated branch plus the wrapper parameter, fails closed."""
import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def _load(name):
    sp = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


PS = _load("head_lep_perr_st")
PD3 = _load("head_lep_pushdup3")


@pytest.fixture(scope="module")
def src():
    base = (HERE / "testdata/pushdup3/ot_s81hd_lep0N_split_tx_io_stages.w8base.sv").read_text()
    return PD3.apply(base, "split", "4'b1000")


def test_off_is_unchanged(src):
    assert PS.apply(src, 0) == src


def test_on_only_adds(src):
    on = PS.apply(src, 1)
    # taking the added text out again gives the source: the original check is kept verbatim in the PERR_ST 0 branch
    back = on.replace(PS.NEW, "").replace("    generate if (PERR_ST == 0) begin : g_perr0\n", "")
    back = back.replace("parameter integer PERR_ST = 1, ", "").replace(".PERR_ST(PERR_ST), ", "")
    back = "".join(line for line in back.splitlines(True) if "parameter integer PERR_ST = 0," not in line)
    assert back == src
    core, wrap = on.index(PS.CORE), on.index(PS.WRAP)
    assert core < on.index("parameter integer PERR_ST = 0,") < on.index("g_perr_st") < wrap < on.index("parameter integer PERR_ST = 1,")
    assert on.count(".PERR_ST(PERR_ST)") == 1


def test_fails_closed(src):
    with pytest.raises(SystemExit):
        PS.apply(PS.apply(src, 1), 1)
    with pytest.raises(SystemExit):
        PS.apply(src, 2)
    with pytest.raises(SystemExit):
        PS.apply(src.replace("if (relp[0] && relp[1]) perr <= 1'b1;", ""), 1)
    with pytest.raises(SystemExit):
        PS.apply(src.replace(".TXP(TXP), .RXH(RXH),", ".RXH(RXH),"), 1)

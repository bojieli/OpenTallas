"""LEP-RX-ADVCOPY text edit: off = unchanged, on = per-bank copies of the advance flags and the write enable, fails closed."""
import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load(name):
    sp = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


AC = _load("head_lep_rx_advcopy")
PD3 = _load("head_lep_pushdup3")


@pytest.fixture(scope="module")
def core():
    base = (HERE / "testdata/pushdup3/ot_s81hd_lep0N_split_tx_io_stages.w8base.sv").read_text()
    return PD3.apply(base, "split", "4'b1000")


@pytest.fixture(scope="module")
def nr():
    return (ROOT / "rtl/dsrom_sys/s81_head/generated/ot_s81hd_lep_nr.sv").read_text()


def test_off_is_unchanged(core, nr):
    assert AC.apply(core, nr, 0) == core


def test_on_changes_only_the_rx_memory_instance(core, nr):
    on = AC.apply(core, nr, 1)
    i = core.index(AC.INST_HEAD)
    j = core.index(AC.INST_B, i) + len(AC.INST_B)
    assert on.startswith(core[:i] + AC.COPIES)
    assert core[j:].rstrip("\n") in on
    # every bank takes its own bit of each copy, and the shared flags no longer reach the memory
    inst = on[on.index(AC.NEW_MOD + " #(.W(H+1)"):]
    inst = inst[:inst.index(";")]
    assert ".we_hit(ac_w)" in inst and "rne_addr" not in inst and "adv_pair" not in inst
    assert "u_rx_mem(" in inst                       # macro and slice instance paths stay as they were


def test_memory_copy_keeps_the_rest(nr):
    new, old = AC.memory(nr), nr[nr.index("module " + AC.OLD_MOD + " #("):]
    old = old[:old.index("\nendmodule\n") + len("\nendmodule\n")]
    a, b = old.splitlines(), new.splitlines()
    assert len(a) == len(b)
    assert sum(x != y for x, y in zip(a, b)) == 4     # name, advance ports, pointer, current hit
    assert "advance_a[ar]" in new and "we_hit[(h*16*SB)/128]" in new


def test_fails_closed(core, nr):
    with pytest.raises(SystemExit):
        AC.apply(AC.apply(core, nr, 1), nr, 1)
    with pytest.raises(SystemExit):
        AC.apply(core, nr, 2)
    with pytest.raises(SystemExit):
        AC.apply(core.replace(AC.INST_A, ""), nr, 1)
    with pytest.raises(SystemExit):
        AC.apply(core, nr.replace("u_current(.enable(we),", "u_current(.enable(we2),"), 1)

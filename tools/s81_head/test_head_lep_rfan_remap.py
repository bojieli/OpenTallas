"""head_lep_rfan_remap: identity on unchanged parameters; the option-A map keeps each surviving leaf's parent and is
the literal the C0-hoist bench uses."""
import re
from pathlib import Path

import head_lep_rfan_remap as R

W14A = dict(PIN=6, POUT=8, PLW=3, COL0=2, PAIR=1, KTX="16'h1111", KTR="16'h3112", KRX="16'h2440", RTG=47, RTR=4, RFN3=6,
            RFPL="512'h00010402010102010102020404000003030303000004040404040404000003030000040404040403030105050202"
                 "010202020201010101010101020202030301")
BENCH = Path(__file__).with_name("head_lep_c0hoist_bench.sh").read_text()


def lit(name):
    return int(re.search(name + r"=\"512'h([0-9a-f]+)\"", BENCH).group(1), 16)


def test_identity():
    old, new, val, idx = R.remap(W14A, 0x2440, 2)
    assert old == new and len(new) == 56 and val == R.num(W14A["RFPL"]) % (1 << (8 * 56))
    assert all(o == n for o, n in idx.items())


def test_option_a_and_hoist_only():
    for name, krx, count in (("RFPL_A", 0x2000, 38), ("RFPL_HOIST", 0x2440, 54)):
        old, new, val, idx = R.remap(W14A, krx, 0)
        assert len(new) == count and val == lit(name)
        pl = R.num(W14A["RFPL"])
        assert all((pl >> 8 * o) & 255 == (val >> 8 * n) & 255 for o, n in idx.items())
    assert lit("RFPL_W14A") == R.num(W14A["RFPL"])

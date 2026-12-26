"""lec.py OT_LEC_TRACE_LATE_CONST: a delay memory (ot_hdc_delay_rf) whose input bit is tied to 1 has rows that become 1 only
when they are written.  Without the option the output register is dropped by the signature search before the rows are known and
stays free, so a good netlist reads as different (S81-CAPC5R 12-25: about 1,590 points).  The option only proposes; the joint
induction and the raw base (state before the first write unknown) still decide.
    python3 -m pytest -q tools/die_plan/test_lec_trace_late_const.py"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lec  # noqa: E402
from test_lec_cons_base import needs_abc  # noqa: E402
from test_lec_memory_layout import _seq  # noqa: E402

ROWS = 4


def _or(m, a, b):
    return m.AND(a ^ 1, b ^ 1) ^ 1


def _delay(m, l, p, d):
    """ot_hdc_delay_rf, W = 1, D = 6, no reset: input register, four rows, free-running write pointer, output register"""
    w0, w1 = l["w0"], l["w1"]
    dec = [m.AND(w0 ^ (i & 1) ^ 1, w1 ^ (i >> 1) ^ 1) for i in range(ROWS)]
    out, rd = {p + "din": d}, 0
    for i in range(ROWS):
        row = l[f"{p}m{i}"]
        out[f"{p}m{i}"] = _or(m, m.AND(dec[i], l[p + "din"]), m.AND(dec[i] ^ 1, row))
        rd = _or(m, rd, m.AND(dec[i], row))
    out[p + "dout"] = rd
    return out


def _model(tmp_path, d, folded, n):
    """n memories side by side; the gate has no memory at all, its r registers read the output as the constant folded[i]"""
    names = [f"x{i}_{r}" for i in range(n) for r in ("din", "m0", "m1", "m2", "m3", "dout")]
    rs = [f"r{i}" for i in range(n)]
    ptr = lambda m, l: {"w0": l["w0"] ^ 1, "w1": m.XOR(l["w0"], l["w1"])}

    def gold(m, l):
        o = ptr(m, l)
        for i in range(n):
            o.update(_delay(m, l, f"x{i}_", d))
            o[f"r{i}"] = m.AND(l["a"], l[f"x{i}_dout"])
        return o
    gate = lambda m, l: dict(ptr(m, l), **{r: l["a"] if folded[i] else 0 for i, r in enumerate(rs)})
    g, gm = _seq(tmp_path, "g", ["a", "rn"], ["w0", "w1"] + rs + names, gold)
    t, tm = _seq(tmp_path, "t", ["a", "rn"], ["w0", "w1"] + rs, gate)
    return lec.Lec(g, gm, t, tm)


def _verdict(L, tmp_path, monkeypatch, on, edges=6):
    monkeypatch.setenv("OT_LEC_RESET_CYCLES", str(edges))
    monkeypatch.setenv("OT_LEC_RAW_BASE_STEPS", str(edges))
    monkeypatch.setenv("OT_LEC_TRACE_LATE_CONST", "1") if on else monkeypatch.delenv("OT_LEC_TRACE_LATE_CONST", raising=False)
    lec.correspond(L, tmp_path, 100, [])
    m, _ = L.build(with_compare=True, with_hyp=True)
    st = lec.prove(m, tmp_path, 100, [], tag="verdict")
    return {k.split(".")[-1]: v for k, v in st.items() if ".r" in k and k.startswith("ff:")}


@pytest.mark.parametrize("n", [1, 3])
@pytest.mark.parametrize("d", [0, 1])
@needs_abc
def test_tied_input_is_proved_and_every_wrong_constant_differs(tmp_path, monkeypatch, d, n):
    L = _model(tmp_path, d, [d] * n, n)
    good = _verdict(L, tmp_path, monkeypatch, True)
    late = {f"ff:u_dut.x{i}_{r}" for i in range(n) for r in ("m0", "m2", "m3", "dout")} if d else set()
    assert {k for _, k in L.trace_late} == late      # not the write pointer: equal in every lane, but it toggles
    assert good == {f"r{i}": "proved" for i in range(n)}
    for bad in range(n):                    # one wrong memory among good ones is named, the others stay proved
        got = _verdict(_model(tmp_path, d, [d ^ (i == bad) for i in range(n)], n), tmp_path, monkeypatch, True)
        assert got == {f"r{i}": "differs" if i == bad else "proved" for i in range(n)}


@needs_abc
def test_default_is_unchanged(tmp_path, monkeypatch):
    assert _verdict(_model(tmp_path, 1, [1], 1), tmp_path, monkeypatch, False) == {"r0": "differs"}


@needs_abc
def test_window_shorter_than_the_memory_is_not_proved(tmp_path, monkeypatch):
    """after 5 edges the output register can still hold power-up data"""
    assert _verdict(_model(tmp_path, 1, [1], 1), tmp_path, monkeypatch, True, edges=5) == {"r0": "differs"}


@needs_abc
def test_late_constant_that_waits_for_an_input_stays_a_difference(tmp_path, monkeypatch):
    """s <= s | b is 1 in the second half of every random trace and inductive, but no number of edges makes it 1"""
    g, gm = _seq(tmp_path, "g", ["a", "b"], ["s", "r0"], lambda m, l: {"s": _or(m, l["s"], l["b"]), "r0": m.AND(l["a"], l["s"])})
    t, tm = _seq(tmp_path, "t", ["a", "b"], ["r0"], lambda m, l: {"r0": l["a"]})
    L = lec.Lec(g, gm, t, tm)
    assert _verdict(L, tmp_path, monkeypatch, True) == {"r0": "differs"}
    assert L.trace_late == {("gold", "ff:u_dut.s"): 1}

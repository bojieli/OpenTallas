"""LEC-FPREG-7 10-27 (S81 dsdv_bksel_c 6,382 differ): the S81 cores name their ACTIVE-LOW async reset 'rst'
(always @(posedge ck or negedge rst[0])).  The name rule asserted rst = 1, i.e. released, so the LEC reset state reset
nothing and every constant base case failed.  The asserted level is now the level that forces the registers
(structure), decided on gold and applied to the gate; OT_LEC_RESET_POLARITY=name restores the name rule.
    python3 -m pytest -q tools/die_plan/test_lec_reset_polarity.py"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lec  # noqa: E402
from test_lec_memory_layout import _seq  # noqa: E402

REGS = [f"q{i}" for i in range(4)]


def _lec(tmp_path, port, active_low):
    def nxt(m, l):
        on = l[port] if active_low else l[port] ^ 1         # 1 while the reset is released
        return {q: m.AND(on, l["a"] if i == 0 else l[REGS[i - 1]]) for i, q in enumerate(REGS)}
    g, gm = _seq(tmp_path, "gold", [port, "a"], REGS, nxt)
    t, tm = _seq(tmp_path, "gate", [port, "a"], REGS, nxt)
    return lec.Lec(g, gm, t, tm)


def test_active_low_rst_is_asserted_low(tmp_path):
    L = _lec(tmp_path, "rst", active_low=True)
    lec.noreset_classify(L)
    assert L.rst_asserted == {"gold": {"pi:rst[0]": 0}, "gate": {"pi:rst[0]": 0}}
    assert all(L.rst_val[(sd, f"ff:u_dut.{q}")][0] == 0 for sd in ("gold", "gate") for q in REGS)


def test_active_high_rst_keeps_the_name_rule(tmp_path):
    L = _lec(tmp_path, "rst", active_low=False)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 1}
    assert all(L.rst_val[("gold", f"ff:u_dut.{q}")][0] == 0 for q in REGS)


def test_active_low_rst_n_unchanged(tmp_path):
    L = _lec(tmp_path, "rst_n", active_low=True)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst_n[0]": 0}


def test_name_rule_override_reproduces_the_old_wrong_state(tmp_path, monkeypatch):
    # control: with the old name rule the active-low 'rst' is held released, so no register is reset
    monkeypatch.setenv("OT_LEC_RESET_POLARITY", "name")
    L = _lec(tmp_path, "rst", active_low=True)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 1}
    assert all(L.rst_val[("gold", f"ff:u_dut.{q}")][0] is None for q in REGS)


def test_constant_registers_do_not_mask_the_reset_level(tmp_path):
    # S81 RXsf shape: gold keeps many constant-driven registers (known at either level), so the raw count of known
    # registers is close at both levels; only the registers forced by ONE level decide the polarity.
    consts = [f"k{i}" for i in range(12)]
    def nxt(m, l):
        r = {q: m.AND(l["rst"], l["a"] if i == 0 else l[REGS[i - 1]]) for i, q in enumerate(REGS)}
        r.update({k: 0 for k in consts})
        return r
    g, gm = _seq(tmp_path, "gold", ["rst", "a"], REGS + consts, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst", "a"], REGS, lambda m, l: {q: nxt(m, l)[q] for q in REGS})
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0}
    assert all(L.rst_val[("gate", f"ff:u_dut.{q}")][0] == 0 for q in REGS)


def _piped(tmp_path, port, active_low, front, n=4):
    """`front` registers between the reset port and the n registers it resets"""
    F, Q = [f"r{i}" for i in range(front)], [f"q{i}" for i in range(n)]
    def nxt(m, l):
        on = l[F[-1]] if active_low else l[F[-1]] ^ 1
        r = {f: l[port] if i == 0 else l[F[i - 1]] for i, f in enumerate(F)}
        r.update({q: m.AND(on, l["a"] if i == 0 else l[Q[i - 1]]) for i, q in enumerate(Q)})
        return r
    g, gm = _seq(tmp_path, "gold", [port, "a"], F + Q, nxt)
    t, tm = _seq(tmp_path, "gate", [port, "a"], F + Q, nxt)
    return lec.Lec(g, gm, t, tm), Q


def test_registers_in_front_do_not_hide_the_level(tmp_path):
    """12-26 (TIMING): one edge sees only the front registers, which take the port's value at either level"""
    for k, (port, low, front) in enumerate((("rst", True, 1), ("rst", True, 3), ("rst", False, 3), ("rst_n", True, 2), ("rst_n", False, 2), ("rst", True, 9))):
        (tmp_path / str(k)).mkdir()
        L, Q = _piped(tmp_path / str(k), port, low, front)
        lec.noreset_classify(L)
        assert L.rst_asserted["gold"] == L.rst_asserted["gate"] == {f"pi:{port}[0]": 0 if low else 1}, (port, low, front)
        if front <= 3:                                          # the reset window has 4 edges
            assert all(L.rst_val[(sd, f"ff:u_dut.{q}")][0] == 0 for sd in ("gold", "gate") for q in Q)


def test_one_register_decides_when_nothing_changes_any_more(tmp_path):
    L, Q = _piped(tmp_path, "rst", True, 2, n=1)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0}


def _two(tmp_path, front=0):
    """as many registers forced by the one level as by the other"""
    def nxt(m, l):
        return {q: m.AND(l["rst"] if i < 2 else l["rst"] ^ 1, l["a"]) for i, q in enumerate(REGS)}
    g, gm = _seq(tmp_path, "gold", ["rst", "a"], REGS, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst", "a"], REGS, nxt)
    return lec.Lec(g, gm, t, tm)


def test_an_undecidable_level_is_refused(tmp_path, monkeypatch):
    L = _two(tmp_path)
    with pytest.raises(lec.LecError, match=r"reset level of pi:rst\[0\] cannot be decided: 2 register.* 2 only at 1"):
        lec.noreset_classify(L)
    monkeypatch.setenv("OT_LEC_RESET_POLARITY", "name")
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 1}


def test_edges_run_out(tmp_path, monkeypatch):
    monkeypatch.setattr(lec, "RESET_LEVEL_EDGES", (2, 3))
    L, _ = _piped(tmp_path, "rst", True, 5)
    with pytest.raises(lec.LecError, match="cannot be decided"):
        lec.noreset_classify(L)


def test_a_port_that_resets_nothing_keeps_the_name_rule(tmp_path):
    g, gm = _seq(tmp_path, "gold", ["rst", "a"], REGS, lambda m, l: {q: l["a"] for q in REGS})
    t, tm = _seq(tmp_path, "gate", ["rst", "a"], REGS, lambda m, l: {q: l["a"] for q in REGS})
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 1}


def test_the_level_can_be_given_from_the_source(tmp_path, monkeypatch):
    L = _two(tmp_path)
    for b in (0, 1):
        monkeypatch.setenv("OT_LEC_RESET_LEVEL", f"rst={b}")
        lec.noreset_classify(L)
        assert L.rst_asserted == {"gold": {"pi:rst[0]": b}, "gate": {"pi:rst[0]": b}}
        assert L.rst_val[("gold", "ff:u_dut.q0")][0] == (0 if b == 0 else None)


@pytest.mark.parametrize("text,why", [("rst=1", "says 1, the source design says 0"), ("rst=2", "is not port=0"), ("rst", "is not port=0"),
                                      ("rst=0,rst=1", "twice"), ("rst=0 clr=1", "no reset port")])
def test_a_wrong_given_level_stops(tmp_path, monkeypatch, text, why):
    L, _ = _piped(tmp_path, "rst", True, 3)
    monkeypatch.setenv("OT_LEC_RESET_LEVEL", text)
    with pytest.raises(lec.LecError, match=why):
        lec.noreset_classify(L)


def test_a_few_registers_forced_early_by_the_released_level_do_not_decide(tmp_path):
    """3 registers take a constant when the port is high (edge 1), 12 are reset when it is low, behind 3 registers"""
    F, Q, E = ["r0", "r1", "r2"], [f"q{i}" for i in range(12)], ["e0", "e1", "e2"]
    def nxt(m, l):
        r = {f: l["rst"] if i == 0 else l[F[i - 1]] for i, f in enumerate(F)}
        r.update({q: m.AND(l["r2"], l["a"]) for q in Q})
        r.update({e: m.AND(l["rst"] ^ 1, l["a"]) for e in E})
        return r
    g, gm = _seq(tmp_path, "gold", ["rst", "a"], F + Q + E, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst", "a"], F + Q + E, nxt)
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0}


def test_constants_that_run_in_while_released_are_no_reset(tmp_path):
    """12 registers without reset take a constant 0 only while the port is high and hold otherwise; 4 are reset when it is low.  A count of the
    registers forced at one level only would say 'asserted at 1' (12 against 4)"""
    H = [f"h{i}" for i in range(12)]
    def nxt(m, l):
        r = {q: m.AND(l["rst"], l["a"]) for q in REGS}
        r.update({h: m.AND(l["rst"] ^ 1, l[h]) for h in H})
        return r
    g, gm = _seq(tmp_path, "gold", ["rst", "a"], REGS + H, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst", "a"], REGS + H, nxt)
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0}


def test_only_such_constants_and_a_name_without_level_is_refused(tmp_path):
    def nxt(m, l):
        return {q: m.AND(l["rst"] ^ 1, l[q]) for q in REGS}
    g, gm = _seq(tmp_path, "gold", ["rst"], REGS, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst"], REGS, nxt)
    L = lec.Lec(g, gm, t, tm)
    with pytest.raises(lec.LecError, match="cannot be decided"):
        lec.noreset_classify(L)


@pytest.mark.parametrize("port,low", [("rst", 2), ("rst", 3), ("rst_n", 2), ("rst_n", 1)])
def test_a_narrow_majority_is_refused_whatever_the_name(tmp_path, port, low):
    """low of the registers are reset at 0, the other of 2 + low at 1"""
    Q = [f"q{i}" for i in range(2 + low)]
    def nxt(m, l):
        return {q: m.AND(l[port] if i < low else l[port] ^ 1, l["a"]) for i, q in enumerate(Q)}
    g, gm = _seq(tmp_path, "gold", [port, "a"], Q, nxt)
    t, tm = _seq(tmp_path, "gate", [port, "a"], Q, nxt)
    with pytest.raises(lec.LecError, match=f"{low} register.* 2 only at 1"):
        lec.noreset_classify(lec.Lec(g, gm, t, tm))


def test_another_port_in_reset_does_not_hide_the_level(tmp_path):
    """rst (active low) clears q*, which are only set by registers that rst_n holds: with rst_n asserted, q* stay 0 when rst is released"""
    P = [f"p{i}" for i in range(4)]
    def nxt(m, l):
        r = {p: m.AND(l["rst_n"], l["a"]) for p in P}
        r.update({q: m.AND(l["rst"], m.AND(l[p] ^ 1, l[q] ^ 1) ^ 1) for q, p in zip(REGS, P)})
        return r
    g, gm = _seq(tmp_path, "gold", ["rst", "rst_n", "a"], REGS + P, nxt)
    t, tm = _seq(tmp_path, "gate", ["rst", "rst_n", "a"], REGS + P, nxt)
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0, "pi:rst_n[0]": 0}


def test_a_free_running_counter_shows_the_level(tmp_path):
    """mu72 landing: the only registers with a reset are counters without any input; after the release their value is known at every edge, but it moves"""
    def nxt(m, l):
        x = lambda a, b: m.AND(m.AND(a, b ^ 1) ^ 1, m.AND(a ^ 1, b) ^ 1) ^ 1
        return {"c0": m.AND(l["rst"], l["c0"] ^ 1), "c1": m.AND(l["rst"], x(l["c0"], l["c1"]))}
    g, gm = _seq(tmp_path, "gold", ["rst"], ["c0", "c1"], nxt)
    t, tm = _seq(tmp_path, "gate", ["rst"], ["c0", "c1"], nxt)
    L = lec.Lec(g, gm, t, tm)
    lec.noreset_classify(L)
    assert L.rst_asserted["gold"] == {"pi:rst[0]": 0}


def test_a_given_level_is_in_the_result(tmp_path, monkeypatch):
    """the proof rests on the caller's word then: whoever books it must see that"""
    L = _two(tmp_path)
    monkeypatch.setenv("OT_LEC_RESET_LEVEL", "rst=0")
    lec.noreset_classify(L)
    s = lec.noreset_report(L)
    assert s["reset_level_given"] == {"rst": 0} and s["reset_asserted"]["gold"] == {"pi:rst[0]": 0} and s["reset_level_rule"] == "struct"
    monkeypatch.delenv("OT_LEC_RESET_LEVEL")
    monkeypatch.setenv("OT_LEC_RESET_POLARITY", "name")
    lec.noreset_classify(L)
    s = lec.noreset_report(L)
    assert s["reset_level_given"] == {} and s["reset_level_rule"] == "name"


def test_another_given_level_is_another_reset_state(tmp_path, monkeypatch):
    L = _two(tmp_path)
    stamps = set()
    for x in ("", "rst=0", "rst=1"):
        monkeypatch.setenv("OT_LEC_RESET_LEVEL", x)
        stamps.add(lec._native_reset_stamp(L))
    assert len(stamps) == 3


@pytest.mark.parametrize("inv", [0, 1])
@pytest.mark.parametrize("b", [0, 1])
def test_a_given_level_means_the_port_not_the_inverted_literal(tmp_path, monkeypatch, inv, b):
    """the port may enter the model inverted (literal = NOT port): the given level is the port's"""
    L = _two(tmp_path)
    monkeypatch.setenv("OT_LEC_RESET_LEVEL", f"rst={b}")
    key = "pi:rst[0]"
    lit = L.gp[key]
    lv = {}
    R = lec.reset_vars(L.gold, {key: lit ^ inv}, levels=lv)
    assert lv == {key: b} and R == {lit >> 1: b ^ inv}


def test_the_setting_reaches_the_container(tmp_path, monkeypatch):
    from types import SimpleNamespace
    seen = []
    monkeypatch.setattr(lec.subprocess, "run", lambda c, *a, **k: seen.append(c) or SimpleNamespace(returncode=0))
    monkeypatch.setenv("OT_LEC_RESET_LEVEL", "rst=0")
    monkeypatch.setenv("OT_LEC_RESET_POLARITY", "name")
    a = SimpleNamespace(kit=str(tmp_path), out=str(tmp_path / "o"), conflicts=1, jobs=1, netlist=None, reuse=False, gold_frontend=None, hints=None, port_map=None)
    lec.via_docker(a, "img", 1)
    assert "OT_LEC_RESET_LEVEL=rst=0" in seen[0] and "OT_LEC_RESET_POLARITY=name" in seen[0]

"""CLK-TOOL-TAPS-ONCE: die_trial.clock_taps asks die_clock_pins once per type (not per partition), same taps, says where it is."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

# ---- die_trial.clock_taps ----------------------------------------------------------------------------------------

class _P:
    def __init__(self):
        self.parts = {"p3": {"type": "B"}, "p1": {"type": "A"}, "p2": {"type": "A"}, "p4": {"type": "B"}, "p5": {"type": "A"}}

    def to_die(self, n, xy):
        k = int(n[1:])
        return (xy[0] + 100.0 * k + 0.0004, xy[1] - 7.0 * k + 0.0004)


def _old_clock_taps(P, gen_phys):
    out = []
    for n, p in sorted(P.parts.items()):
        for port, x, y in gen_phys.die_clock_pins(P, p["type"]):
            X, Y = P.to_die(n, (x, y))
            out.append((n, port, round(X, 3), round(Y, 3)))
    return out


def test_clock_taps_once_per_type_same_result(monkeypatch, capsys):
    import die_trial
    P = _P()
    calls = []

    def fake(P_, tn):
        calls.append(tn)
        return [(f"clk_{tn}{i}", 1.5 * i, 2.25 * i) for i in range(3)]
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", fake)
    want = _old_clock_taps(P, die_trial.gen_phys)
    assert len(calls) == 5
    calls.clear()
    monkeypatch.setenv("OT_CLOCK_TAPS_LOG_EVERY", "2")
    got = die_trial.clock_taps(P)
    assert got == want and sorted(calls) == ["A", "B"]
    err = capsys.readouterr().err
    assert err.count("clock_taps:") == 2 and "4/5 partitions, 2 types" in err


def test_clock_taps_error_surfaces(monkeypatch):
    import die_trial

    def boom(P_, tn):
        raise ValueError("no entry for " + tn)
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", boom)
    with pytest.raises(ValueError, match="no entry for A"):
        die_trial.clock_taps(_P())


def test_clock_taps_log_off(monkeypatch, capsys):
    import die_trial
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", lambda P_, tn: [("c", 0.0, 0.0)])
    monkeypatch.setenv("OT_CLOCK_TAPS_LOG_EVERY", "0")
    die_trial.clock_taps(_P())
    assert capsys.readouterr().err == ""

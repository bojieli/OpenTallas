"""P-AUTOPILOT-TICK-OVERRUN: tool_skew_measure_all / tools_lag_rows every 3rd tick"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


class FakeAP:
    DRY = False

    def __init__(self, d):
        self.AP_DIR = d
        self.logs = []

    def log(self, m):
        self.logs.append(m)


def setup(monkeypatch):
    runs = []
    rt = ["a" * 40]
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/x", rt[0]))

    def fake_all(AP, cfg, st, ap_dir):
        runs.append(len(runs))
        return {"s81": {"n_differ": len(runs), "tools_lag": f"TOOLS-LAG s81 {len(runs)} commits"}}
    monkeypatch.setattr(KW, "tool_skew_measure_all", fake_all)
    return runs, rt


def test_runs_on_ticks_0_and_3_only(monkeypatch, tmp_path):
    runs, rt = setup(monkeypatch)
    ap = FakeAP(tmp_path)
    got = []
    for tick in range(6):
        rows = KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)
        got.append((len(runs), rows))
    assert [g[0] for g in got] == [1, 1, 1, 2, 2, 2]                  # measured on tick 0 and 3
    assert got[1][1] == got[0][1] == {"s81": {"n_differ": 1, "tools_lag": "TOOLS-LAG s81 1 commits"}}   # consumers get the last value
    assert got[4][1]["s81"]["n_differ"] == 2
    assert json.loads((tmp_path / KW.SKEW_TICK_FILE).read_text())["n"] == 6


def test_rt_change_forces_a_run(monkeypatch, tmp_path):
    runs, rt = setup(monkeypatch)
    ap = FakeAP(tmp_path)
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)                  # tick 0: run
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)                  # tick 1: skip
    rt[0] = "b" * 40
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)                  # tick 2: rt moved -> run
    assert len(runs) == 2
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)                  # tick 3: counter hit, run
    assert len(runs) == 3
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)
    assert len(runs) == 3


def test_config_every_one_runs_each_tick(monkeypatch, tmp_path):
    runs, rt = setup(monkeypatch)
    for _ in range(3):
        KW.tool_skew_measure_gated(FakeAP(tmp_path), {"tool_skew_every_ticks": 1}, {}, tmp_path)
    assert len(runs) == 3


def test_failed_run_still_counts_and_reruns_next_tick(monkeypatch, tmp_path):
    runs, rt = setup(monkeypatch)
    ap = FakeAP(tmp_path)
    monkeypatch.setattr(KW, "tool_skew_measure_all", lambda *a: (_ for _ in ()).throw(RuntimeError("boom")))
    try:
        KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)
    except RuntimeError:
        pass
    book = json.loads((tmp_path / KW.SKEW_TICK_FILE).read_text())
    assert book["n"] == 1 and "rt" not in book                         # rt not recorded: the next tick measures again
    setup_runs = []
    monkeypatch.setattr(KW, "tool_skew_measure_all", lambda *a: setup_runs.append(1) or {})
    KW.tool_skew_measure_gated(ap, {}, {}, tmp_path)
    assert setup_runs == [1]

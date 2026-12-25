"""MEMPOLICY_1210 (COORD 12-10): the small lane closes under 10 % MemAvailable; a die-class job above DIE_BYPASS_MAX_GB is admitted by memory"""
import importlib.machinery, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def reconcile():
    ld = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_mp", os.path.join(HERE, "ot-heavy-reconcile"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_mp", ld))
    argv, sys.argv = sys.argv, ["x"]
    try: ld.exec_module(m)
    finally: sys.argv = argv
    return m


def test_small_lane_closed_under_ten_percent(monkeypatch):
    m = reconcile()
    tot = int([l for l in open("/proc/meminfo") if l.startswith("MemTotal:")][0].split()[1]) / 1048576.0
    assert m.small_lane(8, 0.08 * tot, 0, 20, 16, 30, 0.01 * tot)[0] is False
    assert "MEMPOLICY_1210" in m.small_lane(8, 0.08 * tot, 0, 20, 16, 30, 0.01 * tot)[1]
    assert m.small_lane(8, 0.30 * tot, 0, 20, 16, 30, 0.01 * tot)[0] is True


def test_die_bypass_limited_by_size():
    s = open(os.path.join(HERE, "ot-heavy")).read()
    assert "DIE_BYPASS_MAX_GB:-16" in s and '[ "$_dieby" = 1 ]' in s
    assert "DIECLASS_1125: die-level job admitted at once" in s      # the small die-level bypass is kept (owner rule 11-24)

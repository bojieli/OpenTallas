import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grt_usage as G

HDR = "[INFO GRT-0096] Final congestion report:\nLayer         Resource        Demand        Usage (%)    Max H / Max V / Total Congestion\n" + "-" * 87 + "\n"


def log(rows, total):
    return "noise\n" + HDR + "".join("%-6s %14d %13d %11.2f%% %9d / %d / %d\n" % r for r in rows) + "-" * 87 + "\nTotal %s\n" % total


def test_wrapped_total_recomputed_large_die():
    rows = [("M2", 1500000000, 2000000, 0.13, 0, 0, 0), ("M3", 1500000000, 1500000, 0.10, 3, 0, 7),
            ("M4", 1500000000, 667941, 0.04, 0, 2, 5)]
    r = G.parse_final_report(log(rows, "-1702099001      4167941      -0.24%        3 / 2 / 12"))
    assert r["resource"] == 4500000000 and r["demand"] == 4167941
    assert r["total_wrapped"] and r["reported"]["resource"] == -1702099001
    assert (r["max_h"], r["max_v"], r["total_overflow"]) == (3, 2, 12)
    assert abs(r["usage_pct"] - 0.09) < 0.01


def test_second_log_negative_total():
    rows = [("M2", 2000000000, 10, 0.0, 0, 0, 0), ("M3", 2000000000, 10, 0.0, 0, 0, 0)]
    r = G.parse_final_report(log(rows, "-294967296 20 -0.00% 0 / 0 / 0"))
    assert r["resource"] == 4000000000 and r["total_wrapped"]


def test_consistent_total_not_wrapped_and_none():
    rows = [("M2", 100, 10, 10.0, 0, 0, 0), ("M3", 300, 30, 10.0, 1, 0, 2)]
    r = G.parse_final_report(log(rows, "400 40 10.00% 1 / 0 / 2"))
    assert not r["total_wrapped"] and r["usage_pct"] == 10.0
    assert G.parse_final_report("no report here") is None

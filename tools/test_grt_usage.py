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


def _rows(n, res=1500000000):
    return [("M%d" % (i + 2), res, 1000, 0.0, 0, 0, 0) for i in range(n)]


def test_inspect_passes_full_stack_with_wrapped_total():
    r = G.inspect_report(log(_rows(8), "-951704627 8000 -0.00% 0 / 0 / 0"))
    assert r["verdict"] == "PASS" and r["layers_parsed"] == 8 and r["report"]["total_wrapped"]


def test_inspect_fails_total_only_and_missing_report():
    only_total = G.inspect_report(log([], "-1702099001 4167941 -0.24% 0 / 0 / 0"))
    assert (only_total["verdict"], only_total["reason"], only_total["layers_parsed"]) == ("FAIL", "VACUOUS", 0)
    assert G.inspect_report("nothing")["reason"] == "VACUOUS"


def test_inspect_fails_short_stack_and_header_expectation():
    assert G.inspect_report(log(_rows(5), "1 1 0.00% 0 / 0 / 0"))["reason"] == "COUNT-MISMATCH"
    assert G.inspect_report(log(_rows(8), "1 1 0.00% 0 / 0 / 0"), expected_layers=12)["reason"] == "COUNT-MISMATCH"
    assert G.inspect_report("7000 nets\n" + log(_rows(8), "1 1 0.00% 0 / 0 / 0"))["nets"] == 7000


def test_wrapped_total_is_visible_in_the_verdict_output(capsys, tmp_path):
    rows = [("M%d" % (i + 2), 1500000000, 200000, 0.01, 0, 0, 0) for i in range(8)]       # qc_real_14 shape: Total printed -483468327
    text = log(rows, "-483468327 1600000 0.02% 0 / 0 / 0")
    g = G.inspect_report(text)
    assert g["verdict"] == "PASS" and g["total_wrapped"]
    assert g["note"].startswith("GRT-TOTAL-WRAPPED: printed total overflowed int32 (-483468327), recomputed 0.01% usage") or "GRT-TOTAL-WRAPPED" in g["note"]
    f = tmp_path / "grt.log"
    f.write_text(text)
    import runpy
    import sys
    sys.argv = ["grt_usage.py", str(f)]
    try:
        runpy.run_path(G.__file__, run_name="__main__")
    except SystemExit as e:
        assert e.code == 0
    out = capsys.readouterr().out
    assert "GRT_USAGE PASS" in out and "GRT-TOTAL-WRAPPED" in out
    assert not G.inspect_report(log(rows, "12000000000 1600000 0.01% 0 / 0 / 0"))["note"]    # a consistent total: no note

"""T71 (R42): the die flow's GRT table goes through grt_usage; a wrapped Total is carried into the fabric report, a table without layer rows fails."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fabric_report as FR  # noqa: E402

HDR = "[INFO GRT-0096] Final congestion report:\nLayer         Resource        Demand        Usage (%)    Max H / Max V / Total Congestion\n" + "-" * 87 + "\n"


def log(rows, total):
    return "noise\n" + HDR + "".join("%-6s %14d %13d %11.2f%% %9d / %d / %d\n" % r for r in rows) + "-" * 87 + "\nTotal %s\n" % total


def rows(n, res=1500000000, dem=200000):
    return [("M%d" % (i + 4), res, dem, 0.01, 0, 0, 0) for i in range(n)]


def test_wrapped_total_is_carried_into_the_report():          # the qc_real_14 shape: Total -483468327
    g = FR.grt_guard(log(rows(6), "-483468327 1200000 0.01% 0 / 0 / 0"), min_layers=6)
    assert g["verdict"] == "PASS" and g["total_wrapped"] is True
    assert g["recomputed_resource"] == 9000000000 and g["recomputed_usage_pct"] is not None
    assert g["note"].startswith("GRT-TOTAL-WRAPPED: printed total overflowed int32 (-483468327)")


def test_normal_log_has_no_wrap_note():
    g = FR.grt_guard(log(rows(6, 100, 10), "600 60 10.00% 0 / 0 / 0"), min_layers=6)
    assert g["verdict"] == "PASS" and g["total_wrapped"] is False and g["note"] == ""


def test_log_without_layer_rows_or_report_fails():
    assert FR.grt_guard(log([], "-1702099001 4167941 -0.24% 0 / 0 / 0"))["reason"] == "VACUOUS"
    assert FR.grt_guard("fabric.log without a GRT table")["verdict"] == "FAIL"
    assert FR.grt_guard(log(rows(3), "1 1 0.00% 0 / 0 / 0"), min_layers=6)["reason"] == "COUNT-MISMATCH"

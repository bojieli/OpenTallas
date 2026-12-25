"""GRT-USAGE-TABLE-INT32-OVERFLOW (STACK-TOOLS 12-11): every die-level reader of the GRT Total row uses the recomputed total.
The log is the shape of the real S81 die grt.log (epyc7 DIE-S81-KV/g13/s81/grt.log): layer rows sum to 4260451650, the printed Total wrapped to -34515646."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "chip_assembly")); sys.path.insert(0, str(HERE / "s81_dv")); sys.path.insert(0, str(HERE / "fleet_viz"))
import grt_usage

ROWS = [("M1", 0, 0), ("M2", 0, 0), ("M3", 0, 0), ("M4", 188569916, 394920), ("M5", 189053448, 733735), ("M6", 176031333, 396464),
        ("M7", 785666876, 757889), ("M8", 705875897, 46983), ("M9", 847531348, 240251), ("M10", 573754980, 303363),
        ("M11", 573596804, 0), ("M12", 110200536, 418995), ("M13", 110170512, 460649)]
LOG = ("[INFO GRT-0096] Final congestion report:\nLayer         Resource        Demand        Usage (%)    Max H / Max V / Total Congestion\n" + "-" * 87 + "\n"
       + "".join("%-6s %14d %13d %11.2f%% %9d /  0 /  0\n" % (n, r, d, (100.0 * d / r if r else 0.0), 0) for n, r, d in ROWS)
       + "-" * 87 + "\nTotal        -34515646       3753249          -10.87%             0 /  0 /  0\n\n[INFO GRT-0018] Total wirelength: 44464388 um\n")
RES = sum(r for _, r, _ in ROWS); DEM = sum(d for _, _, d in ROWS)


def test_numbers_are_the_s81_die_ones():
    assert RES == 4260451650 and DEM == 3753249 and RES - 2 ** 32 == -34515646


def test_total_row_recomputed():
    t = grt_usage.total_row(LOG)
    assert t["resource"] == RES and t["demand"] == DEM and t["wrapped"] is True and 0 < t["usage_pct"] < 1
    assert t["printed"]["resource"] == -34515646


def test_v41_die_parse_log():
    import v41_die
    o = v41_die.parse_log(LOG)
    assert o["total_wrapped"] is True and o["total"]["resource"] == RES and o["total"]["usage_pct"] > 0
    assert o["total_printed"]["resource"] == -34515646


def test_v41_corridor_usage_not_negative():
    import v41_corridor, re
    m = re.search(r"GRT-0096\] Final congestion report:.*?Total\s+(-?\d+)\s+(-?\d+)\s+(-?[\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)", LOG, re.S)
    assert v41_corridor._grt_usage_pct(LOG, m) > 0
    assert v41_corridor._grt_usage_pct(LOG, None) is None


def test_die_sta_classify_total(tmp_path):
    import die_sta_classify as D
    out = tmp_path / "case" / "out"; out.mkdir(parents=True)
    (out / "run.log").write_text(LOG)
    g = D.grt_summary(tmp_path / "case", None)
    assert g["grt_total"]["printed_wrapped"] is True and g["grt_total"]["usage_pct"] > 0


def test_plan_now_usage(tmp_path):
    import plan_now, re
    src = plan_now.MET_PY
    i = src.index("def grt(")
    k = src.index("\n", i) + 1
    m = re.search(r"^\S", src[k:], re.M)
    j = k + m.start() if m else len(src)
    ns = {"re": re}
    exec(src[i:j], ns)
    f = tmp_path / "grt.log"; f.write_text(LOG)
    r = ns["grt"](str(f))
    assert 0 < r["grt_usage_pct"] < 1


def test_hbm_die_views_total():
    import hbm_die_views as H
    src = Path(H.__file__).read_text()
    assert "grt_usage.total_row" in src

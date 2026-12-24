"""FLEET-FIX 12-24 (COORD): class_peak() from the p90 of finished peaks with a floor, instead of the all-time maximum.
One 151 GB KV-leaf placement had set the class peak of every placement."""
import importlib.machinery
import importlib.util
import os
import pathlib
import tempfile
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-heavy-reconcile"))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_p90", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_p90", loader))
loader.exec_module(R)

PEAKS = [8.0, 9, 10, 10, 11, 12, 15, 18, 22, 23, 24, 25, 30, 151.0]          # 14 finished runs, one outlier
TABLE = {"run_kit.sh:place": dict(n=14, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=30.0)}


def test_default_off_keeps_the_max():
    with patch.dict(os.environ, {}, clear=False):
        os.environ.pop("CLASS_P90_PEAK", None)
        with patch.object(R, "rd", return_value=""):
            assert R.class_peak("run_kit.sh:place", TABLE) == 151.0


def test_on_uses_p90_with_floor():
    with patch.dict(os.environ, {"CLASS_P90_PEAK": "1"}):
        assert R.class_peak("run_kit.sh:place", TABLE) == 30.0
        small = {"c": dict(n=10, live=0, proved=0, peak_gb=40.0, req_gb=64, p90_gb=9.0)}
        assert R.class_peak("c", small) == 24.0                     # floor
        tiny = {"c": dict(n=10, live=0, proved=0, peak_gb=12.0, req_gb=64, p90_gb=9.0)}
        assert R.class_peak("c", tiny) == 12.0                      # never above the max


def test_outlier_units_and_young_classes_keep_the_max():
    with patch.dict(os.environ, {"CLASS_P90_PEAK": "1"}):
        assert R.class_peak("run_kit.sh:place", TABLE, outlier=True) == 151.0
        young = {"c": dict(n=3, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=10.0)}
        assert R.class_peak("c", young) == 151.0
        nop90 = {"c": dict(n=30, live=0, proved=0, peak_gb=151.0, req_gb=300)}
        assert R.class_peak("c", nop90) == 151.0


def test_outlier_regex():
    for cmd in ("bash /x/S81-OVFSTOP-10/kvt2_gen/gen/run_kit.sh place", "run_kit.sh svc_lo_dsdv_svc_rs__t1", "KV-LEAF-RTL/k/run_kit.sh", "lepe_mu/run_kit.sh", "drc_passes.sh /x/TRUTH-RECHECK/dt1224/slice_station__t30__cl1653104c/db/db.odb"):
        assert R.OUTLIER_RE.search(cmd), cmd
    for cmd in ("bash /x/QC-IDLE-5/coll_core_ring3/gen/run_kit.sh place", "SIGN-QC-SLW/rb_fe_v1/gen/run_kit.sh"):
        assert not R.OUTLIER_RE.search(cmd), cmd


def test_rebuild_sizes_writes_p90_only_from_enough_finished_runs():
    d = tempfile.mkdtemp()
    rows = "".join("2026-12-24T00:00:00\tu%d\trun_kit.sh:place\t300\t%s\t10\t0\n" % (i, p) for i, p in enumerate(PEAKS))
    rows += "".join("2026-12-24T00:00:00\tv%d\tother.sh\t64\t5\t10\t0\n" % i for i in range(3))
    pk = os.path.join(d, "peaks.tsv"); open(pk, "w").write(rows)
    with patch.object(R, "PEAKS", pk), patch.object(R, "SIZES", os.path.join(d, "sizes.json")):
        t = R.rebuild_sizes({})
    assert t["run_kit.sh:place"]["peak_gb"] == 151.0 and t["run_kit.sh:place"]["p90_gb"] == 30.0
    assert "p90_gb" not in t["other.sh"]


# --- PR-REVIEW-2: wiring through books() / phase_target / the n boundary
def _row(**k):
    return dict(dict(unit="u", res=100, active=True, file="", file_age=0, req=100.0, now=10.0, obs=10.0, age=60.0, cls="c"), **k)


def _cp(table, **k):
    with patch.dict(os.environ, {"CLASS_P90_PEAK": "1"}):
        rs = [_row(unit="a", **k)]
        R.books(rs, 1008, 600, table, 0.5)
        return rs[0]["cp"]


def test_books_p90_for_plain_unit_and_max_for_outlier():
    tab = {"c": dict(n=14, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=30.0)}
    assert _cp(tab) == 30.0
    assert _cp(tab, outlier=True) == 151.0


def test_boundary_n7_n8():
    for n, want in ((7, 151.0), (8, 30.0)):
        tab = {"c": dict(n=n, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=30.0)}
        with patch.dict(os.environ, {"CLASS_P90_PEAK": "1"}):
            assert R.class_peak("c", tab) == want, n


def test_class_late_passes_outlier():
    tab = {"c": dict(n=14, live=0, proved=0, peak_gb=151.0, req_gb=300, p90_gb=30.0)}
    with patch.dict(os.environ, {"CLASS_P90_PEAK": "1"}), patch.dict(R._LATE, {"_": {}}):
        assert R.class_late("c", tab) == 30.0
        assert R.class_late("c", tab, True) == 151.0


def test_sizes_merges_p90_by_max():
    import json
    d = tempfile.mkdtemp()
    a, b = os.path.join(d, "a.json"), os.path.join(d, "b.json")
    json.dump({"c": dict(n=9, peak_gb=100.0, req_gb=300, p90_gb=20.0)}, open(a, "w"))
    json.dump({"c": dict(n=3, peak_gb=151.0, req_gb=300, p90_gb=30.0)}, open(b, "w"))
    with patch.object(R, "SIZES", a), patch.object(R, "FLEET", b):
        t = R.sizes()
    assert t["c"]["p90_gb"] == 30.0 and t["c"]["n"] == 9


def test_outlier_flag_wiring_in_source():
    src = open(P).read()
    assert 'outlier=bool(s.get("outlier"))' in src                      # read_units carries it
    assert 'if "outlier" not in s and (cmd or ps):' in src              # never latches False without a command

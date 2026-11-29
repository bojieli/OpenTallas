"""TOOL-RCCAL 11-29 (C-CTS-TT-OPTIMISTIC-VS-GRT, P-GRT-TT-NO-PATH-REPORT): tt_corr.py correlation / gap split, tt_path_dump.tcl,
the TT path report of the post-CTS gate and the correlation stage of the kit runner."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tt_corr  # noqa: E402

TCLSH = shutil.which("tclsh")


def _dump(path, rows, nets=()):
    """rows: (endpoint, slack, launch_lat, data_delay, wire, required) -> an E row with arrival = lat + dd"""
    out = ["#tt_path_dump v1"]
    for ep, slack, lat, dd, wire, req in rows:
        out.append("\t".join(map(str, ["E", ep, slack, lat + dd, req, lat, dd, wire, dd - wire, 5, "sp/" + ep, "setup", 1.0])))
    for n, wc, wd in nets:
        out.append("\t".join(map(str, ["N", n, wc, 1.0, 2, wd])))
    Path(path).write_text("\n".join(out) + "\n")
    return str(path)


def test_gap_splits_into_clock_wire_and_cell_and_adds_up(tmp_path):
    # CTS: lat 100, dd 400 (wire 100), req 480 -> slack -20.  GRT: lat 110, dd 470 (wire 130), req 485 -> slack -95: gap 75
    a = _dump(tmp_path / "a.tsv", [("r1/D", -20.0, 100.0, 400.0, 100.0, 480.0)])
    b = _dump(tmp_path / "b.tsv", [("r1/D", -95.0, 110.0, 470.0, 130.0, 485.0)])
    res, rc = tt_corr.corr(a, b, top=10, threshold=None)
    s = res["split"]
    assert rc == 0 and res["matched"] == 1 and res["wns_gap"] == 75.0
    assert s["gap"]["median"] == 75.0 and s["clock"]["median"] == 5.0 and s["wire"]["median"] == 30.0 and s["cell"]["median"] == 40.0
    assert s["clock"]["median"] + s["wire"]["median"] + s["cell"]["median"] == s["gap"]["median"]


def test_gate_flags_a_gap_over_the_threshold_and_passes_a_correlated_pair(tmp_path):
    a = _dump(tmp_path / "a.tsv", [(f"r{i}/D", -10.0 - i, 100, 400, 100, 490 - i) for i in range(20)])
    bad = _dump(tmp_path / "b.tsv", [(f"r{i}/D", -60.0 - i, 100, 450, 130, 490 - i) for i in range(20)])
    good = _dump(tmp_path / "g.tsv", [(f"r{i}/D", -15.0 - i, 100, 405, 102, 490 - i) for i in range(20)])
    res, rc = tt_corr.corr(a, bad, top=10, threshold=20)
    assert rc == 3 and res["verdict"] == "FLAG" and "wns_gap 50.0 > 20" in res["why"]
    res, rc = tt_corr.corr(a, good, top=10, threshold=20)
    assert rc == 0 and res["verdict"] == "PASS" and res["split"]["pearson"] == 1.0


def test_only_setup_endpoints_and_the_top_n_of_the_reference_count(tmp_path):
    a = _dump(tmp_path / "a.tsv", [("x/D", 0.0, 0, 100, 10, 100), ("y/D", 0.0, 0, 100, 10, 100)])
    t = (tmp_path / "b.tsv")
    _dump(t, [("x/D", -50.0, 0, 150, 10, 100), ("y/D", -5.0, 0, 105, 10, 100)])
    t.write_text(t.read_text() + "E\tz/RN\t-500\t1\t1\t0\t1\t0\t1\t1\tsp\trecovery\t0\n")   # a recovery check is not setup
    res, rc = tt_corr.corr(a, str(t), top=1, threshold=None)
    assert res["matched"] == 1 and res["worst"][0]["ep"] == "x/D" and res["wns_b"] == -50.0


def test_unusable_input_is_exit_2(tmp_path):
    e = tmp_path / "e.tsv"
    e.write_text("#tt_path_dump v1 endpoints 0\n")
    assert tt_corr.main(["corr", str(e), str(e), "--threshold", "20"]) == 2


def test_chain_steps_cover_the_whole_gap(tmp_path):
    p = [_dump(tmp_path / f"{i}.tsv", [("r/D", s, 100, 400 - s, 100 - s / 2, 500)]) for i, s in enumerate((-0.0, -10.0, -40.0, -100.0))]
    res = tt_corr.chain(p, top=5)
    assert len(res["steps"]) == 3 and res["matched"] == 1
    assert round(sum(st["split"]["gap"]["median"] for st in res["steps"]), 6) == res["total"]["gap"]["median"] == 100.0


def test_nets_ratio_per_bucket(tmp_path):
    p = _dump(tmp_path / "p.tsv", [], nets=[("n1", 0.2, 0.1), ("n2", 4.0, 3.0), ("n3", 12.0, 20.0)])
    g = _dump(tmp_path / "g.tsv", [], nets=[("n1", 0.5, 0.2), ("n2", 6.0, 4.0), ("n3", 18.0, 25.0)])
    res = tt_corr.nets(p, g)
    assert res["n"] == 3 and res["c_ratio_all"] == round(24.5 / 16.2, 2)
    b = {x["wcap_lo"]: x for x in res["buckets"]}
    assert b[0.0]["c_ratio"] == 2.5 and b[2.0]["c_ratio"] == 1.5 and b[10.0]["wd_ratio"] == 1.25


def test_main_writes_json_and_prints_one_line(tmp_path, capsys):
    a = _dump(tmp_path / "a.tsv", [("r/D", 0.0, 0, 100, 10, 100)])
    b = _dump(tmp_path / "b.tsv", [("r/D", -30.0, 0, 130, 20, 100)])
    rc = tt_corr.main(["corr", a, b, "--threshold", "20", "--json", str(tmp_path / "c.json")])
    out = capsys.readouterr().out
    assert rc == 3 and out.startswith("OT_TT_CORR FLAG wns_a 0.0 wns_b -30.0 wns_gap 30.0")
    assert json.loads((tmp_path / "c.json").read_text())["verdict"] == "FLAG"


@pytest.mark.skipif(not TCLSH, reason="tclsh")
@pytest.mark.parametrize("name", ["tt_path_dump.tcl", "postcts_gate.tcl", "tt_setup_repair.tcl"])
def test_tcl_files_are_complete(name):
    out = subprocess.run([TCLSH], input=f"set f [open {HERE / name}]; puts [info complete [read $f]]\n", capture_output=True, text=True)
    assert out.stdout.strip() == "1"


def test_path_dump_is_read_only_and_reports_top_n_per_group():
    t = (HERE / "tt_path_dump.tcl").read_text()
    body = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("#"))
    for w in ("repair_timing", "write_db", "estimate_parasitics", "set_wire_rc", "set_layer_rc", "global_route"):
        assert w not in body, w
    assert "report_checks -path_delay max -group_path_count $n" in t and "find_timing_paths -path_delay max -group_path_count $n" in t


def test_postcts_gate_writes_tt_paths_after_its_verdict_and_never_changes_it():
    t = (HERE / "postcts_gate.tcl").read_text()
    i = t.index("TOOL-RCCAL 11-29 (P-GRT-TT-NO-PATH-REPORT")
    assert t.index('puts [format "OT_POSTCTS_GATE %s') < i
    seg = t[i:t.index("# PLAN-READERS-1 11-14", i)]
    assert "ot_tt_path_report /work/postcts_paths_TT.rpt 50" in seg and "ot_tt_path_dump /work/postcts_paths_TT.tsv" in seg
    assert 'ot_pg_C eq "TT"' in seg and "OT_POSTCTS_PATHS" in seg and "set v " not in seg and "catch" in seg


def test_tt_measure_writes_the_dump_only_on_request_and_before_exit():
    t = (HERE / "tt_setup_repair.tcl").read_text()
    m = t[t.index('if {[info exists ::env(OT_TT_SETUP_MEASURE)] && $::env(OT_TT_SETUP_MEASURE) eq "1"} {'):]
    m = m[:m.index("  exit 0\n")]
    assert "OT_TT_PATH_DUMP ot_tt_path_dump 2000 OT_TT_PATH_REPORT ot_tt_path_report 50" in m
    assert "if {![info exists ::env($ot_pd_k)] || $::env($ot_pd_k) eq \"\"} continue" in m and "OT_TT_PATH_DUMP WARNING" in m


def test_run_kit_dumps_cts_reports_grt_and_correlates_after_the_gate():
    import gen_phys
    t = gen_phys.RUN_KIT
    assert "OT_TT_PATH_DUMP=/work/tt_paths_cts.tsv OT_TT_SETUP_MEASURE=1 ODB=\\\"\\$TC4.tt\\\"" in t
    g = t.index("openroad -exit /work/postcts_gate.tcl")
    f = t.index("[ ! -s /work/postcts_paths_TT.rpt ]")
    c = t.index("python3 -I /work/tt_corr.py corr /work/tt_paths_cts.tsv /work/postcts_paths_TT.tsv")
    assert g < f < c < t.index("SETUP_TRIAGE pre-route setup estimate below the stop")
    assert "--threshold \\${TCP:-20}" in t and "rc=" not in t[f:c + 200].split("fi; \\")[0]


def test_flow_refresh_brings_the_helpers_to_running_kits():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_flow_refresh
    got = {(w, n, r) for w, n, r in kit_flow_refresh.ALWAYS}
    assert ("kit+", "tt_path_dump.tcl", "tools/die_plan/tt_path_dump.tcl") in got
    assert ("kit+", "tt_corr.py", "tools/die_plan/tt_corr.py") in got

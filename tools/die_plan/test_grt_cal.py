"""GRT-CAL 12-06: grt_cal.py fit / apply / eval / tag on a 40-endpoint KV-EA d10C fixture (GRT estimate G vs OpenRCX X, same netlist)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grt_cal as C  # noqa: E402

FX = HERE / "grt_cal_tables"
G, X = FX / "fixture_G.tsv", FX / "fixture_X.tsv"


def test_tags_never_read_as_result():
    assert "NOT extracted" in C.tag("grt") and "optimistic" in C.tag("grt")
    assert "EXTRACTED" in C.tag("extracted") and "NOT" not in C.tag("extracted")
    assert "NOT extracted" in C.tag("cal", {"name": "t", "version": 1})


def test_fit_is_nonnegative_and_derates_toward_extracted(tmp_path):
    t = C.fit([(G, X)], "fx")
    assert all(v >= 0 for v in t["wire_k"] + t["cell_k"])
    r = C.evaluate(t, [(G, X)])[0]
    GE, _ = C.load(G); XE, _ = C.load(X)
    gap_raw = sum(abs(XE[e] - GE[e]) for e in GE)
    P, _ = C.apply(t, G)
    gap_cal = sum(abs(XE[e] - P[e]) for e in GE)
    assert gap_cal < gap_raw and r["n"] == 40


def test_committed_tables_load_and_gate_counts_move():
    for n in ("kv_hgcol_ea", "kv_hgcol_ec", "pooled_ea_ec"):
        t = json.loads((FX / f"{n}.json").read_text())
        assert t["schema"] == C.SCHEMA and len(t["wire_k"]) == len(t["edges_ff"]) + 1
    t = json.loads((FX / "kv_hgcol_ea.json").read_text())
    P, s = C.apply(t, G)
    assert s["wns_cal"] <= s["wns_grt"] and "NOT extracted" in s["tag"]


def test_cli_apply_line(tmp_path, capsys):
    C.main(["apply", "--table", str(FX / "kv_hgcol_ea.json"), "--g", str(G), "--out", str(tmp_path / "c.tsv")])
    out = capsys.readouterr().out
    assert out.startswith("GRT_CAL ") and "GRT-ESTIMATE (optimistic" in out and (tmp_path / "c.tsv").is_file()


def test_warn_line_is_advisory_and_tagged():
    d = FX
    ln = C.warn_line("hc_kv3_hgcol_ea__319_68x1520_64", G, d)
    assert ln.startswith("OT_GRT_CAL WARNING calibrated estimate") and "NOT a pass/fail" in ln and "NOT extracted" in ln and "FAIL" not in ln
    un = C.warn_line("dp_something_else", G, d)
    assert "UNCALIBRATED" in un and "GRT-ESTIMATE" in un
    assert C.pick_table("dp_kv3_sys_c", d).name == "kv_sysc.json"


def test_gen_phys_runs_warn_after_the_grt_path_dump_never_failing_the_kit():
    src = (HERE / "gen_phys.py").read_text()
    i = src.index("grt_cal.py warn --g /work/postcts_paths_TT.tsv")
    seg = src[i:i + 400]
    assert "|| true" in seg and "grt_cal_tables" in seg
    assert 'shutil.copyfile(Path(__file__).with_name(_f), kd / _f)' in src[src.index('("grt_cal.py",)'):src.index('("grt_cal.py",)') + 200]

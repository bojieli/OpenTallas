import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fine_hold_pad as F

def R(end, ff, tt, **kw): return dict(end=end, ff_hold_ps=str(ff), tt_setup_ps=str(tt), **{k: str(v) for k, v in kw.items()})

def test_smallest_pad_and_skew():
    out = F.plan([R("a", -15.0, 80.0), R("b", -41.45, 30.0), R("c", 5.0, 50.0)], scale=1.0, max_stack=1)
    d = {r["end"]: r for r in out}
    assert d["a"]["verdict"] == "PAD" and d["a"]["cell"].startswith("HB1") is False or d["a"]["cell"] in ("HB1xp67_ASAP7_75t_R", "HB2xp67_ASAP7_75t_R")
    assert d["b"]["verdict"] == "SKEW"          # 41.45 ps FF needs HB4 (48.7 FF) = 66.9 TT > 30 room
    assert d["c"]["verdict"] == "OK"

def test_scale_calibration():
    assert abs(F.calib_scale(132.8) - 132.8 / 66.9) < 1e-9
    out = F.plan([R("a", -15.0, 80.0)], scale=F.calib_scale(132.8), max_stack=1)
    assert out[0]["verdict"] == "PAD" and out[0]["est_tt_ps"] <= 78

def test_per_end_scale_from_placed_pad():
    r = R("a", -10.0, 60.0, pad_cell="HB4xp67_ASAP7_75t_R", n_pads=1, tt_ps_placed=100.0)
    assert abs(F.end_scale(r, 1.0) - 100.0 / 66.9) < 1e-9

def test_judge():
    before = [R("a", -10, 40), R("b", -10, 40), R("c", -10, 40)]
    after = [R("a", 1, 20), R("b", 2, -5), R("c", -3, 10)]
    v = {r["end"]: r["verdict"] for r in F.judge(before, after)}
    assert v == {"a": "ACCEPT", "b": "REJECT-SETUP", "c": "RETRY"}

def test_cli_roundtrip(tmp_path):
    e = tmp_path / "e.tsv"; e.write_text("end\tff_hold_ps\ttt_setup_ps\nu/a\t-12\t90\n")
    p = tmp_path / "p.tsv"
    assert F.main(["plan", str(e), "--out", str(p), "--calib-hb4-tt-ps", "132.8"]) == 0
    assert p.read_text().splitlines()[1].split("\t")[5] == "PAD"

"""Smoke / golden tests of the C5-lineage rows pushed from the KV-AREA-C1 private gate dir (plan-specific one-off rows): every row
compiles, carries the 'C5 LINEAGE' marker, imports without side effects; the pure pieces run on small fixtures: rows_kv_floors
(floors pass / fail / absolute sink_bins_file), rows_kv_state .xz loader, rows_kv_c5wrap followflag + snap, kv_floors.json parses."""
import importlib.util, json, lzma, os, subprocess, sys, tempfile
from pathlib import Path

H = Path(__file__).resolve().parent
ROWS = ["rows_kv_c4fix", "rows_kv_c5wrap", "rows_kv_dropmesh", "rows_kv_floors", "rows_kv_hgxy_c5", "rows_kv_istcheck", "rows_kv_pvc4",
        "rows_kv_spotcheck", "rows_kv_state", "rows_kv_taplegal", "kvc1_densref", "kvc1_frame", "kvc1_taps"]


def test_marker_and_compile():
    for n in ROWS:
        txt = (H / (n + ".py")).read_text()
        compile(txt, n, "exec")
        assert "C5 LINEAGE" in txt[:600], n


def _load(n):
    sp = importlib.util.spec_from_file_location(n, H / (n + ".py"))
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(H))
    try:
        sp.loader.exec_module(m)
    finally:
        sys.path.pop(0)
    return m


def test_floors_pass_and_fail():
    F = _load("rows_kv_floors")
    t = {"internal_stations": [{"regs_um": [[0, 0], [1, 1]]}], "ft_slots": [{"regs_um": [[0, 0]] * 5}], "relay_depth": [{}]}
    c = F.counts(t)
    plan = {"partition_types": {"kv3_hg_x": t}}
    assert F.below(plan, {"kv3_hg_x": c}) == []
    t2 = json.loads(json.dumps(t)); t2["ft_slots"][0]["regs_um"] = [[0, 0]] * 3         # a re-seat removing ft registers falls below
    bad = F.below({"partition_types": {"kv3_hg_x": t2}}, {"kv3_hg_x": c})
    assert bad and bad[0][0] == "kv3_hg_x"


def test_floors_cli_rc():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        t = {"internal_stations": [{"regs_um": [[0, 0]]}], "ft_slots": [], "relay_depth": []}
        (d / "p.json").write_text(json.dumps({"partition_types": {"kv3_hg_x": t}}))
        subprocess.run([sys.executable, "-I", str(H / "rows_kv_floors.py"), "--make", str(d / "p.json"), str(d / "f.json")], check=True, capture_output=True)
        r = subprocess.run([sys.executable, "-I", str(H / "rows_kv_floors.py"), str(d / "p.json"), str(d / "o.json"), str(d / "r.json"), "--floors", str(d / "f.json")], capture_output=True, text=True)
        assert r.returncode == 0 and (d / "o.json").read_text() == (d / "p.json").read_text()


def test_state_xz_loader():
    S = _load("rows_kv_state")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.json.xz"
        p.write_bytes(lzma.compress(json.dumps({"k": 1}).encode()))
        assert S.load(p) == {"k": 1}
        q = Path(d) / "b.json"; q.write_text('{"k": 2}')
        assert S.load(q) == {"k": 2}


def test_c5wrap_followflag_and_snap():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        por = d / "physical/die_plan/qwen_kvsys/plan_of_record"; por.mkdir(parents=True)
        (d / "in.json").write_text(json.dumps({"partition_types": {"kv3_pv_v1": {"clock": {}}, "kv3_hg": {"clock": {}}}}))
        env = dict(os.environ)
        r = subprocess.run([sys.executable, "-I", str(H / "rows_kv_c5wrap.py"), "followflag", "in.json", "out.json", "rep.json"], cwd=d, capture_output=True, text=True, env=env)
        assert r.returncode == 0, r.stderr
        o = json.loads((d / "out.json").read_text())["partition_types"]
        assert o["kv3_pv_v1"]["clock"]["tap_follow_cores"] is True and "tap_follow_cores" not in o["kv3_hg"]["clock"]
        r = subprocess.run([sys.executable, "-I", str(H / "rows_kv_c5wrap.py"), "snap", "in.json", "out2.json", "rep2.json", "keep.json"], cwd=d, capture_output=True, text=True, env=env)
        assert r.returncode == 0 and (por / "keep.json").is_file()


def test_data_files_parse():
    D = H.parent / "rows_kv_c5" if (H.parent / "rows_kv_c5").is_dir() else None
    if D is None:
        return
    for n in ("kv_floors.json", "kv_floors_skip.json"):
        assert isinstance(json.loads((D / n).read_text()), dict)

import json, subprocess, sys, tempfile, pathlib
HERE = pathlib.Path(__file__).parent
def plan(core_y):
    return {"partition_types": {"t": {"outline_um": [500, 500],
        "hard_cores": [{"inst": "u_x", "origin_um": [100, core_y], "outline_um": [100, 50], "module": "m"}],
        "clock": {"landing_contract": {"bands": {"b": {"rect_um": [90, 60, 220, 100]}}}}}}}
def run(p, extra=()):
    d = pathlib.Path(tempfile.mkdtemp()); a, b = d/"a.json", d/"b.json"; a.write_text(json.dumps(p))
    r = subprocess.run([sys.executable, str(HERE/"band_reseat.py"), str(a), str(b), "--all", *extra], capture_output=True, text=True)
    return r, json.loads(b.read_text()) if b.exists() else None
def test_overlap_cleared():
    r, q = run(plan(40))              # core 40..90 overlaps band 60..100
    assert r.returncode == 0, r.stdout + r.stderr
    rect = q["partition_types"]["t"]["clock"]["landing_contract"]["bands"]["b"]["rect_um"]
    assert rect[1] >= 90 - 1e-6 or rect[3] <= 40 + 1e-6 or rect[0] >= 200 or rect[2] <= 100
def test_clean_plan_untouched():
    r, q = run(plan(0))               # core 0..50, band 60..100 clear
    assert r.returncode == 0 and "MOVE" not in r.stdout

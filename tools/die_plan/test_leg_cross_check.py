"""leg_cross_check.py: red on the c1x t7 row of 12-25 that sent xring_i0 (1,104 bits) over u_xr, green on the row before that move."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leg_cross_check as L

T = "dsdv_slice_c1x_C__t7"


def row(name):
    return json.loads((HERE / "fixtures" / name).read_text())["partition_types"][T]


def run(*a):
    return subprocess.run([sys.executable, str(HERE / "leg_cross_check.py"), *map(str, a)], capture_output=True, text=True)


def test_selftest():
    assert L.selftest() == 0


def test_red_row_names_bus_width_core():
    rep = [r for r in L.check_type(row("leg_cross_red.json"))[0] if r["kind"] == "LEG-CROSS"]
    assert [(r["bus"], r["width"], r["cores"]) for r in rep] == [("xring_i0", 1104, ["u_c.u_xr"])]
    assert rep[0]["z"] > 350


def test_green_row_and_exit_codes(tmp_path):
    assert L.check_type(row("leg_cross_green.json"))[0] == []
    r = run(HERE / "fixtures" / "leg_cross_red.json", "--types", T)
    assert r.returncode == 1 and "LEG-CROSS LONG xring_i0 width 1104" in r.stdout
    assert run(HERE / "fixtures" / "leg_cross_green.json", "--types", T).returncode == 0
    assert run(HERE / "fixtures" / "leg_cross_green.json", "--types", "no_such_type").returncode == 2
    e = tmp_path / "e.json"
    e.write_text(json.dumps({"partition_types": {"x": {"outline_um": [10, 10], "hard_cores": []}}}))
    assert run(e).returncode == 2                      # nothing checked is not a pass


def test_removing_the_core_clears_the_finding():
    t = row("leg_cross_red.json")
    t["hard_cores"] = [c for c in t["hard_cores"] if c["inst"] != "u_c.u_xr"]
    assert not [r for r in L.check_type(t)[0] if r["bus"] == "xring_i0"]

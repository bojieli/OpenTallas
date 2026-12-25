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


def lefroot(tmp_path, t, body):
    """the same made-up view for every core of the row: M6 shapes from body"""
    for c in t["hard_cores"]:
        c["lef"] = "physical/%s.lef" % c["inst"]
        p = tmp_path / c["lef"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("MACRO m\n  OBS\n    LAYER M4 ;\n    RECT 0 0 9999 9999 ;\n%s  END\nEND m\n" % body)
    return [str(tmp_path)]


ALL = "".join("    LAYER M%d ;\n    RECT 0 0 9999 9999 ;\n" % m for m in range(6, 12))


def xring(t, *a, **k):
    return [(r["width"], r["cores"], r["kind"], r["need"], r["free"]) for r in L.check_type(t, *a, **k)[0] if r["bus"] == "xring_i0"]


def test_red_row_names_bus_width_core():
    (w, cores, kind, need, free), = xring(row("leg_cross_red.json"))                  # the sink is a region centre: never a pass
    assert (w, cores, kind, free) == (1104, ["u_c.u_xr"], "UNSURE", None) and need > 5


def test_free_tracks_decide(tmp_path):
    t = row("leg_cross_red.json")                                                     # give the sink its bit places: verdict by numbers
    e, = [e for e in t["internal_stations"] if e["conn"] == "bus:xring_i0"]
    x, y = e.pop("to_um")
    e["regs_um"].append([x, y])
    a, b = lefroot(tmp_path / "a", t, ""), lefroot(tmp_path / "b", t, ALL)
    (_, _, kind, need, free), = xring(t, a)
    assert free > 30 and kind == ("STOP" if need > .5 * free else "NOTE")
    assert xring(t, b)[0][2:] == ("STOP", need, 0)
    assert xring(t, a, use=need / free * 1.01)[0][2] == "NOTE" and xring(t, a, use=need / free * .99)[0][2] == "STOP"
    assert xring(t)[0][2] == "STOP"                                                   # no view


def test_green_row_and_exit_codes(tmp_path):
    assert L.check_type(row("leg_cross_green.json"))[0] == []
    r = run(HERE / "fixtures" / "leg_cross_red.json", "--types", T)
    assert r.returncode == 1 and "xring_i0 width 1104" in r.stdout and "UNKNOWN" in r.stdout
    assert run(HERE / "fixtures" / "leg_cross_green.json", "--types", T).returncode == 0
    assert run(HERE / "fixtures" / "leg_cross_green.json", "--types", "no_such_type").returncode == 2
    e = tmp_path / "e.json"
    e.write_text(json.dumps({"partition_types": {"x": {"outline_um": [10, 10], "hard_cores": []}}}))
    assert run(e).returncode == 2                      # nothing checked is not a pass


def test_removing_the_core_clears_the_finding():
    t = row("leg_cross_red.json")
    t["hard_cores"] = [c for c in t["hard_cores"] if c["inst"] != "u_c.u_xr"]
    assert not [r for r in L.check_type(t)[0] if r["bus"] == "xring_i0"]

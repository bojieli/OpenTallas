"""MDRC-CORES 12-08: a parent pad on a macro pin of another net must be a violation (negative controls)."""
import merged_landing_check as L

PIN = ("M4", (0, 0, 24, 200), "u0", "d[0]", "net_a", "SIGNAL")


def run(shapes, pin=PIN):
    c = L.Landing([pin])
    for s in shapes:
        c.feed(*s)
    return c.result()


def test_own_net_landing_is_legal():
    r = run([("M4", (0, 100, 24, 400), "net_a", "SIGNAL")])
    assert (r["violations"], r["landed_pin_shapes"]) == (0, 1)


def test_pad_of_another_net_on_the_pin_fails():
    r = run([("M4", (0, 100, 24, 400), "net_b", "SIGNAL")])
    assert r["violations"] == 1 and r["examples"][0]["parent_net"] == "net_b"


def test_abutment_fails_and_a_corner_touch_does_not():
    assert run([("M4", (24, 50, 60, 74), "net_b", "SIGNAL")])["violations"] == 1
    assert run([("M4", (24, 200, 60, 224), "net_b", "SIGNAL")])["violations"] == 0


def test_other_layer_and_distant_metal_are_ignored():
    assert run([("M5", (0, 0, 24, 200), "net_b", "SIGNAL"), ("M4", (48, 0, 72, 200), "net_b", "SIGNAL")])["violations"] == 0


def test_signal_on_an_unconnected_pin_fails_and_supply_pins_take_their_supply():
    nc = PIN[:4] + (None, "SIGNAL")
    assert run([("M4", (0, 0, 24, 50), "net_b", "SIGNAL")], nc)["violations"] == 1
    vdd = ("M5", (0, 0, 100, 24), "u0", "VDD", None, "POWER")
    assert run([("M5", (0, 0, 100, 24), "VDD", "POWER")], vdd)["violations"] == 0
    assert run([("M5", (0, 0, 100, 24), "VSS", "GROUND")], vdd)["violations"] == 1


def test_place_follows_the_instance_orientation():
    r = (1, 2, 3, 5)      # on a 10 x 20 master placed at (100, 200)
    assert L.place(r, "R0", 100, 200, 10, 20) == (101, 202, 103, 205)
    assert L.place(r, "MY", 100, 200, 10, 20) == (107, 202, 109, 205)
    assert L.place(r, "MX", 100, 200, 10, 20) == (101, 215, 103, 218)
    assert L.place(r, "R180", 100, 200, 10, 20) == (107, 215, 109, 218)
    assert L.place(r, "R90", 100, 200, 10, 20) == (115, 201, 118, 203)


def test_view_gap_module_loads_when_run_isolated():
    """python3 -I leaves the tool directory off sys.path: the view-coverage pick silently never ran"""
    import pathlib, subprocess, sys
    here = pathlib.Path(__file__).resolve().parent
    code = ("import runpy,sys; m=runpy.run_path(%r); g=m['view_gap_um2'];\n"
            "try: g('/nonexistent.lef','/nonexistent','/dev/null/x')\n"
            "except ModuleNotFoundError: sys.exit(1)\n"
            "except Exception: pass") % str(here / "merged_drc_record.py")
    assert subprocess.run([sys.executable, "-I", "-c", code]).returncode == 0

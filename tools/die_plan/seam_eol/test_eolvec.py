import pytest
pytest.importorskip("shapely")
import eolvec
def run(L, a, b, marker=(0, 0, 0, 24)):
    sh = [("a", "wire") + tuple(a), ("b", "wire") + tuple(b)]
    r = eolvec.analyse(sh, L, marker)
    return [x for x in r if x["inside"]]
# M4 horizontal wires, width 24 (EOL width 25): a ends at x=0 (tip edge x=0, y 0..24); b on the adjacent track above
def test_all():
    A = (-600, 0, 0, 24)
    assert not run("M4", A, (-325 - 20, 48, -20, 72)), "adjacent track, lateral 24 = side: boundary legal"
    assert run("M4", A, (-325 - 20, 47, -20, 71)), "lateral 23 < side 24: corner strictly inside -> real"
    assert run("M4", A, (14, 0, 614, 24)), "facing tips 14 < fwd 48 -> real"
    assert run("M4", A, (24, 0, 624, 24)), "facing tips 24 < fwd 48 -> real"
    assert not run("M4", A, (48, 0, 648, 24)), "facing tips 48 = fwd: boundary legal"
    assert run("M4", A, (47, 0, 647, 24)), "facing 47 -> real"
    assert not run("M4", A, (10, 48, 600, 72)), "other track, lateral 24: legal"
    # M6 width 32 (EOL < 50), side 32
    A6 = (-800, 0, 0, 32)
    assert not run("M6", A6, (-400, 32 + 32, -10, 96)), "M6 lateral 32 legal"
    assert run("M6", A6, (-400, 32 + 31, -10, 95)), "M6 lateral 31 real"
    # M3 vertical width 18, side 13, fwd 31
    A3 = (0, -600, 18, 0)
    assert not run("M3", A3, (18 + 13, -500, 18 + 13 + 18, -3), (0, -3, 18, 0)), "M3 lateral 13 legal"
    assert run("M3", A3, (18 + 12, -500, 18 + 12 + 18, -3), (0, -3, 18, 0)), "M3 lateral 12 real"
    assert not run("M3", A3, (0, 31, 18, 600), (0, 0, 18, 31)), "M3 facing 31 = fwd legal"
    assert run("M3", A3, (0, 30, 18, 600), (0, 0, 18, 30)), "M3 facing 30 real"
    # same net, two disconnected polygons count as different pins
    sh = [("a", "wire", -600, 0, 0, 24), ("a", "wire", 14, 0, 614, 24)]
    assert [x for x in eolvec.analyse(sh, "M4", (0, 0, 14, 24)) if x["inside"]], "same-net disconnected polygons are checked"
    # touching same-net shapes merge: no EOL edge
    sh = [("a", "wire", -600, 0, 0, 24), ("a", "wire", 0, 0, 614, 24)]
    assert not eolvec.analyse(sh, "M4", (0, 0, 14, 24))
if __name__ == "__main__":
    test_all(); print("ok")


def test_refuses_non_eol_rules():
    assert eolvec.check_rules(["Lef58EolKeepOut"], 1) is None
    assert eolvec.check_rules(["Corner Spacing"], 1) is not None
    assert eolvec.check_rules(["Lef58EolKeepOut", "Metal Spacing"], 2) is not None
    assert eolvec.check_rules(None, 1) is not None
    assert eolvec.check_rules([], 1) is not None


def test_main_exit_code():
    import subprocess, sys, json, tempfile, os
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"shapes": {"w0": []}}, f); f.close()
    p = subprocess.run([sys.executable, os.path.join(os.path.dirname(eolvec.__file__), "eolvec.py"), f.name, "M4",
                        "[[0,0,0,24]]", '["Corner Spacing"]'], capture_output=True)
    assert p.returncode == 2
    p = subprocess.run([sys.executable, os.path.join(os.path.dirname(eolvec.__file__), "eolvec.py"), f.name, "M4",
                        "[[0,0,0,24]]"], capture_output=True)
    assert p.returncode == 2

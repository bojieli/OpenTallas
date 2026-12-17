"""kvpc_exact_m45_gate.judge: every removed-piece class, and the verdict, on small synthetic before / after views."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvpc_exact_m45 as K
import kvpc_exact_m45_gate as G


def _lef(m4):
    rects = "".join(f"     RECT  {a} {b} {c} {d} ;\n" for a, b, c, d in m4)
    return ("VERSION 5.8 ;\nMACRO core\n  CLASS BLOCK ;\n  SIZE 20 BY 20 ;\n  OBS\n    LAYER M4 ;\n" + rects +
            "    LAYER M5 ;\n  END\nEND core\n")


def _judge(tmp_path, before, after, shapes):
    b, a, s = tmp_path / "b.lef", tmp_path / "a.lef", tmp_path / "s.tsv"
    b.write_text(_lef(before))
    a.write_text(_lef(after))
    s.write_text("".join("\t".join(map(str, row)) + "\n" for row in shapes))
    return G.judge(K, b, a, s)


def test_halo_classes_pass(tmp_path):
    r = _judge(tmp_path, [(1, 1, 1.1, 1.2), (5, 5, 5.1, 5.2)], [],
               [("BPIN", "a", "M4", 1000, 1210, 1100, 1300), ("WIRE", "a", "M4", 1000, 1100, 1100, 1150),
                ("BPIN", "b", "M4", 5000, 5210, 5100, 5300)])
    assert r["counts"]["M4"] == {"HALO-EMPTY": 1, "HALO-OWN": 1} and r["verdict"] == "PASS"


def test_foreign_and_pg_fail(tmp_path):
    r = _judge(tmp_path, [(1, 1, 1.1, 1.2), (5, 5, 5.1, 5.2)], [],
               [("BPIN", "a", "M4", 1000, 1210, 1100, 1300), ("WIRE", "x", "M4", 1000, 1100, 1100, 1150),
                ("BPIN", "b", "M4", 5000, 5210, 5100, 5300), ("SWIRE", "VDD", "M4", 5000, 5000, 5100, 5200)])
    assert r["counts"]["M4"] == {"FOREIGN": 1, "PG-CUT": 1} and r["verdict"] == "FAIL"


def test_sliver_residue_has_a_numeric_tolerance(tmp_path):
    # no pin, no metal: a 6 nm sliver is SLIVER-RESIDUE (pass); a 100 nm piece is unexplained (fail)
    ok = _judge(tmp_path, [(5, 5, 5.2, 5.006)], [], [])
    assert ok["counts"]["M4"] == {"SLIVER-RESIDUE": 1} and ok["verdict"] == "PASS"
    bad = _judge(tmp_path, [(5, 5, 5.2, 5.1)], [], [])
    assert bad["counts"]["M4"] == {"NO-PIN-UNEXPLAINED": 1} and bad["verdict"] == "FAIL"
    # a thin piece within grow (48 nm) of real metal is NOT a residue: it guards that metal
    near = _judge(tmp_path, [(5, 5, 5.2, 5.006)], [], [("WIRE", "x", "M4", 5000, 5030, 5200, 5054)])
    assert near["counts"]["M4"] == {"NO-PIN-UNEXPLAINED": 1}


def test_added_obs_fails(tmp_path):
    r = _judge(tmp_path, [], [(1, 1, 2, 2)], [])
    assert r["added"]["M4"] == 1 and r["verdict"] == "FAIL"

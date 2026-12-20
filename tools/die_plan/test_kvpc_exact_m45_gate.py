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


def test_proximity_is_per_piece_not_per_region(tmp_path):
    # one merged region: a piece next to pin a, joined to a long thin piece reaching x 3.0 that holds net b's metal.  Pin b
    # lies inside the region's bbox + 50 nm (y 1.21) but 186 nm from the piece with b's metal: per piece, b is NOT near, so
    # that metal is foreign there.  Judged on the region's bbox (the reviewed form), b counted as near: HALO-OWN, a pass.
    r = _judge(tmp_path, [(1, 1, 1.1, 1.2), (1.1, 1, 3.0, 1.024)], [],
               [("BPIN", "a", "M4", 1000, 1210, 1100, 1300), ("WIRE", "b", "M4", 2900, 1000, 2950, 1024),
                ("BPIN", "b", "M4", 2900, 1210, 2950, 1300)])
    assert r["counts"]["M4"] == {"FOREIGN": 1} and r["verdict"] == "FAIL"


def test_exposed_foreign_metal_within_min_spacing(tmp_path):
    # the removed piece holds no metal, but a foreign wire 10 nm beside it is no longer covered by the after OBS
    r = _judge(tmp_path, [(1, 1, 1.1, 1.2), (1.11, 1, 1.2, 1.2)], [],
               [("BPIN", "a", "M4", 1000, 1210, 1100, 1300), ("WIRE", "x", "M4", 1110, 1000, 1200, 1200)])
    # two regions (10 nm apart): the one holding x is FOREIGN, the one beside it EXPOSED
    assert r["counts"]["M4"] == {"EXPOSED": 1, "FOREIGN": 1} and r["verdict"] == "FAIL"
    r2 = _judge(tmp_path, [(1, 1, 1.1, 1.2)], [], [("BPIN", "a", "M4", 1000, 1210, 1100, 1300),
                                                   ("WIRE", "x", "M4", 1110, 1000, 1200, 1200)])
    assert r2["counts"]["M4"] == {"EXPOSED": 1} and r2["verdict"] == "FAIL"
    # the same wire still covered by after OBS: not exposed
    r3 = _judge(tmp_path, [(1, 1, 1.1, 1.2), (1.1, 1, 1.25, 1.2)], [(1.1, 1, 1.25, 1.2)],
                [("BPIN", "a", "M4", 1000, 1210, 1100, 1300), ("WIRE", "x", "M4", 1110, 1000, 1200, 1200)])
    assert r3["counts"]["M4"] == {"HALO-EMPTY": 1} and r3["verdict"] == "PASS"


def test_dbu_header_of_the_dump_wins(tmp_path):
    s = tmp_path / "s.tsv"
    s.write_text("# dbu 4000\nWIRE\tx\tM4\t4000\t4000\t8000\t8000\n")
    rows, dbu = G.read_shapes(s, dbu=1000)
    assert dbu == 4000 and rows == [("WIRE", "x", "M4", (1000, 1000, 2000, 2000))]


def test_check_end_to_end_and_expect_before_sha(tmp_path, capsys):
    # a tiny real splice (the kvpc_exact_m45 unit-test fixture): PASS with the right reference sha, FAIL with a wrong one
    import test_kvpc_exact_m45 as T
    b, d, s = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "s.tsv"
    b.write_text(T.BASE)
    d.write_text(T.HEAD + "  OBS\n    LAYER M4 ;\n     RECT  0.5 49.5 1.05 50 ;\n    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n"
                 "END core\n")
    s.write_text("# dbu 1000\nBPIN\ta\tM4\t1000\t49500\t1050\t50000\nWIRE\ta\tM4\t500\t49500\t1050\t50000\n"
                 "SWIRE\tVSS\tM5\t40000\t0\t40024\t50000\n")
    args = ["check", "--base", str(b), "--detail", str(d), "--shapes", str(s), "--work", str(tmp_path)]
    assert G.main(args) == 2                                   # --expect-before-sha is mandatory ...
    assert "NOT-RUN" in capsys.readouterr().out
    assert G.main(args + ["--reference-only"]) == 0           # ... unless --reference-only says so
    out = capsys.readouterr().out
    assert "KVPC_GATE PASS" in out
    ref = out.split("before ")[1].split()[0]
    assert G.main(args + ["--expect-before-sha", "0" * 64]) == 1
    assert "KVPC_GATE FAIL" in capsys.readouterr().out
    assert len(ref) == 16

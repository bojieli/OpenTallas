"""OWNER 11-29: the defect field of a new export comes from checks that already ran."""
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "die_plan"), str(HERE.parent / "fleet")]
import auto_export as AE  # noqa: E402

NS = {"os": os, "json": json, "glob": __import__("glob")}
src = AE.PROBE                              # already formatted
exec(compile(src[src.index("def known_defect("):src.index("def unit(")], "probe", "exec"), NS)


def run(tmp, lecs=(), pg=None):
    sod, base = tmp / "kit" / "signoff", tmp / "kit" / "base"
    sod.mkdir(parents=True)
    base.mkdir()
    (base / "6_final.v").write_text("module m; endmodule\n")
    sha = hashlib.sha256((base / "6_final.v").read_bytes()).hexdigest()
    for i, (v, differs, tied) in enumerate(lecs):
        d = tmp / "kit" / ("lec_routed_%d" % i)
        d.mkdir()
        j = dict(verdict=v, counts=dict(compare_points=10, differs=differs))
        if tied in ("this", "other"):
            j["netlist_sha256"] = sha if tied == "this" else "0" * 64
        elif tied == "path":
            j["netlist"] = str(base / "6_final.v")
        elif tied == "work":
            j["netlist"] = "/work/base/6_final.v"
        (d / "lec.json").write_text(json.dumps(j))
        os.utime(d / "lec.json", (2e9 + i, 2e9 + i))
    rec = {"checks": {"pg": pg or {"open_terms": 0, "verdict": "PASS"}}}
    return NS["known_defect"](rec, str(sod), str(tmp / "kit"), str(base), lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest())[0]


def test_open_supply_terminals(tmp_path):
    assert run(tmp_path, pg={"open_terms": 3, "verdict": "FAIL"}) == ""      # census report-only (COORD 12-03)


def test_proven_difference_and_missing_registers_only(tmp_path):
    assert run(tmp_path / "a", [("NOT EQUIVALENT", 4, "this")]) == "C-LEC-PROVEN-DIFF"
    assert run(tmp_path / "b", [("KEEP FAIL", 0, "this")]) == "C-KEPT-REGISTER-MISSING"
    assert run(tmp_path / "c", [("UNPROVEN", 261, "this")]) == ""            # unproven / incomplete is not a defect
    assert run(tmp_path / "d", [("NOT EQUIVALENT", 0, "this")]) == ""
    assert run(tmp_path / "e", [("NOT EQUIVALENT", 4, "other")]) == ""       # another netlist
    assert run(tmp_path / "f", [("NOT EQUIVALENT", 4, "")]) == ""            # proof names no netlist
    assert run(tmp_path / "g", [("NOT EQUIVALENT", 4, "this"), ("EQUIVALENT", 0, "this")]) == ""   # a later proof of the same netlist clears it
    assert run(tmp_path / "h") == ""
    assert run(tmp_path / "i", [("NOT EQUIVALENT", 4, "path")]) == "C-LEC-PROVEN-DIFF"        # older LEC names the netlist by path
    assert run(tmp_path / "j", [("NOT EQUIVALENT", 4, "this"), ("UNPROVEN", 9, "this")]) == ""  # the newest proof decides
    assert run(tmp_path / "k", [("KEEP FAIL", 5, "work")]) == "C-KEPT-REGISTER-MISSING"      # container path of the kit

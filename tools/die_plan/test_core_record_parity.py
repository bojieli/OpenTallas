"""Negative controls: a netlist that computes something else, and a view with a moved / extra pin, must be flagged."""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_record_lefdef as LD


def _aig(path, lit0, lit1):
    """2 inputs (var 1, 2), 1 latch (var 3, the output capture), 1 AND (var 4 = lit0 & lit1)"""
    hi, lo = max(lit0, lit1), min(lit0, lit1)
    path.write_bytes(b"aig 4 2 1 0 1\n8\n" + bytes([8 - hi, hi - lo]))
    path.with_suffix(".map").write_text("input 0 0 a\ninput 1 0 b\nlatch 0 0 lec_po_o$_DFF_P_.lecq\n")


def _cosim(tmp_path, gate_lits):
    _aig(tmp_path / "gold.aig", 2, 4)
    _aig(tmp_path / "gate.aig", *gate_lits)
    subprocess.run([sys.executable, str(HERE / "core_record_cosim.py"), str(HERE / "lec.py"), str(tmp_path), "--cycles", "90",
                    "--json", str(tmp_path / "r.json")], check=True)
    return json.loads((tmp_path / "r.json").read_text())["verdict"]


def test_cosim_same_function(tmp_path):
    assert _cosim(tmp_path, (4, 2)) == "COSIM-MATCH"


def test_cosim_flags_other_function(tmp_path):
    assert _cosim(tmp_path, (2, 5)) == "COSIM-DIFF"


def test_cosim_reset_names():
    src = (HERE / "core_record_cosim.py").read_text()
    pat = re.compile(src.split('RST = re.compile(r"')[1].split('")')[0])
    assert all(pat.search(n) for n in ("rst", "rst_n", "rst_in", "wrst_n", "u_ox__rrst_n", "t_rst_n"))
    assert not any(pat.search(n) for n in ("first", "burst", "worst_n"))


LEF = """MACRO m
  SIZE 10.0 BY 10.0 ;
  PIN a
    PORT
      LAYER M4 ;
        RECT 0.0 1.0 0.2 1.1 ;
    END
  END a
END m
"""


def _def(y):
    return ("UNITS DISTANCE MICRONS 1000 ;\nDIEAREA ( 0 0 ) ( 10000 10000 ) ;\nPINS 1 ;\n"
            "    - a + NET a + DIRECTION INPUT + USE SIGNAL\n      + PORT\n        + LAYER M4 ( -100 -50 ) ( 100 50 )\n"
            "        + PLACED ( 100 %d ) N ;\nEND PINS\n" % y)


def test_lefdef_match():
    assert LD.compare(LEF, _def(1050))["status"] == "MATCH"


def test_lefdef_flags_moved_pin():
    r = LD.compare(LEF, _def(5000))
    assert r["status"] == "DIFF" and r["moved"] == ["a"]

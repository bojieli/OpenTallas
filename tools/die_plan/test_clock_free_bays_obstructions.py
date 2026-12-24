"""clock_free_bays: a database with M2-M7 routing obstructions the DEF did not carry is refused; M1 / M8+ ones are no finding (DIE-HEAD 12-24)."""
import ast
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_free_bays as B  # noqa: E402


def test_dump_script_is_valid_python_and_counts_layers():
    ast.parse(B.ODB_DUMP.replace("@ODB@", "x.odb").replace("@CELLS@", "[]"))
    assert "obs_m2_m7" in B.ODB_DUMP and "('M2', 'M3', 'M4', 'M5', 'M6', 'M7')" in B.ODB_DUMP and "obs_layers" in B.ODB_DUMP


def test_m8_only_database_is_no_finding():
    B.check_obstructions_read({"obstructions": 5751, "obs_m2_m7": 0}, {"obstructions": 0})          # hd_tile: 5751, all M8


def test_all_m2_m7_read_is_no_finding():
    B.check_obstructions_read({"obstructions": 900, "obs_m2_m7": 804}, {"obstructions": 804})        # hd_lep0N_w


def test_missing_m2_m7_obstructions_are_refused_with_the_counts():
    with pytest.raises(SystemExit) as e:
        B.check_obstructions_read({"obstructions": 900, "obs_m2_m7": 804}, {"obstructions": 800}, "db.odb")
    m = str(e.value)
    assert "804" in m and "800" in m and "db.odb" in m
    with pytest.raises(SystemExit):
        B.check_obstructions_read({"obs_m2_m7": 1}, {"obstructions": 0})                              # one missing is enough


def test_the_map_reads_a_blockage_section_as_metal(tmp_path):
    import test_clock_free_bays as T
    T.make(tmp_path)
    d = (tmp_path / "t.def").read_text().replace("END DESIGN", "BLOCKAGES 2 ;\n - LAYER M5 RECT ( 5400 0 ) ( 8000 270 ) ;\n - LAYER M8 RECT ( 0 0 ) ( 10800 1080 ) ;\nEND BLOCKAGES\nEND DESIGN")
    (tmp_path / "t.def").write_text(d)
    size, cls = B.read_lef_sizes([tmp_path / "x_sc7p5t.lef"])
    m = B.BayMap(B.build_map(tmp_path / "t.def", "t", size, cls, {}, "stack"))
    assert m.free(0, 0) and not m.free(5832, 0) and m.d["stats"]["obstructions"] == 1                # M5 blocks, M8 does not


def test_map_odb_refuses_when_the_def_lost_obstructions(tmp_path, monkeypatch):
    odb = tmp_path / "x.odb"
    odb.write_bytes(b"odb")
    lib = {"size": {}, "vias": {}, "cls": {}, "cells": None, "obs_m2_m7": 3, "obs_layers": {"M2": 3}}
    monkeypatch.setattr(B, "odb_to_def", lambda *a, **k: (str(tmp_path / "b.def"), lib))
    monkeypatch.setattr(B, "build_map", lambda *a, **k: {"stats": {"obstructions": 1}})
    with pytest.raises(SystemExit) as e:
        B.map_odb(str(odb), "t", str(tmp_path / "out.json"))
    assert "3" in str(e.value) and "read only 1" in str(e.value)
    assert not (tmp_path / "out.json").exists()                      # no map is written


def test_dump_obstruction_lines_count_layers_on_a_fake_block(tmp_path):
    import json
    src = B.ODB_DUMP
    tail = src[src.index("lay = {}"):]
    tail = tail[:tail.index('"""')] if '"""' in tail else tail
    (tmp_path / "lib.json").write_text("{}")
    tail = tail.replace("/o/lib.json", str(tmp_path / "lib.json"))

    class L:
        def __init__(s, n): s.n = n
        def getName(s): return s.n

    class O:
        def __init__(s, n): s.l = None if n is None else L(n)
        def getBBox(s): return s
        def getTechLayer(s): return s.l

    class Blk:
        def getObstructions(s): return [O("M2"), O("M5"), O("M5"), O("M7"), O("M8"), O("M1"), O(None)]

    ns = {"b": Blk(), "json": json}
    exec(tail, ns)                                                    # noqa: S102 - the dump's own lines, fake block
    got = json.loads((tmp_path / "lib.json").read_text())
    assert got["obs_layers"] == {"M2": 1, "M5": 2, "M7": 1, "M8": 1, "M1": 1, "none": 1}
    assert got["obs_layers"]["M5"] == 2                                # two on one layer: counts add, not set
    assert got["obs_m2_m7"] == 4

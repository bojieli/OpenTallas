"""KV-GRID: gen_hgland.py structural test on synthetic inputs (no EDA)."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _inputs(t):
    cols = [dict(name=f"a_bt_i[{b}]", layer="M4", x=319.68, y=round(250.008 + b * 0.048 * 13, 3)) for b in range(1559)]
    (t / "pins_o.json").write_text(json.dumps(dict(pins=cols)))
    v = t / "v"
    v.mkdir()
    (v / "pins.json").write_text(json.dumps([dict(bus="d", bit=b, layer="M4", x=0.042, y=8.892 + 0.192 * b, face="W") for b in range(1560)]))
    (t / "cells.sv").write_text("module ot_dp_st #(parameter integer W = 1) (input wire clk);\nendmodule\n"
                                "module ot_dp_dly #(parameter integer W = 1) (input wire clk);\nendmodule\n")


def _run(t, *extra):
    out = t / "out"
    subprocess.run([sys.executable, "-I", str(HERE / "gen_hgland.py"), "--strip", "e", "--pins-from", str(t / "pins_o.json"),
                    "--views", str(t / "v"), "--bind-cells", str(t / "cells.sv"), "--out", str(out), *extra], check=True)
    return out


def test_strip_files_consistent():
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        _inputs(t)
        o = _run(t, "--core-tap")
        pins = json.loads((o / "pins.json").read_text())["pins"]
        names = [p["name"] for p in pins]
        assert len(names) == len(set(names))
        core = json.loads((o / "kv3_hgland_e_core.json").read_text())
        assert set(core["pin_class"]) == set(names)
        assert core["pin_class"]["clk_c1"] == "clk"
        for face_x in (0.0, 129.6):   # no two pins on one track of a face
            ys = [p["y"] for p in pins if p["x"] == face_x and p["layer"] == "M4"]
            assert len(ys) == len(set(ys))
        # abutment: strip W-face a_bt_o rows equal the column a_bt_i rows
        col = {int(q["name"].split("[")[1][:-1]): q["y"] for q in json.loads((t / "pins_o.json").read_text())["pins"]}
        got = {int(p["name"].split("[")[1][:-1]): p["y"] for p in pins if p["name"].startswith("a_bt_o[")}
        assert all(abs(got[b] - col[b]) < 0.025 for b in col)
        hc = json.loads((o / "hard_children.json").read_text())
        blk = hc["blocks"][0]
        assert blk["orient"] == "MY" and abs(blk["y"] - 1166.412) < 1e-6   # macro track offset 0.012 (DRT-0073 otherwise)
        assert blk["x"] + 44.064 < 129.6
        rec = json.loads((o / "recipes_tile.json").read_text())
        assert rec["kv3_hgland_e"]["clock_taps"]["core_taps"] == [["clk_c1", "u_cl"]]
        assert "i_ectl_tN_i" in rec["kv3_hgland_e"]["timed_face"]["buses"]

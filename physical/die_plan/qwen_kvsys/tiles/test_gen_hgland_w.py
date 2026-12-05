"""KV-GRID: gen_hgland_w.py structural test on synthetic inputs (no EDA)."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[3] / "rtl" / "common"


def test_west_strip_files():
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        cols = [dict(name=f"b_ft6_i[{b}]", layer="M4", x=0.0, y=round(1264.2 + b * 0.048 * 4, 3)) for b in range(1057)]
        (t / "ea.json").write_text(json.dumps(dict(pins=cols)))
        v = t / "v"
        v.mkdir()
        (v / "pins.json").write_text(json.dumps(dict(pins=[dict(name=f"d[{b}]", face="W", x=0.042, y=7.26 + 0.192 * b, layer="M4") for b in range(1057)])))
        (t / "cells.sv").write_text("module ot_dp_st #(parameter integer W = 1) (input wire clk);\nendmodule\nmodule ot_dp_rrelay (input wire clk);\nendmodule\n")
        out = t / "out"
        subprocess.run([sys.executable, "-I", str(HERE / "gen_hgland_w.py"), "--pins-from", str(t / "ea.json"), "--views", str(v),
                        "--bind-cells", str(t / "cells.sv"), "--rtl-common", str(COMMON), "--out", str(out)], check=True)
        pins = json.loads((out / "pins.json").read_text())["pins"]
        names = [p["name"] for p in pins]
        assert len(names) == len(set(names))
        core = json.loads((out / "kv3_hgland_w_core.json").read_text())
        assert set(core["pin_class"]) == set(names)
        for x in (0.0, 103.68):
            ys = [p["y"] for p in pins if p["x"] == x and p["layer"] == "M4"]
            assert len(ys) == len(set(ys))
        rtl = (out / "rtl" / "kv3_hgland_w.sv").read_text()
        for m in ("u_cland_origin", "u_cland_reader_start_ft6_i_4", "u_cland_collect_rst_n_t15", "u_ft_ft6_o_0"):
            assert m in rtl
        assert "fclk_out_cland_up_w" not in rtl.replace("// fclk_out_cland_up_w", "")   # type-level tap, not in the tile
        cells = (out / "rtl" / "hgland_cells.sv").read_text()
        for m in ("ot_dp_landing_origin_s", "ot_dp_landing_relay_rep", "ot_dp_landing_collect"):
            assert f"module {m}" in cells

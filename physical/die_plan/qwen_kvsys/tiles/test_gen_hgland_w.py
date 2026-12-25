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


def _bench(tile_sv, work, cells_extra):
    """compile + run the exactness bench; returns the HGLANDW line"""
    import shutil
    bind = HERE / "tb_w"
    out = work / "bench"
    subprocess.run([sys.executable, "-I", str(HERE / "gen_bench_w.py"), "--bind", str(bind / "hgi_part_fixture.sv"), "--tile", str(tile_sv), "--out", str(out)], check=True)
    srcs = [HERE / "tb_w" / "macro.sv", COMMON / "ot_dp_clk_landing_ca.sv", COMMON / "ot_dp_clk_landing.sv", COMMON / "ot_meso_fifo.sv",
            bind / "bind_cells_fixture.sv", work / "neg.sv", out / "gold.sv", out / "tb.sv"]
    vvp = work / "b.vvp"
    subprocess.run(["iverilog", "-g2012", "-o", str(vvp), "-s", "tb", str(tile_sv)] + [str(s) for s in srcs], check=True)
    r = subprocess.run(["vvp", "-n", str(vvp)], check=True, capture_output=True, text=True).stdout
    return [l for l in r.splitlines() if l.startswith("HGLANDW")][0]


def test_relay_neg_exactness_and_dropped_stage_mutant():
    """--relay-neg strip == flat bind cycle for cycle; the variant without the extra rising stage must FAIL (half-cycle shift)."""
    import re
    import shutil
    if shutil.which("iverilog") is None:
        return
    bind = HERE / "tb_w"
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        cols = [dict(name=f"b_ft6_i[{b}]", layer="M4", x=0.0, y=round(1264.2 + b * 0.048 * 4, 3)) for b in range(1057)]
        (t / "ea.json").write_text(json.dumps(dict(pins=cols)))
        v = t / "v"
        v.mkdir()
        (v / "pins.json").write_text(json.dumps(dict(pins=[dict(name=f"d[{b}]", face="W", x=0.042, y=7.26 + 0.192 * b, layer="M4") for b in range(1057)])))
        out = t / "out"
        subprocess.run([sys.executable, "-I", str(HERE / "gen_hgland_w.py"), "--pins-from", str(t / "ea.json"), "--views", str(v),
                        "--bind-cells", str(bind / "bind_cells_fixture.sv"), "--rtl-common", str(COMMON), "--relay-neg", "--out", str(out)], check=True)
        cells = (out / "rtl" / "hgland_cells.sv").read_text()
        m = re.search(r"\(\* keep_hierarchy \*\)\nmodule ot_dp_landing_relay_neg.*?endmodule\n\(\* keep_hierarchy \*\)\nmodule ot_dp_landing_relay_rep_neg.*?endmodule", cells, re.S)
        (t / "neg.sv").write_text("`timescale 1ns/1ps\n" + m.group(0) + "\n")
        tile = out / "rtl" / "kv3_hgland_w.sv"
        rtl = tile.read_text()
        assert "u_cland_reader_start_ft6_i_3b" in rtl and "ot_dp_landing_relay_rep_neg" in rtl
        assert _bench(tile, t, None).endswith("PASS")
        mut = t / "mut.sv"
        mut.write_text(rtl.replace(".d(cland_reader_start_ft6_i_3b), .q(cland_reader_start_ft6_i_4)", ".d(cland_reader_start_ft6_i_3), .q(cland_reader_start_ft6_i_4)"))
        assert mut.read_text() != rtl
        assert _bench(mut, t, None).endswith("FAIL")

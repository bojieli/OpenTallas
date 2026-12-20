"""Literal raw reset copies for a dedicated START launch flop."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derived_drop  # noqa: E402
import schema  # noqa: E402
from landing_raw_branches import RawBranchError  # noqa: E402
from test_derived_drop import Fake  # noqa: E402
from test_start_pins_compose import A_BODY, Landings, start_vehicle, strap_vehicle  # noqa: E402


def branch():
    return dict(name="ts", base="rr_parent", stages=[dict(original="rst_n_t0", xy_um=[2, 2])], consumers=["tstart"])


def emit(rows, extra="", *, launch=True):
    plan, tree = start_vehicle() if launch else strap_vehicle(strap_form=True)
    plan["partition_types"]["A"]["clock"] = {"landing_raw_branches": rows}
    body = A_BODY.replace(
        " assign x",
        " ot_dp_rrelay up (.clk(clk), .d(rst_root_n), .q(rr_parent));\n" + extra + " assign x",
    )
    return Landings(plan, tree).type_rtl("A", body)


def test_role_and_binding():
    for doc in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        props = doc["properties"]["partition_types"]["additionalProperties"]["properties"]
        rows = props["clock"]["properties"]["landing_raw_branches"]
        pattern = rows["items"]["properties"]["consumers"]["items"]["pattern"]
        assert re.fullmatch(pattern, "tstart")
        assert not re.fullmatch(pattern, "tstart:bogus")
    rtl = emit([branch()])
    assert "u_cland_tstart_o (.clk(clk), .rst_raw_n(cland_raw_ts_0), .d(cland_start_d), .q(cland_tstart_out))" in rtl
    assert "u_cland_fstart_x (.clk(clk), .rst_raw_n(cland_start_raw)" in rtl
    assert "assign cland_start_raw = rst_n_t0;" in rtl
    assert "u_cland_raw_ts_0 (.clk(clk), .d(rr_parent), .q(cland_raw_ts_0))" in rtl
    with pytest.raises(RawBranchError, match="duplicate raw consumer"):
        emit([branch(), dict(branch(), name="other")])
    with pytest.raises(RawBranchError, match="unused raw consumers"):
        emit([branch()], launch=False)
    bad = dict(branch(), stages=[dict(original="other_reset", xy_um=[2, 2])])
    with pytest.raises(RawBranchError, match="phase/equation differs"):
        emit([bad], " ot_dp_rrelay alias0 (.clk(clk), .d(rr_parent), .q(other_reset));\n")


def test_reach_without_forwarded_starts():
    cells = Fake({"A": {"rr_parent": ("rst_root_n", (0, 0))}})
    pin = dict(name="cland_tstart_out", xy_um=[4, 4])
    row = branch()
    typ = {"clock": {"landing_contract": {"pins": [pin]}, "landing_raw_branches": [row]}}
    assert not derived_drop.rstreach_type("A", typ, cells, reach=4)
    pin["xy_um"] = [4, 5]
    assert "5 um hop" in derived_drop.rstreach_type("A", typ, cells, reach=4)[0]
    pin["xy_um"] = [2, 2]
    assert "4 um hop" in derived_drop.rstreach_type("A", typ, cells, reach=3)[0]
    pin["xy_um"] = [float("nan"), 0]
    assert "nonfinite" in derived_drop.rstreach_type("A", typ, cells)[0]
    del pin["xy_um"]
    assert "cland_tstart_out" in derived_drop.rstreach_type("A", typ, cells)[0]


@pytest.mark.skipif(not shutil.which("iverilog") or not shutil.which("vvp"), reason="needs Icarus")
def test_actual_launch_edges(tmp_path):
    rtl = emit([branch()])
    launch = next(line for line in rtl.splitlines() if "u_cland_tstart_o (" in line)
    copy = next(line for line in rtl.splitlines() if "u_cland_raw_ts_0 (" in line)
    reset = re.search(r"module ot_dp_rrelay \(.*?endmodule", (HERE / "gen_rtl.py").read_text(), re.S)[0]
    face = HERE.parents[1] / "rtl/common/ot_dp_clk_landing_ca.sv"
    cell = re.search(r"module ot_dp_landing_relay \(.*?endmodule", face.read_text(), re.S)[0]
    test = tmp_path / "tb.sv"
    test.write_text(reset + "\n" + cell + """
module tb;
 reg clk=0, rst_root_n=0, cland_start_d=1;
 wire rr_parent, cland_start_raw, cland_raw_ts_0, cland_tstart_out, reference;
 ot_dp_rrelay up(clk, rst_root_n, rr_parent);
 ot_dp_rrelay orig(clk, rr_parent, cland_start_raw);
 ot_dp_landing_relay prior(clk, cland_start_raw, cland_start_d, reference);
""" + copy + "\n" + launch + """
 integer i;
 task tick;
 begin
   #1 clk=1; #1 clk=0;
   if (cland_raw_ts_0 !== cland_start_raw || cland_tstart_out !== reference) $fatal(1);
 end
 endtask
 initial begin
   repeat(4) tick();
   if (reference !== 0) $fatal(1);
   rst_root_n=1;
   repeat(2) begin tick(); if (cland_tstart_out !== 0) $fatal(1); end
   tick(); if (cland_tstart_out !== 1) $fatal(1);
   for (i=0;i<100;i=i+1) begin
     rst_root_n=i%7>1; cland_start_d=i%3==0;
     tick();
   end
   $finish;
 end
endmodule
""")
    subprocess.run(["iverilog", "-g2012", "-o", "tb", test], cwd=tmp_path, check=True)
    subprocess.run(["vvp", "tb"], cwd=tmp_path, check=True)


def test_corridor_rebuild_respects_tstart_opt_in(tmp_path):
    from test_kv_start_corridor_raw_copy import BODY, COPY, KS, _type

    (tmp_path / "kvx_part.sv").write_text(BODY + COPY)
    for enabled in (False, True):
        typ = _type()
        clock = typ["clock"]
        if enabled:
            clock["landing_raw_branches"][0]["consumers"].append("tstart")
            with pytest.raises(SystemExit, match="cland_tstart_out"):
                KS.raw_type(None, "kvx", typ, str(tmp_path), 4.32, 10.8)
        clock["landing_contract"]["pins"].append({"name": "cland_tstart_out", "xy_um": [40.0, 570.0]})
        rep = KS.raw_type(None, "kvx", typ, str(tmp_path), 4.32, 10.8)
        assert ("tstart" in rep["consumers"]) is enabled
        assert any("tstart" in b["consumers"] for b in clock["landing_raw_branches"]) is enabled

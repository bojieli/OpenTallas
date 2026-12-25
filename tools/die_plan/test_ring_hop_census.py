"""ring_hop_census.py / relay_seat_reach.py (S81-R0HOP 11-30): forked relay tree and over-reach fixed leg are found, the seat is
moved with no stage added.  python3 -m pytest -q tools/die_plan/test_ring_hop_census.py"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

SV = """module t(input wire clk);
    wire [3:0] w_u_src_o;
    wire [3:0] w_u_y_a_o;
    wire [3:0] w_u_y_cp_o;
    wire [3:0] q0;
    wire [3:0] q1;
    // as-built u.u_src
    core u_u_src (
        .o(w_u_src_o)
    );
    dsfd_rly_4_EW u_u_y_a (.ck(clk), .i(w_u_src_o[3:0]), .o(w_u_y_a_o));
    dsfd_rly_4_EW u_u_y_cp (.ck(clk), .i(w_u_y_a_o[3:0]), .o(w_u_y_cp_o));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_u_far_i_0_0 (.clk(clk), .d(w_u_y_cp_o[3:0]), .q(q0));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_u_near_i_0_0 (.clk(clk), .d(w_u_y_cp_o[3:0]), .q(q1));
    // as-built u.u_far
    core u_u_far (
        .i(q0[3:0])
    );
    // as-built u.u_near
    core u_u_near (
        .i(q1[3:0])
    );
endmodule
"""


def _tree(tmp_path):
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "col_h9_r0_t.sv").write_text(SV)
    (tmp_path / "pins.json").write_text(json.dumps({"pins": [{"name": "o[0]", "x": 1, "y": 1}, {"name": "i[0]", "x": 1, "y": 1}]}))
    core = lambda inst, x, y: {"inst": inst, "module": "core", "origin_um": [x, y], "outline_um": [2, 2], "pins_file": "pins.json"}
    plan = {"partition_types": {"col_h9_r0_t": {
        "outline_um": [1500, 1200],
        "hard_cores": [core("u.u_src", 1200, 200), core("u.u_far", 100, 100), core("u.u_near", 600, 600)],
        "relay_sites": {f"u_u_y_a.u.o[{k}]": [700.0 + k * 1.404, 700.0] for k in range(4)}}}}
    (tmp_path / "plan.json").write_text(json.dumps(plan))
    return tmp_path


def _census(d, plan):
    out = d / "census.json"
    subprocess.run([sys.executable, str(HERE / "ring_hop_census.py"), str(plan), str(d / "rtl"), str(d), str(out)], check=True,
                   capture_output=True)
    return json.loads(out.read_text())["col_h9_r0_t"]


def test_census_then_reseat(tmp_path):
    d = _tree(tmp_path)
    r = _census(d, d / "plan.json")
    assert [x["fork"] for x in r["trees"]] == [True] and r["trees"][0]["root"] == "u_u_y_cp"
    assert len(r["fixed_legs"]) == 1 and r["fixed_legs"][0][1] == "u_u_y_a.i"
    subprocess.run([sys.executable, str(HERE / "relay_seat_reach.py"), str(d / "plan.json"), str(d / "rtl"), str(d),
                    str(d / "ops.json"), str(d / "rep.json")], check=True, capture_output=True)
    ops = json.loads((d / "ops.json").read_text())["ops"]
    assert len(ops) == 4
    sys.path.insert(0, str(HERE))
    import apply_ops
    plan = json.loads((d / "plan.json").read_text())
    ap, _sk, stale, _ = apply_ops.apply(plan, ops)
    assert ap == 4 and not stale
    (d / "plan2.json").write_text(json.dumps(plan))
    assert _census(d, d / "plan2.json")["fixed_legs"] == []

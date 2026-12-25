import copy

import pytest

import rows_kv_pcstages as R

LEF = """MACRO m
  SIZE 100 BY 100 ;
  PIN pc__po[0]
    DIRECTION OUTPUT ;
    PORT
      LAYER M5 ;
        RECT  99 50 100 51 ;
    END
  END pc__po[0]
END m
"""


def plan():
    def t(cores):
        return dict(outline_um=[1000.0, 1500.0], hard_cores=cores,
                    buses=[dict(name="o_slg_Q_N_rsp", width=64, dir="out"), dict(name="o_kvpc_Q_N_pc__po", width=32, dir="out"),
                           dict(name="i_kvpc_Q_N_o_prev", width=16, dir="in")])
    core = [dict(inst="kvpc0", orient="R0", origin_um=[600, 600], outline_um=[100, 100], lef="x/qwen_kvsys/v/m.lef")]
    types = {"kv3_pc_v1__a": t(core), "peer": dict(outline_um=[1000.0, 1500.0], buses=[])}
    parts = [dict(name="pc0", type="kv3_pc_v1__a", origin_um=[0, 0], orient="R0"),
             dict(name="e", type="peer", origin_um=[1000, 0], orient="R0"),
             dict(name="w", type="peer", origin_um=[-1000, 0], orient="R0")]
    port = lambda i, s, sb, d, db, face, win: dict(id=i, face=face, window_um=win, src=dict(part=s, bus=sb), dst=dict(part=d, bus=db))
    ports = [port("L1_0", "pc0", "o_slg_Q_N_rsp", "e", "x", "E", [400, 440]),
             port("L2_0", "pc0", "o_kvpc_Q_N_pc__po", "w", "x", "W", [600, 640]),
             port("L3_0", "w", "y", "pc0", "i_kvpc_Q_N_o_prev", "E", [1400, 1440])]
    lanes = [dict(id="L1", ports=["L1_0"], fixed_cycles=2), dict(id="L2", ports=["L2_0"]), dict(id="L3", ports=["L3_0"])]
    lat = {"lanes": {k: dict(cycles=5, fixed=2, natural=5) for k in ("L1", "L2", "L3")}}
    return dict(partition_types=types, partitions=parts, ports=ports, lanes=lanes, latency=lat)


RTL = "ot_dp_st #(.W(32)) u_bout_o_kvpc_Q_N_pc__po (.clk(clk), .rst_n(rst_n), .d(w_kvpc0_pc_po[31:0]), .ea(rst_n));"


def run(tmp_path, raw=None):
    (tmp_path / "v").mkdir(exist_ok=True)
    (tmp_path / "v" / "m.lef").write_text(LEF)
    return R.apply(raw or plan(), lambda tn: RTL, tmp_path, select=r"kv3_pc")


def test_ranks_reach_and_pricing(tmp_path):
    out, rep = run(tmp_path)
    st = {s["bus"]: s for s in rep["stations"]}
    assert set(st) == {"o_slg_Q_N_rsp", "o_kvpc_Q_N_pc__po", "i_kvpc_Q_N_o_prev"}
    assert all(s["max_hop_um"] <= R.REACH for s in st.values())
    e = {x["conn"]: x for x in out["partition_types"]["kv3_pc_v1__a"]["internal_stations"]}
    assert len(e["bus:o_slg_Q_N_rsp"]["regs_um"]) == st["o_slg_Q_N_rsp"]["ranks"] >= 1
    assert e["bus:o_kvpc_Q_N_pc__po"]["from_um"] == [699.5, 650.5]          # the core LEF pin, R0
    lanes = {x["id"]: x for x in out["lanes"]}
    assert lanes["L1"]["fixed_cycles"] == 2 + st["o_slg_Q_N_rsp"]["ranks"]
    assert out["latency"]["lanes"]["L3"]["cycles"] == 5 + st["i_kvpc_Q_N_o_prev"]["ranks"]
    assert rep["pins_moved"] == 0 and out["ports"] == plan()["ports"]


def test_sites_stay_off_macros_and_twice_is_refused(tmp_path):
    out, rep = run(tmp_path)
    t = out["partition_types"]["kv3_pc_v1__a"]
    boxes = R.blocks(t)
    assert all(R.free(p, boxes, t["outline_um"]) for e in t["internal_stations"] for p in e["regs_um"])
    with pytest.raises(ValueError, match="applied twice"):
        run(tmp_path, copy.deepcopy(out))


def test_an_existing_station_row_is_left_alone(tmp_path):
    raw = plan()
    raw["partition_types"]["kv3_pc_v1__a"]["internal_stations"] = [dict(conn="bus:o_slg_Q_N_rsp", regs_um=[[1, 1]])]
    out, rep = run(tmp_path, raw)
    assert [s["bus"] for s in rep["skipped"]] == ["o_slg_Q_N_rsp"]
    assert out["partition_types"]["kv3_pc_v1__a"]["internal_stations"][0]["regs_um"] == [[1, 1]]
    assert next(x for x in out["lanes"] if x["id"] == "L1")["fixed_cycles"] == 2


def test_type_filter_leaves_every_other_type_identical(tmp_path):
    raw = plan()
    raw["partition_types"]["kv3_pc_v1__b"] = copy.deepcopy(raw["partition_types"]["kv3_pc_v1__a"])
    raw["partitions"].append(dict(name="pc1", type="kv3_pc_v1__b", origin_um=[0, 5000], orient="R0"))
    before = copy.deepcopy(raw)
    (tmp_path / "v").mkdir()
    (tmp_path / "v" / "m.lef").write_text(LEF)
    out, rep = R.apply(raw, lambda tn: RTL, tmp_path, select=r"__a$")
    assert out["partition_types"]["kv3_pc_v1__b"] == before["partition_types"]["kv3_pc_v1__b"]
    assert out["partition_types"]["peer"] == before["partition_types"]["peer"] and rep["types_changed"] == 1
    with pytest.raises(ValueError, match="no kv3_pc type"):
        R.apply(plan(), lambda tn: RTL, tmp_path, select="nothing")


def test_command_bus_ranks_add_to_the_pc_read_landing_wait(tmp_path):
    raw = plan()
    raw["latency"]["pc_landing_extra"] = 3
    out, rep = run(tmp_path, raw)
    n = next(s["ranks"] for s in rep["stations"] if s["bus"] == "o_kvpc_Q_N_pc__po")
    assert out["latency"]["pc_landing_extra"] == 3 + n and rep["pc_landing_extra"] == [3, 3 + n]

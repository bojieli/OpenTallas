import copy, json, re, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.append(str(HERE.parent / "diecomp" / "constructs"))
import rows_reset_window as W          # noqa: E402
import emit                             # noqa: E402
import schema                           # noqa: E402

T = "kv3_pc_v1"
# measured names (CODEX2-KVPC guided.tsv, LEAF-REG-classes.tsv, CODEX3-SVCRT 4_cts_final.rpt)
TABLE = [
    ("u_bound.u_rrl_438/q$_DFF_P_/QN", "u_bound.u_prg_kvpc3_f_11/q$_DFF_P_/D", -372.7),                       # relay -> relay
    ("u_bound.u_lpad_i_host_hbm_rst_n.q[0]$_DFF_P_/QN", "u_bound.u_lrg_slg_8/q$_DFF_P__rtap_clk_t49/D", -359.6),
    ("u_bound.u_lpad_i_host_hbm_rst_n.q[0]$_DFF_P_/QN", "u_bound.u_lrg_slg_8/q$_DFF_P__rtap_clk_t55/D", -353.6),
    ("u_u_vp_u_rr.rst_n[9]$_DFF_PN0_/QN", "u_u_vp_g_wr1_u_w.sv_q[3]$_DFF_PN0_/RESETN", -120.0),                # reset reg -> async pin
    ("u_lpad_leafdn_i0.q[594]__rs5$_DFF_P_/QN", "u_u_lf3_u_vp_u_rr.rst_n[17]$_DFF_P_/D", -143.8),              # plan clone -> reset reg
    ("u_lpad_leafdn_i0.q[594]__rs5$_DFF_P_/QN", "u_x.o[3]$_DFF_PN0_/RESETN", -99.0),                           # broad launch -> async
    ("u_bound.u_rrl_438/q$_DFF_P_/QN", "u_bound.u_hsl3.soo[2]$_DFF_PN0_/D", -90.0),                            # sync reset consumer
    ("u_bound.u_rrl_588/q$_DFF_N_/QN", "u_bound.u_rrl_589/state$_DFF_P_/D", -60.0),                            # tree relay -> relay
    ("u_bound.u_hsl3.lpc_status[2]$_DFF_P_/QN", "u_bound.u_hsl3.soo[2]$_DFF_PN0_/D", -347.3),                  # data
    ("u_bound.u_y_xd_kvpc3_pc_pi_0_1.q[75]$_DFF_P_/QN", "u_bound.u_y_xd_kvpc3_pc_pi_0_2.q[75]$_DFF_P_/D", -543.0),
]


def plan():
    return {"reset": {"release": "wavefront"},
            "partition_types": {T: {"relay_split": [{"flop": "u_lpad_leafdn_i0.q[594]",
                                                     "clones": [{"name": "u_lpad_leafdn_i0.q[594]__rs5", "sinks": []}]}]},
                                "other": {}}}


def test_only_reset_legs_are_taken_and_data_is_never_matched():
    raw = plan()
    rep = W.apply(raw, {T: TABLE})
    r = rep["types"][T]
    assert (r["taken"], r["skipped_data"], r["skipped_sync_consumer"], r["skipped_broad"]) == (6, 2, 1, 1)
    assert r["worst_taken_ps"] == -372.7 and r["worst_left_ps"] == -543.0
    rows = raw["partition_types"][T]["mcp"]
    assert len(rows) == 5                                                    # two taps of u_lrg_slg_8 are one row
    pairs = {(x["from"][0], x["to"][0]) for x in rows}
    assert ("u_bound.u_rrl_438*q*", "u_bound.u_prg_kvpc3_f_11*q*") in pairs
    assert ("u_u_vp_u_rr.rst_n*", "u_u_vp_g_wr1_u_w.sv_q*/RESETN") in pairs    # async pin form: only the reset pin
    assert ("u_bound.u_rrl_588*q*", "u_bound.u_rrl_589*state*") in pairs
    assert ("u_lpad_leafdn_i0.q*__rs5*", "u_u_lf3_u_vp_u_rr.rst_n*") in pairs
    for f, t in pairs:
        assert "lpc_status" not in f and "pc_pi" not in f and "soo" not in t
    assert "mcp" not in raw["partition_types"]["other"]
    assert rep["contract"]["equivalence"] == "PENDING" and rep["contract"]["release_window_clocks"] == 1
    assert all(l["delta_cycles"] == 0 and l["rate"] == 1 and l["access_cycles"] == 2 for l in rep["lag"])


def test_rows_fit_the_plan_schema_and_the_one_sdc_emitter():
    raw = plan()
    W.apply(raw, {T: TABLE}, c=3)
    sub = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["mcp"]
    pat = re.compile(sub["items"]["properties"]["from"]["items"]["pattern"])
    for row in raw["partition_types"][T]["mcp"]:
        assert set(row) == {"name", "c", "from", "to"} and 2 <= row["c"] <= sub["items"]["properties"]["c"]["maximum"]
        assert all(pat.match(g) for g in row["from"] + row["to"])
        lines = emit.mcp_path_lines(row)
        assert lines[0].startswith("set_multicycle_path -setup 3 -from [get_cells {")
        assert lines[1].startswith("set_multicycle_path -hold 2 -from [get_cells {")
        assert ("[get_pins {" in lines[0]) == ("/" in row["to"][0])


def test_idempotent_and_byte_copy_without_reset_pairs(tmp_path):
    raw = plan()
    W.apply(raw, {T: TABLE})
    again = copy.deepcopy(raw)
    rep = W.apply(again, {T: TABLE})
    assert again == raw and rep["changed"] == [] and rep["lag"] == []
    tab = tmp_path / "d.tsv"
    tab.write_text("#tt_path_dump v1 endpoints 2 n 100\n"
                   "E\tu_a.soo[2]$_DFF_P_/D\t-347.3\t0\t0\t0\t0\t0\t0\t3\tu_a.st[2]$_DFF_P_/QN\tsetup\t1.0\n"
                   "E\tu_rrl_2/q$_DFF_P_/D\t-12.0\t0\t0\t0\t0\t0\t0\t3\tu_rrl_1/q$_DFF_P_/QN\tsetup\t1.0\n")
    pin = tmp_path / "in.json"
    pin.write_text(json.dumps(plan()) + "\n")
    assert W.main([str(pin), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--table", "%s=%s" % (T, tab)]) == 0
    assert (tmp_path / "out.json").read_bytes() == pin.read_bytes()             # data pair + a reset pair above the limit
    assert W.main([str(pin), str(tmp_path / "o2.json"), str(tmp_path / "r2.json")]) == 0
    assert (tmp_path / "o2.json").read_bytes() == pin.read_bytes()             # no table = off


def test_recovery_checks_of_async_pins_are_read(tmp_path):
    tab = tmp_path / "r.tsv"
    tab.write_text("#tt_path_dump v1 endpoints 1 n 100\n"
                   "E\tu_x.g_rsreg.rq$_DFF_PN0_/RESETN\t-293.0\t0\t0\t0\t0\t0\t0\t20\tu_rrl_364/q$_DFF_P_/QN\trecovery\t1.0\n")
    assert W.read_table(str(tab), -42.0) == [("u_rrl_364/q$_DFF_P_/QN", "u_x.g_rsreg.rq$_DFF_PN0_/RESETN", -293.0)]



def test_refusals():
    with pytest.raises(W.RowError, match="2..4"):
        W.apply(plan(), {T: TABLE}, c=5)
    p = plan()
    p["reset"]["release"] = "pipelined"
    with pytest.raises(W.RowError, match="wavefront"):
        W.apply(p, {T: TABLE})
    with pytest.raises(W.RowError, match="no such type"):
        W.apply(plan(), {"nope": TABLE})
    p = plan()
    W.apply(p, {T: TABLE})
    p["partition_types"][T]["mcp"][0]["c"] = 3
    with pytest.raises(W.RowError, match="different mcp row"):
        W.apply(p, {T: TABLE})
    many = [("u_rrl_%d/q$_DFF_P_/QN" % i, "u_rrl_%d/q$_DFF_P_/D" % (i + 1000), -50.0) for i in range(W.MAX_ROWS + 1)]
    with pytest.raises(W.RowError, match="reset-tree plan problem"):
        W.apply(plan(), {T: many})

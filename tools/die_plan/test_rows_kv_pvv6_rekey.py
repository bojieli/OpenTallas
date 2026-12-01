import json

import pytest

import rows_kv_pvv6_rekey as R

KEY = "u_pd2_i_astk_E_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_2_%d_pvg2_p3_%s.q"


def plan(stage="49", n=128):
    sites = {KEY % (i, stage): [1.0, 2.0] for i in range(512, 512 + n)}
    sites["u_other.q"] = [3.0, 4.0]
    latch = [{"launch": "u_bound." + KEY.replace(".q", "_sg0.q") % (512, stage), "latch": "u_bound.u_fl_pd2" + (KEY % (512, stage))[5:-2] + "_sg1/q"}]
    return {"partition_types": {"kv3_pv_v6": {"relay_sites": sites, "dly_latch_sites": latch}}}


def test_rekeys_all_seats_keeping_sites():
    p = plan()
    new = R.rekey(p)
    sites = p["partition_types"]["kv3_pv_v6"]["relay_sites"]
    assert len(new) == 128 and len(sites) == 129
    assert sites[KEY % (512, "50")] == [1.0, 2.0] and KEY % (512, "49") not in sites
    latch = p["partition_types"]["kv3_pv_v6"]["dly_latch_sites"][0]
    assert "_p3_50_sg0.q" in latch["launch"] and "_p3_50_sg1/q" in latch["latch"]


@pytest.mark.parametrize("p", [plan(n=127), plan(stage="50")])
def test_refuses_other_input(p):
    with pytest.raises(ValueError):
        R.rekey(p)


def test_declares_drops_and_checks_rtl(tmp_path, monkeypatch):
    (tmp_path / "in.json").write_text(json.dumps(plan()))
    args = ["x", tmp_path / "in.json", tmp_path / "out.json", tmp_path / "rep.json"]
    rtl = tmp_path / "kv3_pv_v6_part.sv"
    rtl.write_text("".join((KEY % (i, "50"))[:-2] + " (.clk(clk));\n" for i in range(512, 640)))
    monkeypatch.setenv("KV_PV_RX_RTL_ROOT", str(tmp_path))
    R.main(args)
    lines = (tmp_path / "out.json.drop_list").read_text().splitlines()
    assert len(lines) == 128 and all(x.startswith("DROP partition_types.kv3_pv_v6.relay_sites.") for x in lines)
    rtl.write_text("module empty; endmodule\n")
    with pytest.raises(ValueError):
        R.main(args)

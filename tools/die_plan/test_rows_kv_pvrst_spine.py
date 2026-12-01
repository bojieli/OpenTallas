"""KVT-PVRST: PV reset spine stage row and the report-only RSTREACH SPINE warning."""
import json

import pytest

import reset_replicate as RRP
import rows_kv_pvrst_spine as R

ROW = {"driver_re": "u_rs_ri_pv_u_g\\d+_j_rst_n", "form": "rsync", "optional": True, "region_re": "^(.*)$",
       "copy_depth": 4, "tail_clear": "sync"}
MOD = """module m;
    wire [0:0] rq;
    ot_dp_rsync #(.W(1), .S(%d)) u_rs_ri_pv_u_g1_j_rst_n (.clk(clk), .a(ri), .q(rq));
    core u_a (
        .rst_n(rq[0])
    );
    core u_b (
        .rst_n(rq[0])
    );
endmodule
"""


def fixture():
    plan = {"partition_types": {n: {"reset_replicate": [dict(ROW)]} for n in ("kv3_pv", "kv3_pve", "kv3_pv_v1e")}}
    plan["partition_types"]["kv3_hg"] = {}
    ab = {"reset_spines": [{"pin": "host", "sync_stages": 2, "sink_stages": [
        {"types": ["kv3_hg"], "sync_stages": 5}, {"types": ["kv3_pv"], "sync_stages": 6}]}]}
    return plan, ab


def test_row_adds_missing_pieces_at_the_family_depth_and_is_idempotent():
    plan, ab = fixture()
    got = R.apply(plan, ab)
    assert got["types_added"] == ["kv3_pv_v1e", "kv3_pve"] and got["sync_stages"] == 6
    assert ab["reset_spines"][0]["sink_stages"][0]["types"] == ["kv3_hg"]
    assert all(R.stages(ab["reset_spines"][0], n) == 6 for n in ("kv3_pv", "kv3_pve", "kv3_pv_v1e"))
    before = json.dumps(ab)
    assert R.apply(plan, ab)["types_added"] == [] and json.dumps(ab) == before


def test_row_refuses_a_pv_type_without_the_replicate_row():
    plan, ab = fixture()
    plan["partition_types"]["kv3_pve"] = {}
    with pytest.raises(R.RowError):
        R.apply(plan, ab)


def test_inert_warning_only_at_two_stages():
    _, rows = RRP.apply(MOD % 2, [ROW])
    assert rows[0]["copies"] == 0 and len(RRP.inert_check(rows, "kv3_pve")) == 1
    text, rows = RRP.apply(MOD % 6, [ROW])
    assert rows[0]["copies"] == 2 and RRP.inert_check(rows, "kv3_pve") == [] and "ot_dp_rtail #(.D(4))" in text

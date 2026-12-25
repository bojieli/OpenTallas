"""P-PEER-ABI: cross-die pair guard (tools/die_plan/peer_abi.py).  Fixture: the live KV/QC STATUS-v1 mismatch."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import peer_abi as PA  # noqa: E402

KV_SRC = "module kv3_sys_c_part; \n    qkd_d2d_static_sfm #(.FEG(1), .NL(2), .NTX(3), .SAFE_RC(1), .SRAMV(2), .TXDP(32'h039ba2ae)%s) u_d2d_kv (\n .x(w));\nendmodule\n"
QC_SRC = "module qfd_qc_glue_part;\n    %s #(.HEAD_CONTEXT(1), .TXDP(32'h15011213)) u_d2d_rom (\n .x(w));\nendmodule\n"


def mk_bind(root, name, fname, text):
    d = Path(root) / name / "rtl"
    d.mkdir(parents=True)
    (d / fname).write_text(text)
    return str(d.parent)


def kv(tmp, compat=None, name="kv"):
    extra = "" if compat is None else f", .OBS1_COMPAT({compat})"
    return mk_bind(tmp, name, "kv3_sys_c_part.sv", KV_SRC % extra)


def qc(tmp, module="qfd_d2d_static_ovl_sf7_obs1", name="qc"):
    return mk_bind(tmp, name, "qfd_qc_glue_part.sv", QC_SRC % module)


def test_live_pair_kv_default_vs_qc_status_v1_is_a_mismatch(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", kv(tmp_path), {"qwen_compute": ("/none", qc(tmp_path))})
    assert rec["verdict"] == "FAIL"
    row, lat = rec["pairs"]
    assert row["pair"] == "QC-KV:status" and row["state"] == "MISMATCH"
    assert lat["pair"] == "QC-KV:lanelat" and lat["state"] == "UNKNOWN"      # fixture binds carry no pair image / landing table
    assert "OBS1_COMPAT=0" in row["detail"] and row["fix_side"].startswith("KV")


def test_same_pair_seen_from_the_qc_cut_also_fails(tmp_path):
    rec = PA.gate("qwen_compute", "/none", qc(tmp_path), {"qwen_kvsys": ("/none", kv(tmp_path))})
    assert rec["verdict"] == "FAIL" and rec["pairs"][0]["state"] == "MISMATCH"


def test_kv_obs1_compat_1_matches(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", kv(tmp_path, 1), {"qwen_compute": ("/none", qc(tmp_path))})
    assert rec["verdict"] == "PASS" and rec["pairs"][0]["state"] == "MATCH"


def test_legacy_qc_master_is_accepted_by_default_kv(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", kv(tmp_path), {"qwen_compute": ("/none", qc(tmp_path, "qfd_d2d_static_ovl_sf7"))})
    assert rec["verdict"] == "PASS"


def test_unreadable_peer_is_unknown_and_does_not_block(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", kv(tmp_path), {"qwen_compute": ("/nonexistent", None)})
    assert rec["verdict"] == "PASS" and rec["pairs"][0]["state"] == "UNKNOWN"


def test_die_without_a_pair_passes():
    assert PA.gate("hbm", "/none", None, {})["verdict"] == "PASS"


def test_param_parser_handles_nested_parens_and_defaults():
    t = "foo_x #(.A(f(1,2)), .B(3)) u_i (.p(q));"
    (i,) = PA.find_instances(t, "foo_x", "u_i")
    assert i["params"] == {"A": "f(1,2)", "B": "3"}


def link_tree(tmp, name, serdes_extra="", common="K"):
    d = Path(tmp) / name / PA.LINK_DIR
    d.mkdir(parents=True)
    (d / "ot_pdie_serdes.sv").write_text("module ot_pdie_serdes #(parameter integer PMA_LAT = 4%s) (input wire clk, output wire [543:0] pma_tx);\n" % serdes_extra)
    (d / "ot_s81_kp4_enc.sv").write_text("module ot_s81_kp4_enc #(parameter integer N=1) (input wire ck);\n")
    (d / "ot_s81_kp4_dec.sv").write_text("module ot_s81_kp4_dec #(parameter integer N=1) (input wire ck);\n")
    (d / "ot_s81_kp4_common.sv").write_text(common)
    return str(Path(tmp) / name)


def test_s81_head_link_match_and_mismatch(tmp_path):
    a, b = link_tree(tmp_path, "s81"), link_tree(tmp_path, "head")
    assert PA.gate("s81", a, None, {"s81_head": (b, None)})["pairs"][0]["state"] == "MATCH"
    c = link_tree(tmp_path, "head2", common="K2")
    r = PA.gate("s81", a, None, {"s81_head": (c, None)})
    assert r["verdict"] == "FAIL" and "kp4_common" in r["pairs"][0]["detail"]
    e = link_tree(tmp_path, "head3", serdes_extra=", parameter integer NEW = 0")
    assert PA.gate("s81_head", e, None, {"s81": (a, None)})["verdict"] == "FAIL"


def test_cli_census_exit_code(tmp_path, capsys):
    rc = PA.main(["census", "--kv", "/none:" + kv(tmp_path), "--qc", "/none:" + qc(tmp_path)])
    assert rc == 1 and "MISMATCH" in capsys.readouterr().out
    assert PA.main(["census", "--kv", "/none:" + kv(tmp_path, 1, "kv1"), "--qc", "/none:" + qc(tmp_path, name="qc1")]) == 0


# ------------------------------------------------------------------------------------------- P-PEER-LAT (QC-KV:lanelat)
# Pair image + landing table shaped like the live D 1126152300 bind: K [174,162,155,3], seams 95,95,93,93,93,77,77,
# HOST_REC_RT 158 = host 88 + back 70, EMB_RT 152 = slot 87 + row 65.
IMG = """// GENERATED fixture
localparam integer D2D_CAL_OFS = -8;  // K cal_start minus C cal_start, edges
localparam [31:0] D2D_TXDP_C = 32'h15011213;   // compute TXDP ports 0..3 = [19, 18, 1, 21]; die stages {'CS_TXS': 7, 'CS_RXV': 7, 'CS_RXP': 7, 'CS_X3S': 8, 'SC_TX': 8, 'SC_X3': 8, 'KS_RXV': 95, 'KS_RXP': 95, 'KS_TXS': 93, 'KS_TXK': 93, 'KS_TXB': 93, 'SK_TXV': 77, 'SK_TXP': 77}
localparam [31:0] D2D_TXDP_K = 32'h039ba2ae;   // KV TXDP ports 0..3 = [174, 162, 155, 3]
"""
CSEQ = 'module qfd_sysface_cseq_single;\n    `include "../qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh"\nendmodule\n'


def M(lane, source, port, asb, bound, landed):
    return {"sink_port": port, "sink_bits": [[0, 0]], "source": source, "source_bits": [[0, 0]], "asbuilt_stages": asb,
            "bound_stages": bound, "landed_stages": landed, "lane": lane}


LANDING = [
    dict(sink="kvs_attn", src_part="sys_c", members=[
        M("L351", "d2d_kv.att_rx_v", "d2d__srx", 11, 94, 95), M("L351", "d2d_kv.rx_payload", "d2d__rx_payload", 11, 94, 95),
        M("L346", "d2d_kv.rx_payload", "d2d__rx_payload", 11, 95, 95), M("L343", "d2d_kv.att_tx_slot", "d2d__att_tx_slot", 9, 87, 93),
        M("L342", "d2d_kv.att_tx_kind", "d2d__att_tx_kind", 9, 87, 93), M("L341", "d2d_kv.att_tx_beat", "d2d__att_tx_beat", 9, 87, 93)]),
    dict(sink="d2d_kv", src_part="hub_C", members=[
        M("L1427", "kvs_attn.attn__tx_payload", "att_tx_payload", 9, 72, 77), M("L1428", "kvs_attn.attn__tx_valid", "att_tx_v", 9, 77, 77)]),
    dict(sink="host", src_part="sys_c", members=[
        M("L354", "d2d_kv.record_send_kind", "record_send_kind", 1, 84, 88), M("L354", "d2d_kv.record_witness_slot", "record_witness_slot", 1, 84, 88),
        M("L350", "d2d_kv.engine_result_v", "engine_result_v", 1, 82, 88), M("L344", "d2d_kv.abort_drained", "abort_drained", 1, 75, 88),
        M("L356", "d2d_kv.transport_fault", "transport_fault", 1, 87, 88), M("L2047", "d2d_kv.abort_drained", "abort_drained", 1, 88, 88)]),
    dict(sink="d2d_kv", src_part="hub_Wi", members=[
        M("L751", "host.record_tx", "record_tx", 0, 68, 70), M("L751", "host.record_tx_observed_v", "record_tx_observed_v", 0, 68, 70),
        M("L749", "host.host_link_reset_req", "host_link_reset_req", 0, 70, 70), M("L746", "host.link_rst_n", "rst_n", 4, 75, 75),
        M("L1525", "kvs_emb.rowtx__emb_tx_v", "emb_tx_v", 0, 65, 65), M("L1524", "kvs_emb.rowtx__emb_tx_payload", "emb_tx_payload", 0, 60, 65)]),
    dict(sink="kvs_emb", src_part="sys_c", members=[
        M("L356", "d2d_kv.emb_tx_slot", "d2d__emb_tx_slot", 1, 87, 87), M("L344", "d2d_kv.abort_drained", "d2d__svc", 4, 75, 90)]),
    dict(sink="kvs_ctl", src_part="sys_c", members=[M("L355", "d2d_kv.engine_result_v", "d2d__svc", 4, 90, 90)]),
]
CYCLES = {m["lane"]: m["bound_stages"] for g in LANDING for m in g["members"]}


def qc_tree(tmp, img=IMG, name="qct"):
    t = Path(tmp) / name
    (t / PA.D2D_SRC_DIR).mkdir(parents=True)
    (t / PA.D2D_SRC_DIR / PA.PAIR_IMAGE).write_text(img)
    (t / "rtl/qwen_split").mkdir(parents=True)
    (t / "rtl/qwen_split/qfd_sysface_cseq_single.sv").write_text(CSEQ)
    return str(t)


def kv_bind(tmp, name="kvb", landing=True, txdp="32'h039ba2ae"):
    b = Path(kv(tmp, 1, name))
    if landing:
        (b / "bus_groups.json").write_text(json.dumps({"landing": LANDING}))
    if txdp != "32'h039ba2ae":
        f = b / "rtl/kv3_sys_c_part.sv"
        f.write_text(f.read_text().replace("32'h039ba2ae", txdp))
    return str(b)


def plan(tmp, name, **over):
    c = dict(CYCLES, **over)
    p = Path(tmp) / f"{name}.json"
    p.write_text(json.dumps({"latency": {"lanes": {k: {"cycles": v} for k, v in c.items()}}}))
    return str(p)


def lat(rec):
    (r,) = [x for x in rec["pairs"] if x["pair"] == "QC-KV:lanelat"]
    return r, {g["leg"]: g for g in r["legs"]} if "legs" in r else {}


def test_lanelat_bound_landing_matches_the_qc_pair_image(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", kv_bind(tmp_path), {"qwen_compute": (qc_tree(tmp_path), qc(tmp_path))})
    r, legs = lat(rec)
    assert r["state"] == "MATCH" and rec["verdict"] == "PASS", r["detail"]
    assert {k: legs[k]["kv"] for k in ("KS_RXV", "KS_TXS", "SK_TXP", "HOST_REC_RT", "EMB_RT")} == \
        dict(KS_RXV=95, KS_TXS=93, SK_TXP=77, HOST_REC_RT=158, EMB_RT=152)
    assert legs["TXDP_K_bound"]["kv"] == [174, 162, 155, 3] and legs["RESULT_AT_HOST"]["state"] == "MATCH"
    assert r["lanes"]["L355"]["state"] == "LOCAL"          # kvs_ctl landing set: no QC-held constant
    assert rec["descriptors"]["kv"]["lanelat"]["TXDP_K_derived"] == [174, 162, 155, 3]


def test_lanelat_hub_growth_inside_the_landing_headroom_still_matches(tmp_path):
    """HUB-r23f shape: L344 75 -> 82, L350 82 -> 83 share the HOST landing set with record_send_kind; set max stays 87"""
    rec = PA.gate("qwen_kvsys", "/none", kv_bind(tmp_path, landing=False), {"qwen_compute": (qc_tree(tmp_path), qc(tmp_path))},
                  plan=plan(tmp_path, "hub", L344=82, L350=83, L355=97), kv_ref_bind=kv_bind(tmp_path, "ref"))
    r, legs = lat(rec)
    assert r["state"] == "MATCH" and legs["HOST_REC_RT"]["kv"] == 158
    assert rec["descriptors"]["kv"]["lanelat"]["mode"] == "predicted"
    v = r["lanes"]["L344"]
    assert v["member_of"] == [] and "HOST_REC_RT" in v["aligned_with"] and v["headroom"] == 6 and v["state"] == "MATCH"


def test_lanelat_growth_past_the_sizing_fails(tmp_path):
    """the HOST record out leg itself (L354 84 -> 91), and an aligned lane (L344) past its headroom, both exceed TXDP_K[1]"""
    q = {"qwen_compute": (qc_tree(tmp_path), qc(tmp_path))}
    ref = kv_bind(tmp_path, "ref")
    rec = PA.gate("qwen_kvsys", "/none", None, q, plan=plan(tmp_path, "grow", L354=91), kv_ref_bind=ref)
    r, legs = lat(rec)
    # L354 91: bound - asb 90 > set max 87 -> the HOST set lands at 91, HOST_REC_RT 158 -> 161
    assert rec["verdict"] == "FAIL" and r["state"] == "MISMATCH" and legs["HOST_REC_RT"]["kv"] == 161
    assert r["fix_side"].startswith("BOTH") and r["lanes"]["L354"]["state"] == "MISMATCH"
    rec2 = PA.gate("qwen_kvsys", "/none", None, q, plan=plan(tmp_path, "grow2", L344=95), kv_ref_bind=ref)
    r2, legs2 = lat(rec2)
    assert rec2["verdict"] == "FAIL" and legs2["HOST_REC_RT"]["kv"] == 165
    assert r2["lanes"]["L344"]["state"] == "MISMATCH" and r2["lanes"]["L344"]["headroom"] < 0


def test_lanelat_shorter_leg_is_slack_not_a_failure(tmp_path):
    rec = PA.gate("qwen_kvsys", "/none", None, {"qwen_compute": (qc_tree(tmp_path), qc(tmp_path))},
                  plan=plan(tmp_path, "short", L1525=60), kv_ref_bind=kv_bind(tmp_path, "ref"))
    r, legs = lat(rec)
    assert legs["EMB_RT"]["state"] == "SLACK" and rec["verdict"] == "PASS" and r["slack_legs"] == ["EMB_RT"]


def test_lanelat_peer_without_the_parameter_is_unknown_not_pass(tmp_path):
    no_stages = IMG.replace("; die stages {", "; stages-not-recorded {")
    rec = PA.gate("qwen_kvsys", "/none", kv_bind(tmp_path), {"qwen_compute": (qc_tree(tmp_path, no_stages), qc(tmp_path))})
    r, legs = lat(rec)
    assert r["state"] == "UNKNOWN" and legs["KS_TXS"]["state"] == "UNKNOWN" and legs["HOST_REC_RT"]["state"] == "MATCH"
    no_img = "localparam integer D2D_CAL_OFS = 0;\n"
    r2, _ = lat(PA.gate("qwen_kvsys", "/none", kv_bind(tmp_path, "kv2"), {"qwen_compute": (qc_tree(tmp_path, no_img, "q2"), qc(tmp_path, name="qc2"))}))
    assert r2["state"] == "UNKNOWN" and "D2D_TXDP_K" in r2["detail"]
    r3, _ = lat(PA.gate("qwen_kvsys", "/none", kv_bind(tmp_path, "kv3", landing=False), {"qwen_compute": (qc_tree(tmp_path, name="q3"), qc(tmp_path, name="qc3"))}))
    assert r3["state"] == "UNKNOWN" and "bus_groups" in r3["detail"]
    for x in (r, r2, r3):
        assert x["state"] != "MATCH"


def test_lanelat_bound_txdp_differs_from_the_image(tmp_path):
    rec = PA.gate("qwen_compute", qc_tree(tmp_path), qc(tmp_path), {"qwen_kvsys": ("/none", kv_bind(tmp_path, txdp="32'h03030416"))})
    r, legs = lat(rec)
    assert legs["TXDP_K_bound"]["state"] == "MISMATCH" and rec["verdict"] == "FAIL"


def test_landing_law_reproduces_the_bound_table():
    ms = PA.landing_members({"landing": LANDING}, dict(CYCLES))
    got = {(m["sink"], m["lane"], m["port"]): m["landed"] for m in ms}
    want = {(g["sink"], m["lane"], m["sink_port"]): m["landed_stages"] for g in LANDING for m in g["members"]}
    assert got == want


def test_cli_census_lanelat_lanes(tmp_path, capsys):
    rc = PA.main(["census", "--kv", "/none:" + kv_bind(tmp_path), "--qc", qc_tree(tmp_path) + ":" + qc(tmp_path),
                  "--lanes", "L344,L355"])
    out = capsys.readouterr().out
    assert rc == 0 and "QC-KV:lanelat" in out and "lane L344" in out and "lane L355" in out


# KV-SYSC 12-03: the KV D2D masters accept STATUS-v1 by default, so a plan that drops the leaf param cannot recreate the defect.
REPO = Path(__file__).resolve().parents[2]
KV_MASTERS = ("qkd_d2d_static_core_sfm", "qkd_d2d_static_sfm", "qkd_d2d_static_ovl_sfm")


def _tree(tmp_path, text):
    d = tmp_path / "tree" / PA.D2D_DIR
    d.mkdir(parents=True)
    (d / "ot_qwen_d2d_sfm.sv").write_text(text)
    return str(tmp_path / "tree")


def test_checked_in_kv_masters_default_to_v1_accept():
    for m in KV_MASTERS:
        assert PA.module_default(str(REPO), m, "OBS1_COMPAT") == 1, m


def test_omitted_param_matches_with_checked_in_source(tmp_path):
    rec = PA.gate("qwen_kvsys", str(REPO), kv(tmp_path), {"qwen_compute": ("/none", qc(tmp_path))})
    assert rec["pairs"][0]["state"] == "MATCH"


def test_mutated_default_0_is_caught(tmp_path):
    src = (REPO / PA.D2D_DIR / "ot_qwen_d2d_sfm.sv").read_text()
    mut = src.replace("integer OBS1_COMPAT = 1", "integer OBS1_COMPAT = 0")
    assert mut != src
    rec = PA.gate("qwen_kvsys", _tree(tmp_path, mut), kv(tmp_path), {"qwen_compute": ("/none", qc(tmp_path))})
    assert rec["pairs"][0]["state"] == "MISMATCH"


def test_explicit_0_still_fails_with_checked_in_source(tmp_path):
    rec = PA.gate("qwen_kvsys", str(REPO), kv(tmp_path, 0), {"qwen_compute": ("/none", qc(tmp_path))})
    assert rec["pairs"][0]["state"] == "MISMATCH"

"""rows_kv_pvalign.py + kv_pvalign_tables.py (KV-PVALIGN 12-06): synthetic plan / bind, no die data."""
import copy
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_pvalign_tables as KT
import rows_kv_pvalign as R
import schema


def plan():
    core = lambda i: {"inst": i}
    pv = {"hard_cores": [core("pvg0_p0"), core("pvg0_p1")], "contents": [],
          "relay_depth": [{"D": 1, "bits": [0, 1023], "inst": "pv_u_g0_j", "port": "ts0", "side": "sink"},
                          {"D": 1, "bits": [0, 3], "inst": "vport_E", "port": "pr_t", "side": "sink"},
                          {"D": 2, "inst": "u_x", "port": "o"}]}
    v1n = {"hard_cores": [core("pvg0_p0")], "contents": [], "relay_depth": [{"D": 1, "bits": [0, 1023], "inst": "pv_u_g0_j", "port": "ts1", "side": "sink"}]}
    hub = {"hard_cores": [], "contents": [core("pvN__u_ctl")]}
    other = {"hard_cores": [core("pvg0_p0")], "contents": [], "relay_depth": []}
    p = {"partitions": [{"name": "pv_S_3", "type": "kv3_pv_v3"}, {"name": "pv_N_1", "type": "kv3_pv_v1n"}, {"name": "hub_C", "type": "kv3_hub_C"},
                        {"name": "hg_EN_0", "type": "kv3_hg"}],
         "partition_types": {"kv3_pv_v3": pv, "kv3_pv_v1n": v1n, "kv3_hub_C": hub, "kv3_hg": other},
         "clock": {"core_link_pipe": {"types": ["kv3_pv_v1n"],
                                      "modules": {"ot_qwen_tp8_pv_join_t": {"ts1": 3}, "qkd_rlyi_258s": {"y": 4}},
                                      "sources": {"qkd_pv16_vport_b": {"out_v_lo": [{"D": 4, "bits": [0, 511]}]}}}}}
    return p


TABS = {"v_rows": [{"sink": "native_composite_pv_S_3_pvg0_p0", "port": "s0__pv2", "lo": 0, "add": 2, "vport": "vport_WS_0", "src_pipe": 0},
                   {"sink": "native_composite_pv_S_3_pvg0_p0", "port": "s0__pv2", "lo": 128, "add": 2, "vport": "vport_WS_0", "src_pipe": 0},
                   {"sink": "native_composite_pv_S_3_pvg0_p1", "port": "s1__pv2", "lo": 0, "add": 74, "vport": "vport_WS_1", "src_pipe": 0},
                   {"sink": "native_composite_pv_N_1_pvg0_p0", "port": "s0__pv2", "lo": 0, "add": 1, "vport": "vport_EN_0", "src_pipe": 4}],
        "hdr": [{"pair": 1, "vport": "vport_WN_3", "D": 5, "inst": "pvN__u_ctl", "ports": {"in_t": [42, 55, 14], "in_valid": [3, 3, 1]}}]}


def run(p, sel=r"^kv3_pv", header=True):
    q = copy.deepcopy(p)
    return q, R.apply(q, TABS, re.compile(sel), header)


def test_rows_deep_pads_merge_and_header_and_deletions():
    p = plan()
    q, rep = run(p)
    assert rep["errors"] == []
    rd = q["partition_types"]["kv3_pv_v3"]["relay_depth"]
    mine = [r for r in rd if r.get("note", "").startswith("KV-PVALIGN")]
    assert {(r["inst"], r["port"], tuple(r["bits"]), r["D"]) for r in mine} == {("pvg0_p0", "s0__pv2", (0, 255), 2), ("pvg0_p1", "s1__pv2", (0, 127), 74)}
    assert not any(r["inst"] == "pv_u_g0_j" for r in rd) and any(r["inst"] == "u_x" for r in rd)       # join row gone, other rows kept
    assert any(r["inst"] == "vport_E" and r["port"] == "pr_t" for r in rd)                                    # request tag pipe untouched
    assert len(rep["pr_tag_pipes_in_plan"]) == 1
    hdr = [r for r in q["partition_types"]["kv3_hub_C"]["relay_depth"]]
    assert {(r["port"], tuple(r["bits"]), r["D"]) for r in hdr} == {("in_t", (42, 55), 5), ("in_valid", (3, 3), 5)}
    assert max(r["D"] for r in mine) <= 128 and rep["flops"]["V"] == 256 * 2 + 128 * 74 + 128 * 5


def test_v1n_source_pipe_restated_as_sink_depth_and_module_entry_removed():
    q, rep = run(plan())
    clp = q["clock"]["core_link_pipe"]
    assert "sources" not in clp and "ot_qwen_tp8_pv_join_t" not in clp["modules"] and "qkd_rlyi_258s" in clp["modules"]
    v1n = [r for r in q["partition_types"]["kv3_pv_v1n"]["relay_depth"] if r.get("note", "").startswith("KV-PVALIGN")]
    assert [(r["inst"], r["D"]) for r in v1n] == [("pvg0_p0", 5)] and len(rep["deleted"]) >= 4


def test_idempotent_and_unselected_types_untouched():
    p = plan()
    q, _ = run(p)
    r2 = copy.deepcopy(q)
    R.apply(r2, TABS, re.compile(r"^kv3_pv"), True)
    assert r2 == q
    q3, _ = run(p, sel=r"^kv3_pv_v3$", header=False)
    assert q3["partition_types"]["kv3_pv_v1n"] == p["partition_types"]["kv3_pv_v1n"]
    assert q3["partition_types"]["kv3_hub_C"] == p["partition_types"]["kv3_hub_C"] and q3["partition_types"]["kv3_hg"] == p["partition_types"]["kv3_hg"]
    assert q3["clock"] == p["clock"]


def test_guards():
    p = plan()
    bad = copy.deepcopy(TABS)
    bad["v_rows"][2]["add"] = 129
    q = copy.deepcopy(p)
    assert R.apply(q, bad, re.compile(r"^kv3_pv"), True)["errors"]
    bad = copy.deepcopy(TABS)
    bad["v_rows"][0]["sink"] = "native_composite_pv_S_9_pvg0_p0"
    assert R.apply(copy.deepcopy(p), bad, re.compile(r"^kv3_pv"), True)["errors"]
    bad = copy.deepcopy(TABS)
    bad["v_rows"].append(dict(bad["v_rows"][0]))                       # same bits twice -> overlapping sink rows
    assert any("overlapping" in e for e in R.apply(copy.deepcopy(p), bad, re.compile(r"^kv3_pv"), True)["errors"])


def test_output_schema_valid_on_node():
    import jsonschema
    node = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_depth"]
    q, _ = run(plan())
    for t in q["partition_types"].values():
        jsonschema.validate(t.get("relay_depth", []), node)


def synth_bind():
    sinks, pipes = {}, {}
    src = lambda v, j, st: ["pin", f"{v}.out_v_lo[{j}]", st, False]
    # one slice (pair 0, column 3, bank 0): leaf native_composite_pv_S_3_pvg0_p0 slice s0 -> join u_s3_j ts0[0..511]
    for i in range(512):
        sinks[f"pvw_0__u_s3_j.ts0[{i}]"] = ["pin", f"native_composite_pv_S_3_pvg0_p0.s0__ts[{i}]", 0, False]
    sinks["native_composite_pv_S_3_pvg0_p0.s0__bc[0]"] = ["pin", "pvw_0__u_ctl.cmd[0]", 60, False]
    for i in range(256):
        sinks[f"native_composite_pv_S_3_pvg0_p0.s0__pv2[{i}]"] = src("vport_WS_0", i, 80 if i < 128 else 59)
    sinks["pvw_0__u_ctl.in_t[0]"] = ["pin", "vport_WS_0.out_t[0]", 20, False]
    pipes["native_composite_pv_S_3_pvg0_p0.s0__pv2[5]"] = 1
    return sinks, pipes


def test_tables_generator_skew_and_late_header():
    sinks, pipes = synth_bind()
    t = KT.derive(sinks, pipes)
    rows = {r["lo"]: r for r in t["v_rows"]}
    # half 0 judged at its first bit: V 80, command 60 + header 20 -> skew 0 (no row); half 128: 60 + 20 - 59 = 21
    assert 0 not in rows and rows[128]["add"] == 21 and t["hdr"] == []
    sinks["native_composite_pv_S_3_pvg0_p0.s0__pv2[128]"] = ["pin", "vport_WS_0.out_v_lo[128]", 90, False]     # 10 late
    t = KT.derive(sinks, pipes)
    assert [(h["vport"], h["D"]) for h in t["hdr"]] == [("vport_WS_0", 10)] and t["hdr"][0]["ports"]["in_t"] == [0, 0, 1]
    assert {r["lo"]: r["add"] for r in t["v_rows"]} == {0: 10}          # the late half is now on time, the other gets +10


def test_e_pads_as_sink_rows_up_to_115_stages_and_merge_halves():
    tabs = copy.deepcopy(TABS)
    tabs["e_rows"] = [{"sink": "native_composite_pv_S_3_pvg0_p0", "port": "s0__pe2", "half": 0, "add_stages": 115},
                      {"sink": "native_composite_pv_S_3_pvg0_p0", "port": "s0__pe2", "half": 1, "add_stages": 115},
                      {"sink": "native_composite_pv_S_3_pvg0_p1", "port": "s1__pe2", "half": 1, "add_stages": 3},
                      {"sink": "native_composite_pv_S_3_pvg0_p1", "port": "s1__pe2", "half": 0, "add_stages": 0}]
    q = copy.deepcopy(plan())
    rep = R.apply(q, tabs, re.compile(r"^kv3_pv"), True)
    assert rep["errors"] == []
    e = {(r["inst"], r["port"], tuple(r["bits"]), r["D"]) for r in q["partition_types"]["kv3_pv_v3"]["relay_depth"] if r.get("note") == "KV-PVALIGN E"}
    assert e == {("pvg0_p0", "s0__pe2", (0, 31), 115), ("pvg0_p1", "s1__pe2", (16, 31), 3)}
    assert rep["flops"]["E"] == 32 * 115 + 16 * 3

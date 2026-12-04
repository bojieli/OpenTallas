"""tests for rows_kv_hgrr2_plan (KV-HGRR2 part B): python3 -m pytest tools/die_plan/test_rows_kv_hgrr2_plan.py"""
import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_kv_hgrr2_plan as R  # noqa: E402

ROOT = HERE.parents[1]


def lef(pins):
    return "".join(f"  PIN {n}\n    PORT\n      LAYER M4 ;\n        RECT {x} {y} {x} {y} ;\n    END\n  END {n}\n" for n, (x, y) in pins.items())


def mini():
    """the hg geometry that matters, with synthetic LEF pins: ectl row, head column e0 / e2 / e4, landing bands"""
    q = {}
    lefs = {}
    for c, (ox, w, lo, hi, nsi) in dict(ectl_q0=(60.48, 216.0, 0, 511, 25), ectl_q1=(336.96, 243.648, 256, 1023, 283),
                                       ectl_q2=(656.64, 243.648, 0, 767, 15), ectl_q3=(976.32, 216.0, 512, 1023, 537)).items():
        p = {f"rsp_data[{k}]": (0.1, 29.0 + (k - lo) * 142.0 / (hi - lo)) for k in range(lo, hi + 1)}
        side = w - 0.1
        p.update({f"si[{k}]": (side, 2.0 + k * 168.0 / nsi) for k in range(nsi)})
        if c == "ectl_q0":
            p.update({f"s2[{i}]": (12.6 + i * 0.27, 0.1) for i in range(34)})
            p.update({f"s3[{i}]": (21.9 + i * 0.27, 0.1) for i in range(34)})
            p["fault[0]"] = (0.1, 16.8)
        p["rst_n[0]"] = (108.4, 86.4)
        lefs[c + ".lef"] = p
        q[c] = dict(inst=c, lef=c + ".lef", origin_um=[ox, 1321.92], outline_um=[w, 172.8], orient="R0")
    for c, y, orient, face in (("head0_e0", 17.28, "R0", 0.1), ("head0_e2", 336.96, "R0", 215.9), ("head0_e4", 725.76, "MX", 0.1)):
        lefs[c + ".lef"] = {f"g_front__row_in[{i}]": (4.0 + i * 0.78, face) for i in range(256)}
        if c == "head0_e0":
            lefs[c + ".lef"].update({"u_kt__g_f": (133.0, 0.1), "u_kt__sc_f": (214.0, 0.1)})
        q[c] = dict(inst=c, lef=c + ".lef", origin_um=[60.48, y], outline_um=[216.0, 216.0], orient=orient)
    for c, x in (("head1_e0", 764.64), ("ex_0", 336.96)):
        q[c] = dict(inst=c, lef=c + ".lef", origin_um=[x, 17.28 if c != "ex_0" else 750.0], outline_um=[216.0, 216.0], orient="R0")
        lefs[c + ".lef"] = {}
    rows = [{"bits": b, "conn": "bus:" + R.KRSP, "from_um": [123.0, 277.0], "regs_um": [[370, 300], [450, 520], [500, 700], [500, 930], [500, 1162]]}
            for b in (512, 768, 768, 512)]
    t = dict(outline_um=[1278.72, 1520.64], hard_cores=list(q.values()), internal_stations=rows,
             buses=[dict(name=b, width=34) for b, _ in R.BINS],
             clock=dict(landing_contract=dict(bands={R.BINS[0][0]: dict(rect_um=[1218.24, 231.5, 1261.44, 248.8]),
                                                     R.BINS[1][0]: dict(rect_um=[1231.2, 264.0, 1274.4, 281.0])})),
             reg_leaf_split=[dict(leaf="u_hst0_t2", copies=[
                 dict(name="a", pins=["u_head0_e0.*"], site_um=[186.92, 285.12]),
                 dict(name="b", pins=["u_head0_e2.*__row_in", "u_head0_e4.*__row_in"], site_um=[198.37, 972.0])])])
    insts = {"hg_a": {"type": "kv3_hg_v1"}, "other": {"type": "x"}}
    plan = dict(partition_types={"kv3_hg_v1": t, "x": {}}, partitions=insts,
                ports=[dict(id="p1", src=dict(part="hg_a", bus=R.KF)), dict(id="p2", src=dict(part="other", bus="z"))],
                lanes=[dict(id="L1", ports=["p1"], fixed_cycles=3), dict(id="L2", ports=["p2"], fixed_cycles=1)],
                latency=dict(lanes={"L1": dict(fixed=3, natural=3, cycles=9), "L2": dict(fixed=1, natural=1, cycles=1)}))
    return plan, lefs


def face(tn, bus):
    return (6.0, 17.6)


def run(parts=("bins", "krsp", "kf", "rls", "si", "soft")):
    plan, lefs = mini()
    new, rep = R.apply(plan, parts, face, lefs)
    return plan, new, rep, lefs


def test_row_is_opt_in_and_leaves_input():
    plan, new, rep, _ = run()
    assert "relay_sites" not in plan["partition_types"]["kv3_hg_v1"]
    assert new["partition_types"]["x"] == plan["partition_types"]["x"]


def test_seats_off_macros_distinct_and_hops_in_budget():
    _, new, rep, lefs = run()
    t = new["partition_types"]["kv3_hg_v1"]
    geo = R.Geo(t, lefs)
    s = t["relay_sites"]
    assert len(s) == 68 + 1024 + 258 + 3
    assert all(not geo.blocked(*v) for v in s.values())
    assert len({tuple(v) for v in s.values()}) == len(s)
    r = rep["types"]["kv3_hg_v1"]
    for b, _p in R.BINS:
        assert max(r["bins"][b]["hop_ps_pess"]) <= R.BUDGET
    assert r["krsp"]["max_pin_um"] <= r["krsp"]["L_max_um"]
    assert max(r["si"]["ps_pess"].values()) <= R.BUDGET
    assert all(max(v["ps_pess"]) <= R.BUDGET for v in r["soft"].values())


def test_krsp_bit_map_matches_the_wrapper():
    gen = ROOT / "physical/die_plan/qwen_kvsys/cores/harden/ectlk_q/gen_ectlk_pc.py"
    if not gen.exists():
        pytest.skip("sparse tree")
    for q, (lo, hi) in R.SLICES.items():
        assert f'("{q[5:]}", "rsp_data[{hi}:{lo}]")' in gen.read_text()


def test_krsp_keeps_existing_tail_and_refuses_partial():
    plan, lefs = mini()
    t = plan["partition_types"]["kv3_hg_v1"]
    t["relay_sites"] = {f"u_lpad_{R.KRSP}.q[{k}]": [305.694, 1400.0] for k in range(1, 1025)}
    _, rep = R.apply(plan, ("krsp",), face, lefs)
    assert rep["types"]["kv3_hg_v1"]["krsp"]["seats"] == 0
    del t["relay_sites"][f"u_lpad_{R.KRSP}.q[7]"]
    with pytest.raises(ValueError, match="partial"):
        R.apply(plan, ("krsp",), face, lefs)


def test_bins_refuse_when_a_stage_is_needed():
    plan, lefs = mini()
    t = plan["partition_types"]["kv3_hg_v1"]
    t["clock"]["landing_contract"]["bands"][R.BINS[0][0]]["rect_um"] = [1270.0, 2.0, 1272.0, 4.0]
    t["outline_um"] = [1278.72, 1520.64]
    old = R.K_PESS
    R.K_PESS = 0.75
    try:
        with pytest.raises(ValueError, match=r"needs \+1 stage"):
            R.apply(plan, ("bins",), face, lefs)
    finally:
        R.K_PESS = old


def test_kf_station_prices_exactly_its_lanes():
    _, new, rep, _ = run()
    t = new["partition_types"]["kv3_hg_v1"]
    rows = [r for r in t["internal_stations"] if r["conn"] == "bus:" + R.KF]
    assert len(rows) == 1 and len(rows[0]["regs_um"]) == 1
    assert rep["kf"]["lanes_plus_1"] == ["L1"]
    assert new["latency"]["lanes"]["L1"] == dict(fixed=4, natural=4, cycles=10)
    assert new["latency"]["lanes"]["L2"] == dict(fixed=1, natural=1, cycles=1)
    assert new["lanes"][0]["fixed_cycles"] == 4
    with pytest.raises(ValueError, match="already stationed"):
        R.apply(new, ("kf",), face, run()[3])


def test_parts_without_kf_change_no_lane():
    plan, new, rep, _ = run(("bins", "krsp", "rls", "si", "soft"))
    assert new["lanes"] == plan["lanes"] and new["latency"] == plan["latency"] and "kf" not in rep


def test_rls_moves_only_the_group_behind_another_core():
    _, new, rep, _ = run(("rls",))
    row = new["partition_types"]["kv3_hg_v1"]["reg_leaf_split"][0]
    cp = {c["name"]: c for c in row["copies"]}
    assert cp["b"]["pins"] == ["u_head0_e4.*__row_in"] and cp["d"]["pins"] == ["u_head0_e2.*__row_in"]
    assert 553 < cp["d"]["site_um"][1] < 725 and cp["a"]["pins"] == ["u_head0_e0.*"]
    import reg_leaf_split as RLS
    RLS.config(new["partition_types"]["kv3_hg_v1"])


def test_efault_key_must_be_the_live_one():
    plan, _ = mini()
    pytest.importorskip("bind_efault_stage")
    with pytest.raises(ValueError, match="expected"):
        R.efault_apply({"efault_stage": {"types": ["kv3_.*"], "reach_um": 300}}, plan, {}, face)
    assert re.fullmatch(R.HG_EFAULT_NEW, "kv3_hg_v1p6__r1") and re.fullmatch(R.HG_EFAULT_NEW, "kv3_hub_C")
    assert not re.fullmatch(R.HG_EFAULT_NEW, "kv3_hgi_v1") and not re.fullmatch(R.HG_EFAULT_NEW, "kv3_pv_v1")


def _with_score_memories():
    plan, lefs = mini()
    t = plan["partition_types"]["kv3_hg_v1"]
    parts = []
    for m, y in (("u_sc0", 738.7), ("u_sc1", 786.3)):
        pins = {f"wd_in[{i}]": (0.1, 14.0 + i * 0.1) for i in range(128)}
        pins.update({f"w_addr_in[{i}]": (0.1, 28.0 + i) for i in range(8)})
        pins.update({f"r_addr_in[{i}]": (0.1, 1.0 + i) for i in range(8)})
        pins.update(w_ce_in=(0.1, 13.0), r_ce_in=(0.1, 0.9))
        lefs[m + ".lef"] = pins
        parts.append(dict(physical_inst="u_bound." + R.EP + "." + m, lef=m + ".lef", origin_um=[1207.44, y],
                          outline_um=[57.048, 42.12], orient="R0"))
    t["contents"] = [dict(inst="astk__u_strip_u_strip_g_ep_p__u_ep", physical_parts=parts)]
    return plan, lefs


def test_leaf_seats_new_flops_clear_of_macros_and_in_budget():
    plan, lefs = _with_score_memories()
    new, rep = R.apply(plan, ("bins", "krsp", "rls", "si", "soft", "leaf"), face, lefs)
    t = new["partition_types"]["kv3_hg_v1"]
    s = t["relay_sites"]
    keys = [k for k in s if re.search(r"[.](scw_|se_fq|u_sa[.])", k)]
    assert len(keys) == 138 + 10 + 1
    assert len({tuple(v) for v in s.values()}) == len(s)
    geo = R.leaf_geo(t, lefs, ".")
    assert all(not geo.blocked(*s[k]) for k in keys)
    r = rep["types"]["kv3_hg_v1"]["leaf"]
    assert all(max(v["ps_pess"]) <= R.BUDGET for v in r.values())
    assert new["lanes"] == plan["lanes"]


def test_leaf_needs_the_score_memories():
    plan, lefs = mini()
    with pytest.raises(ValueError, match="score memory"):
        R.apply(plan, ("leaf",), face, lefs)

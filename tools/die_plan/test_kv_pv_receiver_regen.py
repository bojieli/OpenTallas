"""kv_pv_receiver_regen.py (KV-PVALIGN 12-06): elastic PV receiver sizing from a synthetic bind and the real base / m4 lane tables."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_pv_receiver_regen as RG
from test_rows_kv_pvalign import synth_bind

LANES = Path(__file__).resolve().parents[2] / "physical/die_plan/qwen_kvsys/r8/kv_pv_receiver/elastic_lanes_base_m4.json"


def test_synthetic_bind_lanes_and_sizing():
    sinks, pipes = synth_bind()
    lanes, _, _ = None, None, None
    import kv_pvalign_tables as KT
    got = {}
    for h in KT.half_skews(sinks, pipes):
        got.setdefault(f"{h['sink']}.{h['port'][:2]}", [None] * 4)[h["lo"] // 128] = h["skew"]
    assert got == {"native_composite_pv_S_3_pvg0_p0.s0": [0, 21, None, None]}
    got["native_composite_pv_S_3_pvg0_p0.s0"][2:4] = [30, 12]           # E late by 30 / 12
    r = RG.evaluate(got, depth=64, fia=232)
    b = r["banks"]["native_composite_pv_S_3_pvg0_p0.s0"]
    assert b["spread"] == 30 + 21 and b["required"] == 54 and b["depth_pow2"] == 64 and b["status"] == "OK" and r["pv_aligned"]
    s = RG.evaluate(got, depth=32, fia=232)
    assert s["banks"]["native_composite_pv_S_3_pvg0_p0.s0"]["status"] == "SHORT" and s["banks"]["native_composite_pv_S_3_pvg0_p0.s0"]["short_by"] == 22
    assert not s["pv_aligned"] and s["e_coarse"] and s["el_drain"] == 30 + RG.FRONT_POP + 4


def test_verdict_needs_e_lateness_depth_and_init():
    lanes = {"b.s0": [0, 5, None, None]}
    assert not RG.evaluate(lanes, 32, 232, e_known=False)["pv_aligned"]
    ok = {"b.s0": [0, 5, 3, 3]}
    assert RG.evaluate(ok, 32, 232)["pv_aligned"]
    assert not RG.evaluate(ok, None, 232)["pv_aligned"]                  # no built depth
    assert not RG.evaluate(ok, 32, None)["pv_aligned"]                   # init check not run
    assert not RG.evaluate({"b.s0": [90, 0, 3, 3]}, 256, 100)["pv_aligned"]   # init lead 85 < 90 + 2
    assert RG.evaluate({"b.s0": [0, 0, 300, 0]}, 256, 232)["n_too_deep"] == 1


def test_real_tables_uniform_32_short_and_table_depth_clean():
    d = json.loads(LANES.read_text())
    for name, short32 in (("base", 400), ("m4", 456)):
        lanes = d[name]
        assert len(lanes) == 512
        assert RG.evaluate(lanes, 32, 232)["n_short"] == short32
        t = RG.evaluate(lanes, None, 232)
        table = {k: b["depth_pow2"] for k, b in t["banks"].items()}
        r = RG.evaluate(lanes, table, 232)
        assert r["n_short"] == 0 and r["n_ok"] == 512 and r["pv_aligned"]
        assert max(b["spread"] for b in t["banks"].values()) == {"base": 142, "m4": 148}[name]
        assert RG.evaluate(lanes, 256, 232)["n_short"] == 0 and RG.evaluate(lanes, 128, 232)["n_short"] == {"base": 12, "m4": 140}[name]

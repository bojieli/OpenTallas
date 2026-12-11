import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import halo_check as H
import plan_gate_pre as G
def P(**kw): return {"partition_types": kw}
def test_missing_on_macro_type_fails():
    ok, bad, note = H.check(P(a={"clock": {}, "hard_cores": [{}]}, b={"clock": {"die_bays_macro_halo_um": 4.0}, "hard_cores": [{}]}))
    assert ok == 1 and bad == [("a", None)]
def test_wrong_value_fails():
    ok, bad, _ = H.check(P(a={"clock": {"die_bays_macro_halo_um": 2.0}, "contents": [{}]}))
    assert bad == [("a", 2.0)]
def test_macro_less_type_is_a_note():
    ok, bad, note = H.check(P(io={"clock": {}}))
    assert not bad and note == ["io"]
def test_all_set_passes():
    ok, bad, note = H.check(P(a={"clock": {"die_bays_macro_halo_um": 4.0}, "hard_cores": [{}]}))
    assert ok == 1 and not bad
def test_is_kv_plan():
    assert H.is_kv_plan({"name": "qwen_kvsys"}) and H.is_kv_plan({"die": "qwen_kvsys"})
    assert H.is_kv_plan({}, "x/physical/die_plan/qwen_kvsys/plan.json")
    assert not H.is_kv_plan({"name": "s81"}, "x/physical/die_plan/s81/plan.json")
def test_pre_only_on_kv(tmp_path):
    bad = {"a": {"clock": {}, "hard_cores": [{}]}}
    kv = tmp_path / "kv.json"; kv.write_text(json.dumps({"name": "qwen_kvsys", "partition_types": bad}))
    s8 = tmp_path / "s8.json"; s8.write_text(json.dumps({"name": "s81", "partition_types": bad}))
    f = G.check_kvhalo(str(kv))
    assert f and f[0].startswith("FAIL KVHALO")
    assert G.check_kvhalo(str(s8)) == []
    kv.write_text(json.dumps({"name": "qwen_kvsys", "partition_types": {"a": {"clock": {"die_bays_macro_halo_um": 4.0}, "hard_cores": [{}]}}}))
    assert G.check_kvhalo(str(kv)) == []

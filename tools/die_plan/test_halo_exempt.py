import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import halo_check as H
import plan_gate_pre as G
T = "kv3_hub_Ei"; SHA = H.EXEMPT[T]["db_sha256"]
def P(t, v): return {"name": "qwen_kvsys", "partition_types": {t: {"clock": {"die_bays_macro_halo_um": v}, "hard_cores": [{}]}}}
def gate(tmp, plan, built=None):
    p = tmp / "plan.json"; p.write_text(json.dumps(plan))
    bp = None
    if built is not None:
        bp = tmp / "built.json"; bp.write_text(json.dumps(built))
    return G.check_kvhalo(str(p), built_path=str(bp) if bp else None)
def test_exempt_sha_passes(tmp_path): assert gate(tmp_path, P(T, 2.0), {T: SHA}) == []
def test_other_sha_same_type_fails(tmp_path):
    f = gate(tmp_path, P(T, 2.0), {T: "0" * 64}); assert f and f[0].startswith("FAIL KVHALO " + T)
def test_absent_file_fails(tmp_path):
    f = gate(tmp_path, P(T, 2.0)); assert f and f[0].startswith("FAIL KVHALO " + T)
def test_unreadable_file_fails(tmp_path):
    p = tmp_path / "plan.json"; p.write_text(json.dumps(P(T, 2.0))); b = tmp_path / "b.json"; b.write_text("not json")
    assert G.check_kvhalo(str(p), built_path=str(b))
def test_missing_type_in_file_fails(tmp_path):
    assert gate(tmp_path, P(T, 2.0), {"kv3_hgi_v8": SHA})
def test_unlisted_type_fails(tmp_path):
    assert gate(tmp_path, P("kv3_other", 2.0), {"kv3_other": SHA})
def test_value_must_equal_measured(tmp_path):
    assert gate(tmp_path, P(T, 3.0), {T: SHA}) and gate(tmp_path, P(T, 4.0), {T: SHA}) == []
def test_new_build_at_4_passes_without_file(tmp_path):
    assert gate(tmp_path, P("kv3_other", 4.0)) == []
def test_write_built_hashes_the_bytes(tmp_path):
    db = tmp_path / "x.odb"; db.write_bytes(b"abc" * 1000)
    rec = H.write_built(tmp_path / "o.json", [(T, db)])
    assert rec[T] == hashlib.sha256(b"abc" * 1000).hexdigest() and H.load_built(tmp_path / "o.json") == rec

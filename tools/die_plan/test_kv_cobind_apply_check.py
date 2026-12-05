"""KV + compute co-bind APPLY checks: fail closed."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_cobind_apply_check as C                  # noqa: E402


def test_lanelat_row_is_found_only_with_a_state():
    j = dict(lanelat=dict(x=1), pairs=[dict(pair="QC-KV:status", state="MATCH"), dict(pair="QC-KV:lanelat", state="MISMATCH")])
    assert C.find_lanelat(j)["state"] == "MISMATCH"
    assert C.find_lanelat(dict(pair="QC-KV:lanelat")) is None


def test_unrebound_kv_side_and_missing_bind_fail(tmp_path):
    out = tmp_path / "r.json"
    assert C.main([str(tmp_path / "m" / "bind"), "--out", str(out)]) == 1
    r = json.loads(out.read_text())
    assert r["verdict"] == "FAIL" and r["a"]["verdict"] == "FAIL" and "not rebound" in r["a"]["detail"]
    assert r["b"]["verdict"] == "FAIL"


def test_committed_record_passes_a_and_old_kv_profile_fails_it():
    rec = C.ROOT / C.RECORD
    assert C.check_a(C.ROOT, rec, rec / "kv_profile/kv_dcal.profile.json")[0]
    old = C.ROOT / "physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_onet_1203/kv_dcal.profile.json"
    ok, why = C.check_a(C.ROOT, rec, old)
    assert not ok and "R6" in why

"""KV + compute co-bind APPLY checks: fail closed."""
import json, sys
from pathlib import Path
import pytest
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


@pytest.mark.skipif(not (C.ROOT / C.RECORD / "kv_profile/kv_dcal.profile.json").is_file(),
                    reason="the pair record (and the compute include pinned to it) is applied with the KV row, not landed with the tools")
def test_committed_record_passes_a_and_old_kv_profile_fails_it():
    rec = C.ROOT / C.RECORD
    assert C.check_a(C.ROOT, rec, rec / "kv_profile/kv_dcal.profile.json")[0]
    old = C.ROOT / "physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_onet_1203/kv_dcal.profile.json"
    ok, why = C.check_a(C.ROOT, rec, old)
    assert not ok and "R6" in why


def binds(tmp_path, bound=2, netlist_station=True, phy=5, kv_lane=None):
    q = tmp_path / "qc"; (q / "rtl").mkdir(parents=True)
    rows = []
    for name in C.FDI:
        out = "_tx_" in name
        rows.append(dict(lane=name, src="glue" if out else "ucie_kv", dst="ucie_kv" if out else "glue",
                         bus_out=name if out else "x", bus_in="x" if out else name, bound_stages=bound,
                         macro_pin_reg_ends=["dst" if out else "src"]))
    (q / "bind_latency.json").write_text(json.dumps(dict(buses=rows)))
    (q / "rtl/qfd_qc_glue_part.sv").write_text("".join(f"ot_dp_st #(.W(1)) {i} ();\n" for _, i in C.FDI.values()) if netlist_station else "")
    k = tmp_path / "kv"; k.mkdir()
    (k / "bind_latency.json").write_text(json.dumps(dict(buses=[dict(lane=None, src=None, dst=None)] + ([kv_lane] if kv_lane else []))))
    inc = tmp_path / "i.svh"; inc.write_text(f"// pinreg=1 txl=6 phy={phy} token_cycles\n")
    return inc, q, k


@pytest.mark.parametrize("kw,ok", [(dict(), False),                                       # bound today: 8 against 7
                                   (dict(phy=6), True),                                   # fix A: recompile at phy 6
                                   (dict(bound=1, netlist_station=False), True),          # fix B: station removed
                                   (dict(bound=1, netlist_station=False, phy=6), False)])
def test_fdi_latency_compiled_must_equal_bound(tmp_path, kw, ok):
    got, why = C.check_fdi(*binds(tmp_path, **kw))
    assert got is ok, why
    if not kw:
        assert "bound 8" in why and "compiled 7" in why


def test_fdi_fails_closed(tmp_path):
    inc, q, k = binds(tmp_path / "a", netlist_station=False)
    with pytest.raises(ValueError):                                                         # table and netlist disagree
        C.check_fdi(inc, q, k)
    assert not C.check_fdi(inc, None, k)[0]
    inc, q, k = binds(tmp_path / "b", phy=6, kv_lane=dict(lane="l", src="sys_c", dst="ucie_cmp"))
    assert not C.check_fdi(inc, q, k)[0]

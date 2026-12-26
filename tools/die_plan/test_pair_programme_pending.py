"""A pair record with transport values only: good for every KV type but the one with the link leaf (COORD 12-25 19:07 PST)."""
import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import pair_programme_pending as P  # noqa: E402

REC = {"programme_pending": "period, include, boot image"}
LEAF = {"kv3_sys_c"}
OTHERS = {"kv3_pv_v3", "kv3_pc_v3", "kv3_hgi_v8", "kv3_hub_Wo", "kv3_hub_C"}


@pytest.fixture
def clean(tmp_path):
    f = tmp_path / "a.sv"
    f.write_text("// from d2d_cal_image.svh, D2D_TOKEN_PERIOD\nmodule a; endmodule\n/* $readmemh(\"x\") */\n")
    return [str(f)]


def test_other_types_bind(clean):
    assert P.findings(REC, LEAF, OTHERS, clean, False) == ([], [])


def test_sys_c_stops_a_counting_bind(clean):
    err, _w = P.findings(REC, LEAF, {"kv3_sys_c"}, clean, False)
    assert len(err) == 1 and err[0].startswith("PAIR_PROGRAMME_PENDING kv3_sys_c")
    assert P.findings(REC, LEAF, None, clean, False)[0]                       # a whole-die bind emits it too
    err, warn = P.findings(REC, LEAF, {"kv3_sys_c"}, clean, True)             # DO_NOT_COUNT
    assert not err and len(warn) == 1


def test_final_record_stops_nothing(clean):
    assert P.findings({}, LEAF, None, clean, False) == ([], [])


@pytest.mark.parametrize("text", ['`include "d2d_cal_image_qc_pair.svh"', 'initial $readmemh("target3.hex", m);', "localparam T = D2D_TOKEN_PERIOD;"])
def test_a_source_that_takes_the_programme_stops_every_type(tmp_path, clean, text):
    f = tmp_path / "b.sv"
    f.write_text(f"module b;\n{text}\nendmodule\n")
    assert not P.programme_uses(clean)
    err, _w = P.findings(REC, LEAF, {"kv3_pv_v3"}, clean + [str(f)], False)
    assert len(err) == 1 and "b.sv" in err[0]


def _binder(tmp_path, sys_c="kv3_sys_c", module="qkd_d2d_static_sfm", record=REC, **kw):
    f = tmp_path / P.RECORD_REL
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(record))
    return NS(**{**dict(base=tmp_path, param_regen={"x": 1}, ab={"param_regen": {"file": "bind/kvbind1025/regen_kv_2350.py"}}, cpart={0: "sys_c", 1: "pv_N_1"},
                        plan={"partitions": [{"name": "sys_c", "type": "kv3_sys_c"}, {"name": "pv_N_1", "type": "kv3_pv_v3"}]},
                        parts={"sys_c": {"type": sys_c}, "pv_N_1": {"type": "kv3_pv_v3"}},
                        F=NS(cells=[NS(module=module), NS(module="qkd_pv16")])), **kw})


def test_check_reads_the_leaf_from_the_binder(tmp_path, clean):
    B = _binder(tmp_path)
    assert P.check_binder(B, {"kv3_pv_v3"}, clean, False) == ([], [])
    assert len(P.check_binder(B, {"kv3_sys_c"}, clean, False)[0]) == 1
    assert len(P.check_binder(B, None, clean, False)[0]) == 1
    assert P.check_binder(_binder(tmp_path, record={}), None, clean, False) == ([], [])                   # final record
    assert P.check_binder(_binder(tmp_path, module="some_other_link"), None, clean, False) == ([], [])    # another die


@pytest.mark.parametrize("kw", [dict(ab={"param_regen": {"file": "r8/kv_pv_col_regen.py"}}), dict(param_regen=None), dict(param_regen=None, ab={})])
def test_no_hook_name_and_no_missing_hook_result_opens_the_stop(tmp_path, clean, kw):
    """LEPW-ROW's review: three ways round the stop"""
    B = _binder(tmp_path, **kw)
    assert len(P.check_binder(B, None, clean, False)[0]) == 1
    assert len(P.check_binder(B, {"kv3_sys_c"}, clean, False)[0]) == 1


def test_a_variant_name_does_not_open_the_stop(tmp_path, clean):
    err, _w = P.check_binder(_binder(tmp_path, sys_c="kv3_sys_c__v0"), {"kv3_sys_c__v0"}, clean, False)
    assert len(err) == 1 and "kv3_sys_c__v0" in err[0]


def test_missing_record_stops_sys_c(tmp_path, clean):
    B = _binder(tmp_path)
    (tmp_path / P.RECORD_REL).unlink()
    assert len(P.check_binder(B, None, clean, False)[0]) == 1
    assert P.check_binder(B, {"kv3_pv_v3"}, clean, False) == ([], [])


def test_the_record_reaches_only_the_link_leaf(monkeypatch, tmp_path):
    """the hook takes one parameter from the record, TXDP of the link leaf; period, include and boot image are no input at all"""
    q = ROOT / "physical/die_plan/qwen_kvsys/bind/kvbind1025"
    if not (q / "test_regen_kv_2350.py").is_file():
        pytest.skip("KV hook not in this checkout")
    s = importlib.util.spec_from_file_location("t_regen_kv_2350", q / "test_regen_kv_2350.py")
    T = importlib.util.module_from_spec(s)
    s.loader.exec_module(T)
    rec = json.loads(T.H.PAIR.read_text())
    seen = []
    for more in ({}, dict(token_period=1), dict(kv_boot_image={"dir": "x"}), dict(programme_pending="x", D2D_TXDP_C=[1, 2, 3, 4])):
        f = tmp_path / "pair_image_txdp.json"
        f.write_text(json.dumps({**rec, **more}))
        monkeypatch.setattr(T.H, "PAIR", f)
        seen.append(T.H.txdp(T.record_ctx(rec))[0])
    assert all(x == seen[0] for x in seen)
    assert {p: set(v) for p, v in seen[0].items()} == {"top.sys_c.d2d_kv": {"TXDP"}}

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


# ---- COORD 12-26: the type with the link leaf binds for counting when its TXDP is the record's; it carries the mark until the final image is compared
K = 0x03b2b9be
OPEN = {**REC, "D2D_TXDP_K": [190, 185, 178, 3], "sv_literal": "32'h03b2b9be"}
INST = "module kv3_sys_c_part (input wire clk);\n    qkd_d2d_static_sfm #(.EPOCH_LRST(1), .NTX(3){}) u_d2d_kv (\n        .ck({{2{{clk}}}}));\nendmodule\n"


def _part(d, text=f", .TXDP({K})", name="kv3_sys_c_part.sv"):
    d.mkdir(exist_ok=True)
    (d / name).write_text(INST.format(text))
    return str(d / name)


@pytest.mark.parametrize("text", [f", .TXDP({K})", ", .TXDP(32'h03b2b9be)", ", .TXDP( 32'h03b2_b9be )"])
def test_the_records_txdp_binds_for_counting_with_the_mark(tmp_path, clean, text):
    B, out = _binder(tmp_path / "t", record=OPEN), tmp_path / "out"
    fl = clean + [_part(out, text)]
    assert P.check_binder(B, {"kv3_sys_c"}, fl, False, out) == ([], [])
    m = json.loads((out / P.MARK_FILE).read_text())["types"]["kv3_sys_c"]
    assert m == dict(state="open", mark="profile ROM content open", txdp_built=[K], txdp_record=K, txdp_ok=True)
    assert P.kit_mark(out, "kv3_sys_c", Path(fl[-1]).read_text()) == {"kv3_sys_c": m}


@pytest.mark.parametrize("text", [", .TXDP(50529302)", "", ", .TXDP(PR ? TXDP : 0)", f", .TXDP({K + 1})"])
def test_a_wrong_or_missing_txdp_stops(tmp_path, clean, text):
    """50529302 = the module default that a failed parameter step leaves behind (trial of 12-25)"""
    B, out = _binder(tmp_path / "t", record=OPEN), tmp_path / "out"
    fl = clean + [_part(out, text)]
    err, _w = P.check_binder(B, {"kv3_sys_c"}, fl, False, out)
    assert len(err) == 1 and "u_d2d_kv is built with TXDP" in err[0]
    err, warn = P.check_binder(B, {"kv3_sys_c"}, fl, True, out)
    assert not err and len(warn) == 1


def test_one_wrong_leaf_of_two_stops(tmp_path, clean):
    f = Path(_part(tmp_path / "o"))
    f.write_text(f.read_text().replace("endmodule", f"qkd_d2d_static_ovl_sfm #(.TXDP({K - 1})) u_two (.ck(clk));\nendmodule"))
    err, _w = P.findings(OPEN, LEAF, LEAF, clean + [str(f)], False)
    assert len(err) == 1 and "u_two" in err[0] and "u_d2d_kv" not in err[0]


def test_no_leaf_in_the_rtl_stops(tmp_path, clean):
    f = _part(tmp_path / "o", name="kv3_pv_v3_part.sv")          # the leaf in another type's file proves nothing
    assert "no link leaf found" in P.findings(OPEN, LEAF, LEAF, clean + [f], False)[0][0]
    g = Path(_part(tmp_path / "o"))
    g.write_text("/*" + g.read_text() + "*/")
    assert "no link leaf found" in P.findings(OPEN, LEAF, LEAF, clean + [str(g)], False)[0][0]


@pytest.mark.parametrize("rec", [{**OPEN, "sv_literal": "32'h03b2b9bf"}, {**OPEN, "D2D_TXDP_K": [190, 185, 178]}, {k: v for k, v in OPEN.items() if k != "sv_literal"}])
def test_a_record_that_disagrees_with_itself_stops(tmp_path, clean, rec):
    assert "no usable TXDP" in P.findings(rec, LEAF, LEAF, clean + [_part(tmp_path / "o")], False)[0][0]


def test_a_source_that_reads_the_image_still_stops_sys_c(tmp_path, clean):
    f = tmp_path / "b.sv"
    f.write_text('module b;\n`include "d2d_cal_image.svh"\nendmodule\n')
    err, _w = P.findings(OPEN, LEAF, LEAF, clean + [_part(tmp_path / "o"), str(f)], False)
    assert len(err) == 1 and "b.sv" in err[0]


def test_kit_without_a_mark_is_refused(tmp_path, clean):
    B, out = _binder(tmp_path / "t", record=OPEN), tmp_path / "out"
    fl = clean + [_part(out)]
    with pytest.raises(ValueError, match="no valid"):
        P.kit_mark(out, "kv3_sys_c", Path(fl[-1]).read_text())
    P.check_binder(B, {"kv3_sys_c"}, fl, False, out)
    f = out / P.MARK_FILE
    good = json.loads(f.read_text())
    for change in (dict(mark="done"), dict(mark=None), dict(state="x"), dict(txdp_built=[1])):
        f.write_text(json.dumps({**good, "types": {"kv3_sys_c": {**good["types"]["kv3_sys_c"], **change}}}))
        with pytest.raises(ValueError):
            P.kit_mark(out, "kv3_sys_c", Path(fl[-1]).read_text())
    assert P.kit_mark(out, "kv3_pv_v3", "module kv3_pv_v3_part; endmodule") == {}                 # a type without the link leaf needs none


def test_the_mark_of_an_earlier_bind_does_not_survive(tmp_path, clean):
    out = tmp_path / "out"
    fl = clean + [_part(out)]
    P.check_binder(_binder(tmp_path / "t", record=OPEN), {"kv3_sys_c"}, fl, False, out)
    P.check_binder(_binder(tmp_path / "t", record=OPEN), {"kv3_pv_v3"}, fl, False, out)
    assert not (out / P.MARK_FILE).exists()


@pytest.mark.parametrize("key", ["types", "pair_programme"])          # the bind's mark file, or kit_rtl.json
def test_close_compares_with_the_final_image(tmp_path, key):
    import hashlib
    d = tmp_path / "img"
    d.mkdir()
    img, mark, rc = d / "d2d_cal_image.svh", tmp_path / "m.json", tmp_path / "closed.json"
    mark.write_text(json.dumps({key: {"kv3_sys_c": dict(state="open", txdp_built=[K])}}))

    def run(text, sha=None):
        img.write_text(text)
        return P.main(["close", str(mark), str(img), sha or hashlib.sha256(img.read_bytes()).hexdigest(), str(rc)])
    good = "localparam [31:0] D2D_TXDP_C = 32'h15011213;\nlocalparam [31:0] D2D_TXDP_K = 32'h03b2b9be;   // K\n"
    assert run(good) == 0 and json.loads(rc.read_text())["verdict"] == "PASS"
    for bad in (good.replace("b2b9be", "b2b9bf"), good.replace("D2D_TXDP_K", "D2D_TXDP_X"), good + good, "// " + good.replace("\n", " ")):
        assert run(bad) == 1 and not rc.exists()                      # an old PASS receipt goes too
    assert run(good, "0" * 64) == 1
    (d / "NOT_A_PROOF.txt").write_text("trial\n")
    assert run(good) == 1
    (d / "NOT_A_PROOF.txt").unlink()
    mark.write_text(json.dumps({key: {}}))
    assert run(good) == 1


def test_the_committed_record_agrees_with_itself():
    f = ROOT / P.RECORD_REL
    if not f.is_file():
        pytest.skip("record not in this checkout")
    r = json.loads(f.read_text())
    assert P.record_txdp(r) == K and r["D2D_TXDP_K"][1] == 2 + r["HOST_REC_RT"] + 2 and r["D2D_TXDP_K"][2] == 1 + r["EMB_RT"] + 2

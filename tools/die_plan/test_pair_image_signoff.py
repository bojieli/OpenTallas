"""PAIR-IMAGE 12-26 (COORD): a kit built while the common link image was open is signed only after the comparison with the final image."""
import ast
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff as S  # noqa: E402

K = 0x03b2b9be


def _kit(d, built=(K,), **receipt):
    """a kit with the mark and, when given, a receipt; receipt values replace those of a good one"""
    d.mkdir(parents=True, exist_ok=True)
    (d / "config.mk").write_text("export X = 1\n")
    m = d / S.PAIR_OPEN
    m.write_text(json.dumps(dict(pair_programme={"kv3_sys_c": dict(state="open", mark="profile ROM content open", txdp_built=list(built))})))
    if receipt:
        receipt.pop("good", None)
        (d / S.PAIR_CLOSED).write_text(json.dumps({**dict(verdict="PASS", types=["kv3_sys_c"], txdp=K, image_sha256="a" * 64,
                                                         mark_sha256=hashlib.sha256(m.read_bytes()).hexdigest()), **receipt}))
    return d


def _judge(kit):
    r = S.pair_image_guard(dict(inputs=dict(kit=str(kit)), verdict="SIGNED", local_verdict="SIGNED", release_qualified=True, reasons=[]))
    return r["verdict"], r["reasons"]


def test_a_kit_without_the_mark_is_unchanged(tmp_path):
    assert _judge(tmp_path) == ("SIGNED", [])
    r = dict(verdict="SIGNED", reasons=[])
    assert S.pair_image_guard(dict(r)) == r                      # a record that names no kit


def test_open_is_not_signed_and_closed_is(tmp_path):
    v, why = _judge(_kit(tmp_path / "a"))
    assert v == "NOT SIGNED" and "profile ROM content open" in why[0]
    assert _judge(_kit(tmp_path / "b", good=1)) == ("SIGNED", [])


@pytest.mark.parametrize("bad", [dict(txdp=K + 1), dict(txdp=None), dict(verdict="FAIL"), dict(image_sha256=None), dict(image_sha256="abc"),
                                 dict(mark_sha256="0" * 64), dict(types=["kv3_hub_C"])])
def test_a_receipt_that_does_not_fit_is_not_signed(tmp_path, bad):
    assert _judge(_kit(tmp_path / "k", **bad))[0] == "NOT SIGNED"


def test_another_txdp_in_the_netlist_is_not_signed(tmp_path):
    assert "another netlist" in _judge(_kit(tmp_path / "k", built=(50529302,), good=1))[1][0]
    assert _judge(_kit(tmp_path / "l", built=(K, K - 1), good=1))[0] == "NOT SIGNED"


@pytest.mark.parametrize("text", ["", "{}", "[]", '{"pair_programme": {}}', '{"pair_programme": {"kv3_sys_c": {"txdp_built": []}}}',
                                  '{"pair_programme": {"kv3_sys_c": {"txdp_built": [null]}}}'])
def test_an_unreadable_mark_is_not_signed(tmp_path, text):
    k = _kit(tmp_path / "k", good=1)
    (k / S.PAIR_OPEN).write_text(text)
    assert _judge(k)[0] == "NOT SIGNED"
    (k / S.PAIR_OPEN).write_text(json.dumps(dict(pair_programme={"kv3_sys_c": dict(txdp_built=[K])})))
    (k / S.PAIR_CLOSED).write_text("[]")
    assert _judge(k)[0] == "NOT SIGNED"


def test_an_eco_folder_follows_its_parent_kit(tmp_path):
    e = _kit(tmp_path / "k") / "eco_1/i0"
    e.mkdir(parents=True)
    (e / "config_eco.mk").write_text("export X = 2\n")
    assert _judge(e)[0] == "NOT SIGNED"
    _kit(tmp_path / "k", good=1)
    assert _judge(e) == ("SIGNED", [])


def test_the_verdict_function_calls_the_guard_after_the_profile():
    src = ast.parse((HERE / "signoff.py").read_text())
    calls = [[(c.func.id if isinstance(c.func, ast.Name) else c.func.attr) for s in f.body if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
              for c in [s.value] if isinstance(c.func, (ast.Name, ast.Attribute))] for f in ast.walk(src) if isinstance(f, ast.FunctionDef)]
    hit = [c for c in calls if "pair_image_guard" in c]
    assert len(hit) == 1 and hit[0].index("apply") < hit[0].index("pair_image_guard")


def test_gen_phys_carries_the_mark_into_the_kit():
    """the lines of gen_phys themselves, run on a kit_rtl.json with and without the mark"""
    s = (HERE / "gen_phys.py").read_text()
    a = s.index('            _ppm = json.loads(')
    code = compile("if 1:\n" + s[a:s.index("            import bind_gate_scope as GSC", a)], "gen_phys", "exec")
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        kj, kit = Path(d) / "kit_rtl.json", _kit(Path(d) / "kit", good=1)
        for man, there in ((dict(pair_programme={"kv3_sys_c": dict(state="open", txdp_built=[K])}), True), ({}, False)):
            kj.write_text(json.dumps(man))
            exec(code, dict(json=json, Path=Path, kits=[kit], _kj=kj, tn="kv3_sys_c"))
            assert (kit / S.PAIR_OPEN).exists() is there and not (kit / S.PAIR_CLOSED).exists()
            assert (S.pair_image_problem(kit) is not None) is there


@pytest.mark.parametrize("name, text, refused", [
    ("kv3_sys_c_part_bound.sv", "module m;\nqkd_d2d_static_sfm #(.TXDP(62044606)) u_d2d_kv (.ck(ck));\nendmodule", True),
    ("kv3_sys_c_part.sv", "module m;\nqkd_d2d_static_sfm #(.TXDP(62044606)) u_a [1:0] (.ck(ck));\nendmodule", True),
    ("kv3_sys_c_part_bound.sv", "module m;\nqkd_pv16 u_a (.ck(ck));\nendmodule", False),
    ("qkd_d2d_lib.sv", "module qkd_d2d_static_ovl_sfm (input ck);\nqkd_d2d_static_sfm u_core (.ck(ck));\nendmodule", False)])
def test_a_link_leaf_without_a_mark_cannot_be_signed(tmp_path, capsys, name, text, refused):
    """kit RTL made by a bind.py that knows no mark (main before this change): the kit must not pass as one without the leaf"""
    s = (HERE / "gen_phys.py").read_text()
    a = s.index('            _ppm = json.loads(')
    code = compile("if 1:\n" + s[a:s.index("            import bind_gate_scope as GSC", a)], "gen_phys", "exec")
    kj, kit, f = tmp_path / "kit_rtl.json", _kit(tmp_path / "kit", good=1), tmp_path / name
    f.write_text(text)
    kj.write_text(json.dumps(dict(files=[str(f)])))
    exec(code, dict(json=json, Path=Path, kits=[kit], _kj=kj, tn="kv3_sys_c"))
    assert (_judge(kit)[0] == "NOT SIGNED") is refused
    assert ("cannot be signed" in capsys.readouterr().out) is refused


C = 0x15011213
GLUE = "module qfd_qc_glue_part_bound;\nqfd_d2d_static_ovl_sf7_obs1 #(.HEAD_CONTEXT(1), .TXDP(%s)) u_d2d_rom (.ck(ck));\nendmodule"


def _glue_kit(tmp_path, txdp, name="qfd_qc_glue_part_bound.sv", tn="glue"):
    """the lines of gen_phys themselves on a compute kit"""
    s = (HERE / "gen_phys.py").read_text()
    a = s.index('            _ppm = json.loads(')
    code = compile("if 1:\n" + s[a:s.index("            import bind_gate_scope as GSC", a)], "gen_phys", "exec")
    kj, kit = tmp_path / "kit_rtl.json", tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    f = kit / "rtl" / name
    f.write_text(GLUE % txdp)
    kj.write_text(json.dumps(dict(files=[str(f)])))
    exec(code, dict(json=json, Path=Path, kits=[kit], _kj=kj, tn=tn))
    return kit


def _image(d, c):
    d.mkdir()
    f = d / "d2d_cal_image.svh"
    f.write_text(f"localparam [31:0] D2D_TXDP_C = 32'h{c:08x};\nlocalparam [31:0] D2D_TXDP_K = 32'h{K:08x};\n")
    return [str(f), hashlib.sha256(f.read_bytes()).hexdigest()]


@pytest.mark.parametrize("built, signed", [("32'h15011213", True), ("32'h15011214", False), ("32'h03b2b9be", False), ("SEL ? 1 : 2", False)])
def test_the_glue_is_compared_with_the_compute_value(tmp_path, built, signed):
    import pair_programme_pending as P
    kit = _glue_kit(tmp_path, built)
    assert (kit / S.PAIR_OPEN).is_file() and _judge(kit)[0] == "NOT SIGNED"
    rc = P.main(["close", str(kit / S.PAIR_OPEN), *_image(tmp_path / "img", C), str(kit / S.PAIR_CLOSED)])
    assert (rc == 0) is signed and (_judge(kit)[0] == "SIGNED") is signed


def test_a_glue_kit_from_before_the_mark_is_not_signed_unseen(tmp_path):
    import pair_programme_pending as P
    kit = _glue_kit(tmp_path, "32'h15011213")
    (kit / S.PAIR_OPEN).unlink()
    assert "not compared with D2D_TXDP_C" in _judge(kit)[1][0]
    assert P.main(["qcmark", str(kit), "glue", str(kit / S.PAIR_OPEN)]) == 0
    assert P.main(["close", str(kit / S.PAIR_OPEN), *_image(tmp_path / "img", C), str(kit / S.PAIR_CLOSED)]) == 0
    assert _judge(kit) == ("SIGNED", [])
    assert P.main(["qcmark", str(kit), "nk", str(tmp_path / "x")]) == 1 and not (tmp_path / "x").exists()


def test_other_compute_kits_get_no_mark(tmp_path):
    kit = _glue_kit(tmp_path, "32'h15011213", name="qfd_d2d_static_lib.sv")
    assert not (kit / S.PAIR_OPEN).exists() and _judge(kit) == ("SIGNED", [])


def test_a_mark_with_two_constants_is_refused(tmp_path):
    import pair_programme_pending as P
    m = tmp_path / "m.json"
    for types in (dict(a=dict(constant="D2D_TXDP_C", txdp_built=[C]), b=dict(txdp_built=[C])), dict(a=dict(constant="D2D_FIRST_TOKEN", txdp_built=[C]))):
        m.write_text(json.dumps(dict(pair_programme=types)))
        with pytest.raises(ValueError, match="expected"):
            P.close(m, *_image(tmp_path / f"i{len(types)}", C))

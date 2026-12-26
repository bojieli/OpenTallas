"""bind_leaf_ties.py + the txdp_sel row of parent_id_straps.py (TXDP-SEL 2026-12-25)"""
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind_leaf_ties as LT  # noqa: E402
import parent_id_straps as PI  # noqa: E402

W = "32'h15011213"
QC = "qfd_d2d_static_ovl_sf7_obs1"


def binder(tmp_path, tie=W, derived=W, image=W, mx="32", strap=True, ports=None, n=1, **over):
    (tmp_path / "img.svh").write_text(f"localparam [31:0] D2D_TXDP_C = {image};\n")
    row = dict(dict(path="d2d_rom", port="txdp_sel", width=32, value=tie, equals_param="TXDP", byte_max_param="TXDP_MAX",
                    image=dict(file="img.svh", symbol="D2D_TXDP_C")), **over)
    cells = [NS(path="d2d_rom", kind="leaf", ports=dict(ports or {"ck": [7]}), dirs={"ck": "input"}, params={"TXDP": derived, "TXDP_MAX": mx}) for _ in range(n)]
    rx = re.compile(r"d2d_rom\.txdp_sel")
    return NS(ab=dict(leaf_ties=[row]), base=str(tmp_path), F=NS(cells=cells), cell_index=lambda: {"d2d_rom": 0}, errors=[],
              R=NS(is_strap=lambda p: strap and bool(rx.fullmatch(p))))


def test_tie_is_added_bit_exact_and_accepted(tmp_path):
    b = binder(tmp_path)
    LT.apply(b)
    c = b.F.cells[0]
    assert sum(int(x) << i for i, x in enumerate(c.ports["txdp_sel"])) == 0x15011213 and c.dirs["txdp_sel"] == "input" and c.ports["ck"] == [7]
    assert LT.errors(b) == [] and b.leaf_ties[0]["ok"]


def test_absent_is_no_effect(tmp_path):
    b = binder(tmp_path); b.ab = {}
    LT.apply(b)
    assert list(b.F.cells[0].ports) == ["ck"] and LT.errors(b) == []


@pytest.mark.parametrize("kw,say", [
    (dict(derived="32'h15011313"), "values differ"), (dict(image="32'h15011214"), "values differ"), (dict(tie="32'h15011214"), "values differ"),
    (dict(mx="20"), "outside 1..20"), (dict(mx="0"), "outside 1..0"),
    (dict(tie="32'h15001213", derived="32'h15001213", image="32'h15001213"), "byte 2 = 0"),
    (dict(image="32'h15011213", equals_param="NOPE"), "KeyError")])
def test_wrong_number_is_an_error(tmp_path, kw, say):
    b = binder(tmp_path, **kw)
    LT.apply(b)
    assert any(say in e for e in LT.errors(b))


@pytest.mark.parametrize("kw,say", [
    (dict(strap=False), "not a declared strap"), (dict(ports={"txdp_sel": ["0"] * 32}), "already connects"), (dict(n=2), "2 leaves"), (dict(n=0), "0 leaves"),
    (dict(value="33'h115011213"), "does not fit"), (dict(value=""), "malformed"), (dict(extra=1), "malformed")])
def test_wrong_row_stops(tmp_path, kw, say):
    with pytest.raises(ValueError, match=re.escape(say)):
        LT.apply(binder(tmp_path, **kw))


def test_parent_id_row():
    d = lambda m=QC, w=32, v=0x15011213: dict(module=m, inst="d2d_rom", parent_id_straps=dict(txdp_sel=dict(width=w, value=v)))
    assert PI.validate_parent_id_straps(d(), {"txdp_sel": 32}, actual_module=QC) == {"txdp_sel": {"width": 32, "value": 0x15011213}}
    assert PI.type_parent_id_straps(dict(contents=[d()]))["d2d_rom"]["txdp_sel"]["value"] == 0x15011213
    for bad, act in ((d(m="qfd_other"), None), (d(w=31), QC), (d(v=0x15001213), QC), (d(), "qfd_other")):
        with pytest.raises(ValueError):
            PI.validate_parent_id_straps(bad, {"txdp_sel": bad["parent_id_straps"]["txdp_sel"]["width"]}, actual_module=act)


def test_txdp_sel_glue_content_name():
    c = dict(module="d2d_rom", inst="u_d2d_rom", parent_id_leaf="d2d_rom", parent_id_straps=dict(txdp_sel=dict(width=32, value=0x15011213)))
    for act in (None, QC):
        assert PI.validate_parent_id_straps(c, {"txdp_sel": 32}, actual_module=act)["txdp_sel"]["value"] == 0x15011213
    for bad, act in ((c, "tt_ctlm"), (dict(c, parent_id_leaf="u_other"), None), (dict(c, module="sys_face"), None)):
        with pytest.raises(ValueError, match="txdp_sel"):
            PI.validate_parent_id_straps(bad, {"txdp_sel": 32}, actual_module=act)

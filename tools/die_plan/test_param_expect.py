"""param_expect.py: the bound value, the named value and the calendar image must agree (TXDP of the QC glue)"""
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latency_policy as LP  # noqa: E402
import param_expect as PE  # noqa: E402

W = "32'h15011213"


def binder(tmp_path, bound=W, named=W, image=W, **over):
    (tmp_path / "img.svh").write_text(f"// D2D_TXDP_C = 32'h0;\nlocalparam [31:0] D2D_TXDP_C = {image};   // ports\n")
    row = dict(dict(path="d2d_rom", param="TXDP", value=named, image=dict(file="img.svh", symbol="D2D_TXDP_C")), **over)
    cell = NS(params={} if bound is None else {"TXDP": bound})
    return NS(ab=dict(param_regen=dict(file="x.py", expect=[row])), base=str(tmp_path), F=NS(cells=[cell]), cell_index=lambda: {"d2d_rom": 0}, errors=[])


def test_equal_values_pass_in_any_notation(tmp_path):
    for v in (W, "32'h1501_1213", str(0x15011213), f"{0x15011213:032b}", '"32\'h15011213"'):
        b = binder(tmp_path, bound=v)
        assert PE.errors(b) == [] and b.param_expect[0]["ok"] and len(b.param_expect[0]["image_sha256"]) == 64


@pytest.mark.parametrize("kw", [dict(bound="32'h15011214"), dict(named="32'h15011313"), dict(image="32'h14011213"), dict(bound="0")])
def test_each_single_difference_is_an_error(tmp_path, kw):
    e = PE.errors(binder(tmp_path, **kw))
    assert len(e) == 1 and "values differ" in e[0]


@pytest.mark.parametrize("kw,text", [
    (dict(bound=None), "set no value"), (dict(path="d2d_romx"), "no such leaf"), (dict(value=""), "malformed"), (dict(extra=1), "malformed"),
    (dict(image=dict(file="none.svh", symbol="D2D_TXDP_C")), "none.svh"), (dict(image=dict(file="img.svh", symbol="D2D_TXDP_K")), "defined 0 times")])
def test_missing_things_never_pass(tmp_path, kw, text):
    b = binder(tmp_path, bound=kw.pop("bound", W))
    b.ab["param_regen"]["expect"][0].update(kw)
    e = PE.errors(b)
    assert len(e) == 1 and text in e[0]


def test_without_the_key_nothing_happens(tmp_path, capsys):
    for ab in ({}, {"param_regen": {"file": "x.py"}}):
        assert PE.errors(NS(ab=ab, base=str(tmp_path))) == []
    assert capsys.readouterr().out == ""


def test_messages_are_blocking(tmp_path):
    for kw in (dict(bound="0"), dict(bound=None)):
        assert not any(LP.is_advisory(m) for m in PE.errors(binder(tmp_path, **kw)))


def test_bind_runs_the_check_after_the_hook(tmp_path):
    """the lines of bind.py themselves are executed"""
    src = (HERE / "bind.py").read_text()
    at = src.index("    B.regen_params()\n")
    m = re.search(r"^    import param_expect\b.*\n    B\.errors\.extend\(param_expect\.errors\(B\)\)\n", src[at:], re.M)
    assert m and src.count("param_expect.errors(") == 1
    b = binder(tmp_path, bound="0")
    exec("if True:\n" + m[0], {"B": b})
    assert len(b.errors) == 1 and b.errors[0].startswith("PARAM_EXPECT d2d_rom.TXDP")

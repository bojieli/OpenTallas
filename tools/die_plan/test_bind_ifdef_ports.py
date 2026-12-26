"""IFDEF-PORT: a header port under an `ifdef nobody sets is no open input of the as-built instance."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402

# parse_modules drops the first port after a directive line (l_vh, l_v): known, not changed here
SRC = """module sx #(parameter W = 4) (
  input wire clk,
`ifdef SX_LONG
  input wire l_vh,
  input wire [39:0] l_th,
`endif
`ifndef SX_NO_D
  input wire l_v,
  input wire [W-1:0] l_d,
`endif
  output wire q);
endmodule
"""


def _binder(tmp_path, defines=(), type_defines=(), text=SRC):
    f = tmp_path / "sx.sv"
    f.write_text(text)
    b = bind.Binder.__new__(bind.Binder)
    b.ab = {"defines": list(defines), "files": [str(f)], "rtl_roots": []}
    b.types = {"t": {"verilog_defines": list(type_defines)}, "u": {}}
    b.base = str(tmp_path)
    b.F = NS(leaf_inputs={})
    b._leaf_master0, b.param_defaults = {}, {}
    b._liw_idx, b._liw_pref = {}, []
    b._liw_mods, b._liw_pick, b._liw_absent = {}, {"sx": str(f)}, {}
    return b


def _want(b, **params):
    return b._leaf_input_widths(NS(ytype="sx", module="sx", path="u_sx", params=params))


def test_port_under_an_unset_ifdef_is_not_expected(tmp_path):
    assert _want(_binder(tmp_path), W=8) == {"clk": 1, "l_d": 8}


def test_port_is_expected_again_when_the_build_or_a_type_sets_the_define(tmp_path):
    full = {"clk": 1, "l_th": 40, "l_d": 4}
    assert _want(_binder(tmp_path, ["SX_LONG"])) == full
    assert _want(_binder(tmp_path, ["SX_LONG=1"])) == full
    assert _want(_binder(tmp_path, [], ["SX_LONG"])) == full


def test_ifndef_port_goes_only_when_every_define_set_drops_it(tmp_path):
    assert "l_d" not in _want(_binder(tmp_path, ["SX_NO_D"]))
    assert "l_d" in _want(_binder(tmp_path, [], ["SX_NO_D"]))      # only one type sets it: still expected


def test_unparseable_preprocessed_header_removes_nothing(tmp_path, monkeypatch):
    import hard_core_param_all as HP
    monkeypatch.setattr(HP, "preprocess", lambda text, defs: "")
    assert "l_th" in _want(_binder(tmp_path))


def test_port_of_a_single_type_is_expected_when_another_type_drops_it(tmp_path):
    src = SRC.replace("`ifdef SX_LONG\n", "`ifdef SX_LONG\n`ifndef SX_NO_D\n", 1).replace("l_th,\n`endif", "l_th,\n`endif\n`endif", 1)
    b = _binder(tmp_path, [], ["SX_LONG"], src)
    b.types["u"] = {"verilog_defines": ["SX_NO_D"]}       # neither no define nor both together show l_th; type t alone does
    assert "l_th" in _want(b)
    b = _binder(tmp_path, [], ["SX_LONG", "SX_NO_D"], src)
    assert "l_th" not in _want(b)

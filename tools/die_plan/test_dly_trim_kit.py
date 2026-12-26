"""dly_trim_kit.py in the real generator (tiny plan, a bound source with one half-read delay line): off = the kit without the option;
on by the plan or by OT_DLY_TRIM_TYPES = the line holds its read bits only; the bound file stays; wrong settings stop."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dly_trim_kit as K  # noqa: E402
import gen_phys as GP  # noqa: E402
import kit_dly_trim as T  # noqa: E402
import schema as S  # noqa: E402

DLY = """module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
endmodule
"""
LINE = "ot_dp_dly #(.W(16), .D(12)) u_d12_x (.clk(clk), .d(d12_i), .q(d12_x));"


def plan(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    m = raw["partition_types"]["mid"]["module"]
    p = "clk,rst_n,input [7:0] cfg_i,output"
    f = tmp_path / f"{m}_bound.sv"
    f.write_text(f"module {m}_bound(input {p} reg [7:0] cfg_o);\nwire [15:0] d12_i = {{cfg_i, ~cfg_i}};\nwire [15:0] d12_x;\n{LINE}\n"
                 "always @(posedge clk) cfg_o <= d12_x[15:8];\nendmodule\n" + DLY)
    w = tmp_path / f"{m}.sv"
    w.write_text(f"module {m}(input {p} [7:0] cfg_o);\n{m}_bound u_bound(.clk(clk),.rst_n(rst_n),.cfg_i(cfg_i),.cfg_o(cfg_o));\nendmodule\n")
    fl = tmp_path / "bound.f"
    fl.write_text(f"{w}\n{f}\n")
    return raw, f, fl


def kit(raw, fl, out):
    GP.write_phys(raw, out, types=["mid"], kit_rtl={"mid": str(fl)}, trial=True, skip_ir=True, rc_cal=False)
    return {str(p.relative_to(out / "mid")): p.read_bytes().replace(str(out).encode(), b"<OUT>") for p in (out / "mid").rglob("*") if p.is_file()}


def test_kit_off_and_on(tmp_path, monkeypatch, low_stack_optin):
    raw, f, fl = plan(tmp_path)
    src = f.read_text()
    monkeypatch.delenv(K.ENV, raising=False)
    off = kit(raw, fl, tmp_path / "off")
    assert "dly_trim.json" not in off and off[f"rtl/{f.name}"].decode() == src
    monkeypatch.setenv(K.ENV, "mid")
    on = kit(raw, fl, tmp_path / "env")
    new = on[f"rtl/{f.name}"].decode()
    assert ".W(8)" in new and LINE not in new and f.read_text() == src
    r = json.loads(on["dly_trim.json"])["files"][f.name]
    assert (r["lines"], r["stage_bits_before"], r["stage_bits_after"]) == (1, 192, 96)
    changed = {k for k in set(on) | set(off) if on.get(k) != off.get(k)}
    assert {"dly_trim.json", f"rtl/{f.name}"} <= changed
    assert not [k for k in changed if k.endswith((".sdc", ".tcl"))], changed
    monkeypatch.delenv(K.ENV)
    raw["partition_types"]["mid"]["dly_trim"] = True
    assert kit(raw, fl, tmp_path / "row")[f"rtl/{f.name}"].decode() == new


def test_off_returns_the_given_list(tmp_path):
    _raw, f, _fl = plan(tmp_path)
    assert K.plan_kit([str(f)], None, tmp_path / "s") == ([str(f)], {})
    assert not (tmp_path / "s").exists()


def test_env_names_must_be_types():
    assert K.cfg_of({}, "b", ("a", "b"), {K.ENV: "a"}) is None
    assert K.cfg_of({}, "a", ("a", "b"), {K.ENV: "a, b"}) == T.DEFAULTS
    with pytest.raises(T.TrimError, match="no such type"):
        K.cfg_of({}, "a", ("a", "b"), {K.ENV: "aa"})
    for v in (1, True, "4"):
        with pytest.raises(T.TrimError, match="min_d"):
            K.cfg_of({"dly_trim": {"min_d": v}}, "a", ("a",), {})


def test_reader_in_another_source_keeps_the_line(tmp_path):
    _raw, f, _fl = plan(tmp_path)
    g = tmp_path / "probe.sv"
    g.write_text("module probe; initial $display(top.d12_x); endmodule\n")
    files, p = K.plan_kit([f, g], T.DEFAULTS, tmp_path / "s")
    assert files == [f, g] and p[f.name][0] == p[f.name][1] and p[f.name][2]["lines"] == 0


def test_staged_text_must_be_the_planned_one(tmp_path):
    _raw, f, _fl = plan(tmp_path)
    _files, p = K.plan_kit([f], T.DEFAULTS, tmp_path / "s")
    st = tmp_path / "rtl"
    st.mkdir()
    (st / f.name).write_text(f.read_text() + "\n")
    with pytest.raises(T.TrimError, match="differs from the planned source"):
        K.apply_kit(st, p)


@pytest.mark.parametrize("v,bad", [(True, 0), (False, 0), ({"min_d": 9}, 0), ({"min_d": 1}, 1), ({"min_d": True}, 1), ({"x": 3}, 1), ("yes", 1)])
def test_schema(v, bad):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    n = len(S.validate(raw))
    raw["partition_types"]["mid"]["dly_trim"] = v
    assert (len(S.validate(raw)) > n) == bool(bad)

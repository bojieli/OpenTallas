"""dly_trim_kit.py in the real generator (tiny plan, a bound source with one half-read delay line): off = the kit without the option;
on by the plan or by OT_DLY_TRIM_TYPES = the line holds its read bits only; the bound file stays; wrong settings stop."""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dly_trim_kit as K  # noqa: E402
import gen_phys as GP  # noqa: E402
import kit_istations as KI  # noqa: E402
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


def test_places_follow_their_bit(tmp_path, monkeypatch, low_stack_optin):
    """the row names the bound source's bits: bit 12 of the line (kept bits 8..15) is bit 4 in the kit; a place nobody can use stops"""
    raw, f, fl = plan(tmp_path)
    monkeypatch.delenv(K.ENV, raising=False)
    t = raw["partition_types"]["mid"]
    t["relay_sites"] = {"u_d12_x.r[3][12]": [40.0, 40.5]}
    off = kit(raw, fl, tmp_path / "off")["istations.tcl"].decode()
    assert "u_d12_x.r[3][12]" in off and K.TAG not in off
    t["dly_trim"] = True
    on = kit(raw, fl, tmp_path / "on")["istations.tcl"].decode()
    assert "u_d12_x.r[3][4]" in on and "u_d12_x.r[3][12]" not in on and on.count(K.TAG) == 1
    t["relay_sites"] = {"u_d12_x.r[3][3]": [40.0, 40.5]}
    with pytest.raises(T.TrimError, match="has no reader"):
        kit(raw, fl, tmp_path / "no")
    # an istations.tcl of the kit-rtl step made with the other setting
    ist = f.parent / "istations.tcl"
    for body, sw in ((off, True), (on, False)):
        ist.write_text(body)
        t["dly_trim"] = sw
        t["relay_sites"] = {"u_d12_x.r[3][12]": [40.0, 40.5]}
        with pytest.raises(T.TrimError, match="other delay lines"):
            kit(raw, fl, tmp_path / f"mix{sw}")
    monkeypatch.setattr(KI, "DLY_TRIM", ())


LINES = [dict(inst="u_d18_x_b", bits=[257], n=1), dict(inst="u_d201_v", bits=list(range(128, 256)), n=128)]


@pytest.mark.parametrize("old,new", [
    ("u_d18_x_b_sg2.r[5][257]", "u_d18_x_b_sg2.r[5][0]"),             # kv3_pv_v1n: the one read bit of 258
    ("u_bound.u_fl_d18_x_b_sg1.q[257]", "u_bound.u_fl_d18_x_b_sg1.q"),
    ("u_d201_v_ramld_sg0.r[7][128]", "u_d201_v_ramld_sg0.r[7][0]"),
    ("u_bound/u_d201_v_sg11.r[0][200]", "u_bound/u_d201_v_sg11.r[0][72]"),
    ("u_d201_v2_sg1.r[0][200]", "u_d201_v2_sg1.r[0][200]"),           # another line
    ("u_pd201_v_sg1.r[0][200]", "u_pd201_v_sg1.r[0][200]")])
def test_rename(old, new):
    out, ren = K.rename_keys({old: [1.0, 2.0]}, LINES)
    assert out == {new: [1.0, 2.0]} and bool(ren) == (old != new)


def test_rename_stops():
    for k, why in (("u_d201_v_sg1.r[0][5]", "no register"), ("u_d18_x_b.r[0][0]", "no register"), ("u_d201_v_sg1.r[5]", "cannot be translated"),
                   ("u_d201_v_sg1.g_seg[0].r[0][200]", "cannot be translated")):
        with pytest.raises(T.TrimError, match=why):
            K.rename_keys({k: [1.0, 2.0]}, LINES)
    assert K.rename_keys({"u_d201_v_sg1": [1.0, 2.0]}, LINES) == ({"u_d201_v_sg1": [1.0, 2.0]}, {})      # the whole instance: no bit


def test_the_station_step_sees_the_same_lines(tmp_path):
    raw, f, _fl = plan(tmp_path)
    assert K.lines_of(raw, "mid", f.read_text()) == []
    raw["partition_types"]["mid"]["dly_trim"] = True
    _files, p = K.plan_kit([f], K.cfg_of(raw["partition_types"]["mid"], "mid"), tmp_path / "s")
    assert K.lines_of(raw, "mid", f.read_text()) == K.trimmed(p) and K.trimmed(p)[0]["bits"] == list(range(8, 16))


def test_latch_rows_follow_their_bit():
    row = dict(outline_um=[9, 9], dly_latch_sites=[dict(latch="u_bound.u_fl_d201_v_sg1.q[200]$_DLATCH_N_", launch="u_bound.u_d201_v_sg0.r[7][200]$_DFF_P_",
                                                        capture="u_bound.u_d9_other_sg1.r[0][200]$_DFF_P_", origin_um=[1.0, 2.0])])
    new = K.latch_row(row, LINES)
    e = new["dly_latch_sites"][0]
    assert (e["latch"], e["launch"]) == ("u_bound.u_fl_d201_v_sg1.q[72]$_DLATCH_N_", "u_bound.u_d201_v_sg0.r[7][72]$_DFF_P_")
    assert e["capture"] == row["dly_latch_sites"][0]["capture"] and e["origin_um"] == [1.0, 2.0]
    assert K.latch_row(row, []) is row and "[200]" in row["dly_latch_sites"][0]["latch"]


def test_option_with_a_ring_memory(tmp_path, monkeypatch, low_stack_optin):
    """kv3_pv_v1n's case: the ring is planned on the narrowed line, so the memory holds the 32 read bits of 64 and no unread one"""
    raw, f, fl = plan(tmp_path)
    monkeypatch.delenv(K.ENV, raising=False)
    f.write_text(f.read_text().replace("wire [15:0] d12_i = {cfg_i, ~cfg_i};", "wire [63:0] d60_i = {8{cfg_i}};\nwire [63:0] d60_x;\nwire [15:0] d12_i = {cfg_i, ~cfg_i};")
                 .replace(LINE, LINE + "\not_dp_dly #(.W(64), .D(60)) u_d60_x (.clk(clk), .d(d60_i), .q(d60_x));")
                 .replace("cfg_o <= d12_x[15:8];", "cfg_o <= d12_x[15:8] ^ d60_x[63:56] ^ d60_x[55:48] ^ d60_x[47:40] ^ d60_x[39:32];"))
    t = raw["partition_types"]["mid"]
    t["pad_ram"] = {"min_flops": 1024, "wide_min_d": 32}

    def ring(out):
        k = kit(raw, fl, tmp_path / out)
        w = re.findall(r"ot_dp_dly_ram #\(\.W\((\d+)\)", k[f"rtl/{f.name}"].decode())
        return k, w
    k, w = ring("off")
    assert w == ["64"] and "dly_trim.json" not in k
    t["dly_trim"] = True
    k, w = ring("on")
    assert w == ["32"], w
    assert {x["inst"]: x["n"] for x in json.loads(k["dly_trim.json"])["files"][f.name]["trimmed"]} == {"u_d12_x": 8, "u_d60_x": 32}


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

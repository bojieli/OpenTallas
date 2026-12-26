"""leaf_output_via: a leaf's output bit through another leaf, unit level and through a whole bind of examples/bind_tiny"""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leaf_output_via as L  # noqa: E402

EX = HERE / "examples" / "bind_tiny"
ROW = {"leaf": "phy", "pin": "up", "via": "gb", "in": "phy_up", "out": "phy_up_core"}
PHY, GB = [("clk", "ck"), ("up", "w_phy_up")], [("ck", "clk")]


def link(rows, leaves):
    err = []
    k = L.Links({L.KEY: rows}, "t", err.append)
    out = {n: k.apply(n, c) for n, c in leaves}
    return out, k.finish(), err


def test_link():
    for order in (("phy", "gb"), ("gb", "phy")):
        out, decl, err = link([ROW], [(n, dict(phy=PHY, gb=GB, other=PHY)[n]) for n in order + ("other",)])
        assert err == [] and out["phy"] == [("clk", "ck"), ("up", "w_lov0_raw")] and out["other"] == PHY
        assert out["gb"] == GB + [("phy_up", "w_lov0_raw"), ("phy_up_core", "w_lov0_out")]
        assert decl[0].strip() == "wire w_lov0_raw, w_lov0_out;" and decl[1].strip().startswith("assign w_phy_up = w_lov0_out;")


@pytest.mark.parametrize("rows,leaves,text", [
    ([ROW], [("phy", PHY)], "met ['leaf']"), ([ROW], [("gb", GB)], "met ['via']"), ([ROW], [], "no leaf"),
    ([ROW], [("phy", PHY), ("phy", PHY), ("gb", GB)], "met"), ([dict(ROW, pin="nope")], [("phy", PHY), ("gb", GB)], "nothing"),
    ([ROW], [("phy", [("up", "{w_a, w_b}")]), ("gb", GB)], "not to one wire"), ([dict(ROW, out="ck")], [("phy", PHY), ("gb", GB)], "already a port"),
    ([ROW, ROW], [("phy", PHY), ("gb", GB)], "named twice"), ([dict(ROW, extra=1)], [], "needs exactly"), ([dict(leaf="phy")], [], "needs exactly")])
def test_every_mismatch_is_an_error(rows, leaves, text):
    assert any(text in e for e in link(rows, leaves)[2])


def test_verify_wants_exactly_the_detour():
    plan = dict(partition_types=dict(ta={L.KEY: [ROW]}, ts={}), partitions=[dict(name="A0", type="ta"), dict(name="S", type="ts")])
    m = L.verify_maps(plan, [("A0", "p0.phy"), ("A0", "p0.xphy"), ("S", "p1.phy"), ("A0", "p0.gb")])
    assert m == ({"p0.phy.up[0]": "p0.gb.phy_up_core[0]"}, {"p0.gb.phy_up[0]": "p0.phy.up[0]"})
    assert L.wanted(m, "p9.q.up[0]", ["pin", "p0.phy.up[0]", 3, False]) == ["pin", "p0.gb.phy_up_core[0]", 3, False]
    assert L.wanted(m, "p0.gb.phy_up[0]", None) == ["pin", "p0.phy.up[0]", 0, False]
    for k, w in (("p9.q.up[0]", ["pin", "p1.phy.up[0]", 3, False]), ("a", None), ("a", ["rst", "low"])):
        assert L.wanted(m, k, w) == w
    assert L.verify_maps({}, [("A0", "p0.phy")]) == ({}, {})


def test_open_input_check_skips_only_the_named_pin():
    t = {L.KEY: [ROW]}
    assert L.drives(t, "p0.gb", "phy_up") and L.drives(t, "gb", "phy_up")
    assert not any(L.drives(t, a, b) for a, b in (("p0.gb", "id"), ("p0.xgb", "phy_up"), ("p0.gb.u", "phy_up"))) and not L.drives({}, "gb", "phy_up")


def tiny(d0, rows, port=True, define=True, extra="", last=""):
    import bind
    d = d0 / "ex"
    shutil.copytree(EX, d)
    v = (d / "die.v").read_text()
    a, b = "  tfor2 for0 (.a0(f0), .a1(f1), .y(fo));\n", ".flt(fo)"
    assert v.count(a) == v.count(b) == 1
    (d / "die.v").write_text(v.replace(a, "").replace(b, ".flt(f0)"))          # lf_b.flt of p0 is read by one leaf of another partition
    s = (d / "leaves.sv").read_text()
    a = "input wire [7:0] i, output reg [7:0] o);\n"
    assert s.count(a) == 1
    if port:                                                                      # the RTL has the pair, the as-built netlist does not know it
        s = s.replace(a, a[:-3] + "\n`ifdef F_VIA\n" + extra + ", input wire f_in, output wire f_out" + last + "\n`endif\n);\n`ifdef F_VIA\n    assign f_out = f_in;\n`endif\n")
    (d / "leaves.sv").write_text(s)
    p = json.loads((d / "die_plan.json").read_text())
    if define:
        p["asbuilt"]["defines"] = p["asbuilt"].get("defines", []) + ["F_VIA"]
    if rows is not None:
        p["partition_types"]["ta"][L.KEY] = rows
    (d / "die_plan.json").write_text(json.dumps(p))
    try:
        rc = bind.main(["all", str(d / "die_plan.json"), "--out", str(d0 / "out"), "--mem", "4"])
    except SystemExit as e:
        rc = e.code
    return rc, "\n".join(f.read_text() for f in sorted((d0 / "out" / "rtl").glob("*.sv")) if "leaves" not in f.name)


@pytest.mark.skipif(not (os.environ.get("OT_BIND_YOSYS") or shutil.which("docker")), reason="no Yosys")
def test_whole_bind(tmp_path, monkeypatch):
    row = {"leaf": "u_b", "pin": "flt", "via": "u_a", "in": "f_in", "out": "f_out"}
    r = {}
    for n, (rows, port, define) in dict(plain=(None, False, False), off=(None, True, False), linked=([row], True, True), unused=(None, True, True),
                                        nowhere=([dict(row, via="u_nope")], True, True), noport=([row], False, True), nodefine=([row], True, False)).items():
        (tmp_path / n).mkdir()
        r[n] = tiny(tmp_path / n, rows, port, define)
    assert [n for n in r if not r[n][0]] == ["plain", "off", "linked"]        # an extra input nobody drives still stops the bind
    (tmp_path / "second").mkdir()
    assert tiny(tmp_path / "second", [row], extra=", input wire f_x")[0]        # the row excuses only its own pin: a second open input of the same leaf stops the bind
    (tmp_path / "last").mkdir()
    assert tiny(tmp_path / "last", [row], last=", input wire f_x")[0]          # 12-26: the same open input directly before the `endif line (die_port_bind dropped it there)
    assert r["plain"][1].replace("/plain/", "/off/") == r["off"][1]
    assert "w_lov" not in r["plain"][1] and all(x in r["linked"][1] for x in (".flt(w_lov0_raw)", ".f_in(w_lov0_raw)", ".f_out(w_lov0_out)"))
    monkeypatch.setattr(L.Links, "finish", lambda s: [f"    wire {x['raw']}, {x['cooked']}; assign {x['net']} = {x['raw']};" for x in s.rows])
    (tmp_path / "wrong").mkdir()
    assert tiny(tmp_path / "wrong", [row])[0]                                   # readers still on the old pin: bind_verify stops

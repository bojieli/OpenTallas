"""leaf_input_copies: kept copies of an in-boundary register bit, unit level and through a whole bind of examples/bind_tiny"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leaf_input_copies as L  # noqa: E402

EX = HERE / "examples" / "bind_tiny"
ROW = {"leaf": "sh", "pin": "slot[1]", "in": "sel", "copies": 3}
BIN = "    ot_dp_st #(.W(9)) u_bin_b (.clk(clk), .rst_n(rst_n_t1), .d(b[8:0]), .ea(b[9]), .q(b_q), .eq(b_eq));"


def copies(rows, slot=("a_q[2]", "b_q[7]"), leaves=("x", "sh"), body=(BIN,), conns=(("clk", "clk"),)):
    err, body, decl = [], list(body), []
    k = L.Copies({L.KEY: rows}, "t", err.append)
    out = {n: k.apply(n, lambda pn: list(slot) if pn == "slot" else [], list(conns), body, decl) for n in leaves}
    k.finish()
    return out, body, decl, err


def test_copies():
    out, body, decl, err = copies([ROW])
    assert err == [] and out == dict(x=[("clk", "clk")], sh=[("clk", "clk"), ("sel", "w_lic0")])
    assert decl == ["    wire [2:0] w_lic0;"] and body[0] == BIN and len(body) == 4
    for k, x in enumerate(body[1:]):
        assert x.startswith(f'    (* keep = "true" *) ot_dp_dly_keep #(.W(1), .D(1)) u_lic0_{k} (.clk(clk), .d(b[7]), .q(w_lic0[{k}]));')


@pytest.mark.parametrize("kw,text", [
    (dict(rows=[ROW], leaves=("x",)), "met 0 times"), (dict(rows=[ROW], leaves=("sh", "sh")), "met 2 times"),
    (dict(rows=[ROW], slot=("a_q[2]", "w_y[7]")), "not one bit"), (dict(rows=[ROW], slot=("a_q[2]", "b_q[7] & x")), "not one bit"),
    (dict(rows=[ROW], slot=("a_q[2]",)), "reads nothing"), (dict(rows=[ROW], body=()), "not one bit"),
    (dict(rows=[ROW], body=(BIN.replace(".q(b_q)", ".q(b_b)"),)), "not one bit"),              # a lane pad follows: q is not the pin's register
    (dict(rows=[ROW], body=(BIN.replace(".d(b[8:0])", ".d(hold_b)"),)), "not one bit"),
    (dict(rows=[ROW], conns=(("sel", "z"),)), "already a port"), (dict(rows=[ROW, ROW]), "named twice"),
    (dict(rows=[dict(ROW, copies=1)]), "needs exactly"), (dict(rows=[dict(ROW, copies=True)]), "needs exactly"), (dict(rows=[dict(ROW, pin="slot")]), "needs exactly"),
    (dict(rows=[dict(ROW, extra=1)]), "needs exactly")])
def test_every_mismatch_is_an_error(kw, text):
    assert any(text in e for e in copies(**kw)[3])


def test_maps():
    plan = dict(partition_types=dict(ta={L.KEY: [ROW]}, ts={}), partitions=[dict(name="A0", type="ta"), dict(name="S", type="ts")])
    assert L.verify_map(plan, [("A0", "p0.sh"), ("A0", "p0.xsh"), ("S", "p1.sh")]) == {f"p0.sh.sel[{k}]": "p0.sh.slot[1]" for k in range(3)}
    assert L.verify_map({}, [("A0", "p0.sh")]) == {}
    t = {L.KEY: [ROW]}
    assert L.drives(t, "p0.sh", "sel") and L.drives(t, "sh", "sel") and not any(L.drives(t, a, b) for a, b in (("p0.sh", "slot"), ("p0.xsh", "sel"))) and not L.drives({}, "sh", "sel")


def tiny(d0, rows, port=True, define=True):
    import bind
    d = d0 / "ex"
    shutil.copytree(EX, d)
    s = (d / "leaves.sv").read_text()
    a = "module lf_a #(parameter integer ID = 0) (input wire clk, input wire rst_n, input wire [7:0] i, output reg [7:0] o);\n"
    assert s.count(a) == 1
    if port:
        s = s.replace(a, a[:-3] + "\n`ifdef F_SEL\n, input wire [2:0] f_sel, output wire f_bad\n`endif\n);\n`ifdef F_SEL\n    assign f_bad = f_sel != {3{i[3]}};\n`endif\n")
    (d / "leaves.sv").write_text(s)
    p = json.loads((d / "die_plan.json").read_text())
    if define:
        p["asbuilt"]["defines"] = p["asbuilt"].get("defines", []) + ["F_SEL"]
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
    row = {"leaf": "u_a", "pin": "i[3]", "in": "f_sel", "copies": 3}
    r = {}
    for n, (rows, port, define) in dict(plain=(None, False, False), off=(None, True, False), copied=([row], True, True), unused=(None, True, True),
                                        nowhere=([dict(row, leaf="u_nope")], True, True), noport=([row], False, True), few=([dict(row, copies=2)], True, True)).items():
        (tmp_path / n).mkdir()
        r[n] = tiny(tmp_path / n, rows, port, define)
    assert [n for n in r if not r[n][0]] == ["plain", "off", "copied"]
    assert r["plain"][1].replace("/plain/", "/off/") == r["off"][1] and "u_lic" not in r["plain"][1]
    m = re.findall(r"u_lic0_(\d) \(\.clk\(clk\), \.d\((\w+)\[(\d+)\]\)", r["copied"][1])
    assert m and {x[0] for x in m} == set("012") and len({x[1:] for x in m}) == 1 and ".f_sel(w_lic0)" in r["copied"][1]
    old = L.Copies.apply
    monkeypatch.setattr(L.Copies, "apply", lambda s, leaf, bits, conns, body, decl: [body.__setitem__(slice(None), [re.sub(r"(u_lic0_1 .*\.d\(\w+\[)\d+", r"\g<1>2", x) for x in body]), c][1]
                        if (c := old(s, leaf, bits, conns, body, decl)) else c)
    (tmp_path / "wrong").mkdir()
    assert tiny(tmp_path / "wrong", [row])[0]                                   # one copy on another bit: bind_verify stops

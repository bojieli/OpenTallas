"""leaf_reset_from: a hard core's reset pin from another leaf's reset output, unit level and through a whole bind of examples/bind_tiny"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leaf_reset_from as L  # noqa: E402

EX = HERE / "examples" / "bind_tiny"
ROW = dict(load="phy", pin="rst_n", source="gb", port="phy_rst_n")
PHY, GB = [("clk", "ck"), ("rst_n", "rst_n")], [("ck", "clk"), ("rst_n", "rst_n")]


def link(rows, leaves):
    err = []
    k = L.Links({L.KEY: rows}, "t", err.append)
    out = {n: k.apply(n, c) for n, c in leaves}
    return out, k.finish(), err


def test_link():
    for order in (("phy", "gb"), ("gb", "phy")):
        out, decl, err = link([ROW], [(n, dict(phy=PHY, gb=GB, other=PHY)[n]) for n in order + ("other",)])
        assert err == [] and out["phy"] == [("clk", "ck"), ("rst_n", "w_lrf0_phy_rst_n")]
        assert out["gb"] == GB + [("phy_rst_n", "w_lrf0_phy_rst_n")] and out["other"] == PHY and len(decl) == 1


@pytest.mark.parametrize("rows,leaves,text", [
    ([ROW], [("phy", PHY)], "met ['load']"), ([ROW], [("gb", GB)], "met ['source']"), ([ROW], [], "no leaf"),
    ([ROW], [("phy", PHY), ("phy", PHY), ("gb", GB)], "met"), ([dict(ROW, pin="clk")], [("phy", PHY), ("gb", GB)], "not to the partition reset"),
    ([dict(ROW, pin="nope")], [("phy", PHY), ("gb", GB)], "nothing"), ([dict(ROW, port="rst_n")], [("phy", PHY), ("gb", GB)], "already a port"),
    ([ROW, ROW], [("phy", PHY), ("gb", GB)], "named twice"), ([dict(ROW, extra=1)], [], "needs exactly"), ([dict(load="phy")], [], "needs exactly")])
def test_every_mismatch_is_an_error(rows, leaves, text):
    assert any(text in e for e in link(rows, leaves)[2])


def test_verify_wants_exactly_the_named_source():
    row = [dict(load="u_a", pin="rst_n", source="u_b", port="rst_no")]
    rst, src = ["rst", "low"], ["pin", "p0.u_b.rst_no[0]", 0, False]
    assert L.wanted(row, "p0.u_a", "rst_n", rst) == src and L.wanted(row, "u_a", "rst_n", rst)[1] == "u_b.rst_no[0]"
    for path, pin, want in (("p0.xu_a", "rst_n", rst), ("p0.u_a", "clk", ["clk", "core"]), ("p0.u_b", "rst_n", rst), ("p0.u_a", "rst_n", ["start"])):
        assert L.wanted(row, path, pin, want) == want
    assert L.wanted(None, "p0.u_a", "rst_n", rst) == rst
    plan = dict(partition_types=dict(ta={L.KEY: row}, ts={}), partitions=[dict(name="A0", type="ta"), dict(name="S", type="ts")])
    assert L.verify_map(plan) == {"A0": row} and L.verify_map({}) == {}


def tiny(tmp_path, rows, port=True):
    import bind
    d = tmp_path / "ex"
    shutil.copytree(EX, d)
    s = (d / "leaves.sv").read_text()
    a = "input wire [3:0] id, output reg [7:0] o, output reg flt);"
    assert s.count(a) == 1
    if port:                                                    # the RTL has the output, the as-built netlist does not know it
        s = s.replace(a, a[:-2] + ", output wire rst_no);\n    assign rst_no = flt;")
    (d / "leaves.sv").write_text(s)
    p = json.loads((d / "die_plan.json").read_text())
    if rows is not None:
        p["partition_types"]["ta"][L.KEY] = rows
    (d / "die_plan.json").write_text(json.dumps(p))
    rc = bind.main(["all", str(d / "die_plan.json"), "--out", str(tmp_path / "out"), "--mem", "4"])
    return rc, {f.name: f.read_text() for f in (tmp_path / "out").rglob("*.sv")}


@pytest.mark.skipif(not (os.environ.get("OT_BIND_YOSYS") or shutil.which("docker")), reason="no Yosys")
def test_whole_bind(tmp_path):
    (tmp_path / "a").mkdir(), (tmp_path / "b").mkdir()
    rc0, plain = tiny(tmp_path / "a", None)
    rc1, linked = tiny(tmp_path / "b", [dict(load="u_a", pin="rst_n", source="u_b", port="rst_no")])
    assert rc0 == rc1 == 0
    f = [n for n in plain if re.search(r"\blf_a\b.*u_", plain[n]) and "module bt_ta" in plain[n]]
    assert len(f) == 1
    new = [x for x in linked[f[0]].splitlines() if x not in plain[f[0]].splitlines()]
    assert sorted(x.strip().split("  //")[0].rstrip(",") for x in new if "w_lrf0" in x) == [
        ".rst_n(w_lrf0_rst_no)", ".rst_no(w_lrf0_rst_no)", "wire w_lrf0_rst_no;"]
    assert "w_lrf" not in plain[f[0]]
    for n, (rows, port) in enumerate([([dict(load="u_a", pin="rst_n", source="u_nope", port="rst_no")], True),      # meets no leaf
                                         ([dict(load="u_a", pin="rst_n", source="u_b", port="rst_no")], False)]):             # RTL without the port
        (tmp_path / f"c{n}").mkdir()
        try:
            rc = tiny(tmp_path / f"c{n}", rows, port)[0]
        except SystemExit as e:
            rc = e.code
        assert rc, n

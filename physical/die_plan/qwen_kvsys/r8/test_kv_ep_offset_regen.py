import importlib.util
import re
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace as N

import pytest

s = importlib.util.spec_from_file_location("kv_ep_offset_regen", Path(__file__).with_name("kv_ep_offset_regen.py"))
M = importlib.util.module_from_spec(s)
s.loader.exec_module(M)
# the depths of the KV-TYPES-6 strict bind (bind_sinks.json): qi is cumulative from the ctl, zi is one hop
QI = [54, 47, 40, 33, 26, 19, 12, 4]


def ctx(qi=QI, zn=None, stacks=("EN", "ES", "WN", "WS"), attn=1):
    zn = zn or {}
    cells = [N(path=f"native_composite_hub_x_astk_{st}", kind="composite", module="m") for st in stacks]
    cells += [N(path=f"attn{i}", kind="leaf", module=M.ATTN) for i in range(attn)]
    for st in stacks:
        cells += [N(path=f"astk_{st}__u_strip_u_strip_g_ep_{e}__u_ep", kind="leaf", module=M.EP[e == 0]) for e in range(8)]

    def depth(path, port):
        if port == M.ZN_PORT:
            return {0: zn.get(path[-2:], 5), 1: zn.get(path[-2:], 5)}
        e = int(path.split("g_ep_")[1][0])
        return {0: qi[e] if port == "qi" else 5, 1: 0}
    return N(F=N(cells=cells), depth=depth)


def test_bound_kv():
    p, r = M.ep_offset(ctx(zn={"WS": 6}))
    assert r["eo"] == [0, 21, 42, 63, 84, 105, 126, 148]
    assert r["per_stack"]["EN"]["last"] - M.REF == 58 and r["chain"] == 59 and r["zb_add"] == 83
    assert p["attn0"] == {"ZB_ADD": 83}
    for e, want in enumerate(r["eo"]):
        v = p[f"astk_EN__u_strip_u_strip_g_ep_{e}__u_ep"]
        assert (v["EO_E"] * e + v["EO_RL"] * (e + e // 2)) == want


def test_no_ep_sets_nothing():
    assert M.ep_offset(N(F=N(cells=[]), depth=None))[0] == {}


def test_stacks_must_agree():
    c = ctx()
    d0 = c.depth
    c.depth = lambda path, port: {0: d0(path, port)[0] + (port == "qi" and "WN" in path and "ep_3" in path)}
    with pytest.raises(ValueError, match="differ between stacks"):
        M.ep_offset(c)


def test_unencodable_offset():
    with pytest.raises(ValueError, match="no EO_E"):
        M.pair(4, 127)
    assert M.leaf_bits() == 9
    with pytest.raises(ValueError, match="9-bit"):
        M.pair(7, 512)
    with pytest.raises(ValueError, match="8-bit"):
        M.pair(7, 256, 8)


def test_width_comes_from_the_leaves(tmp_path):
    d = tmp_path / "rtl/qwen_sys/kv_plan_leaves_1023"
    d.mkdir(parents=True)
    for m in M.EP:
        (d / f"{m}.sv").write_text((LEAF.parent / f"{m}.sv").read_text().replace("wire [8:0] eo =", "wire [7:0] eo ="))
    assert M.leaf_bits(tmp_path) == 8 and M.pair(6, 176, 8) == (72, 0) and M.pair(6, 176, 9) == (200, 0)     # the numbers of one width are wrong in the other
    (d / f"{M.EP[0]}.sv").write_text(LEAF.read_text())
    with pytest.raises(ValueError, match="width of eo"):
        M.leaf_bits(tmp_path)


LEAF = Path(__file__).resolve().parents[4] / "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"


def rtl_eo(tmp_path, rows):
    """eo of the leaf's own source line, simulated, for [(EO_E, EO_RL, e)]"""
    line = re.findall(r"^\s*(wire \[8:0\] eo = [^;]*;)", LEAF.read_text(), re.M)
    assert len(line) == 1
    top = "".join(f"m #(.EO_E({a}), .EO_RL({r})) u{i}(3'd{e});\n" for i, (a, r, e) in enumerate(rows))
    show = "".join(f'$display("%0d", u{i}.eo);\n' for i in range(len(rows)))
    (tmp_path / "t.sv").write_text(f"module m #(parameter integer EO_E = 9, parameter integer EO_RL = 3)(input wire [2:0] eo_e);\n{line[0]}\nendmodule\n"
                                   f"module t;\n{top}initial begin #1;\n{show}end\nendmodule\n")
    subprocess.run(["iverilog", "-g2012", "-s", "t", "-o", str(tmp_path / "t.vvp"), str(tmp_path / "t.sv")], check=True)
    return [int(x) for x in subprocess.run(["vvp", str(tmp_path / "t.vvp")], check=True, capture_output=True, text=True).stdout.split()]


@pytest.mark.skipif(not shutil.which("iverilog"), reason="no iverilog")
def test_every_pair_gives_its_offset_in_the_leaf(tmp_path):
    want, rows = [], []
    for e in range(1, 8):
        for t in range(512):
            try:
                a, r = M.pair(e, t)
            except ValueError:
                assert e == 4 and t % 2                                   # the only offsets the form cannot give
                continue
            want.append(t)
            rows.append((a, r, e))
    assert rtl_eo(tmp_path, rows) == want
    assert rtl_eo(tmp_path, [(29, 0, 6), (200, 0, 6), (199, 0, 6), (72, 0, 6)]) == [174, 176, 170, 432]      # one off in EO_E is another offset


def lanes(qi, zi, zn):
    c = ctx(zn=zn)
    c.depth = lambda path, port: {0: zn[path[-2:]] if port == M.ZN_PORT else
                                  (qi if port == "qi" else zi)[path[5:7]][int(path.split("g_ep_")[1][0])], 1: 0}
    return c


def test_plan_w6_and_its_cure():
    """landed depths of plan 52a6ea79e406: stops; with ep_2.zo -> ep_3.zi (L62, L230) at 18 instead of 16 the four stacks agree, ZB_ADD unchanged"""
    n, z = [73, 59, 50, 41, 32, 23, 14, 4], [0, 11, 5, 16, 17, 5, 7, 5]
    qi = dict(WS=[77, 68, 59, 46, 32, 23, 14, 4], WN=n, ES=[74, 65, 56, 41, 32, 23, 14, 4], EN=n)
    zi = dict(WS=[0, 16, 5, 14, 12, 5, 7, 5], WN=z, ES=[0, 16, 5, 12, 17, 5, 7, 5], EN=z)
    zn = dict(WS=6, WN=5, ES=5, EN=5)
    with pytest.raises(ValueError, match="differ between stacks"):
        M.ep_offset(lanes(qi, zi, zn))
    z = z[:3] + [18] + z[4:]
    p, r = M.ep_offset(lanes(qi, dict(zi, WN=z, EN=z), zn))
    assert r["eo"] == [0, 34, 57, 93, 128, 151, 176, 200] and r["zb_add"] == 24 + 210 - 99
    assert p["astk_WN__u_strip_u_strip_g_ep_6__u_ep"] == dict(EO_E=200, EO_RL=0)


def test_two_attn_leaves():
    with pytest.raises(ValueError, match="2 instances"):
        M.ep_offset(ctx(attn=2))


def test_mixed_depth_port():
    c = ctx()
    d0 = c.depth
    c.depth = lambda path, port: {0: 7, 1: 8} if port == "qi" else d0(path, port)
    with pytest.raises(ValueError, match="one non-zero depth"):
        M.ep_offset(c)

"""The S81 slice sources carry the options of the as-built tree (the copy the routed units were built from), all off by default.

fixtures/s81_asbuilt_options/asbuilt/ = the files of that tree; t29/ = the files of the T29 release tree (12-25); before/ = the files of main before the options came in (379f2224569b).
Both sides are elaborated with yosys and compared register by register (rtl_cone_eq.py):
  as-built file, as-built options  ==  file of this tree, same options + the switches below
  main before, any options         ==  file of this tree, no new switch
and every switch has a red control: without it the first comparison must be DIFFERENT.
"""
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FX = HERE / "fixtures/s81_asbuilt_options"
YOSYS = os.environ.get("OT_YOSYS") or next((str(p) for p in [Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"] if p.exists()),
                                           shutil.which("yosys"))
needs_yosys = pytest.mark.skipif(not YOSYS, reason="no yosys")
S = "rtl/dsrom_sys/s81_dv/"
P = "physical/die_plan/s81/bind/source_modules/portfix178/"
VP, VN, VE = S + "slice/ot_s81sl_vp.sv", S + "slice/ot_s81sl_vn.sv", S + "eng/ot_s81sl_ve.sv"
SL, PF, W3 = S + "slice/ot_s81sl_slice.sv", P + "ot_s81sl_slice.sv", S + "slice/cap_end/ot_s81sl_slice_w3.sv"
LEP = P + "ot_s81sl_slice_lep.sv"
DL = "rtl/hdc/ot_hdc_delay.sv"          # the delay line of the KV bank: the same file on both sides
KIT = ["SYNTHESIS", "OT_S81SL_VP_SRAMREG", "OT_S81SL_VP_CFX", "OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB", "OT_S81SL_KV_TRANSPORT"]   # leaf kits
WR, CR = "OT_S81SL_VP_WRITEPORT", "OT_S81SL_CRR"
# parameters of ot_s81sl_kv_leaf the as-built slice does not write out, at the defaults that module declares
KV = {"KV_XD": 0, "KV_KST": 0, "KV_XMRG": 0, "KV_YBASE": 0, "KV_XST": 0, "KV_SEAM": 0, "KV_CPQ": 3}


# XTRUNK (x-chain: shared relay trunk + 4 kept last-stage copies) is cycle-identical to the 4 chains but not register-identical,
# so the register-by-register comparisons below read this tree with the old 4 chains put back.  The block is matched whole:
# any other edit of it stays visible.  test_xtrunk_equals_the_four_chains proves the two blocks equal.
XT_NEW = """    // XTRUNK: one shared relay trunk (DX - 1 stages), then one copy of the last stage per 1104-bit xc group.  (* keep *):
    // the 4 copies share their d, and opt_merge would fold them into one flop bank
    wire [1103:0] xw5;
    ot_s81sl_rly #(.W(1104), .D(DX > 0 ? DX - 1 : 0)) u_xt (.clk(clk), .d(xw4), .q(xw5));
    genvar c;
    generate for (c = 0; c < 4; c = c + 1) begin : g_xc
        if (DX > 0) begin : g_f
            (* keep *) reg [1103:0] r;
            always @(posedge clk) r <= xw5;
            assign xc[1104 * c +: 1104] = r;
        end else begin : g_w
            assign xc[1104 * c +: 1104] = xw5;
        end
    end endgenerate
"""
XT_OLD = """    genvar c;
    generate for (c = 0; c < 4; c = c + 1) begin : g_xc
        ot_s81sl_rly #(.W(1104), .D(DX)) u_x (.clk(clk), .d(xw4), .q(xc[1104 * c +: 1104]));
    end endgenerate
"""


def netlist(tmp, tag, tree, files, top, defs=(), par=()):
    src = []
    for i, f in enumerate(files):
        if tree == "new" and f in (SL, W3):
            t = (ROOT / f).read_text()
            assert t.count(XT_NEW) == 1, f
            src.append(tmp / f"{tag}_{i}_{Path(f).name}")
            src[-1].write_text(t.replace(XT_NEW, XT_OLD))
        elif tree == "new" or f == DL:
            src.append(ROOT / f)
        else:
            p = tmp / f"{tag}_{i}_{Path(f).name}"
            z = FX / tree / (f.replace("/", "__") + ".gz")
            p.write_bytes(gzip.decompress(z.read_bytes()))
            src.append(p)
    out = tmp / f"{tag}.json"
    cp = "".join(f"chparam -set {k} {v} {top}\n" for k, v in par)
    ys = tmp / f"{tag}.ys"
    ys.write_text(f"read_verilog -sv -defer {' '.join('-D' + d for d in defs)} {' '.join(map(str, src))}\n{cp}hierarchy -top {top}\nproc\n"
                  "setattr -mod -unset keep_hierarchy *\nsetattr -unset keep_hierarchy c:*\nflatten\nopt_expr\nopt_clean\n"
                  # memories as flops: the port order of a $mem cell follows line numbers of the source
                  f"memory_collect\nmemory_map\nopt_expr\nopt_clean\nwrite_json {out}\n")
    r = subprocess.run([YOSYS, "-q", "-s", str(ys)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-600:]
    return out


def equal(a, b):
    n = [x for k, v in KV.items() for x in ("--neutral", f"ot_s81sl_kv_leaf:{k}={v}")]
    r = subprocess.run([sys.executable, str(HERE / "rtl_cone_eq.py"), str(a), str(b), *n], capture_output=True, text=True)
    assert r.returncode in (0, 1) and r.stdout.split()[0] in ("EQUAL", "DIFFERENT"), r.stderr[-600:]
    print(r.stdout[:400])
    return r.returncode == 0


def qualify_copies(j):
    names = {m for d in json.loads(j.read_text())["modules"].values() for m in d["netnames"]}
    return {m.group(0) for m in (re.search(r"g_tx\S*g_std_qualify\.u_(memory|state|pointer)\b", x) for x in names if "$" not in x) if m}


LEAF = [VP, VN, VE]
XR = [("LF_VP_XR", "5'b11111")]
# (the as-built portfix178 slice module has no LF_VP_XR of its own: its wrappers set VP_XR on the leaves)
ASBUILT = {   # name: files, top, defines of the kits, parameters, switches this tree needs
    "vp_xr1": ([VP], "ot_s81sl_vp", KIT, [("XR", 1), ("CFR", 1)], [WR]),
    "vp_xr0": ([VP], "ot_s81sl_vp", KIT, [("XR", 0), ("CFR", 0)], [WR]),
    "vn": ([VN], "ot_s81sl_vn_sp", KIT, [], [CR]),
    "ve": ([VE], "ot_s81sl_ve_sp", KIT, [], [CR]),
    "leaf_portfix": ([PF] + LEAF, "ot_s81sl_leaf", KIT, [("VP_XR", 1)], [WR, CR]),
    "slice_portfix": ([PF] + LEAF, "ot_s81sl_slice", KIT, [], [WR, CR]),
    "slice_portfix_kv": ([PF] + LEAF, "ot_s81sl_slice", KIT, [("KV_ENABLE", 1)], [WR, CR]),
    "slice_rtl": ([SL] + LEAF, "ot_s81sl_slice", KIT, XR, [WR, CR]),
    "w3": ([W3, PF] + LEAF, "ot_s81sl_slice_w3", KIT, XR, [WR, CR]),
    "iq_w3": ([W3, PF] + LEAF, "ot_s81sl_slice_iq_w3", KIT, XR, [WR, CR]),
    "sukv_w3": ([W3, PF] + LEAF, "ot_s81sl_slice_sukv_raw512_w3", KIT, XR, [WR, CR]),
    "lep_txq3": ([LEP], "ot_s81sl_lep_mu", ["SYNTHESIS", "OT_S81SL_LEP_TXQ3"], [("RX_SRAM", 1)], []),
}
BEFORE = {    # this tree without a new switch = main before.  w3 of main never elaborated with the portfix178 slice (KV_XD missing there).
    "vp": ([VP], "ot_s81sl_vp", KIT[:2], []),
    "vp_plain": ([VP], "ot_s81sl_vp", ["SYNTHESIS"], []),
    "vn": ([VN], "ot_s81sl_vn_sp", KIT[:2], []),
    "ve": ([VE], "ot_s81sl_ve_sp", KIT[:2], []),
    "slice_portfix": ([PF] + LEAF, "ot_s81sl_slice", KIT[:2], []),
    "slice_portfix_kv": ([PF] + LEAF, "ot_s81sl_slice", KIT[:2], [("KV_ENABLE", 1)]),
    "slice_rtl": ([SL] + LEAF, "ot_s81sl_slice", KIT[:2], []),
    "slice_rtl_xrd2": ([SL] + LEAF, "ot_s81sl_slice", KIT[:2], [("LF_VN_XRD", "20'h22222"), ("LF_CS_HI_D", "20'h22222")]),
    "w3": ([W3, SL] + LEAF, "ot_s81sl_slice_w3", KIT[:2], []),
    "iq_w3": ([W3, SL] + LEAF, "ot_s81sl_slice_iq_w3", KIT[:2], []),
    "sukv_w3": ([W3, SL] + LEAF, "ot_s81sl_slice_sukv_raw512_w3", KIT[:2], []),
    "lep": ([LEP], "ot_s81sl_slice_lep", ["SYNTHESIS"], []),
    "lep_mu": ([LEP], "ot_s81sl_lep_mu", ["SYNTHESIS"], [("RX_SRAM", 1)]),
}


@needs_yosys
@pytest.mark.parametrize("n", ASBUILT)
def test_asbuilt_options_give_the_asbuilt_netlist(tmp_path, n):
    f, top, d, par, sw = ASBUILT[n]
    a = netlist(tmp_path, "a", "asbuilt", f, top, d, par)
    assert equal(a, netlist(tmp_path, "b", "new", f, top, d + sw, par))
    for s in sw:            # red control: each switch matters
        if n == "vp_xr1" and s == WR:
            with pytest.raises(AssertionError, match="XR needs WRP"):
                netlist(tmp_path, "r", "new", f, top, d, par)
        elif s == WR and any(k in ("VP_XR", "LF_VP_XR") for k, _ in par):
            continue        # refused the same way
        elif s == CR or n == "vp_xr0":
            assert not equal(a, netlist(tmp_path, "r" + s, "new", f, top, d + [x for x in sw if x != s], par))
    if n == "lep_txq3":     # three kept copies of one function: the registers cannot tell, the copies in the netlist can
        r = netlist(tmp_path, "r", "new", f, top, ["SYNTHESIS"], par)
        q = [qualify_copies(x) for x in (a, tmp_path / "b.json", r)]
        assert q[0] == q[1] and q[0] and len(q[0]) % 3 == 0 and not q[2], [len(x) for x in q]


@needs_yosys
@pytest.mark.parametrize("n", BEFORE)
def test_defaults_give_the_netlist_of_main_before(tmp_path, n):
    f, top, d, par = BEFORE[n]
    assert equal(netlist(tmp_path, "a", "before", f, top, d, par), netlist(tmp_path, "b", "new", f, top, d, par))


# The T29 release: its tree with t29.asbuilt.v3.json == this tree with t29.asbuilt.v3_main.json (= v3 + the write port switch), with the
# parameters of its die netlist: XR = 1 on every leaf, station depths of slice 0.  kv = leaf, bank and pool of the tree together.
AB = ROOT / "physical/die_plan/s81/bind/asbuilt"
V3, V3M = (json.loads((AB / f"t29.asbuilt.{v}.json").read_text()) for v in ("v3", "v3_main"))
KVF = [S + "slice/" + f for f in ("ot_s81sl_kv_leaf.sv", "ot_s81sl_kv_bank.sv", "pool_safe_alternate.sv")]
DIE = [("LF_VP_XR", "5'b11111"), ("LF_CS_HI_D", "20'h21122"), ("LF_CS_HO_D", "20'h21122"), ("LF_CS_H_G", "20'h44444"), ("LF_CS_VNI_D", "20'h01011")]
VPX = [("XR", 1), ("CFR", 1), ("CS_HI_D", 2), ("CS_HO_D", 2)]
T29 = {   # files, top, parameters, result of this tree with v3 alone (or the extra switch that must make a difference)
    "vp": ([VP], "ot_s81sl_vp", VPX, "stops"),
    "vp_hqx": ([VP], "ot_s81sl_vp", VPX + [("HQX", 1)], "stops"),
    "vp_xr0": ([VP], "ot_s81sl_vp", [("XR", 0), ("CFR", 1)], "different"),
    "leaf": ([PF] + LEAF, "ot_s81sl_leaf", [("VP_XR", 1)], "stops"),
    "slice": ([PF] + LEAF, "ot_s81sl_slice", DIE, "stops"),
    "slice_w3": ([W3, PF] + LEAF, "ot_s81sl_slice_w3", DIE, "stops"),
    "kv_bank": ([*KVF[1:2], DL], "ot_s81sl_kv_bank", [], "OT_S81_KV_GAIN_TREE"),   # red control: another form of the bank
    "kv_leaf": ([*KVF, DL], "ot_s81sl_kv_leaf", [], None),
}


def test_v3_main_is_v3_and_the_write_port():
    assert hashlib.sha256((AB / "t29.asbuilt.v3.json").read_bytes()).hexdigest().startswith("5c9fcc34161b")
    assert V3M["defines"] == V3["defines"] + [WR] and WR not in V3["defines"]
    assert {k: v for k, v in V3M.items() if k not in ("defines", "note")} == {k: v for k, v in V3.items() if k not in ("defines", "note")}


@needs_yosys
@pytest.mark.parametrize("n", T29)
def test_v3_main_gives_the_circuit_of_the_t29_tree(tmp_path, n):
    f, top, par, red = T29[n]
    a = netlist(tmp_path, "a", "t29", f, top, ["SYNTHESIS", *V3["defines"]], par)
    assert equal(a, netlist(tmp_path, "b", "new", f, top, ["SYNTHESIS", *V3M["defines"]], par))
    if red == "stops":
        with pytest.raises(AssertionError, match="XR needs WRP"):
            netlist(tmp_path, "r", "new", f, top, ["SYNTHESIS", *V3["defines"]], par)
    elif red == "different":
        assert not equal(a, netlist(tmp_path, "r", "new", f, top, ["SYNTHESIS", *V3["defines"]], par))
    elif red:
        assert not equal(a, netlist(tmp_path, "r", "new", f, top, ["SYNTHESIS", *V3M["defines"], red], par))


WRAPPERS = dict(l.split() for l in (FX / "wrappers_before.sha256").read_text().splitlines())


def without(t, macro):
    """The text a tool reads when macro is not defined; every other conditional stays as it is written."""
    out, st = [], []
    for l in t.splitlines(True):
        w = l.split()[:2]
        if w[:1] in (["`ifdef"], ["`ifndef"]):
            st.append([w[1] == macro, w[0] == "`ifndef"])
            if st[-1][0]:
                continue
        elif w[:1] == ["`else"] and st[-1][0]:
            st[-1][1] = not st[-1][1]
            continue
        elif w[:1] == ["`endif"] and st.pop()[0]:
            continue
        if all(keep for mine, keep in st if mine):
            out.append(l)
    assert not st
    return "".join(out)


def test_wrappers_only_gained_the_forward():
    """The slice wrappers = main before + LF_VP_XR (default 0) handed to the leaves: taking the name out gives the old file.
    Options added later, off by default, are taken out first: OT_S81SL_RBWAIT, OT_S81_COLL_RBL1, HBC_ID_RECORD."""
    assert len(WRAPPERS) == 24
    for f, sha in WRAPPERS.items():
        t = (ROOT / f).read_text()
        assert t.count("parameter [4:0] LF_VP_XR = 5'd0, ") >= 1 and "LF_VP_XR = 5'b" not in t, f
        t = re.sub(r"    wire \[1103:0\] xw5;\n(?=    // ---- )", "", t)      # XTRUNK (landed files)
        t = re.sub(r"    ot_s81sl_rly #\(\.W\(1104\), \.D\(DX > 0 \? DX - 1 : 0\)\) u_xt \(\.clk\(ck_C\), \.d\(xw4\), \.q\(xw5\)\);[^\n]*\n", "", t)
        t = re.sub(r"ot_s81sl_xfo #\(\.W\(1104\), \.D\(DX > 0 \? 1 : 0\)\)( u_x\d \(\.clk\(ck_C\), \.d\()xw5\)", r"ot_s81sl_rly #(.W(1104), .D(DX))\1xw4)", t)
        t = t.replace(XT_NEW, XT_OLD)
        o = without(without(t, "OT_S81SL_RBWAIT"), "OT_S81_COLL_RBL1").replace("#(.CORE_CRED(12)\n        ) u_ln", "#(.CORE_CRED(12)) u_ln")
        o = re.sub(r"    parameter integer HBC_ID_RECORD=0,[^\n]*\n|\.ID_RECORD\(HBC_ID_RECORD\),", "", o)
        o = re.sub(r"parameter \[4:0\] LF_VP_XR = 5'd0, |\.LF_VP_XR\(LF_VP_XR\), |\.VP_XR\(LF_VP_XR\[\w+\]\), ", "", o)
        assert "VP_XR" not in o and hashlib.sha256(o.encode()).hexdigest() == sha, f


def test_neutral_kv_parameters_are_the_defaults_of_the_module():
    t = "".join(p.read_text(errors="replace") for p in (ROOT / "rtl/dsrom_sys").rglob("*.sv") if "module ot_s81sl_kv_leaf" in p.read_text(errors="replace"))
    h = t[t.index("module ot_s81sl_kv_leaf"):][:4000]
    for k, v in KV.items():
        m = re.search(rf"\b{k}\s*=\s*(?:\d+'d)?(\d+)", h)
        assert m and int(m.group(1)) == v, k


@needs_yosys
def test_comparison_sees_small_changes(tmp_path):
    """Red controls of rtl_cone_eq.py itself: another cone, another register, another reset value, another wire to an unread instance."""
    src = """module t(input clk, rst, input [3:0] a, output reg [3:0] q, output z);
        wire w; u_unread u(.x(a[0] & q[1]), .y(w)); assign z = w ^ q[0];
        always @(posedge clk or negedge rst) if (!rst) q <= 4'd0; else q <= a + 4'd1; endmodule\n"""
    out = {}
    for i, (a, b) in enumerate([("", ""), ("a + 4'd1", "a + 4'd2"), ("<= 4'd0", "<= 4'd8"), ("a[0] & q[1]", "a[0] & q[2]"), ("w ^ q[0]", "w ^ q[3]"),
                                ("reg [3:0] q", "reg [3:0] q, output reg e"), ("negedge rst", "posedge rst")]):
        v = tmp_path / f"t{i}.v"
        v.write_text(src.replace(a, b) if a else src)
        assert not a or v.read_text() != src
        out[i] = tmp_path / f"t{i}.json"
        subprocess.run([YOSYS, "-q", "-p", f"read_verilog -sv {v}; hierarchy -top t; proc; flatten; opt_expr; opt_clean; write_json {out[i]}"], check=True)
    assert equal(out[0], out[0])
    assert [equal(out[0], out[i]) for i in range(1, 7)] == [False] * 6


@needs_yosys
def test_xtrunk_equals_the_four_chains(tmp_path):
    """Sequential equivalence of XT_OLD and XT_NEW (narrowed to 16 bits, DX = 6) from any initial state: outputs agree from
    cycle 6 on.  Red control: one copy a stage short must not prove."""
    def blk(n, body):
        body = body.replace("1103", "15").replace("1104", "16")
        return (f"module {n}(input wire clk, input wire [15:0] xw4, output wire [63:0] xc);\n"
                f"    localparam integer DX = 6;\n{body}endmodule\n")
    rly = (ROOT / SL).read_text()
    rly = rly[rly.index("module ot_s81sl_rly"):]
    rly = rly[:rly.index("endmodule") + len("endmodule")] + "\n"
    short = XT_NEW.replace("if (DX > 0) begin : g_f", "if (DX > 0 && c != 3) begin : g_f")
    assert short != XT_NEW
    for tag, new, want in (("ok", XT_NEW, True), ("short", short, False)):
        v = tmp_path / f"{tag}.sv"
        v.write_text(rly + blk("gold", XT_OLD) + blk("gate", new))
        r = subprocess.run([YOSYS, "-q", "-p", f"read_verilog -sv {v}; hierarchy; proc; flatten; "
                            "miter -equiv -flatten -make_assert gold gate m; hierarchy -top m; "
                            "sat -verify -prove-asserts -seq 9 -prove-skip 6 m"], capture_output=True, text=True)
        assert (r.returncode == 0) == want, (tag, r.stderr[-600:])

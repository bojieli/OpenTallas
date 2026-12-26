"""The S81 slice sources carry the options of the as-built tree (the copy the routed units were built from), all off by default.

fixtures/s81_asbuilt_options/asbuilt/ = the files of that tree; before/ = the files of main before the options came in (379f2224569b).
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
KIT = ["SYNTHESIS", "OT_S81SL_VP_SRAMREG", "OT_S81SL_VP_CFX", "OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB", "OT_S81SL_KV_TRANSPORT"]   # leaf kits
WR, CR = "OT_S81SL_VP_WRITEPORT", "OT_S81SL_CRR"
# parameters of ot_s81sl_kv_leaf the as-built slice does not write out, at the defaults that module declares
KV = {"KV_XD": 0, "KV_KST": 0, "KV_XMRG": 0, "KV_YBASE": 0, "KV_XST": 0, "KV_CPQ": 3}


def netlist(tmp, tag, tree, files, top, defs=(), par=()):
    src = []
    for i, f in enumerate(files):
        if tree == "new":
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


WRAPPERS = dict(l.split() for l in (FX / "wrappers_before.tokens.sha256").read_text().splitlines())
_TEXT = re.compile(r'"(?:\\.|[^"\\\n])*"|//[^\n]*|/\*.*?\*/', re.S)
_COND = re.compile(r"`(ifdef|ifndef|elsif)\s+(\w+)|`(else|endif)\b|`(define|undef)\s+(\w+)|`(\w+)")
FORWARD = r"parameter \[4:0\] LF_VP_XR = 5'd0, |\.LF_VP_XR\(LF_VP_XR\), |\.VP_XR\(LF_VP_XR\[\w+\]\), "
# parameters a wrapper gained later: file -> [(declaration, hand-over)].  HBC_ID_RECORD 0 = the netlist without it (yosys, HBC_ENABLE 0 and 1; COORD 12-25)
ADDED = {"physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lepw_mab_hbc_prod_mu_72.sv":
         [("parameter integer HBC_ID_RECORD=0,", ".ID_RECORD(HBC_ID_RECORD),")]}


def tokens(t):
    """The words of a source as elaborated with no define given: comments, layout and the branches not taken are gone."""
    t = _TEXT.sub(lambda m: m[0] if m[0][0] == '"' else " ", t)
    on, out, stack, last = set(), [], [], 0
    for m in _COND.finditer(t):
        live = all(s[0] for s in stack)
        if live:
            out.append(t[last:m.start()])
        last = m.end()
        if m[1] in ("ifdef", "ifndef"):
            v = (m[2] in on) == (m[1] == "ifdef")
            stack.append([v, v])
        elif m[1]:
            v = not stack[-1][1] and m[2] in on
            stack[-1] = [v, stack[-1][1] or v]
        elif m[3] == "else":
            stack[-1] = [not stack[-1][1], True]
        elif m[3]:
            stack.pop()
        elif live:
            out.append(m[0])
            if m[4]:
                (on.add if m[4] == "define" else on.discard)(m[5])
    assert not stack, "`ifdef without `endif"
    return re.findall(r'"(?:\\.|[^"\\\n])*"|\w+|[^\w\s]', "".join(out + [t[last:]]))


def wrapper_sha(f, t):
    """sha256 of the wrapper's words without the names it is known to have gained"""
    o = re.sub(FORWARD, "", t)
    for decl, hand in ADDED.get(f, []):
        assert o.count(decl) == 1 and o.count(hand) == 1, (f, decl)
        o = o.replace(decl, "").replace(hand, "")
    return hashlib.sha256("\n".join(tokens(o)).encode()).hexdigest()


def test_wrappers_only_gained_the_forward():
    """The slice wrappers = main before + LF_VP_XR (default 0) handed to the leaves + ADDED, with no define given.  A change behind an `ifdef that is
    off by default does not count; any other change does."""
    assert len(WRAPPERS) == 24 and set(ADDED) <= set(WRAPPERS)
    for f, sha in WRAPPERS.items():
        t = (ROOT / f).read_text()
        assert t.count("parameter [4:0] LF_VP_XR = 5'd0, ") >= 1 and "LF_VP_XR = 5'b" not in t, f
        assert "VP_XR" not in re.sub(FORWARD, "", t) and wrapper_sha(f, t) == sha, f
    assert re.search(r"parameter integer ID_RECORD=0\b", (ROOT / next(iter(ADDED))).with_name("dsdv_hostb_stage_hbc.sv").read_text())


@pytest.mark.parametrize("f", sorted(WRAPPERS))
def test_a_planted_change_of_a_wrapper_is_seen(f):
    t, sha = (ROOT / f).read_text(), WRAPPERS[f]
    end = t.rindex("endmodule")
    behind = lambda s: t[:end] + s + t[end:]
    assert wrapper_sha(f, behind("// note\n  /* more */\n`ifdef OT_NEW_SWITCH\n wire planted;\n`endif\n")) == sha
    for s in ("wire planted;\n", "`ifndef OT_NEW_SWITCH\n wire planted;\n`endif\n", "`ifdef OT_NEW_SWITCH\n`else\n wire planted;\n`endif\n",
              "`define OT_NEW_SWITCH\n", "`define OT_NEW_SWITCH\n`ifdef OT_NEW_SWITCH\n wire planted;\n`endif\n"):
        assert wrapper_sha(f, behind(s)) != sha, s
    assert wrapper_sha(f, t.replace("parameter [4:0] LF_VP_XR = 5'd0, ", "parameter [4:0] LF_VP_XR = 5'd0, parameter integer OTHER = 0, ", 1)) != sha


def test_the_words_follow_define_and_undef():
    src = "`define A\n`ifdef A\n x\n`elsif B\n y\n`else\n z\n`endif\n`undef A\n`ifdef A\n v\n`else\n \"// w\" // c\n`endif\n"
    assert [w for w in tokens(src) if w not in ("`", "define", "undef", "A")] == ["x", '"// w"']


def test_the_added_parameter_counts_only_in_its_file_and_with_default_0():
    f, ((decl, hand),) = next(iter(ADDED.items()))
    t = (ROOT / f).read_text()
    with pytest.raises(AssertionError):
        wrapper_sha(f, t.replace(decl, decl.replace("=0", "=1")))
    with pytest.raises(AssertionError):
        wrapper_sha(f, t.replace(hand, ".ID_RECORD(1),"))
    g = next(x for x in WRAPPERS if x.endswith("mu72/ot_s81sl_slice_lepw_mab_hbc_prod_mu_72.sv") and x != f)
    u = (ROOT / g).read_text()
    assert "HBC_ID_RECORD" not in u
    assert wrapper_sha(g, u.replace("parameter integer HBC_ENABLE=0,", "parameter integer HBC_ENABLE=0, " + decl)) != WRAPPERS[g]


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

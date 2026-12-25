"""FLOP-ATTR-1: lec.py compares the flop attributes the cycle model forgets, per matched register: clock edge,
asynchronous against synchronous reset (and single-valued clear against set), and counts the cells the flow inserts on
purpose (lockup / hold latches, clock gates) as a NAMED class that is allowed only up to the count the kit declares
(kit/lec_inserted_cells.json).  Before it SIGN-QC-SLW: one DFFHQN swapped for DFFLQN was EQUIVALENT.
    python3 -m pytest -q tools/die_plan/test_lec_flop_attrs.py
Unit tests need nothing; the integration tests need docker + the ORFS image."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lec  # noqa: E402


def _have_image():
    if not shutil.which("docker"):
        return False
    return subprocess.run(["docker", "image", "inspect", lec.IMAGE], capture_output=True).returncode == 0


needs_image = pytest.mark.skipif(not _have_image(), reason="needs docker + the ORFS image")

DUMP = """
  attribute \\src "t.v:3.2-3.30"
  cell $_DFF_N_ \\q2$_DFF_N_
    connect \\C \\clk
    connect \\D \\d
    connect \\Q \\q2
  end

  cell $_DLATCH_N_ $auto$ff.cc:337:slice$98
    connect \\E \\clk
    connect \\D \\d
    connect \\Q \\l
  end

  cell $_DFF_PN0_ \\u.q$_DFF_PN0_
    connect \\C \\clk
    connect \\R \\rn
    connect \\D \\d
    connect \\Q \\q
  end
  cell $_DFFSR_PNN_ \\s[1]$_DFFSR_PNN_.IQN$_DFFSR_PNN_
    connect \\C \\clk
  end
  cell $_DFFE_PP_ \\e$_DFFE_PP_
  end
  cell $_ALDFF_PP_ \\a$_ALDFF_PP_
  end
  cell $_SDFF_PN0_ \\y$_SDFF_PN0_
  end
  cell $_DFF_P_ \\u.f$_DFF_P_.IQN$_DFF_P_
    connect \\C n2
  end
  cell $_DFF_N_ \\u.g$_DFF_N_.IQN$_DFF_N_
    connect \\C n2
  end
  cell $_DFF_P_ $flatten\\u.\\f$_DFF_P_.$auto$liberty.cc:242:create_ff$1
  end
  cell $_NOT_ $a1
    connect \\A \\clk
    connect \\Y n1
  end
  cell $_BUF_ $a2
    connect \\A n1
    connect \\Y n2
  end
  cell $_DFF_P_ \\u.h$_DFF_P_.IQN$_DFF_P_
    connect \\C n4
  end
  cell $_NOT_ $a3
    connect \\A \\clk
    connect \\Y n3
  end
  cell $_NOT_ $a4
    connect \\A n3
    connect \\Y n4
  end
  cell $_DFF_P_ \\u.d$_DFF_P_.IQN$_DFF_P_
    connect \\C \\clk
  end
  cell $_DFF_N_ \\u.d$_DFF_N_.IQNN$_DFF_N_
    connect \\C \\clk
  end
"""


def _flops(tmp_path, text=DUMP):
    f = tmp_path / "x.ffattr.rtlil"
    f.write_text(text)
    return lec.read_ff_attrs(f)


def test_dump_is_read_into_edge_and_async_classes(tmp_path):
    fl, lat = _flops(tmp_path)
    assert fl["ff:q2"]["edge"] == "N" and fl["ff:q2"]["async"] == ()
    assert fl["ff:u.q"] == dict(edge="P", type="$_DFF_PN0_", **{"async": ("clear",)})
    assert fl["ff:s[1]"]["async"] == ("clear", "set")
    assert fl["ff:e"]["async"] == () and fl["ff:y"]["async"] == ()       # enable / synchronous reset: not async
    assert fl["ff:a"]["async"] == ("load",)
    # DFFLQN = $_DFF_P_ behind a $_NOT_ on CLK (through a buffer): falling edge; $_DFF_N_ behind it: rising again
    assert fl["ff:u.f"]["edge"] == "N" and fl["ff:u.g"]["edge"] == "P", fl
    assert fl["ff:u.h"]["edge"] == "P", fl                  # NOT + NOT = the same edge, not a difference
    assert "ff:u.d" not in fl, fl                           # one register key on two flops (IQN / IQNN): unattributed
    assert lat == [("\\l", "$_DLATCH_N_")]
    assert lec.read_ff_attrs(tmp_path / "missing") is None


def _a(edge="P", a=()):
    return dict(edge=edge, type="t", **{"async": tuple(a)})


@pytest.mark.parametrize("g,t,what", [
    (_a("P"), _a("N"), "clock edge"),                                    # DFFHQN -> DFFLQN
    (_a("N"), _a("P"), "clock edge"),
    (_a("P", ["clear"]), _a("P"), "async presence"),                     # async reset built as a synchronous one
    (_a("P"), _a("P", ["clear", "set"]), "async presence"),
    (_a("P", ["clear"]), _a("P", ["set"]), "async set/clear"),           # set for reset
    (_a("P", ["set"]), _a("P", ["clear"]), "async set/clear"),
])
def test_attribute_differences_name_the_register(g, t, what):
    d, cls, none = lec.ff_attr_diff({"ff:r[3]": g}, {"ff:r[3]": t}, ["ff:r[3]"])
    assert [(x["register"], x["what"]) for x in d] == [("ff:r[3]", [what])] and none == 0


@pytest.mark.parametrize("g,t", [
    (_a("P"), _a("P")), (_a("N"), _a("N")), (_a("P", ["clear"]), _a("P", ["clear"])),
    (_a("P", ["clear"]), _a("P", ["clear", "set"])),                     # liberty set+clear flop, tied pin
    (_a("P", ["set"]), _a("P", ["clear", "set"])), (_a("P", ["load"]), _a("P", ["clear"])),
])
def test_equal_attributes_are_clean(g, t):
    d, cls, none = lec.ff_attr_diff({"k": g}, {"k": t}, ["k"])
    assert d == [] and sum(cls.values()) == 1


def test_duplicate_key_is_unattributed_not_compared(tmp_path):
    fl, _ = _flops(tmp_path)
    d, cls, none = lec.ff_attr_diff({"ff:u.d": _a("P")}, fl, ["ff:u.d"])
    assert d == [] and none == 1 and cls == {}


def test_double_clock_inversion_is_no_difference(tmp_path):
    fl, _ = _flops(tmp_path)
    d, cls, none = lec.ff_attr_diff({"ff:u.h": _a("P")}, fl, ["ff:u.h"])
    assert d == [] and none == 0 and cls == {"P-edge no-async": 1}


def test_missing_dump_is_unproven_not_a_pass(tmp_path):
    class L:
        matched = ["ff:a"]
    with pytest.raises(lec.Unproven, match="not checked"):
        lec.ff_attr_check(L(), tmp_path, {}, tmp_path)


def test_unmatched_and_unattributed_registers_are_counted_not_compared():
    d, cls, none = lec.ff_attr_diff({"a": _a("P")}, {"a": _a("N"), "b": _a("N")}, ["b", "c"])
    assert d == [] and none == 2 and cls == {}


def test_inserted_declaration(tmp_path):
    assert lec.inserted_declaration(tmp_path) == (dict(lockup_latch=0, icg=0), None)
    (tmp_path / lec.INSERTED_CELLS_FILE).write_text(json.dumps(dict(lockup_latch=2, reason="hold")))
    assert lec.inserted_declaration(tmp_path) == (dict(lockup_latch=2, icg=0), None)
    for bad in ('{"lockup_latch": true}', '{"icg": -1}', "[]", "{not json"):
        (tmp_path / lec.INSERTED_CELLS_FILE).write_text(bad)
        d, err = lec.inserted_declaration(tmp_path)
        assert d == dict(lockup_latch=0, icg=0) and err, bad            # a broken declaration declares nothing


def test_scripts_dump_the_flops_once_before_async2sync():
    for icg in (False, True):
        s = lec.seq_tail("/o/gold", "/f.v", icg)
        i = next(n for n, c in enumerate(s) if "ffattr.rtlil" in c)
        assert s[i - 1].startswith("rename -wire") and not any("async2sync" in c for c in s[:i]), s
    assert "ffattr" not in lec.seq_tail_b("/o/gold", "/f.v")            # phase B runs after the abstraction


# ---------------------------------------------------------------------------------------------------- integration
RTL = """module lec_fa_t (input clk, input rn, input [1:0] a, input b, output [1:0] y, output z);
  reg [1:0] r, r2;
  reg s;
  always @(posedge clk) begin r <= a; r2 <= r; end
  always @(posedge clk or negedge rn) if (!rn) s <= 1'b0; else s <= b;
  assign y = r2;
  assign z = s;
endmodule
"""


def _netlist(v):
    s = ["module lec_fa_t(clk, rn, a, b, y, z);", "  input clk; input rn; input [1:0] a; input b; output [1:0] y; output z;",
         "  wire [1:0] qn, q, l, q2n; wire sn, sd, one;",
         "  TIEHIx1_ASAP7_75t_R th (.H(one));"]
    for i in range(2):
        cell = "DFFLQNx1_ASAP7_75t_R" if (i == 0 and v == "EDGE") else "DFFHQNx1_ASAP7_75t_R"
        s += [f"  {cell} \\r[{i}]$_DFF_P_ (.CLK(clk), .D(a[{i}]), .QN(qn[{i}]));",
              f"  INVx1_ASAP7_75t_R i_{i} (.A(qn[{i}]), .Y(q[{i}]));"]
        d = f"q[{i}]"
        if v in ("LATCH", "LATCH_DECL") and i == 0:           # hold / lockup latch between two flops (inserted on purpose)
            s += [f"  DLLx1_ASAP7_75t_R lk_{i} (.CLK(clk), .D(q[{i}]), .Q(l[{i}]));"]
            d = f"l[{i}]"
        s += [f"  DFFHQNx1_ASAP7_75t_R \\r2[{i}]$_DFF_P_ (.CLK(clk), .D({d}), .QN(q2n[{i}]));",
              f"  INVx1_ASAP7_75t_R j_{i} (.A(q2n[{i}]), .Y(y[{i}]));"]
    if v == "ASYNC_AS_SYNC":                                   # the reset becomes a synchronous AND on D
        s += ["  AND2x2_ASAP7_75t_R sa (.A(b), .B(rn), .Y(sd));",
              "  DFFHQNx1_ASAP7_75t_R \\s$_DFF_P_ (.CLK(clk), .D(sd), .QN(sn));"]
    else:                                                      # reset 0: IQN preset to 1 by RESETN
        rs, st = ("one", "rn") if v == "SET_FOR_RESET" else ("rn", "one")
        s += [f"  DFFASRHQNx1_ASAP7_75t_R \\s$_DFF_PN0_ (.CLK(clk), .D(b), .RESETN({rs}), .SETN({st}), .QN(sn));"]
    s += ["  INVx1_ASAP7_75t_R is (.A(sn), .Y(z));", "endmodule", ""]
    return "\n".join(s)


def _kit(tmp_path, v, declare=None):
    k = tmp_path / v
    (k / "rtl").mkdir(parents=True)
    (k / "rtl" / "lec_fa_t.sv").write_text(RTL)
    n = k / "run" / "results" / "asap7" / "lec_fa_t" / "base"
    n.mkdir(parents=True)
    (n / "1_2_yosys.v").write_text(_netlist(v))
    (k / "config.mk").write_text(
        "export DESIGN_NAME = lec_fa_t\\nexport PLATFORM = asap7\\nexport VERILOG_FILES = /work/rtl/lec_fa_t.sv\\n"
        "export VERILOG_INCLUDE_DIRS = /work/rtl\\nexport VERILOG_DEFINES = -DSYNTHESIS\\nexport SYNTH_HDL_FRONTEND = slang\\n"
        .replace("\\n", "\n"))
    if declare is not None:
        (k / lec.INSERTED_CELLS_FILE).write_text(json.dumps(declare))
    return k


def _run(kit, **env):
    r = subprocess.run([sys.executable, str(HERE / "lec.py"), str(kit), "--mem", "4"], capture_output=True,
                       text=True, timeout=900, env=dict(os.environ, **env))
    return r.returncode, json.loads((kit / "lec" / "lec.json").read_text())


@needs_image
def test_unchanged_netlist_is_equivalent_with_counted_classes(tmp_path):
    rc, r = _run(_kit(tmp_path, "ok"))
    assert rc == 0 and r["verdict"] == "EQUIVALENT", r
    fa = r["flop_attrs"]
    assert fa["n_differ"] == 0 and fa["inserted_classes"] == {} and fa["compared"] == 5, fa
    assert fa["classes"].get("P-edge no-async") == 4 and fa["classes"].get("P-edge async clear") == 1, fa


@needs_image
def test_edge_swap_is_not_equivalent_and_names_the_register(tmp_path):
    rc, r = _run(_kit(tmp_path, "EDGE"))
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r
    assert [d["register"] for d in r["flop_attrs"]["differ"]] == ["ff:u_dut.r[0]"] and "clock edge" in r["reason"], r
    assert "r[0]" in r["reason"], r


@needs_image
def test_async_reset_built_as_synchronous_is_not_equivalent(tmp_path):
    rc, r = _run(_kit(tmp_path, "ASYNC_AS_SYNC"))
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r
    assert [(d["register"], d["what"]) for d in r["flop_attrs"]["differ"]] == [("ff:u_dut.s", ["async presence"])], r


@needs_image
def test_set_for_reset_is_not_equivalent(tmp_path):
    rc, r = _run(_kit(tmp_path, "SET_FOR_RESET"))
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r


@needs_image
def test_undeclared_inserted_latch_is_not_equivalent_and_named(tmp_path):
    rc, r = _run(_kit(tmp_path, "LATCH"))
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r
    assert r["flop_attrs"]["inserted_classes"]["LOCKUP_LATCH_INSERTED"]["allowed"] is False, r
    assert "LOCKUP_LATCH_INSERTED (undeclared)" in json.dumps(r["flop_attrs"]["differ"]), r
    assert "kit/lec_inserted_cells.json" in r["reason"], r["reason"]            # the reason names the declaration file


@needs_image
def test_declared_inserted_latch_is_a_named_allowed_class(tmp_path):
    rc, r = _run(_kit(tmp_path, "LATCH_DECL", declare=dict(lockup_latch=1, reason="hold repair")))
    assert rc == 0 and r["verdict"] == "EQUIVALENT", r
    c = r["flop_attrs"]["inserted_classes"]["LOCKUP_LATCH_INSERTED"]
    assert c["n"] == 1 and c["declared"] == 1 and c["allowed"] is True and r["flop_attrs"]["n_differ"] == 0, r


@needs_image
def test_declaration_is_a_count_not_a_waiver(tmp_path):
    rc, r = _run(_kit(tmp_path, "LATCH", declare=dict(lockup_latch=0)))
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r


@needs_image
def test_undeclared_inserted_clock_gate_copy_is_not_equivalent_and_named(tmp_path):
    import test_lec_icg                                         # the post-hook clock-gate COPY fixture (3 gates, RTL 2)
    k = test_lec_icg._kit(tmp_path, "netlist_COPY.v")
    (k / lec.INSERTED_CELLS_FILE).unlink()                      # its declaration removed
    rc, r = _run(k)
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r
    c = r["flop_attrs"]["inserted_classes"]["ICG_INSERTED"]
    assert c["n"] == 1 and c["declared"] == 0 and c["allowed"] is False and c["cells"] == ["u_dut.u_gb.u_icg_c1"], c
    assert "ICG_INSERTED (undeclared)" in r["reason"] and "kit/lec_inserted_cells.json" in r["reason"], r["reason"]
    (k / lec.INSERTED_CELLS_FILE).write_text(json.dumps(dict(icg=1, reason="ot_ci_tree_gate_copy")))
    rc, r = _run(k)                                             # declared: a named, allowed class; verdict as before
    assert rc == 0 and r["verdict"] == "EQUIVALENT", r
    assert r["flop_attrs"]["inserted_classes"]["ICG_INSERTED"]["allowed"] is True, r


@needs_image
def test_reuse_without_the_dumps_rederives_them_and_still_compares(tmp_path):
    k = _kit(tmp_path, "EDGE")
    rc, r = _run(k)
    assert rc == 1 and r["verdict"] == "NOT EQUIVALENT", r
    for side in ("gold", "gate"):
        (k / "lec" / f"{side}.ffattr.rtlil").unlink()               # AIGs of an older lec.py: no dumps
    p = subprocess.run([sys.executable, str(HERE / "lec.py"), str(k), "--mem", "4", "--reuse"], capture_output=True,
                       text=True, timeout=900)
    r = json.loads((k / "lec" / "lec.json").read_text())
    assert p.returncode == 1 and r["verdict"] == "NOT EQUIVALENT" and "ff:u_dut.r[0]" in json.dumps(r["flop_attrs"]), r
    assert (k / "lec" / "gate.ffattr.rtlil").is_file() and "aig_reuse" not in r, r

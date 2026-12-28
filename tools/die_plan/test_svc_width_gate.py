"""S81-SVC-H8W 11-20: svc_width_gate fails on an H16 lane bound into an H8 core and on an H16 die gather net; the
netlist H stage is exact (identity at H16)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_width_gate as G  # noqa: E402
import svc_h_netlist as N  # noqa: E402

CORE = """`ifndef OT_SVC_HV
`ifdef OT_SVC_H8
`define OT_SVC_HV 8
`else
`define OT_SVC_HV 16
`endif
`endif
module dsdv_svc_rs_c #(parameter logic [39:0] FM = {40{1'b1}}, parameter integer H = `OT_SVC_HV) (
    input wire [4*(H*132+20)-1:0] gi_d, output wire [4*(H*132+20)-1:0] go_d);
endmodule
"""
OLD = """module dsdv_svc_rs_fv_0001 #(parameter bit SMT = 1) (input wire [2131:0] gi_d_n, output wire [2131:0] go_d_n);
    wire [8527:0] c_gi_d; wire [8527:0] c_go_d;
    assign c_gi_d[2131:0] = gi_d_n;
    dsdv_svc_rs_c #(.FM(40'h1)) u (.gi_d(c_gi_d), .go_d(c_go_d));
    assign go_d_n = c_go_d[2131:0];
endmodule
"""
NEW = """module dsdv_svc_rs_fv_0001 #(parameter bit SMT = 1, parameter integer H = `OT_SVC_HV) (
    input wire [H*132+19:0] gi_d_n, output wire [H*132+19:0] go_d_n);
    wire [4*(H*132+20)-1:0] c_gi_d; wire [4*(H*132+20)-1:0] c_go_d;
    assign c_gi_d[(H*132+20)*0 +: (H*132+20)] = gi_d_n;
    dsdv_svc_rs_c #(.FM(40'h1), .H(H)) u (.gi_d(c_gi_d), .go_d(c_go_d));
    assign go_d_n = c_go_d[(H*132+20)*0 +: (H*132+20)];
endmodule
"""
NET = """module dv_die ();
  wire [2132:0] w_sg_00_01_src, w_sg_00_01_dst;
  wire [2132:0] w_sg_00_01_lnd;
  dsdv_svc_rs_fv_0001 u_rsv_00 (.gi_d_n(w_sg_00_01_lnd[2132:1]), .go_d_n(w_sg_00_01_src[2132:1]));
  dsdv_svc_busland_2133 ld_sg_00_01 (.i(w_sg_00_01_src), .o(w_sg_00_01_lnd));
endmodule
"""
LAND = """module dsdv_svc_busland_2133 (input wire [2132:0] i, output wire [2132:0] o); endmodule
module dsdv_svc_busland_1077 (input wire [1076:0] i, output wire [1076:0] o); endmodule
"""


def _run(tmp, fv, defines, net=None):
    for n, t in (("core.sv", CORE), ("fv.sv", fv), ("land.sv", LAND)):
        (tmp / n).write_text(t)
    nl = None
    if net is not None:
        nl = tmp / "net.v"
        nl.write_text(net)
    return G.run(tmp, defines, ["core.sv", "fv.sv", "land.sv"], [r"dsdv_svc_rs_fv_\w+"], nl)


def test_old_portfix_fails_at_h8_only(tmp_path):
    assert _run(tmp_path, OLD, ["OT_SVC_H8"])["width_mismatch"] == 2
    assert _run(tmp_path, OLD, [])["verdict"] == "PASS"


def test_h_form_passes_both(tmp_path):
    assert _run(tmp_path, NEW, ["OT_SVC_H8"])["verdict"] == "PASS"
    assert _run(tmp_path, NEW, [])["verdict"] == "PASS"


def test_netlist_lane_follows_h(tmp_path):
    r = _run(tmp_path, NEW, ["OT_SVC_H8"], NET)
    assert r["verdict"] == "FAIL" and r["width_mismatch"] == 2
    n8, rep = N.transform(NET, 8, 1)
    assert rep["to_lane"] == 1076 and "dsdv_svc_busland_1077 ld_sg_00_01" in n8
    assert _run(tmp_path, NEW, ["OT_SVC_H8"], n8)["verdict"] == "PASS"
    assert N.transform(NET, 16, 1)[0] == NET


MEM = """module dsdv_svc_mem_ar #(parameter integer W = 256, parameter integer AW = 6) (
    input wire [AW-1:0] ra,
    output wire [W-1:0] rd);
endmodule
"""
USERS = """module dsdv_svc_u1 (input wire ck);
    wire [5:0] a1;
    wire [255:0] d1;
    dsdv_svc_mem_ar #(.W(256), .AW(6)) m1 (.ra(a1), .rd(d1));
endmodule
module dsdv_svc_u2 (input wire ck);
    wire [2:0] a2;
    wire [340:0] d2;
    dsdv_svc_mem_ar #(.W(341), .AW(3)) m2 (.ra(a2), .rd(d2));
endmodule
"""


def test_shared_blackbox_fails_at_every_h():
    """COORD 11-20: a slang empty blackbox shared by differently-parameterised svc instances (dsdv_svc_mem_ar W 256 /
    341 / 512) is a finding at H16 and H8 alike; listing it as parameterised clears it."""
    lib = G.library([G.prep(MEM, []), G.prep(USERS, [])])
    assert G.shared_blackbox_widths(lib, {"dsdv_svc_mem_ar"}, set())
    assert not G.shared_blackbox_widths(lib, {"dsdv_svc_mem_ar"}, {"dsdv_svc_mem_ar"})
    hook = (Path(__file__).resolve().parent / "bind_elab.py").read_text()
    assert 'r["H"] == 16 and only_shared' not in hook
    assert 'if r["verdict"] != "PASS":' in hook


HDR = """`ifndef SVC_DNW
`ifdef SVC_DNSL
`define SVC_DNW (((512 + `OT_SVC_DN_SL - 1) / `OT_SVC_DN_SL) + 1)
`else
`define SVC_DNW 513
`endif
`endif
"""
SLICED = """`ifdef OT_SVC_DN_SL
`define SVC_DNSL
`endif
`include "h.svh"
`define XG(h) ((h)*132+20)
module dsdv_svc_rs_c #(parameter integer H = 8) (input wire [4*`SVC_DNW-1:0] dn_i, input wire [`XG(H)-1:0] gi_d);
endmodule
"""
WRAP = """`include "h.svh"
`define XG(h) ((h)*132+20)
module dsdv_svc_rs_fv_0001 (input wire [4*`SVC_DNW-1:0] dn_i, input wire [`XG(8)-1:0] gi_d);
    dsdv_svc_rs_c #(.H(8)) u (.dn_i(dn_i), .gi_d(gi_d));
endmodule
"""


def test_header_and_argument_macros_resolve_and_still_fail_closed(tmp_path):
    """RD-SVC-LO-RS: SVC_DNW is defined in an included header, OT_RS_XG takes an argument (60 false UNRESOLVED)"""
    (tmp_path / "h.svh").write_text(HDR)
    (tmp_path / "core.sv").write_text(SLICED)
    pre = "`ifdef OT_SVC_DN_SL\n`define SVC_DNSL\n`endif\n"
    (tmp_path / "fv.sv").write_text(pre + WRAP)
    run = lambda d: G.run(tmp_path, d, ["core.sv", "fv.sv"], [r"dsdv_svc_rs_fv_\w+"])
    for d in ([], ["OT_SVC_DN_SL=4"]):
        r = run(d)
        assert r["verdict"] == "PASS" and r["ok_ports"] == 2, (d, r)
    (tmp_path / "fv.sv").write_text(WRAP)          # the wrapper keeps 4 x 513 while the core is sliced
    r = run(["OT_SVC_DN_SL=4"])
    assert r["verdict"] == "FAIL" and r["width_mismatch"] == 1 and r["unresolved"] == 0, r
    (tmp_path / "h.svh").unlink()                  # a header that cannot be read stays a refusal
    assert run([])["verdict"] == "FAIL"


def test_macro_is_expanded_with_the_state_at_its_use():
    """define / use / undef / redefine: the use keeps the earlier value (an end-of-file expansion passed a mismatch)"""
    src = "`define W 4\nlogic [`W-1:0] a;\n`undef W\nlogic [`W-1:0] b;\n`define W 8\nlogic [`W-1:0] c;\n"
    assert G.prep(src, []).split("\n") == ["logic [4-1:0] a;", "logic [`W-1:0] b;", "logic [8-1:0] c;", ""]
    call = "`define F(x, y) x+y\nz = `F(1,\n2);\n`define F(x, y) x-y\nv = `F(3, 4);"
    assert G.prep(call, []) == "z = 1+2;\nv = 3-4;"


def test_portfix_overlays_are_fresh():
    """FRESH: the bind178 PORTFIX svc overlays are exactly what svc_rs_faces.py --portfix writes (no hand copy)."""
    import subprocess
    root = Path(__file__).resolve().parents[2]
    # Keep literal repository paths so the sparse source gate stages the
    # role ROMs read by the generator subprocess.
    role_inputs = (
        "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs_roles.svh",
        "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_sx_roles.svh",
    )
    for role_input in role_inputs:
        assert (root / role_input).is_file(), f"missing face generator input: {role_input}"
    gen = root / "tools" / "s81_dv" / "svc_rs" / "svc_rs_faces.py"
    r = subprocess.run([sys.executable, "-I", str(gen), "--root", str(root), "--check", "--only-portfix"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_manifest_preserves_define_starting_with_d(tmp_path):
    (tmp_path / "svc_rs_core.sv").write_text(CORE)
    (tmp_path / "svc_rs_fv.sv").write_text(
        "`ifdef DSFD_PQ_STATIC_X2\n" + NEW + "`else\n" + OLD + "`endif\n"
    )
    manifest = tmp_path / "asbuilt.json"
    for flag in ("DSFD_PQ_STATIC_X2", "-DDSFD_PQ_STATIC_X2"):
        manifest.write_text(json.dumps({
            "defines": ["OT_SVC_H8", flag],
            "files": ["svc_rs_core.sv", "svc_rs_fv.sv"],
        }))
        assert G.main(["--root", str(tmp_path), "--asbuilt", str(manifest)]) == 0


def test_dn_netlist_lane_narrows_and_refuses_partial():
    import pytest
    import svc_dn_netlist as D
    t = """  wire [804:0] w_dn_01_00_src, w_dn_01_00_dst;
  wire [804:0] w_dn_01_00_lnd;
  dsdv_svc_rs_fv_1 u_rsv_00 (.dn_i_n(w_dn_01_00_lnd[804:0]));
  dsdv_svc_rs_fv_2 u_rsv_01 (.dn_o_s(w_dn_01_00_src[804:0]));
  dsdv_svc_busland_805 ld_dn_01_00 (.i(w_dn_01_00_src), .o(w_dn_01_00_lnd));
"""
    out, rep = D.transform(t, 4, 1)
    assert rep["to_bits"] == 203 and "dsdv_svc_busland_203 ld_dn_01_00" in out and "804" not in out
    with pytest.raises(SystemExit):
        D.transform(t.replace("(w_dn_01_00_src[804:0])", "(w_dn_01_00_src[804:1])"), 4, 1)

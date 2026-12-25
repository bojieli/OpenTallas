"""PAIR-FDI 12-05: tools/diecomp/pair_link_latency.py on minimal bound-part fixtures (the shapes bind.py emits)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_link_latency as L  # noqa: E402

QC_GLUE = """module qfd_qc_glue_part (
    input  wire [0:0] bump_bump_fwd_epoch_pad_i,
    input  wire [0:0] bump_bump_fwd_lrst_pad_i,
    input  wire [583:0] d2d_rom__fdi_rx_flit,
    input  wire [1:0] d2d_rom__fdi_rx_v,
    input  wire [1:0] d2d_rom__fdi_tx_up,
    output wire [583:0] d2d_rom__fdi_tx_flit,
    output wire [1:0] d2d_rom__fdi_tx_v,
    output wire [1:0] kv_phy_rst_o
);
%(rx)s
    ot_dp_st #(.W(1)) u_bin_d2d_rom__fdi_tx_up (.clk(clk), .rst_n(r), .d(d2d_rom__fdi_tx_up[0:0]), .ea(d2d_rom__fdi_tx_up[1]), .q(d2d_rom__fdi_tx_up_q), .eq(e2));
    ot_dp_st #(.W(583)) u_bout_d2d_rom__fdi_tx_flit (.clk(clk), .rst_n(r), .d(w_d2d_rom_fdi_tx_flit[582:0]), .ea(rst_n), .q(d2d_rom__fdi_tx_flit[582:0]), .eq(d2d_rom__fdi_tx_flit[583]));
    ot_dp_st #(.W(1)) u_bout_d2d_rom__fdi_tx_v (.clk(clk), .rst_n(r), .d(w_d2d_rom_fdi_tx_v[0]), .ea(rst_n), .q(d2d_rom__fdi_tx_v[0:0]), .eq(d2d_rom__fdi_tx_v[1]));
    ot_dp_st #(.W(1)) u_bout_kv_phy_rst_o (.clk(clk), .rst_n(r), .d(w_d2d_rom_phy_rst_n[0]), .ea(rst_n), .q(kv_phy_rst_o[0:0]), .eq(kv_phy_rst_o[1]));
    ot_dp_dly #(.W(1), .D(%(dc)d)) u_d5_bump_fwd_epoch_o (.clk(clk), .d(w_bump_fwd_epoch_o), .q(d5_bump_fwd_epoch_o));
    ot_dp_dly #(.W(1), .D(%(dc)d)) u_d5_bump_fwd_lrst_o (.clk(clk), .d(w_bump_fwd_lrst_o), .q(d5_bump_fwd_lrst_o));
    qfd_sigbump_input u_bump_fwd_epoch (
        .o(w_bump_fwd_epoch_o),
        .pad_i(bump_bump_fwd_epoch_pad_i)
    );
    qfd_d2d_static_ovl_sf7_obs1 #(.HEAD_CONTEXT(1), .TXDP(32'h15011213)) u_d2d_rom (
        .fdi_rx_flit(d2d_rom__fdi_rx_flit_q[582:0]),
        .fdi_rx_v(d2d_rom__fdi_rx_v_q[0]),
        .fdi_tx_flit(w_d2d_rom_fdi_tx_flit),
        .fdi_tx_up(d2d_rom__fdi_tx_up_q[0]),
        .fdi_tx_v(w_d2d_rom_fdi_tx_v),
        .fwd_epoch(d5_bump_fwd_epoch_o[0]),
        .fwd_link_rst_n(d5_bump_fwd_lrst_o[0]),
        .phy_rst_n(w_d2d_rom_phy_rst_n)
    );
endmodule
"""
RX2 = """    ot_dp_st #(.W(583)) u_bin_d2d_rom__fdi_rx_flit (.clk(clk), .rst_n(r), .d(d2d_rom__fdi_rx_flit[582:0]), .ea(d2d_rom__fdi_rx_flit[583]), .q(d2d_rom__fdi_rx_flit_q), .eq(e0));
    ot_dp_st #(.W(1)) u_bin_d2d_rom__fdi_rx_v (.clk(clk), .rst_n(r), .d(d2d_rom__fdi_rx_v[0:0]), .ea(d2d_rom__fdi_rx_v[1]), .q(d2d_rom__fdi_rx_v_q), .eq(e1));"""
RX_SPLIT = RX2.replace("u_bin_d2d_rom__fdi_rx_v (.clk(clk), .rst_n(r), .d(d2d_rom__fdi_rx_v[0:0])",
                       "u_bin_d2d_rom__fdi_rx_v (.clk(clk), .rst_n(r), .d(x_mid)") + \
    "\n    ot_dp_st #(.W(1)) u_x (.clk(clk), .rst_n(r), .d(d2d_rom__fdi_rx_v[0:0]), .ea(1'b1), .q(x_mid), .eq(e9));"
QC_PHY = "module ot_qkvd_ucie_x64_phy_part (input wire clk);\n    assign tx_v_q = tx_v[0:0];\nendmodule\n"
QC_TOP = """module qwen_compute_bound_top ();
    qfd_qc_glue_part u_glue (
        .d2d_rom__fdi_rx_flit(x_rxf), .d2d_rom__fdi_rx_v(x_rxv), .d2d_rom__fdi_tx_flit(x_txf), .d2d_rom__fdi_tx_up(x_up), .d2d_rom__fdi_tx_v(x_txv));
    ot_qkvd_ucie_x64_phy_part u_ucie_kv (
        .rx_flit(x_rxf), .rx_v(x_rxv), .tx_flit(x_txf), .tx_up(x_up), .tx_v(x_txv));
endmodule
"""
KV = """module kv3_sys_c_part ();
    ot_dp_dly #(.W(1), .D(%(dk)d)) u_d5_d2d_kv_fwd_epoch (.clk(clk), .d(w_d2d_kv_fwd_epoch), .q(d5_d2d_kv_fwd_epoch));
    ot_dp_dly #(.W(1), .D(%(dk)d)) u_d5_d2d_kv_fwd_link_rst_n (.clk(clk), .d(w_d2d_kv_fwd_link_rst_n), .q(d5_d2d_kv_fwd_link_rst_n));
    qkd_d2d_static_sfm #(.FEG(1), .TXDP(50529302)) u_d2d_kv (
        .fdi_rx_flit(w_ucie_rom_rx_flit[582:0]),
        .fdi_rx_v(w_ucie_rom_rx_v[0]),
        .fdi_tx_flit(w_d2d_kv_fdi_tx_flit),
        .fdi_tx_up(w_ucie_rom_tx_up[0]),
        .fdi_tx_v(w_d2d_kv_fdi_tx_v),
        .fwd_epoch(w_d2d_kv_fwd_epoch),
        .fwd_link_rst_n(w_d2d_kv_fwd_link_rst_n)
    );
    qkd_d2d_cal_seq_pin_bc4 #(.EP_SKEW(%(skew)d), .GO_OFS(0), .MUT(0)) u_dcal (
        .epoch_go(w_d2d_kv_fwd_epoch[0]),
        .running(w_dcal_running)
    );
    qkd_fwdbump u_fwb_ep (
        .a(d5_d2d_kv_fwd_epoch[0])
    );
    ot_qkvd_ucie_x64_phy u_ucie_rom (
        .rx_flit(w_ucie_rom_rx_flit),
        .rx_v(w_ucie_rom_rx_v),
        .tx_flit(w_d2d_kv_fdi_tx_flit[582:0]),
        .tx_up(w_ucie_rom_tx_up),
        .tx_v(w_d2d_kv_fdi_tx_v[0])
    );
endmodule
"""


def binds(tmp, rx=RX2, dc=5, dk=5, skew=3, pkg=3, knobs=None):
    for d, files in (("qc", {L.QC_PART: QC_GLUE % dict(rx=rx, dc=dc), L.QC_PHY_PART: QC_PHY, L.QC_TOP: QC_TOP}),
                     ("kv", {L.KV_PART: KV % dict(dk=dk, skew=skew)})):
        (tmp / d / "rtl").mkdir(parents=True, exist_ok=True)
        for n, t in files.items():
            (tmp / d / "rtl" / n).write_text(t)
    prof = tmp / "profile.json"
    prof.write_text(json.dumps(dict(knobs=knobs or dict(LINK_PHY=6, CAL_OFS=-10), link=dict(phy_macro_lat=5, package_epoch_edges=pkg))))
    return tmp / "qc", tmp / "kv", prof


def test_compose3_shape_gives_phy6_and_ofs_minus10(tmp_path):
    qc, kv, prof = binds(tmp_path)
    d = L.derive(qc, kv, prof)
    assert (d["LINK_PHY"], d["CAL_OFS"]) == (6, -10)
    assert d["epoch"]["kv_master_to_compute_master"] == 13 and d["phy"]["compiled_pin_to_pin"] == 8
    assert d["qc"]["lanes"]["fdi_tx_v"]["cells"] == ["u_bout_d2d_rom__fdi_tx_v"] and d["kv"]["lanes"]["fdi_rx_v"]["stations"] == 0
    assert d["kv"]["sequencer"]["module"] == "qkd_d2d_cal_seq_pin_bc4" and d["qc"]["phy_reset"]["stations"] == 1


def test_offset_follows_relays_package_and_skew(tmp_path):
    assert L.derive(*binds(tmp_path / "a", dc=4))["CAL_OFS"] == -9
    assert L.derive(*binds(tmp_path / "b", dk=7))["CAL_OFS"] == -12
    assert L.derive(*binds(tmp_path / "c", pkg=1))["CAL_OFS"] == -8
    assert L.derive(*binds(tmp_path / "d", skew=2))["CAL_OFS"] == -11


def test_valid_and_flit_on_different_stations_refused(tmp_path):
    with pytest.raises(L.LinkError, match="different stations"):
        L.derive(*binds(tmp_path, rx=RX_SPLIT))


def test_check_names_a_stale_image_and_stale_knobs(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    qc, kv, prof = binds(tmp_path, knobs=dict(CAL_OFS=-8))
    d = L.derive(qc, kv, prof)
    old = tmp_path / "old.svh"
    old.write_text("// GENERATED\n// pinreg=1 txl=6 phy=5 token_cycles_through_L35=1\nlocalparam integer D2D_CAL_OFS = -8;  // x\n")
    bad, iv = L.check(d, old, prof)
    assert iv == dict(LINK_PHY=5, CAL_OFS=-8) and len(bad) == 4
    new = tmp_path / "new.svh"
    new.write_text("// GENERATED\n// pinreg=1 txl=6 phy=6 token_cycles_through_L35=1\nlocalparam integer D2D_CAL_OFS = -10;  // x\n")
    prof.write_text(json.dumps(dict(knobs=dict(LINK_PHY=6, CAL_OFS=-10), link=dict(phy_macro_lat=5, package_epoch_edges=3))))
    assert L.check(d, new, prof)[0] == []
    assert L.main(["check", "--qc-bind", str(qc), "--kv-bind", str(kv), "--image", str(old), "--profile", str(prof)]) == 1
    monkeypatch.delenv("OT_LATENCY_STRICT")                 # OWNER 12-06: the stale image is advisory by default (rc 0), LinkError stays FAIL
    assert L.main(["check", "--qc-bind", str(qc), "--kv-bind", str(kv), "--image", str(old), "--profile", str(prof)]) == 0


def test_elastic_window_replaces_the_exact_numbers(tmp_path):
    """PAIR-ELASTIC 12-06: with the latency-insensitive receive an image compiled with link slack passes for every
    package edge count inside the window, and the exact check still refuses the same image"""
    def img(phy, ofs):
        f = tmp_path / f"i{phy}_{ofs}.svh"
        f.write_text(f"// GENERATED\n// pinreg=1 txl=6 phy={phy} token_cycles_through_L35=1\nlocalparam integer D2D_CAL_OFS = {ofs};  // x\n")
        return f
    slack = img(11, -7)                                   # as-built hop 6 + 5 slack, compiled for package 0
    for pkg in (-2, -1, 0, 1, 2, 3):
        qc, kv, prof = binds(tmp_path / f"p{pkg}", pkg=pkg, knobs=dict(LINK_PHY=11, CAL_OFS=-7))
        d = L.derive(qc, kv, prof)
        assert d["CAL_OFS"] == -7 - pkg
        bad, _ = L.check(d, slack, prof, elastic=L.DEPTH)
        assert bad == [] and d["elastic"]["c_to_k_margin"] == 5 - pkg and d["elastic"]["k_to_c_margin"] == 5 + pkg
        assert L.check(d, slack, prof)[0]                 # the exact check refuses the slack image
        assert L.main(["check", "--elastic", "--qc-bind", str(qc), "--kv-bind", str(kv), "--image", str(slack), "--profile", str(prof)]) == 0
    # today's exact image: inside the window only at its own package value (margin 0 both ways)
    qc, kv, prof = binds(tmp_path / "x0", pkg=0, knobs=dict(LINK_PHY=6, CAL_OFS=-7))
    assert L.check(L.derive(qc, kv, prof), img(6, -7), prof, elastic=L.DEPTH)[0] == []
    qc, kv, prof = binds(tmp_path / "x1", pkg=1, knobs=dict(LINK_PHY=6, CAL_OFS=-7))
    bad, _ = L.check(L.derive(qc, kv, prof), img(6, -7), prof, elastic=L.DEPTH)
    assert len(bad) == 1 and "C->K" in bad[0] and "AFTER" in bad[0]
    # too early for the store, and knobs that are not the image's
    qc, kv, prof = binds(tmp_path / "x2", pkg=0, knobs=dict(LINK_PHY=6, CAL_OFS=-7))
    bad, _ = L.check(L.derive(qc, kv, prof), img(30, -7), prof, elastic=16)
    assert sum("early" in b for b in bad) == 2 and sum("profile knob" in b for b in bad) == 1


def test_crossing_cells_count_as_the_delay_they_replace(tmp_path):
    """pair_cdc.py puts synchronisers of the same D in place of the ot_dp_dly on the forwarded epoch and reset"""
    a = tmp_path / "a.sv"; b = tmp_path / "b.sv"
    a.write_text("    ot_dp_dly #(.W(1), .D(5)) u_e (.clk(clk), .d(x), .q(y));\n")
    for cell in ("ot_pair_strobe_tx", "ot_pair_strobe_rx", "ot_pair_rst_rx"):
        b.write_text(a.read_text().replace("ot_dp_dly", cell))
        assert L.Part(b).back("y") == L.Part(a).back("y") == (5, ["u_e"], "x")

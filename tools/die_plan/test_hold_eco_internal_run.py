"""hold_eco_internal_run.py: the one-command post-route internal-endpoint hold ECO (QC-TYPES-R3 11-17): its pure helpers and the
properties that removed the three hand-run restarts (libs from the receipt, Tcl read-only from the checkout, containers as the
calling user)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as H  # noqa: E402

SRC = (HERE / "hold_eco_internal_run.py").read_text()


def test_libs_come_from_the_signoff_receipt_and_std_cells_split_off(tmp_path):
    p = tmp_path / "libraries.json"
    p.write_text(json.dumps({"libraries": [
        {"path": "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_AO_RVT_TT_nldm_211120.lib.gz", "sha256": "x"},
        {"path": "/work/macros/ot_phy_tt.lib", "sha256": "y"}]}))
    allp, std = H.libs_from_receipt(p)
    assert len(allp) == 2 and std == [allp[0]]


def test_kit_local_nomcap_libs_count_as_std_cells(tmp_path):
    """t49 11-21: a receipt with /work/nomcap/ INVBUF+SEQ copies must keep them in the std list (HB4 lives in INVBUF)"""
    p = tmp_path / "libraries.json"
    p.write_text(json.dumps({"libraries": [
        {"path": "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_AO_RVT_TT_nldm_211120.lib.gz", "sha256": "a"},
        {"path": "/work/nomcap/asap7sc7p5t_INVBUF_RVT_TT_nldm_220122.lib.gz", "sha256": "b"},
        {"path": "/work/nomcap/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib.gz", "sha256": "c"},
        {"path": "/nomcap/asap7sc7p5t_SEQ_RVT_FF_nldm_220123.lib.gz", "sha256": "d"},
        {"path": "/work/macros/ot_phy_tt.lib", "sha256": "e"}]}))
    allp, std = H.libs_from_receipt(p)
    assert len(allp) == 5
    assert std == allp[:4]
    assert any("INVBUF" in x for x in std) and "/work/macros/ot_phy_tt.lib" not in std

def test_setup_insert_reuses_the_same_corner_native_clock_and_macro_libraries(tmp_path):
    p = tmp_path / "corner.json"
    receipt = {
        "corner": "tt", "done": True, "rc": 0, "errors": [],
        "ff_vclk_reference": "applied mode pin_flop_mean clock vclk latency_ps 213.901650"
                             " samples 4790 missing 0 clocks 1 forwarded_excluded 16",
    }
    p.write_text(json.dumps(receipt))
    frame = H.native_setup_vclk(p)
    assert frame == ("vclk", "213.901650")
    driver = H.custom_drv_tcl(H.SETUP_INSERT, frame)
    assert "/out/libs.txt" in driver and "/out/libs_std.txt" not in driver
    assert "S2S_NATIVE_TT_VCLK) [list {vclk} 213.901650]" in driver

    for change in (
        {"corner": "ff"},
        {"errors": ["STA error"]},
        {"ff_vclk_reference": "applied mode bound_ff clock vclk latency_ps 364.5"},
        {"ff_vclk_reference": receipt["ff_vclk_reference"].replace("missing 0", "missing 1")},
    ):
        p.write_text(json.dumps({**receipt, **change}))
        frame = H.native_setup_vclk(p)
        assert frame is None
        assert "/out/libs_std.txt" in H.custom_drv_tcl(H.SETUP_INSERT, frame)


def test_session_patch_adds_the_dump_once_per_corner_and_refuses_a_foreign_session():
    s = "a\n" + H.MARK + "\nb\n"
    ff, tt = H.patch_session(s, "ff"), H.patch_session(s, "tt")
    assert "ep_ff.tsv" in ff and "ep_tt.tsv" not in ff and ff.count(H.MARK) == 1
    assert "ep_tt.tsv" in tt and "ep_ff.tsv" not in tt
    try:
        H.patch_session("no marker", "ff")
        raise AssertionError("must refuse")
    except SystemExit:
        pass


def test_cmd_is_retargeted_to_the_dump_copy_with_a_fresh_container_name():
    cmd = "docker run --rm --name so_1_ff_2 -v /o/ff:/out -v /k:/work:ro img run"
    out = H.retarget_cmd(cmd, "/o/ff", "/o/dump/ff", "hei_dump_ff_9")
    assert "-v /o/dump/ff:/out" in out and "--name hei_dump_ff_9" in out and "so_1_ff_2" not in out
    try:
        H.retarget_cmd("docker run -v /x:/out", "/o/ff", "/n", "t")
        raise AssertionError("must refuse")
    except SystemExit:
        pass


def test_endpoints_merge_ff_hold_with_tt_setup_in_ps(tmp_path):
    (tmp_path / "ff").mkdir()
    (tmp_path / "tt").mkdir()
    (tmp_path / "ff" / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
                                               "u/rbs[0]/RESETN\tu/rrl/q\treg\treg\t-1.55e12\n")
    (tmp_path / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu/rbs[0]/RESETN\t120e12\n")
    out = tmp_path / "hold_endpoints.tsv"
    assert H.merge_endpoints(tmp_path, out) == 1
    row = out.read_text().splitlines()[1].split("\t")
    assert row[0] == "u/rbs[0]/RESETN" and abs(float(row[4]) - (-1.55)) < 1e-9 and abs(float(row[5]) - 120.0) < 1e-9


def test_no_hand_copied_inputs_and_containers_run_as_the_caller():
    assert "libraries.json" in SRC and 'ro = rt / "tools/die_plan/post_route_drv"' in SRC
    assert '"-v", "%s:/ro:ro" % ro' in SRC                       # Tcl mounted read-only, never copied (the chmod restarts)
    assert 'user = ["-u", "%d:%d" % (os.getuid(), os.getgid())]' in SRC   # no root-owned outputs
    assert "(a previous ECO)" not in SRC and "never overwrite a previous ECO" in SRC


# --- limits (FABLE-CLOSURE-STRATEGY 11-17 lever 8) ---------------------------------------------------------------------------------
HDR = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\ttt_setup_slack_ps\n"


def _limits(tmp_path, ends, plan, **kw):
    e, p = tmp_path / "e.tsv", tmp_path / "p.tsv"
    e.write_text(HDR + "".join("%s\t%s\t%s\t%s\t%s\t%s\n" % t for t in ends))
    p.write_text("# hold_eco_internal plan\n" + "".join("%s\t%d\n" % t for t in plan)
                 + '# summary {"partial": 0, "skipped": 0, "nets_left_unpadded": 0}\n')
    return H.check_limits(e, p, hb4_tt_ps=132.8, **kw)


def test_inside_the_limits_has_no_violation(tmp_path):
    assert _limits(tmp_path, [("a/D", "s", "reg", "reg", -1.55, 300.0)], [("a/D", 1)]) == []


def test_worst_internal_end_below_minus_15_is_refused_but_port_ends_never_count(tmp_path):
    bad = _limits(tmp_path, [("a/D", "s", "reg", "reg", -15.5, 300.0)], [("a/D", 1)])
    assert any(v.startswith("worst_internal_ff_hold") for v in bad)
    ok = _limits(tmp_path, [("a/D", "s", "reg", "reg", -3.0, 300.0), ("po", "s", "reg", "port", -170.0, 300.0),
                            ("b/D", "pi", "port", "reg", -173.9, 300.0)], [("a/D", 1)])
    assert ok == []                                                    # the parent's port holds are advisory


def test_more_than_100_ends_is_refused(tmp_path):
    ends = [("p%d/D" % i, "s", "reg", "reg", -2.0, 400.0) for i in range(101)]
    assert any(v.startswith("padded_ends 101") for v in _limits(tmp_path, ends, [(e[0], 1) for e in ends]))
    assert _limits(tmp_path, ends[:100], [(e[0], 1) for e in ends[:100]]) == []


def test_setup_room_after_the_pad_is_required_on_every_end(tmp_path):
    v = _limits(tmp_path, [("a/D", "s", "reg", "reg", -20.0, 150.0)], [("a/D", 2)])          # 150 - 2 x 132.8 < 0
    assert any(x.startswith("setup_room a/D") for x in v)
    assert _limits(tmp_path, [("a/D", "s", "reg", "reg", -5.0, 150.0)], [("a/D", 1)]) == []


def test_a_partial_or_skipped_plan_is_refused(tmp_path):
    e, p = tmp_path / "e.tsv", tmp_path / "p.tsv"
    e.write_text(HDR + "a/D\ts\treg\treg\t-3.0\t500.0\n")
    p.write_text('a/D\t1\n# summary {"partial": 1, "skipped": 0, "nets_left_unpadded": 0}\n')
    assert any(v.startswith("plan could not pad") for v in H.check_limits(e, p, hb4_tt_ps=132.8))


def test_net_and_obstruction_checks_are_wired_in_and_refuse_with_exit_4():
    assert "source /out/netcheck.tcl" in SRC and "OT_LIMIT port net" in SRC and "OT_LIMIT non-data net" in SRC
    assert "getObstructions" in SRC and "obs_in != obs_out" in SRC
    assert SRC.count("return finish(4,") >= 3


def test_skipped_port_ends_never_count_but_a_skipped_internal_end_does(tmp_path):
    """S81 col_pg3: 110 input-port ends (the parent's, advisory, never padded) made the plan summary say skipped=110 and the run exit 4.
    Port ends plus a few internal ends must pass; an internal end the plan could not pad must still refuse."""
    ends = [("a/D", "s", "reg", "reg", -3.0, 400.0), ("b/D", "s", "reg", "reg", -2.0, 400.0)] \
        + [("pi%d/D" % i, "arst_n", "port", "reg", -173.9, 400.0) for i in range(110)]
    e, p = tmp_path / "e.tsv", tmp_path / "p.tsv"
    e.write_text(HDR + "".join("%s\t%s\t%s\t%s\t%s\t%s\n" % t for t in ends))
    skips = "".join("# skipped pi%d/D: port path: the parent's, no cell\n" % i for i in range(110))
    p.write_text("a/D\t1\nb/D\t1\n" + skips + '# summary {"partial": 0, "skipped": 110, "nets_left_unpadded": 0, "endpoints": 2}\n')
    assert H.check_limits(e, p, hb4_tt_ps=132.8) == []
    p.write_text("a/D\t1\n" + skips + "# skipped b/D: TT slack 100 - 1 x 132.8 < -42\n"
                 + '# summary {"partial": 0, "skipped": 111, "nets_left_unpadded": 0, "endpoints": 1}\n')
    v = H.check_limits(e, p, hb4_tt_ps=132.8)
    assert len(v) == 1 and v[0].startswith("internal end not padded: b/D")


def test_only_internal_ends_count_toward_max_ends_and_setup_room(tmp_path):
    ends = [("p%d/D" % i, "pi", "port", "reg", -170.0, 10.0) for i in range(150)] + [("a/D", "s", "reg", "reg", -3.0, 400.0)]
    e, p = tmp_path / "e.tsv", tmp_path / "p.tsv"
    e.write_text(HDR + "".join("%s\t%s\t%s\t%s\t%s\t%s\n" % t for t in ends))
    p.write_text("a/D\t1\n" + "".join("# skipped p%d/D: port path: the parent's, no cell\n" % i for i in range(150))
                 + '# summary {"partial": 0, "skipped": 150, "nets_left_unpadded": 0}\n')
    assert H.check_limits(e, p, max_ends=100, hb4_tt_ps=132.8) == []      # 150 port ends, 10 ps of TT setup: none of it counts


def test_ep_tables_are_real_ps_and_legacy_x1e12_tables_still_merge(tmp_path):
    """EP-PS-UNIT 11-19: the dump prints get_property <path end> slack as is (already ps; so_ps converted it a second time, x1e12:
    serdes__t13 H19 ep_tt.tsv read -155709000622182.47 for -155.71 ps).  merge_endpoints reads both table forms the same."""
    import shutil
    import subprocess
    import signoff
    for block in (H.FF_BLOCK, H.TT_BLOCK, signoff.EP_FF_TCL, signoff.EP_TT_TCL):
        assert "[so_ep_ps [get_property $pe slack]]" in block and "so_ps [get_property $pe slack]" not in block
    tclsh = shutil.which("tclsh")
    if tclsh:
        proc = signoff.EP_FF_TCL.split("\n", 1)[0]
        script = proc + '\nputs [so_ep_ps -155.709000622]\nputs [so_ep_ps 12]\nputs [so_ep_ps INF]\n'
        out = subprocess.run([tclsh], input=script, text=True, capture_output=True).stdout.split()
        assert out == ["-155.71", "12.00", "nan"]
    for scale in (1.0, 1e12):
        d = tmp_path / str(int(scale))
        (d / "ff").mkdir(parents=True)
        (d / "tt").mkdir()
        (d / "ff" / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
                                            "u/a/D\tu/b/QN\treg\treg\t%r\nu/c/D\tu/d/QN\treg\treg\t%r\n" % (-17.56 * scale, -0.0 * scale))
        (d / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu/a/D\t%r\nu/c/D\t%r\n" % (-34.35 * scale, 0.5 * scale))
        assert H.merge_endpoints(d, d / "m.tsv") == 2
        rows = [ln.split("\t") for ln in (d / "m.tsv").read_text().splitlines()[1:]]
        assert [(r[0], round(float(r[4]), 2), round(float(r[5]), 2)) for r in rows] == [("u/a/D", -17.56, -34.35), ("u/c/D", 0.0, 0.5)]

import pytest
from pathlib import Path


def _supplied_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("hei_run_s", Path(__file__).resolve().parent / "hold_eco_internal_run.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_supplied_pad_table(tmp_path):
    R = _supplied_module()
    t = tmp_path / "pads.tsv"
    t.write_text("# seam\nu_a/D\t2\nu_b/D\t1\n")
    assert R.read_pad_table(t) == [("u_a/D", 2), ("u_b/D", 1)]
    for bad in ("u_a/D\t0\n", "u_a/D 2\n", "u_a/D\t1\nu_a/D\t1\n", "# none\n"):
        t.write_text(bad)
        with pytest.raises(SystemExit):
            R.read_pad_table(t)
    tt = tmp_path / "ep_tt.tsv"
    tt.write_text("endpoint\ttt_setup_slack_ps\nu_a/D\t500.0\nu_b/D\t10.0\n")
    v = R.supplied_room(tt, [("u_a/D", 2), ("u_b/D", 1), ("u_c/D", 1)], 0.0, 40.0)
    assert len(v) == 2 and v[0].startswith("setup_room u_b/D") and "unknown" in v[1]


def test_netcheck_port_nets_opt_in_only():
    R = _supplied_module()
    assert R.netcheck_tcl() == R.NETCHECK and "port net on" in R.netcheck_tcl(False)
    on = R.netcheck_tcl(True)
    assert "port net on" not in on and "non-data net" in on and "clock pin" in on
    with pytest.raises(SystemExit):
        R.main(["--base", "x", "--kit", "x", "--name", "x", "--out", "x", "--allow-port-nets"])


def test_out_pad_rows_and_flags(tmp_path):
    R = _supplied_module()
    f = tmp_path / "p.tsv"
    f.write_text("out:ad_o[0]\t3\nu_a/D\t1\n")
    assert R.read_pad_table(f) == [("out:ad_o[0]", 3), ("u_a/D", 1)]
    assert "string match out:* $pin" in R.NETCHECK
    tt = tmp_path / "ep_tt.tsv"
    tt.write_text("endpoint\ttt_setup_slack_ps\nu_a/D\t500.0\n")
    assert R.supplied_room(tt, [("out:ad_o[0]", 3), ("u_a/D", 1)], 0.0, 40.0) == []
    ins = (Path(R.__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
    for need in ("OT_HEI_OUTFAN", "feeds a clock pin", "is a clock/START/strap/reset port", "$obt disconnect"):
        assert need in ins
    with pytest.raises(SystemExit):
        R.main(["--base", "x", "--kit", "x", "--name", "x", "--out", "x", "--allow-port-nets"])


def test_filler_refill_helpers():
    R = _supplied_module()
    assert R.filler_removed("OT_HEI inserted 9 HB4 at 3 capture pins, removed 10 filler cells (radius 7.2 um)") == 10
    assert R.filler_removed("OT_HEI inserted 9 HB4 at 3 capture pins, removed 0 filler cells") == 0
    t = R.refill_tcl("/d/x.odb")
    assert "filler_placement" in t and "write_db /d/x.odb" in t and "EMPTY_SITES_AFTER" in t
    assert "EMPTY_SITES" in R.empty_census_tcl("/d/y.odb")
    assert R.parse_sites("a\nEMPTY_SITES_AFTER 42\n", "EMPTY_SITES_AFTER") == 42
    assert R.refill_verdict(100, 100) == [] and R.refill_verdict(100, 90) == []
    assert R.refill_verdict(100, 101) and "not refilled" in R.refill_verdict(100, 5000)[0]    # sites left empty FAIL
    assert R.refill_verdict(None, 3)


def test_insert_skips_hard_placement_blockages():
    R = _supplied_module()
    ins = (Path(R.__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
    assert "PLACEMENT-BLOCKAGE" in ins and "isSoft" in ins and "getBlockages" in ins



def test_refill_cells_cover_every_vt_flavour_of_a_slvt_lvt_netlist():
    """HEAD-DRIVER 12-04: the R-only filler list failed DPL-0050 'No fillers found for SLVTN' on SLVT/LVT cells"""
    R = _supplied_module()
    net = "module m; BUFx2_ASAP7_75t_SL u1 (); INVx1_ASAP7_75t_L u2 (); NAND2x1_ASAP7_75t_R u3 (); endmodule\n"
    flav = R.netlist_flavours(net)
    assert flav == ["R", "L", "SL"]
    t = R.refill_tcl("/d/x.odb")
    cells = t.split("filler_placement -prefix FILLER_ECO_ {")[1].split("}")[0].split()
    for f in flav:
        assert any(c.endswith("_ASAP7_75t_" + f) and c.startswith("FILLER") for c in cells), f
        assert any(c.endswith("_ASAP7_75t_" + f) and c.startswith("DECAP") for c in cells), f
    assert set(R.fill_cells_for(["SL"]).split()) <= set(cells)


def test_copied_netlist_is_writable_even_from_a_readonly_source(tmp_path):
    """HEAD-DRIVER 12-04: shutil.copy kept 6_final.v read-only so write_verilog could not overwrite it"""
    import os
    R = _supplied_module()
    src = tmp_path / "6_final.v"
    src.write_text("module m; endmodule\n")
    src.chmod(0o444)
    (tmp_path / "b").mkdir()
    dst = R.copy_writable(src, tmp_path / "b" / "6_final.v")
    assert os.access(dst, os.W_OK) and dst.read_text() == src.read_text()
    dst.write_text("rewritten\n")                                            # what write_verilog does
    assert "write_verilog /b/6_final.v" in R.write_verilog_tcl() and "WV_DONE" in R.write_verilog_tcl()
    assert "copy_writable(f, b2 / f.name)" in (Path(R.__file__)).read_text()   # the driver copies through it


def test_slot_radius_is_opt_in_and_set_before_the_insert():
    R = _supplied_module()
    assert R.drv_tcl() == R.DRV and "OT_HOLD_SLOT_RADIUS_UM" not in R.DRV
    d = R.drv_tcl(40.0)
    assert d.index("set ::env(OT_HOLD_SLOT_RADIUS_UM) 40\n") < d.index("source /ro/hold_eco_internal_insert.tcl")
    assert d.replace("set ::env(OT_HOLD_SLOT_RADIUS_UM) 40\n", "") == R.DRV


def test_insert_failure_cause_tells_stale_guide_from_frame_guard():
    a1 = "[ERROR RSZ-0074] Failed to build tree from global routes for pin x: found route to 1 pins, expected 3\nError: drv.tcl, 8 RSZ-0074\n"
    a2 = "Signal 11 received\nStack trace:\n 2# grt::GlobalRouter::getPinGridPositions(odb::dbNet*)\n 4# rsz::Resizer::makeBufferedNet(x)\n"
    b = "Error: drv.tcl, 8 S2S_FRAME_UNRELIABLE gap spread 247.8 ps over 23 ends\n"
    assert H.insert_failure_cause(a1).startswith("cause (a)")
    assert H.insert_failure_cause(a2).startswith("cause (a)")
    assert H.insert_failure_cause(b).startswith("cause (b)")
    assert H.insert_failure_cause("out of memory") == "cause not classified"
    assert "insert_failure_cause(" in SRC and "%s; %s" in SRC


def test_setup_repair_reruns_global_route_before_repair_timing():
    tcl = (HERE / "post_route_drv" / "setup_repair_insert.tcl").read_text()
    call = tcl.index("::s2s::refresh_grt $blk }")
    assert tcl.index("global_route -allow_congestion") < call < tcl.index("eval repair_timing -setup")
    assert "S2S_GRT_REFRESH 1" in tcl and "set_routing_layers -signal M2-$top" in tcl
    assert call > tcl.index("set maxp")


def test_allow_congestion_is_opt_in_and_forwarded_to_the_container():
    """AUTO-CLOSE2 12-11: OT_HEI_ALLOW_CONGESTION=N reaches the route Tcl like OT_HEI_MAX_LAYER; unset keeps the plain global_route"""
    assert '"--allow-congestion"' in SRC and '"OT_HEI_ALLOW_CONGESTION=%d" % allow_cong' in SRC
    tcl = (HERE / "post_route_drv" / "hold_eco_internal_route.tcl").read_text()
    assert "-allow_congestion" in tcl and "OT_HEI_ALLOW_CONGESTION used:" in tcl and "overflow(s) tolerated, detail route decides" in tcl
    plain = [ln for ln in tcl.splitlines() if ln.startswith("  global_route") and "-allow_congestion" not in ln]
    assert plain and "-congestion_iterations 30 -verbose" in plain[0]      # default path unchanged
    assert "exceed OT_HEI_ALLOW_CONGESTION" in tcl                          # more than N overflows still fail


def test_allow_congestion_counts_report_blocks_and_fails_closed(tmp_path):
    """run the congestion-count fragment of the route Tcl on stub reports: missing / empty / garbage reports are errors (never counted as 0),
    one block passes N=1 with the visible line, two blocks exceed N=1; a missing report is 'no congestion' only when every net has guides"""
    import shutil
    import subprocess
    if not shutil.which("tclsh"):
        return
    tcl = (HERE / "post_route_drv" / "hold_eco_internal_route.tcl").read_text()
    a = tcl.index("set hei_allow 0")
    b = tcl.index("} else {\n  global_route", a)
    stub = "proc global_route args {}\nproc net_ok {m} {return {g}}\nproc net_bad {m} {return {}}\n"
    block = "violation type: Horizontal congestion\n\tsrcs: net:n1\n\tcomment: capacity:0 usage:1 congestion:1\n"

    def go(n, text, net="net_ok"):
        rpt = tmp_path / "grt_congestion.rpt"
        pre = "set out %s\nset ::env(OT_HEI_ALLOW_CONGESTION) %s\nset selected [dict create n1 %s]\n" % (tmp_path, n, net)
        if text is not None:        # the script deletes a stale report, so the stub global_route writes it
            stub_w = "proc global_route args {set f [open %s w]; puts -nonewline $f {%s}; close $f}\n" % (rpt, text)
        else:
            stub_w = ""
        (tmp_path / "frag.tcl").write_text(pre + stub + stub_w + tcl[a:b] + "}\n")
        return subprocess.run(["tclsh", str(tmp_path / "frag.tcl")], capture_output=True, text=True)
    r = go(1, block)
    assert r.returncode == 0 and "OT_HEI_ALLOW_CONGESTION used: 1 overflow(s) tolerated, detail route decides" in r.stdout
    r = go(1, block * 2)
    assert r.returncode != 0 and "exceed OT_HEI_ALLOW_CONGESTION=1" in r.stderr
    r = go(3, block * 3)
    assert r.returncode == 0 and "used: 3 overflow(s)" in r.stdout
    for text, why in (("", "empty"), ("garbage\nnothing here\n", "unparsable"), ("\n \n", "empty")):
        r = go(1, text)
        assert r.returncode != 0 and "congestion report unusable: %s/grt_congestion.rpt (%s)" % (tmp_path, why) in r.stdout, (why, r.stdout, r.stderr)
    r = go(1, None)                 # no report, every net has guides: OpenROAD writes no file when there is no congestion
    assert r.returncode == 0 and "used: 0 overflow(s) tolerated" in r.stdout
    r = go(1, None, net="net_bad")   # no report and a net without guides: unusable, not 0
    assert r.returncode != 0 and "(missing)" in r.stdout


def test_unconnected_signal_iterm_is_skipped_not_fatal(tmp_path):
    """hd_host_e setup replay 12-11: an iterm of a moved/sized cell with no net (getNet = NULL) must be skipped and counted, a normal one selected"""
    import shutil
    import subprocess
    if not shutil.which("tclsh"):
        return
    tcl = (HERE / "post_route_drv" / "hold_eco_internal_route.tcl").read_text()
    a = tcl.index("set selected [dict create]\nset hei_unconn 0")
    b = tcl.index("# DRT-0206", a)
    stub = """
proc mt_sig {m} {return SIGNAL}
proc mt_pg {m} {return POWER}
proc it_ok {m} {switch $m getMTerm {return mt_sig} getNet {return net_a}}
proc it_nc {m} {switch $m getMTerm {return mt_sig} getNet {return NULL}}
proc it_pg {m} {switch $m getMTerm {return mt_pg} getNet {return NULL}}
proc net_a {m} {return n_a}
proc inst_x {m} {return {it_ok it_nc it_nc it_pg}}
proc blk {m name} {if {$name eq "x"} {return inst_x} else {return NULL}}
set blk blk
set names {x}
"""
    frag = stub + tcl[a:b] + 'puts "SEL [dict keys $selected]"\n'
    (tmp_path / "frag.tcl").write_text(frag)
    r = subprocess.run(["tclsh", str(tmp_path / "frag.tcl")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "OT_HEI_ROUTE skipped 2 unconnected signal iterm(s)" in r.stdout and "SEL n_a" in r.stdout


def test_retry_boxes_reject_partial_empty_and_invalid_scans():
    import pytest
    valid = dict(schema="opentallas.odb_short_scan.v1", truncated=False, shorts=1,
                 sites=[dict(bbox_um=[0, 0, 1, 1])])
    for update in [dict(truncated=True), dict(shorts=2), dict(schema="other"),
                   dict(sites=[], shorts=0), dict(sites=[{}])]:
        with pytest.raises(ValueError):
            H.retry_boxes({**valid, **update})
    for value in [True, "0", None, float("nan"), float("inf"), 2]:
        with pytest.raises(ValueError):
            H.retry_boxes({**valid, "sites": [dict(bbox_um=[value, 0, 1, 1])]})


def test_retry_boxes_on_three_real_m2_sites(tmp_path):
    """Replay clc6d66f5b's three markers against the rejected insert's three HB4 rows."""
    import subprocess
    boxes = H.retry_boxes(dict(schema="opentallas.odb_short_scan.v1", truncated=False, shorts=3,
                               sites=[dict(bbox_um=b) for b in [
                                   [438.061, 228.024, 438.179, 228.042],
                                   [436.333, 541.116, 436.379, 541.134],
                                   [440.059, 552.060, 440.123, 552.078]]]))
    base = H.drv_tcl(20)
    assert "ot_hei_retry_boxes" not in base
    driver = H.retry_driver(base, boxes)
    assignment = next(line for line in driver.splitlines() if line.startswith("set ::ot_hei_retry_boxes "))
    tcl = (HERE / "post_route_drv/hold_eco_internal_insert.tcl").read_text()
    # Exercise the actual insertion hook without an OpenDB session.
    body = tcl[:tcl.index("proc ot_hei_run")]
    hook = tcl[tcl.index("  if {[info exists ::ot_hei_retry_boxes]"):tcl.index("  set gone ")]
    script = tmp_path / "check.tcl"
    script.write_text(body + assignment + """
set rows {{227880} {541080} {551880} {552150}}
set rowh 270
set dbu 1000
set occ [dict create 227880 {{10 20}}]
""" + hook + """
foreach row $rows {
  set y [lindex $row 0]
  if {[dict exists $occ $y]} {puts "$y [dict get $occ $y]"}
}
""")
    assert subprocess.check_output(["tclsh", str(script)], text=True).splitlines() == [
        "OT_HEI retry boxes 3", "227880 {10 20} {438025 438215}",
        "541080 {436297 436415}", "551880 {440023 440159}"]


def test_insert_container_is_named_as_late_eco_like_the_route_container():
    from pathlib import Path
    common = ["docker", "run", "--rm", "-u", "1:1"]
    cmd = H.insert_cmd(common, "dp_col_h9_r1__t1/x", 42, Path("/o"), Path("/ro"), Path("/k"), None, "img")
    i = cmd.index("--name")
    assert cmd[i + 1] == H.eco_container("dp_col_h9_r1__t1/x", 42) + "-ins" and cmd[i + 1].startswith("prd-s2eco-") and cmd[i + 1].endswith("-42-ins")
    assert cmd[:5] == common and cmd.count("--name") == 1 and cmd[-5:] == ["img", H.OPENROAD, "-no_init", "-exit", "/out/drv.tcl"]
    vols = [cmd[i + 1] for i, x in enumerate(cmd) if x == "-v"]
    assert vols == ["/o/in:/in:ro", "/o/ins:/out", "/ro:/ro:ro", "/k:/work:ro"]                       # H3: exactly these four mounts, only /out writable
    assert "/o/ins:/out" in cmd and "/k:/work:ro" in cmd and "/o/in:/in:ro" in cmd and "/ro:/ro:ro" in cmd             # every mount the insert reads, read-only where it must be
    assert cmd[i + 1] != H.eco_container("dp_col_h9_r1__t1/x", 42)                      # not the route container's name: docker names are unique
    with_custom = H.insert_cmd(common, "n", 7, Path("/o"), Path("/ro"), Path("/k"), Path("/c/x.tcl"), "img")
    assert "/c:/ins_tcl:ro" in with_custom and "--name" in with_custom


def test_the_insert_run_goes_through_insert_cmd():
    src = SRC
    assert 'ins_rc = run(insert_cmd(common, a.name, os.getpid(), out, ro, kit, custom, a.image, a.max_cells_per_bin), out / "ins" / "drv.log")' in src
    assert src.count('"-exit", "/out/drv.tcl"') == 1                                      # the only place that builds the insert command


# ---- S81-COL-STAGE2 12-22: the released-net second route pass ------------------------------------------------------------------
RPT = """violation type: Short
\tsrcs: net:_22190_ net:clktrim_124_drv_n
\tbbox = (452.9110, 616.0500) - (452.9480, 616.0680) on Layer M2
violation type: Short
\tsrcs: net:clknet_leaf_18_clk_t74_regs net:u_bound.u_y.r\\[0\\]\\[254\\]
\tbbox = (735.8710, 617.6340) - (735.9350, 617.6520) on Layer M2
violation type: Short
\tsrcs: net:u_bound.u_y.r\\[0\\]\\[4\\] net:clktrim_13_drv_n
\tbbox = (736.1950, 617.5620) - (736.2320, 617.5800) on Layer M2
violation type: Short
\tsrcs: net:clktrim_1_drv_n net:clktrim_2_drv_n
\tbbox = (1.0, 1.0) - (1.1, 1.1) on Layer M2
violation type: Short
\tsrcs: net:data_a net:data_b
\tbbox = (2.0, 2.0) - (2.1, 2.1) on Layer M2
violation type: Metal Spacing
\tsrcs: inst:u_x net:clktrim_7_drv_n net:data_c
\tbbox = (3.0, 3.0) - (3.1, 3.1) on Layer M3
violation type: Short
\tsrcs: net:u_bound.rst_rl_233 net:clktrim_9_drv_n
\tbbox = (4.0, 4.0) - (4.1, 4.1) on Layer M2
"""
SEL = ["clktrim_124_drv_n", "clktrim_13_drv_n", "clktrim_1_drv_n", "clktrim_2_drv_n", "clktrim_7_drv_n", "clktrim_9_drv_n"]


def test_release_candidates_are_the_frozen_side_of_selected_vs_frozen_markers_only():
    got = H.release_candidates(RPT, SEL)
    # kept: the two data nets next to a trim net.  not: the clock net, the reset net, sel-sel, frozen-frozen, the marker with a cell pin
    assert got == ["_22190_", "u_bound.u_y.r[0][4]"]


def many(n):
    return "".join("violation type: Short\n\tsrcs: net:d%04d net:t\n\tbbox = (1, 1) - (2, 2) on Layer M2\n" % i for i in reversed(range(n)))


@pytest.mark.parametrize("n", [200, 201, 297, 2500])
def test_release_candidates_are_never_cut(n):
    assert H.release_candidates(many(n), ["t"]) == ["d%04d" % i for i in range(n)]


def test_release_extra_nets_escapes_bus_brackets_for_tcl():
    assert H.release_extra_nets(["a[1]", "b"]) == "{a\\[1\\]} {b}"


def test_relchk_ok_keeps_only_accepted_nets():
    assert H.relchk_ok("noise\nRELCHK a OK \nRELCHK b DROP direct:x/RESETN(+0)\nRELCHK c OK \n") == ["a", "c"]


def test_release_env_moves_the_route_to_pass2_and_drops_the_first_passes_resume():
    env = ["-e", "OT_HEI_IN=/out/ins.odb", "-e", "OT_HEI_CELLS=/out/c.tsv", "-e", "OT_HEI_OUT=/out/route", "-e", "OT_ECO_DRT_MAX_ITER=16",
           "-e", "OT_HEI_FREEZE_UNRELATED=1", "-e", "OT_HEI_GRT_IN=/resume/hei_grt.odb", "-v", "/x:/resume:ro"]
    got = H.release_env(env, ["a[1]"])
    assert "OT_HEI_FREEZE_UNRELATED=1" in got and "OT_HEI_GRT_IN=/resume/hei_grt.odb" not in got and "/x:/resume:ro" not in got
    assert got.count("OT_ECO_DRT_MAX_ITER=12") == 1 and "OT_ECO_DRT_MAX_ITER=16" not in got
    assert "OT_HEI_IN=/out/pass2/in.odb" in got and "OT_HEI_OUT=/out/pass2/route" in got and "OT_HEI_EXTRA_NETS={a\\[1\\]}" in got


def _fake_ins(tmp_path, rpt=RPT):
    ins = tmp_path / "ins"
    (ins / "route").mkdir(parents=True)
    (ins / "route" / "hei_drc.rpt").write_text(rpt)
    (ins / "route" / "selected_nets.txt").write_text("\n".join(SEL) + "\n")
    (ins / "route" / "hei_routed.odb").write_text("pass1")
    return ins


def _runner(ins, pass2_markers, ok=("_22190_",)):
    calls = []

    def run(cmd, log):
        calls.append((cmd, log))
        if "/ro/release_check.tcl" in cmd:
            Path(log).write_text("".join("RELCHK %s OK \n" % n for n in ok) + "RELCHK u_bound.u_y.r[0][4] DROP port\n")
        else:
            r2 = ins / "pass2" / "route"
            r2.mkdir(parents=True, exist_ok=True)
            (r2 / "hei_routed.odb").write_text("pass2")
            (r2 / "hei_drc.rpt").write_text("".join("violation type: Short\n\tsrcs: net:a net:b\n\tbbox = (1, 1) - (2, 2) on Layer M2\n" for _ in range(pass2_markers)))
            Path(log).write_text("OT_HEI_ROUTE_DONE nets 3\n")
        return 0
    return run, calls


def test_release_pass_routes_only_the_database_checked_nets_and_adopts_a_better_result(tmp_path):
    ins = _fake_ins(tmp_path)
    run, calls = _runner(ins, 0)
    rec = H.release_pass(ins, ["docker", "run"], ["-e", "OT_HEI_IN=/out/ins.odb"], Path("/ro"), Path("/kit"), "img", "openroad", run,
                         copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert rec["released"] == 1 and rec["dropped"] == 1 and rec["markers_pass1"] == 7 and rec["adopted"]
    # FROZEN-PAIR 12-25: the two pairs of frozen nets were not routed again: still open, in the count and in the report every reader takes
    assert rec["markers_not_judged"] == 2 and rec["markers_pass2"] == 2
    assert [m[2][1] for m in H.drc_markers((ins / "route" / "hei_drc.rpt").read_text())] == ["net:u_bound.u_y.r[0][254]", "net:data_b"]
    route_cmd = calls[1][0]
    own = ("clktrim_13_drv_n", "clktrim_1_drv_n", "clktrim_2_drv_n", "clktrim_7_drv_n", "clktrim_9_drv_n")
    assert "OT_HEI_EXTRA_NETS=" + " ".join("{%s}" % n for n in ("_22190_", *sorted(own))) in route_cmd and "OT_ECO_DRT_MAX_ITER=12" in route_cmd and "OT_HEI_IN=/out/pass2/in.odb" in route_cmd
    assert (ins / "route" / "hei_routed.odb").read_text() == "pass2" and (ins / "route_pass1" / "hei_routed.odb").read_text() == "pass1"
    assert (ins / "pass2" / "in.odb").read_text() == "pass1"


def test_release_pass_keeps_the_first_result_when_the_second_is_not_better(tmp_path):
    ins = _fake_ins(tmp_path)
    run, _ = _runner(ins, 7)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert "adopted" not in rec and (ins / "route" / "hei_routed.odb").read_text() == "pass1"


def test_release_pass_does_nothing_without_markers_or_without_an_accepted_net(tmp_path):
    ins = _fake_ins(tmp_path, rpt="")
    run, calls = _runner(ins, 0)
    assert H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run)["skipped"] == "no DRC markers" and not calls
    ins2 = _fake_ins(tmp_path / "b", rpt="violation type: Short\n\tsrcs: net:d net:e\n\tbbox = (1, 1) - (2, 2) on Layer M2\n")
    run2, calls2 = _runner(ins2, 0, ok=())
    rec = H.release_pass(ins2, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run2)
    assert "skipped" in rec and not calls2                # two frozen nets: no second route


def test_release_pass_frees_every_net_the_markers_name_and_says_so(tmp_path, capsys):
    names = ["d%04d" % i for i in range(297)]               # as many as col_h9_r1 pv4ef1b59c needed
    ins = _fake_ins(tmp_path, rpt=many(297))
    (ins / "route" / "selected_nets.txt").write_text("t\n")
    run, calls = _runner(ins, 0, ok=names)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert (ins / "pass2" / "rel_in.txt").read_text().split() == names
    assert "OT_HEI_EXTRA_NETS=" + " ".join("{%s}" % n for n in names) in calls[1][0]
    assert (rec["candidates"], rec["released"], rec["dropped"], rec["markers_not_judged"], rec["markers_pass2"]) == (297, 297, 0, 0, 0)
    assert "297 frozen net(s) to release, 297 released, 0 refused" in capsys.readouterr().out


def test_release_pass_stops_before_a_list_no_command_can_hold(tmp_path, capsys):
    ins = _fake_ins(tmp_path, rpt=many(20000))
    (ins / "route" / "selected_nets.txt").write_text("t\n")
    run, calls = _runner(ins, 0, ok=["d%04d" % i for i in range(20000)])
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert "20000 nets to route again" in rec["skipped"] and "STOP, 20000 nets" in capsys.readouterr().out and "adopted" not in rec
    assert len(calls) == 1 and (ins / "route" / "hei_routed.odb").read_text() == "pass1" and H.drc_markers((ins / "route" / "hei_drc.rpt").read_text())


CLOCK_PAIR = "violation type: Short\n\tsrcs: net:clknet_leaf_20_clk net:u_y.r\\[0\\]\\[227\\]\n\tbbox = (195.2230, 177.7320) - (195.2510, 177.7500) on Layer M2\n"


def test_a_short_against_a_clock_net_gets_the_own_net_routed_again(tmp_path):
    """S81-COL col_h9_r1 pv152ea348: pass 1 reported this short, pass 2 fixed both nets and reported 0, the short scan found it"""
    ins = _fake_ins(tmp_path, rpt=CLOCK_PAIR)
    (ins / "route" / "selected_nets.txt").write_text("u_y.r\\[0\\]\\[227\\]\n")
    run, calls = _runner(ins, 0)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert len(calls) == 1 and "OT_HEI_EXTRA_NETS={u_y.r\\[0\\]\\[227\\]}" in calls[0][0]
    assert rec["own_nets_again"] == 1 and rec["markers_pass2"] == rec["markers_not_judged"] == 0 and rec["adopted"]


def test_a_frozen_net_the_database_check_drops_gets_its_partner_routed_again(tmp_path):
    ins = _fake_ins(tmp_path, rpt="violation type: Short\n\tsrcs: net:u_bound.u_y.r\\[0\\]\\[4\\] net:clktrim_13_drv_n\n\tbbox = (1, 1) - (2, 2) on Layer M2\n")
    run, calls = _runner(ins, 0, ok=())
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert "OT_HEI_EXTRA_NETS={clktrim_13_drv_n}" in calls[1][0] and rec["dropped"] == 1 and rec["markers_pass2"] == 0


DIE_SPOT = "violation type: Cut Short\n\tsrcs: obstruction:  net:u_bound_u_u_t3_ck_cb1_tree\n\tbbox = (699.9960, 84.1080) - (700.0200, 84.1320) on Layer V4\n"


def test_an_own_net_on_a_die_spot_is_routed_again_a_clock_net_too(tmp_path):
    """S81-COL col_h9_r1 pv152ea348: the clock via at (699.996, 84.108) stayed on the blocked spot, the final report said 0"""
    ins = _fake_ins(tmp_path, rpt=DIE_SPOT)
    (ins / "route" / "selected_nets.txt").write_text("u_bound_u_u_t3_ck_cb1_tree\n")
    run, calls = _runner(ins, 0)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert len(calls) == 1 and "OT_HEI_EXTRA_NETS={u_bound_u_u_t3_ck_cb1_tree}" in calls[0][0]
    assert (rec["own_nets_again"], rec["markers_not_judged"], rec["markers_pass2"]) == (1, 0, 0) and rec["adopted"]


def test_a_frozen_net_on_a_die_spot_stays_in_the_final_report(tmp_path):
    ins = _fake_ins(tmp_path, rpt=DIE_SPOT + CLOCK_PAIR)
    (ins / "route" / "selected_nets.txt").write_text("u_y.r\\[0\\]\\[227\\]\n")                     # the clock net on the spot is not the ECO's own
    run, _ = _runner(ins, 0)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert rec["adopted"] and (rec["markers_not_judged"], rec["markers_pass2"]) == (1, 1)
    assert (ins / "route" / "hei_drc.rpt").read_text() == DIE_SPOT
    alone = _fake_ins(tmp_path / "b", rpt=DIE_SPOT)                                                    # nothing to route again: the first report stays as it is
    rec = H.release_pass(alone, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run)
    assert "adopted" not in rec and (alone / "route" / "hei_drc.rpt").read_text() == DIE_SPOT


def test_a_marker_is_not_counted_twice_and_the_pieces_are_the_report():
    assert "".join(H.marker_blocks(RPT)) == RPT and len(H.marker_blocks(RPT)) == len(H.drc_markers(RPT)) == 7
    assert H.unjudged_markers(RPT, ["data_b"]) == [b for b in H.marker_blocks(RPT) if "net:data_a" not in b]


def test_main_runs_the_release_pass_after_the_frozen_route_only():
    """the route step calls release_pass only when --release-pass and the freeze are on, and before the obstruction check"""
    i = SRC.index("if a.release_pass and freeze:")
    assert i < SRC.index('obs_out = obstructions(out / "ins" / "route", "hei_routed.odb")', i - 200)


# ---- ASK-FLOOR 12-24: a hold-ECO launch below 95 GB is refused (the route peaks 83-92 GiB; a 60 GB ask died at 82.9 GiB) ----
def _cgroup(tmp_path, own_max, parent_max="max"):
    root = tmp_path / "cg"
    own = root / "system.slice" / "oth-1.scope"
    own.mkdir(parents=True)
    (own / "memory.max").write_text(own_max + "\n")
    (own.parent / "memory.max").write_text(parent_max + "\n")
    (tmp_path / "proc_cgroup").write_text("0::/system.slice/oth-1.scope\n")
    return str(tmp_path / "proc_cgroup"), str(root)


def test_own_memory_limit_reads_the_scope_and_walks_up_when_unlimited(tmp_path):
    pc, root = _cgroup(tmp_path, str(60 * 2**30))
    assert abs(H.own_memory_limit_gb(pc, root) - 60.0) < 1e-6
    (tmp_path / "b").mkdir()
    pc, root = _cgroup(tmp_path / "b", "max", str(120 * 2**30))
    assert abs(H.own_memory_limit_gb(pc, root) - 120.0) < 1e-6
    assert H.own_memory_limit_gb(str(tmp_path / "missing"), str(tmp_path)) is None     # unreadable = unknown, never a refusal


def test_ask_floor_refuses_60_passes_100_and_unknown():
    assert "refusing" in H.check_ask_floor(60.0, environ={})
    assert H.check_ask_floor(100.0, environ={}) is None
    assert H.check_ask_floor(95.0, environ={}) is None
    for gib in (89, 90, 91, 92, 93, 94):
        assert "refusing" in H.check_ask_floor(float(gib), environ={}), gib
    assert H.check_ask_floor(95.0, environ={}) is None and H.check_ask_floor(100.0, environ={}) is None
    assert H.HOLD_ECO_ASK_FLOOR_GB * 2**30 == 102005473280


def test_ask_floor_override_needs_a_reason_and_is_logged(capsys):
    assert "refusing" in H.check_ask_floor(30.0, environ={"OT_HEI_ALLOW_SMALL_ASK": "  "})
    assert H.check_ask_floor(30.0, environ={"OT_HEI_ALLOW_SMALL_ASK": "small db t49, peak 12 GB"}) is None
    out = capsys.readouterr().out
    assert "ASK-FLOOR override: ask 30 GiB" in out and "small db t49, peak 12 GB" in out


def test_main_refuses_a_60_gb_launch_before_doing_anything(monkeypatch, tmp_path):
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 60.0)
    monkeypatch.delenv("OT_HEI_ALLOW_SMALL_ASK", raising=False)
    argv = ["--base", str(tmp_path), "--kit", str(tmp_path), "--name", "x", "--out", str(tmp_path / "out")]
    try:
        H.main(argv)
        raise AssertionError("main accepted a 60 GB ask")
    except SystemExit as e:
        assert "refusing, this job's memory limit is 60.0 GiB" in str(e)
    assert not (tmp_path / "out").exists()


def test_ask_floor_through_the_cgroup_read_in_gib(tmp_path):
    for n, gib in enumerate((60, 89, 94, 95, 100)):
        d = tmp_path / str(n)
        d.mkdir()
        pc, root = _cgroup(d, str(gib * 2**30))
        refused = H.check_ask_floor(H.own_memory_limit_gb(pc, root), environ={})
        assert (refused is not None) == (gib < 95), (gib, refused)


def test_dry_run_is_not_checked_even_at_60_gib(monkeypatch, tmp_path):
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 60.0)
    monkeypatch.delenv("OT_HEI_ALLOW_SMALL_ASK", raising=False)
    argv = ["--base", str(tmp_path / "nobase"), "--kit", str(tmp_path), "--name", "x", "--out", str(tmp_path / "out"), "--dry-run"]
    try:
        H.main(argv)
    except SystemExit as e:
        assert "refusing, this job's memory limit" not in str(e)     # it got past the floor and stopped on the missing base


def test_unknown_limit_stays_fail_open_but_says_the_check_was_skipped(capsys):
    assert H.check_ask_floor(None, environ={}) is None
    out = capsys.readouterr().out
    assert "ASK-FLOOR check skipped" in out and "unreadable or unlimited" in out


@pytest.mark.parametrize("scale", (1.0, 1e12))
@pytest.mark.parametrize("slacks", ((20.0, 700.0), (700.0, 20.0)))
def test_an_endpoint_of_two_path_groups_has_the_room_of_its_worst_row(tmp_path, slacks, scale):
    """12-25, sle_hc2 pv0d63d22b: ep_tt.tsv holds one row per endpoint and path group; the last one won, 693.55 instead of 262.91"""
    (tmp_path / "tt").mkdir()
    (tmp_path / "ff").mkdir()
    tt = tmp_path / "tt" / "ep_tt.tsv"
    tt.write_text("endpoint\ttt_setup_slack_ps\n" + "".join(f"u_a/D\t{s * scale}\n" for s in slacks) + f"u_b/D\t{300.0 * scale}\n")
    (tmp_path / "ff" / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\nu_a/D\tu_s/Q\treg\treg\t-5.0\n")
    assert H.supplied_room(tt, [("u_a/D", 1)], 0.0, 40.0) and not H.supplied_room(tt, [("u_b/D", 1)], 0.0, 40.0)
    assert H.merge_endpoints(tmp_path, tmp_path / "m.tsv") == 1
    assert (tmp_path / "m.tsv").read_text().splitlines()[1].split("\t")[5] == "20.000"


def test_a_marker_the_second_route_reports_itself_is_counted_once(tmp_path):
    pair = "violation type: Short\n\tsrcs: net:a net:b\n\tbbox = (1, 1) - (2, 2) on Layer M2\n"      # what _runner's second route reports
    ins = _fake_ins(tmp_path, rpt=CLOCK_PAIR.replace("u_y.r\\[0\\]\\[227\\]", "clktrim_1_drv_n") + pair)
    run, _ = _runner(ins, 1)
    rec = H.release_pass(ins, [], [], Path("/ro"), Path("/kit"), "img", "openroad", run, copy=lambda s, d: Path(d).write_text(Path(s).read_text()))
    assert rec["markers_not_judged"] == 1 and rec["markers_pass2"] == 1 and (ins / "route" / "hei_drc.rpt").read_text() == pair

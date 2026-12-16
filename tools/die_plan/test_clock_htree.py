"""CLK-ARMD-ADOPT 12-04: clock arm D (one feed pin + H-tree trunk + tap drivers + pads) as the reusable region clock tool.
Plan knob clock.htree (opt-in per listed type, default off) -> re-based vclk, tap target kept, kit files; the tcl pure procs
(clock_htree.tcl) are cross-checked against the python reference with tclsh."""
import json
import random
import shutil
import subprocess
from pathlib import Path

import pytest

import clock_htree as CH
import gen_phys
import schema

HERE = Path(__file__).parent
HT = dict(types=["src"], trunk_tt_ps=1137.5, trunk_ff_ps=850.0, window_ps=22.0)


def _raw(htree=None, tap_window=None):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    if htree is not None:
        raw["clock"]["seam_hold"] = dict(sender_ps=25, seam_ps=80)
    if htree is not None:
        raw["clock"]["htree"] = htree
    if tap_window:
        raw["clock"]["seam_hold"] = dict(sender_ps=25, seam_ps=80)
        raw["clock"]["tap_window"] = dict(window_ps=tap_window)
    return raw


def test_default_off_byte_identical():
    P = schema.Plan(_raw())
    assert gen_phys.htree_cfg(P, "src") is None
    ib = gen_phys.insertion_binding(P, "src")
    assert "tap_tt" not in ib and ib["tt"] == 250
    assert "vclk" not in gen_phys.clock_phase_tcl(P, "src", before_cts=True)
    assert "htree" not in gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src")).lower()


def test_only_listed_types():
    P = schema.Plan(_raw(HT))
    assert gen_phys.htree_cfg(P, "src")["feed_pin"] == "clkr"
    assert gen_phys.htree_cfg(P, "mid") is None
    assert gen_phys.insertion_binding(P, "mid")["tt"] == 250


def test_vclk_rebased_and_tap_target_kept():
    P = schema.Plan(_raw(HT))
    ib = gen_phys.insertion_binding(P, "src")
    assert ib["tt"] == pytest.approx(250 + 1137.5)
    assert ib["tap_tt"] == 250 and ib["tap_ff"] == pytest.approx(ib["ff"] - 850.0)
    assert 0 < ib["ff"] <= ib["tt"]
    assert "assumed" in ib["basis"]["ff"] and "htree" in ib["basis"]["tt"]
    s = gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src"))
    assert f"set_clock_latency -source {gen_phys.t_lib(ib['tt']):.4f} [get_clocks vclk]" in s
    st = gen_phys.htree_stage_vclk_tcl(P, "src")
    assert f"set_clock_latency -source {gen_phys.t_lib(250):.4f} [get_clocks vclk]" in st
    assert st in gen_phys.clock_phase_tcl(P, "src", before_cts=True)
    assert gen_phys.htree_stage_vclk_tcl(P, "mid") == ""


def test_config_validation():
    assert CH.cfg({}, "src") is None
    for bad in (dict(HT, trunk_tt_ps=0), dict(HT, trunk_ff_ps=2000.0), dict(HT, feed_pin="a b"), dict(HT, pad_step_ps=0)):
        with pytest.raises(ValueError):
            CH.cfg({"htree": bad}, "src")
    assert schema.validate_structure(_raw(HT)) == []
    assert schema.validate_structure(_raw(dict(HT, bogus=1)))
    assert schema.validate_structure(_raw(dict(types=["src"], trunk_tt_ps=1137.5, trunk_ff_ps=850.0)))   # window_ps required


def test_window_is_the_measured_tap_spread_not_the_plan_window():
    """the trunk replaces the per-port window: IO delays / hold gate price window_ps of listed types; others keep tap_window."""
    P = schema.Plan(_raw(HT, tap_window=93.0))
    assert gen_phys.tap_window_ps(P, "src") == 22.0
    assert gen_phys.tap_window_ps(P, "mid") == 93.0
    assert gen_phys.tap_window_io_shift(P, "src") == (-22.0, 22.0)
    s = gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src"))
    io = gen_phys.IO_BUDGET * gen_phys.t_lib(P.die["period_ps"])
    assert f"set_input_delay -max {io - 22.0:.4f} -clock vclk " in s
    with pytest.raises(ValueError, match="seam_hold"):
        raw = _raw(HT)
        del raw["clock"]["seam_hold"]
        gen_phys.tap_window_ps(schema.Plan(raw), "src")


def test_vclk_corner_skips_gone_tap_ports():
    t = (HERE / "vclk_corner.tcl").read_text()
    assert "OT_HTREE" in t and "skipped: clock.htree" in t


def test_htree_type_ignores_per_port_and_offset_forms():
    """a trunk type has ONE flat measured window: the plan's per-port window table / offset table do not apply to it."""
    raw = _raw(HT, tap_window=93.0)
    raw["clock"]["tap_window"]["per_port_ps"] = {"src": {"clk": 70.0}, "mid": {"clk": 70.0}}
    P = schema.Plan(raw)
    assert gen_phys.tap_window_port_table(P, "src") == {} and gen_phys.tap_offset_table(P, "src") == {}
    assert gen_phys.tap_window_port_table(P, "mid") == {"clk": 70.0}
    assert gen_phys.tap_window_ps(P, "src") == 22.0 and gen_phys.tap_window_max_ps(P, "src") == 22.0
    assert gen_phys.tap_window_ps(P, "mid") == 93.0


def test_env_lines_keep_tap_target_separate():
    P = schema.Plan(_raw(HT))
    h = gen_phys.htree_cfg(P, "src")
    e = CH.env_lines(h, gen_phys.insertion_binding(P, "src"), [10, 20])
    assert "export OT_HTREE = 1" in e and "export OT_HTREE_FEED_UM = 10 20" in e
    assert not any("OT_TAP_TARGET_PS" in x for x in e)
    assert "export OT_HTREE_TRUNK_PS = 1137.5" in e


def test_cts_post_hook_anchor_unique():
    body = (HERE / "cts_post.tcl").read_text()
    assert body.count("uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]\n") == 1
    assert (HERE / "clock_htree.tcl").exists()


# ---- tcl <-> python parity ---------------------------------------------------------------------------------------------------
tclsh = shutil.which("tclsh")
needs_tcl = pytest.mark.skipif(tclsh is None, reason="tclsh missing")


def _tcl(script):
    out = subprocess.run([tclsh], input=f"source {HERE / 'clock_htree.tcl'}\n" + script, capture_output=True, text=True, check=True)
    return out.stdout


@needs_tcl
def test_tree_parity_random():
    rnd = random.Random(7)
    for npts in (1, 2, 3, 7, 16, 94):
        pts = [(f"t{i}", rnd.randrange(0, 1400000), rnd.randrange(0, 1200000)) for i in range(npts)]
        py_nodes, py_leaves = CH.flatten(CH.tree(pts))
        tpts = " ".join("{%s %d %d}" % p for p in pts)
        out = _tcl(f"set f [ot_ht_flatten [ot_ht_tree {{{tpts}}} 0]]\nputs [lindex $f 0]\nputs [lindex $f 1]\n").splitlines()
        tcl_nodes = [tuple(int(x) for x in n.split()) for n in _lists(out[0])]
        tcl_leaves = [(n.split()[0], int(n.split()[1]), int(n.split()[2])) for n in _lists(out[1])]
        assert tcl_nodes == py_nodes
        assert tcl_leaves == py_leaves
        assert len(py_nodes) == npts - 1                       # binary tree: leaves - 1 node buffers


def _lists(line):
    """split a tcl list of {a b c} words"""
    out, depth, cur = [], 0, ""
    for c in line.strip():
        if c == "{":
            depth += 1
            if depth == 1:
                cur = ""
                continue
        if c == "}":
            depth -= 1
            if depth == 0:
                out.append(cur)
                continue
        if depth:
            cur += c
    return out


def test_arm_d_shape_94_taps_depth_7():
    """arm D of col_h9_r1 pv0bab1162: 94 taps -> 93 node buffers, binary depth 7 (plus the root buffer and the tap driver)."""
    rnd = random.Random(1)
    pts = [(f"t{i}", rnd.randrange(0, 10**6), rnd.randrange(0, 10**6)) for i in range(94)]
    nodes, leaves = CH.flatten(CH.tree(pts))
    assert len(nodes) == 93 and len(leaves) == 94
    assert max(d for _n, _p, d in leaves) == 7


@needs_tcl
def test_pad_update_parity_and_convergence():
    cur = {"a": 600.0, "b": 700.5, "c": 560.2, "d": 650.0}
    lp = {"a": 0.0, "b": -53.17, "c": -215.39}
    k = {n: 0 for n in cur}
    tb, nk, mr = CH.pad_update(cur, lp, k, 22.0)
    out = _tcl("set r [ot_ht_pad_update {a 600.0 b 700.5 c 560.2 d 650.0} {a 0.0 b -53.17 c -215.39} {a 0 b 0 c 0 d 0} 22.0]\n"
               "puts [lindex $r 0]\nputs [lindex $r 1]\nputs [lindex $r 2]\n").splitlines()
    assert float(out[0]) == pytest.approx(tb)
    assert dict(zip(out[1].split()[::2], map(int, out[1].split()[1::2]))) == nk
    assert float(out[2]) == pytest.approx(mr)
    # the pads equalise arrival - L_p to within half a step
    new = {n: cur[n] + 22.0 * nk[n] for n in cur}
    eff = [new[n] - lp.get(n, 0.0) for n in cur]
    assert max(eff) - min(eff) <= 22.0 / 2 + 1e-9 + 22.0 * 0  # rounding residual only
    assert all(v >= 0 for v in nk.values())


_SDC = ["current_design x",
        "create_clock -name clk -period 833.0000 \\",
        "    [list [get_ports {clk}]\\",
        "          [get_ports {clk_c0}]\\",
        "          [get_ports {clk_t1}]]",
        "set_clock_uncertainty -setup 0.0000 clk",
        "create_clock -name vclk -period 833.0000 ",
        "set_clock_latency -source 450.0000 [get_clocks {vclk}]",
        "set_clock_latency -source -late -184.5700 -clock [get_clocks {clk}] [get_ports {clk_c0}]",
        "set_clock_latency -source -early -93.0000 -clock [get_clocks {clk}] [get_ports {clk_t1}]",
        "create_clock -name fclk -period 833.0000 [get_ports {fclk_o}]",
        "set_clock_latency -source -early -5.0000 -clock [get_clocks {fclk}] [get_ports {fclk_o}]",
        "set_input_delay 1 -clock [get_clocks {vclk}] [get_ports {clk_sel}]"]


def test_sdc_rewrite_python():
    out = CH.sdc_rewrite(_SDC, "clkr", "833.0000", "1587.5000")
    assert "create_clock -name clk -period 833.0000 [get_ports {clkr}]" in out
    assert not any("clk_c0" in x or "clk_t1" in x for x in out)
    assert "set_clock_latency -source 1587.5000 [get_clocks {vclk}]" in out
    assert "create_clock -name fclk -period 833.0000 [get_ports {fclk_o}]" in out
    assert any("fclk}] [get_ports {fclk_o}]" in x for x in out)         # edge clock latency untouched
    assert any("clk_sel" in x for x in out)                              # a non-tap port with a clk_ prefix survives


@needs_tcl
def test_sdc_rewrite_tcl_matches_python():
    py = CH.sdc_rewrite(_SDC, "clkr", "833.0000", "1587.5000")
    lines = "\n".join(_SDC).replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("[", "\\[").replace("]", "\\]").replace("$", "\\$").replace('"', '\\"')
    out = _tcl(f'set L [split "{lines}" "\\n"]\n'
               'foreach l [ot_ht_sdc_rewrite $L clkr 833.0000 1587.5000 {^clk(_t[0-9]+|_c[0-9]+)?$}] { puts $l }\n')
    assert out.splitlines() == py


def test_plan_event_lists_exact_types_and_records_rebase(tmp_path):
    import plan_htree_event as PE
    raw = _raw()
    raw["clock"]["seam_hold"] = dict(sender_ps=25, seam_ps=80)
    out, rows = PE.apply(raw, ["src"], 1137.5, 895.5, 22.0)
    assert out["clock"]["htree"]["types"] == ["src"] and "htree" not in raw["clock"]
    assert rows == [dict(type="src", base_tt=250.0, base_ff=pytest.approx(202.5), vclk_tt=1387.5, vclk_ff=pytest.approx(1098.0))]
    assert "TT 250->1387.5" in out["clock"]["htree"]["note"] and "assumed" in out["clock"]["htree"]["note"]
    with pytest.raises(ValueError, match="not in the plan"):
        PE.apply(raw, ["nope"], 1137.5, 895.5, 22.0)
    with pytest.raises(ValueError, match="already"):
        PE.apply(out, ["src"], 1137.5, 895.5, 22.0)
    # variants are not swept in: a pattern is not a type name
    with pytest.raises(ValueError):
        PE.apply(raw, ["s.*"], 1137.5, 895.5, 22.0)


def _kit(tmp_path):
    for f in ("cts_post.tcl", "tapbal_grt.tcl"):
        shutil.copyfile(HERE / f, tmp_path / f)
    return tmp_path


def test_hook_goes_after_the_grt_tap_prepass_when_the_kit_runs_it(tmp_path):
    P = schema.Plan(_raw(HT))
    kd = _kit(tmp_path)
    before_cts = (kd / "cts_post.tcl").read_text()
    gen_phys.install_htree(P, "src", {"clock": {"tap_grt_pre": True}}, kd)
    tb = (kd / "tapbal_grt.tcl").read_text()
    assert tb.count("source [file join $tg_dir clock_htree.tcl]") == 1
    assert tb.index("clock_htree.tcl") > tb.index("pinreg_pad.tcl") and tb.index("clock_htree.tcl") < tb.index("write_db")
    assert "OT_HTREE_WRITE_SDC" in tb and (kd / "cts_post.tcl").read_text() == before_cts
    assert (kd / "clock_htree.tcl").exists()
    # tapbal_grt.tcl is an OPTIONAL stage-1 step for stage1_fast.py, and the trunk is not: a guard at the top of the
    # file would skip the trunk and its 4_cts.sdc with it, and the run would report that kit as a plain CTS result
    import importlib.util
    spec = importlib.util.spec_from_file_location("stage1_fast", HERE.parent / "autopilot" / "stage1_fast.py")
    S1F = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(S1F)
    assert S1F.HOOKS["tapbal_grt.tcl"][2] in S1F.OPTIONAL_GROUPS
    assert S1F.mandatory_steps("tapbal_grt.tcl", tb) == ["CLK-ARMD-ADOPT: arm-D clock trunk + 4_cts.sdc (never skipped in stage 1)"]


def test_hook_goes_into_cts_post_without_the_prepass(tmp_path):
    P = schema.Plan(_raw(HT))
    kd = _kit(tmp_path)
    before = (kd / "tapbal_grt.tcl").read_text()
    gen_phys.install_htree(P, "src", {"clock": {"tap_grt_pre": False}}, kd)
    body = (kd / "cts_post.tcl").read_text()
    assert body.index("clock_htree.tcl") < body.index("pg_connect.tcl") and body.count("clock_htree.tcl") == 1
    assert (kd / "tapbal_grt.tcl").read_text() == before


def test_tap_passes_survive_the_trunk_and_pad_to_the_base_bound():
    assert "findInst trunk_root" in (HERE / "tap_balance.tcl").read_text()
    pp = (HERE / "pinreg_pad.tcl").read_text()
    assert "OT_HTREE_TAP_VCLK" in pp and "$::env(OT_VCLK_TT)" in pp


def test_config_mk_exports_base_and_rebased_vclk():
    P = schema.Plan(_raw(HT))
    ib = gen_phys.insertion_binding(P, "src")
    e = CH.env_lines(gen_phys.htree_cfg(P, "src"), ib)
    assert "export OT_HTREE_REPORT = /work/htree_taps.tsv" in e
    src = (HERE / "gen_phys.py").read_text()
    assert "export OT_HTREE_TAP_VCLK" in src and "export OT_HTREE_VCLK" in src
    assert "OT_TAP_TARGET_PS = {ib.get('tap_tt', ib['tt']):g}" in src


@needs_tcl
def test_tap_balance_skips_cleanly_behind_a_trunk():
    """tapbal_grt / post-GRT passes re-source tap_balance.tcl: with the trunk in the db it must report and return, not fail."""
    script = ("namespace eval ord {}\nproc ord::get_db_block {} { return blk }\nproc blk {args} { return obj1 }\n"
              f"source {HERE / 'tap_balance.tcl'}\nputs \"after $::tb_added\"\n")
    out = subprocess.run([tclsh], input=script, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert "OT_TAP_BALANCE skipped: clock.htree" in out.stdout and "after 0" in out.stdout

"""kv3_hub_Wi host parent: the boot pulse and the reset glue, exercised on the lines the generator writes (Icarus)."""
import copy
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_hubwi_parent_stations as P  # noqa: E402

WI = ROOT / "physical/die_plan/qwen_kvsys/bind/kv_host_wi"
RTL = [ROOT / "rtl/qwen_sys/ot_qwen_sys_rst_seq.sv", ROOT / "rtl/qwen_sys/reset_tree_20261013/qkd_hubwi_rst_glue.sv"]
SPEC = json.loads((WI / "parent_stations_spec.json").read_text())


def gen(spec):
    return P.generate((WI / "parent_src.sv").read_text(), WI / "wrappers_s", spec)[0]


@pytest.fixture(scope="module")
def parent():
    return gen(SPEC)


def without(spec, glue=False, boot_reset=False):
    s = copy.deepcopy(spec)
    if glue:
        s.pop("reset_glue")
    if boot_reset:
        for r in s["reset_relays"]:
            for f in r.get("follow", []):
                f.pop("reset", None)
    return s


def chk(cond, what):
    return f'    if (({cond}) !== 1\'b1) begin $display("GLUE_BAD {what}"); $finish; end'


RENEW = [
    "    irr = 1; repeat (2) @(posedge clk);", chk("boot_image_ready", "image ready does not pass"),
    "    phy_rx_v_w = 1; tsoft = cyc; soft_r = 1; repeat (4) @(posedge clk); soft_r = 0; repeat (1300) @(posedge clk);",
    chk("tfall < tsoft && link_rst_n && !die_rst_n && !kvrg_start_ok", "link reset during traffic on W, or die reset not at once"),
    "    phy_rx_v_w = 0; phy_rx_v_e = 1; repeat (1300) @(posedge clk);", chk("tfall < tsoft && link_rst_n", "link reset during traffic on E"),
    "    phy_rx_v_e = 0; phy_tx_v = 1; repeat (1300) @(posedge clk);", chk("tfall < tsoft && link_rst_n", "link reset during own traffic"),
    "    phy_tx_v = 0; boot(2); repeat (4) @(posedge clk);",
    chk("tfall - tbusy > 1000 && tfall - tbusy < 1100", "no link reset, or not after the quiet wait"),
    chk("hmin > 2047", "HBM reset too short: stale link_up"), chk("!kvrg_drain_timeout", "drain fault without a loss"),
    chk("!boot_image_ready", "old image ready level passed"),
    "    irr = 0; repeat (3) @(posedge clk); irr = 1; repeat (2) @(posedge clk);", chk("boot_image_ready", "new image ready blocked"),
]


def bench(tmp, text, name):
    """the sequencer of the prompt core plus the parent's own relay / glue lines; a cold boot and one renewed reset.  With the glue the
    renewed reset is asked for while the link still carries words on phy_rx_v_w, phy_rx_v_e and phy_tx_v in turn (1,300 clocks each)"""
    if not shutil.which("iverilog"):
        pytest.skip("iverilog is not installed")
    glue = "u_kvrg" in text
    nets = r"kvhw_rr_(?:link|die|hbm)_rst_n|kvhw_fl_boot_go|kvrg_"
    decl = [ln for ln in text.splitlines() if re.match(rf"  wire (\[[^\]]*\] )?(?:{nets})\w*;", ln)]
    cells = [ln for ln in text.splitlines() if re.match(rf"  (?:kvhw_rflop u_(?:{nets})|\(\* keep = \"true\" \*\) qkd_hubwi_rst_glue )", ln)]
    assert len(cells) > 8
    core = lambda n: f"kvrg_core_{n}" if glue else f"kvhw_rr_{n}_raw"  # noqa: E731
    flop = re.search(r"^module kvhw_rflop.*?^endmodule", text, re.M | re.S)[0]
    tb = "\n".join([
        "`timescale 1ns/1ps", "module tb;", "  reg clk = 0; always #0.5 clk = ~clk;", "  wire ck_csr = clk;",
        "  reg por_n = 0, soft_r = 0; reg [1:0] link_up = 0; reg phy_tx_v = 0, phy_rx_v_w = 0, phy_rx_v_e = 0;",
        "  wire kvhw_rr_host_rst_n_comb = por_n; wire link_rst_n, hbm_rst_n, die_rst_n, boot_go, sys_ready, bf;" + (" wire boot_image_ready;" if glue else ""),
        "  reg [7:0] bd = 0; integer cyc = 0, tgo = 0, n = 0, bad = 0, i; reg wait_ans = 0;", *decl,
        "" if glue else "  wire kvrg_start_ok = 1'b1;",
        "  reg irr = 0; assign kvrg_image_ready_raw = irr;" if glue else "  wire boot_image_ready = 1'b0;",
        "  integer tfall = -1, tsoft = 0, tbusy = 0, hlow = 0, hmin = 1000000; reg lr_d = 0, seen = 0;",
        "  always @(posedge clk) begin lr_d <= link_rst_n; if (lr_d && !link_rst_n) tfall <= cyc; if (phy_tx_v || phy_rx_v_w || phy_rx_v_e) tbusy <= cyc;",
        "    if (!hbm_rst_n) hlow <= hlow + 1; else begin if (hlow != 0 && seen && hlow < hmin) hmin <= hlow; hlow <= 0; seen <= 1; end end",
        "  ot_qwen_sys_rst_seq #(.NL(2), .ND(8), .T_LINK(20000), .T_HBM(4000)) u_core (.clk(clk), .por_n(por_n), .soft_rst(soft_r), "
        f".link_up({'kvrg_core_link_up' if glue else 'link_up'}), .boot_done(bd), .boot_ok(bd), .host_rst_n(), .link_rst_n({core('link_rst_n')}), "
        f".hbm_rst_n(kvhw_rr_hbm_rst_n_raw), .boot_go(kvhw_fl_boot_go_raw), .die_rst_n({core('die_rst_n')}), .sys_ready(sys_ready), .boot_fault(bf), "
        ".boot_state(), .boot_err(), .boot_cycles());", *cells,
        "  // the HBM side answers 100 clocks after the pulse; its reset clears the answer",
        "  always @(posedge clk) begin cyc <= cyc + 1; if (!hbm_rst_n) begin bd <= 0; wait_ans <= 0; end",
        "    else if (boot_go) begin wait_ans <= 1; tgo <= cyc; n <= n + 1; end else if (wait_ans && cyc == tgo + 100) bd <= 8'hff;",
        "    if (kvrg_start_ok && !die_rst_n && cyc > 20 && " + ("1" if glue else "0") + ") bad <= bad + 1; end",
        "  task boot(input integer k); begin for (i = 0; i < 30000 && !(sys_ready && die_rst_n && kvrg_start_ok) && !bf; i = i + 1) @(posedge clk);",
        "    if (!(sys_ready && die_rst_n && kvrg_start_ok) || n != k || bad != 0) begin $display(\"BOOT_STUCK boot %0d pulses %0d fault %b bad %0d\", k, n, bf, bad); $finish; end end endtask",
        "  initial begin repeat (20) @(posedge clk); por_n = 1; repeat (60) @(posedge clk); link_up = 3; boot(1);",
        "    repeat (200) @(posedge clk);", *(RENEW if glue else ["    soft_r = 1; repeat (4) @(posedge clk); soft_r = 0; repeat (20) @(posedge clk); boot(2);"]),
        "    $display(\"BOOT_OK\"); $finish; end",
        "endmodule", flop])
    f = tmp / f"{name}.sv"
    f.write_text(tb)
    libs = [x for x in (ROOT / "rtl").rglob("*.sv") if re.search(r"^module\s+(ot_reset_sync|ot_qwen_rst_root)\b", x.read_text(errors="ignore"), re.M)]
    one = {}
    for x in libs:
        for m in re.findall(r"^module\s+(ot_reset_sync|ot_qwen_rst_root)\b", x.read_text(errors="ignore"), re.M):
            one.setdefault(m, x)
    src = [str(x) for x in dict.fromkeys([f, *RTL, *one.values()])]
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(tmp / f"{name}.vvp"), *src], check=True, capture_output=True, text=True)
    return subprocess.run(["vvp", "-n", str(tmp / f"{name}.vvp")], capture_output=True, text=True, timeout=300).stdout


def test_bound_parent_is_current(parent):
    assert parent == (WI / "parent.sv").read_text()


def test_boots_cold_and_again(tmp_path, parent):
    assert "BOOT_OK" in bench(tmp_path, parent, "new")


def test_pulse_survives_without_the_glue(tmp_path):
    assert "BOOT_OK" in bench(tmp_path, gen(without(SPEC, glue=True)), "noglue")


@pytest.mark.parametrize("glue", [True, False])
def test_control_pulse_reset_by_die_reset_is_lost(tmp_path, glue):
    out = bench(tmp_path, gen(without(SPEC, glue=glue, boot_reset=True)), "old")
    assert "BOOT_STUCK boot 1 pulses 0" in out


@pytest.mark.parametrize("old,new,what", [
    (".link_rst_n(kvhw_rr_link_rst_n_raw), .die_rst_n(", ".link_rst_n(), .die_rst_n(", "GLUE_BAD|BOOT_STUCK"),
    (".image_ready_o(boot_image_ready)", ".image_ready_o()", "GLUE_BAD image ready does not pass"),
    (".image_ready_i(kvrg_image_ready_raw), .image_ready_o(boot_image_ready)", ".image_ready_i(1'b0), .image_ready_o()", "GLUE_BAD"),
    (".rx_v(phy_rx_v_w | phy_rx_v_e)", ".rx_v(1'b0)", "GLUE_BAD link reset during traffic on W"),
    (".rx_v(phy_rx_v_w | phy_rx_v_e)", ".rx_v(phy_rx_v_w)", "GLUE_BAD link reset during traffic on E"),
    (".tx_v(phy_tx_v)", ".tx_v(1'b0)", "GLUE_BAD link reset during own traffic"),
    (".LMASK(2047)", ".LMASK(1)", "GLUE_BAD HBM reset too short"),
])
def test_control_cut_connection_is_seen(tmp_path, parent, old, new, what):
    assert parent.count(old) == 1
    assert re.search(what, bench(tmp_path, parent.replace(old, new), "cut"))


def test_control_link_up_around_the_mask(tmp_path, parent):
    text = parent.replace(".core_link_up(kvrg_core_link_up)", ".core_link_up()")
    text = re.sub(r"^  wire \[1:0\] kvrg_core_link_up;", "  wire [1:0] kvrg_core_link_up = link_up;", text, flags=re.M)
    assert "BOOT_OK" not in bench(tmp_path, text, "unmasked")


def test_glue_edits(parent):
    assert parent.count("&& kvrg_start_ok") == 3 and parent.count("link_physical_fault | kvrg_drain_timeout") == 1
    assert re.search(r"^  assign kvrg_image_ready_raw = ", parent, re.M) and not re.search(r"^  assign boot_image_ready = ", parent, re.M)


@pytest.mark.parametrize("key,val", [("image_ready", "no_such"), ("physical_fault", "no_such"), ("link_up", "u_control__none"),
                                     ("admit_assigns", ["no_such"]), ("die_rst_n", "u_control__sys_ready")])
def test_refuses_a_wrong_name(key, val):
    s = copy.deepcopy(SPEC)
    s["reset_glue"][key] = val
    with pytest.raises(P.GenError):
        gen(s)


def test_follow_reset_must_be_a_relayed_reset():
    s = copy.deepcopy(SPEC)
    for r in s["reset_relays"]:
        for f in r.get("follow", []):
            f["reset"] = "u_control__sys_ready"
    with pytest.raises(P.GenError):
        gen(s)

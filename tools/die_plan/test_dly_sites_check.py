"""dly_sites_check.py: stale DLY latch table names (pd count, ASTK chain depth) against a synthetic yosys netlist.
    python3 -m pytest -q tools/die_plan/test_dly_sites_check.py"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import dly_sites_check as d

A = "i_astk_E_u_strip_data_p_2_624_pvg2_p3_"
NET = "\n".join([
    f"  (* hdlname = \"u_bound u_fl_pd3_{A}67_sg1\" *)",
    f"  \\$paramod\\ot_dp_lk\\W=s32'1  \\u_bound.u_fl_pd3_{A}67_sg1  (",
    f"  wire \\u_bound.u_pd3_{A}67_sg0.r[0][0] ;",
    f"  wire \\u_bound.u_pd3_{A}67_sg1.r[0][0] ;",
    "  wire \\u_bound.u_pd4_ram_pdram_3_0_sg0.r[0][0] ;",
    "  wire \\u_bound.u_pd4_ram_pdram_3_0_sg1.r[0][0] ;",
    "  \\u_bound.u_fl_pd4_ram_pdram_3_0_sg1 (",
]) + "\n"


def row(latch, src, dst):
    return "\t".join([latch, "DLLx1_ASAP7_75t_R", src, dst, "clk_t4", "clk_t9", "1.000", "2.000"])


STALE = row(f"u_bound.u_fl_pd2_{A}50_sg1/q$_DLATCH_N_", f"u_bound.u_pd2_{A}50_sg0.q$_DFF_P_", f"u_bound.u_pd2_{A}50_sg1.q$_DFF_P_")
RAM = row("u_bound.u_fl_pd3_ram_pdram_3_0_sg1/q$_DLATCH_N_", "u_bound.u_pd3_ram_pdram_3_0_sg0.q$_DFF_P_", "u_bound.u_pd3_ram_pdram_3_0_sg1.q$_DFF_P_")
GOOD = row(f"u_bound.u_fl_pd3_{A}67_sg1/q$_DLATCH_N_", f"u_bound.u_pd3_{A}67_sg0.q$_DFF_P_", f"u_bound.u_pd3_{A}67_sg1.q$_DFF_P_")


def test_stale_name_is_derived():
    rows, misses, counts = d.check([STALE, RAM], NET)
    assert counts == {"present": 0, "resolved": 6, "missing": 0, "ambiguous": 0}
    assert rows[0][0] == f"u_bound.u_fl_pd3_{A}67_sg1/q$_DLATCH_N_"
    assert rows[0][2] == f"u_bound.u_pd3_{A}67_sg0.q$_DFF_P_"
    assert rows[1][0] == "u_bound.u_fl_pd4_ram_pdram_3_0_sg1/q$_DLATCH_N_"


def test_matching_names_untouched():
    rows, misses, counts = d.check([GOOD], NET)
    assert not misses and rows[0] == GOOD.split("\t")


def test_missing_and_ambiguous():
    amb = NET + f"  \\u_bound.u_fl_pd5_{A}79_sg1 (\n  \\u_bound.u_fl_pd3_{A}86_sg1 (\n"
    rows, misses, counts = d.check([STALE], amb)
    assert counts["ambiguous"] >= 1
    other = row("u_bound.u_fl_pd2_i_astk_W_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_", "u_bound.u_pd2_zz_sg0.q$_DFF_P_", "u_bound.u_pd2_zz_sg1.q$_DFF_P_")
    _, m2, c2 = d.check([other], NET)
    assert c2["missing"] == 3 and all(x[3] == "missing" for x in m2)


def test_every_rewritten_name_exists(tmp_path):
    rows, _, _ = d.check([STALE, RAM, GOOD], NET)
    names = d.netlist_names(NET)
    for r in rows:
        for col in (0, 2, 3):
            assert d.split_field(r[col])[1] in names


def test_cli_exit_codes(tmp_path):
    t, n, o = tmp_path / "t.tsv", tmp_path / "n.v", tmp_path / "o.tsv"
    n.write_text(NET)
    script = str(Path(d.__file__))
    t.write_text(GOOD + "\n")
    assert subprocess.run([sys.executable, script, str(t), str(n)], capture_output=True).returncode == 0
    t.write_text(STALE + "\n" + GOOD + "\n")
    r = subprocess.run([sys.executable, script, str(t), str(n)], capture_output=True, text=True)
    assert r.returncode == 1 and "resolved" in r.stdout and "_50_sg1" in r.stdout
    r = subprocess.run([sys.executable, script, str(t), str(n), "--allow-resolvable", "--rewrite", str(o)], capture_output=True, text=True)
    assert r.returncode == 0
    assert subprocess.run([sys.executable, script, str(o), str(n)], capture_output=True).returncode == 0
    t.write_text(row("u_bound.u_fl_pd2_nothing_sg1", "u_bound.u_pd2_nothing_sg0", "u_bound.u_pd2_nothing_sg1") + "\n")
    assert subprocess.run([sys.executable, script, str(t), str(n), "--allow-resolvable"], capture_output=True).returncode == 1


def _spell_net(*names):
    return "\n".join(f"  DFFHQNx1_ASAP7_75t_R \\u_bound.{n}  (.CLK(clk));" for n in names) + "\n"


def test_flop_spelling_resolved_and_named():
    """DLY-SITE-SPELL: table .q, netlist .r[0] (and the reverse) resolves; neither is a named miss; exact wins."""
    sx = "u_pd3_x_sg"
    net = _spell_net(sx + "0.r[0]$_DFF_P_", sx + "1.r[0]$_DFF_P_")
    r = row(f"u_bound.u_fl_pd3_x_sg1/q$_DLATCH_N_", f"u_bound.{sx}0.q$_DFF_P_", f"u_bound.{sx}1.q$_DFF_P_")
    rows, misses, counts = d.check([r], net + "  \\u_bound.u_fl_pd3_x_sg1 (\n")
    assert counts["resolved"] == 2 and rows[0][2] == f"u_bound.{sx}0.r[0]$_DFF_P_"
    rows, misses, counts = d.check([r], _spell_net(sx + "0.q$_DFF_P_", sx + "1.q$_DFF_P_") + "  \\u_bound.u_fl_pd3_x_sg1 (\n")
    assert counts == {"present": 3, "resolved": 0, "missing": 0, "ambiguous": 0}
    both = _spell_net(sx + "0.q$_DFF_P_", sx + "0.r[0]$_DFF_P_", sx + "1.q$_DFF_P_") + "  \\u_bound.u_fl_pd3_x_sg1 (\n"
    assert d.check([r], both)[2]["present"] == 3                     # exact preferred
    gone = _spell_net(sx + "0.r[0]$_DFF_P_") + "  \\u_bound.u_fl_pd3_x_sg1 (\n  \\u_bound.u_pd3_x_sg1 (\n"
    _, misses, counts = d.check([r], gone)
    assert counts["missing"] == 1 and misses[-1][2] == f"u_bound.{sx}1.q$_DFF_P_"

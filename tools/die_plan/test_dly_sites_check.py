"""dly_sites_check.py: stale DLY latch table names (pd count, ASTK chain depth) against a synthetic yosys netlist.
    python3 -m pytest -q tools/die_plan/test_dly_sites_check.py"""
import subprocess
import sys
from pathlib import Path

import pytest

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


def seat(name, x, y, master="DLLx1_ASAP7_75t_R"):
    return "\t".join([name, master, "s", "d", "clk_t4", "clk_t9", str(x), str(y)])


S1 = "u_bound.u_fl_pd4_ram_pdram_3_16_sg1/q$_DLATCH_N_"
S2 = "u_bound.u_fl_pd4_ram_pdram_3_17_sg1/q$_DLATCH_N_"


def test_geom_clean_table():
    rows = [seat(S1, "2125.062", "558.090"), seat(S2, "2129.760", "562.680")]
    assert d.seat_findings(rows, macros=[("u_bound.ram", 100, 100, 50, 50)], relays=[("u_rrl_1/q", 2100.0, 558.090)]) == []


def test_geom_macro_overlap_names_blocker_and_um():
    got = d.seat_findings([seat(S1, "2125.062", "558.090")], macros=[("u_bound.ram0", 2125.5, 558.0, 50, 50)])
    assert len(got) == 1
    assert S1 in got[0] and "macro u_bound.ram0" in got[0]
    assert "x 2125.500..2125.872 um (0.372 um) y 558.090..558.360 um (0.270 um)" in got[0]


def test_geom_seat_overlapping_seat_and_relay_site():
    rows = [seat(S1, "2125.062", "558.090"), seat(S2, "2125.116", "558.090")]
    got = d.seat_findings(rows, relays=[("u_rrl_7/q", 2125.800, 558.090)])
    assert any("other seat " + S1 in g and "x 2125.116..2125.872 um (0.756 um)" in g for g in got)
    assert any("plan relay_site u_rrl_7/q" in g and "x 2125.800..2125.872 um (0.072 um)" in g for g in got)
    assert d.seat_findings([seat(S1, "1.000", "1.000"), seat(S2, "1.810", "1.000")]) == []      # abutting seats are clear


def test_geom_unknown_master_is_an_error():
    with pytest.raises(ValueError, match="unknown master"):
        d.seat_findings([seat(S1, "1", "1", master="DLLx9_ASAP7_75t_R")])


def test_geom_cli(tmp_path):
    t, mp, plan = tmp_path / "t.tsv", tmp_path / "macro_place.tcl", tmp_path / "plan.json"
    script = str(Path(d.__file__))
    t.write_text(seat(S1, "2125.062", "558.090") + "\n")
    mp.write_text("place_macro -macro_name {u_bound.ram0} -location {2125.5000 558.0000} -orientation R0\n")
    plan.write_text('{"partition_types": {"pv": {"relay_sites": {"u_rrl_7/q": [2125.8, 558.09]}}}}')
    run = lambda *a: subprocess.run([sys.executable, script, "geom", str(t), *a], capture_output=True, text=True)
    r = run()
    assert r.returncode == 0 and "DLY_SITES_GEOM PASS" in r.stdout
    r = run("--macro-place", str(mp), "--macro-size", "u_bound.ram0=50x50")
    assert r.returncode == 1 and "macro u_bound.ram0" in r.stdout and "0.372 um" in r.stdout
    r = run("--plan", str(plan), "--type", "pv")
    assert r.returncode == 1 and "plan relay_site u_rrl_7/q" in r.stdout
    assert run("--master-width", "x").returncode == 2
    assert subprocess.run([sys.executable, script, "geom"], capture_output=True).returncode == 2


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

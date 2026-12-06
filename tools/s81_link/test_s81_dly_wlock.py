"""SERDES-DLY-WLOCK: the tree flat_lp carries exactly the generated write-lockup option, the option is idempotent and
define-off identical, lp.py gen() applies it, the lockstep bench exercises it, and a landing multicycle row (plan mcp row
with hold) emits the landed-parent record's contract lines."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "s81_link"))
sys.path.insert(0, str(ROOT / "tools" / "diecomp" / "constructs"))
import s81_dly_wlock as K  # noqa: E402
import emit  # noqa: E402

FLAT = ROOT / "rtl/dsrom_sys/s81_link/lp/ot_s81_kp4_dec_native_flat_lp.sv"


def test_tree_file_is_generated_form():
    tree = FLAT.read_text()
    base = K.strip_wlock_option(tree)
    assert K.FLAG not in base
    assert K.add_wlock_option(base) == tree          # byte for byte
    assert K.add_wlock_option(tree) == tree          # idempotent


def test_define_off_branch_is_original_and_single():
    tree = FLAT.read_text()
    assert tree.count("`ifdef OT_S81_KP4_DLY_WLOCK\n") == 1
    assert K.strip_wlock_option(tree).count(K.OLD) == 1


def test_lockup_is_negedge_on_the_dly_clock_into_u_dly():
    tree = FLAT.read_text()
    assert "always @(negedge ck_dly) x_q__l_dly__lk <= (MUT == 1) ? x_q : lpl_0_o;" in tree
    assert "assign x_q__l_dly = x_q__l_dly__lk;" in tree
    assert re.search(r"u_dly \(\.clk\(ck_dly\), \.rst_n\(lpr_c_u_dly\), \.w_d\(x_q__l_dly\)", tree)


def test_lp_gen_applies_hook():
    src = (ROOT / "tools/landed_parent/lp.py").read_text()
    assert "add_wlock_option" in src and 'top_lp == "ot_s81_kp4_dec_native_flat_lp"' in src


def test_template_change_refused():
    tree = K.strip_wlock_option(FLAT.read_text()).replace(K.OLD, "")
    try:
        K.add_wlock_option(tree)
    except ValueError:
        return
    raise AssertionError("missing landing output must be refused")


def test_bench_covers_option_and_mutant():
    sh = (ROOT / "rtl/dsrom_sys/s81_link/run_s81_kp4_lp_breg.sh").read_text()
    assert "-DOT_S81_KP4_DLY_WLOCK" in sh and "OT_BASEOFF_DLY_WLOCK" in sh and "-DWLOCK_MUT_POS" in sh


def test_landing_mcp_row_emits_the_record_contract():
    rec = json.loads((ROOT / "results/arch/serdes_native_1019/ot_s81_kp4_dec_native_flat_lp_record.json").read_text()) \
        if (ROOT / "results/arch/serdes_native_1019/ot_s81_kp4_dec_native_flat_lp_record.json").is_file() else None
    row = {"name": "lpl0", "c": 2, "hold": 3, "from": ["u_bound.u_core.u_dec.u_lpl_0_w.*"], "to": ["u_bound.u_core.u_dec.u_lpl_0_r.*"]}
    assert emit.mcp_path_lines(row) == [
        "set_multicycle_path -setup 2 -from [get_cells {u_bound.u_core.u_dec.u_lpl_0_w.*}] -to [get_cells {u_bound.u_core.u_dec.u_lpl_0_r.*}]",
        "set_multicycle_path -hold 3 -from [get_cells {u_bound.u_core.u_dec.u_lpl_0_w.*}] -to [get_cells {u_bound.u_core.u_dec.u_lpl_0_r.*}]"]
    if rec is not None:                               # sparse clones may not carry results/
        assert (rec["E"], rec["D"]) == (2, 4)
        assert all(L["sdc"].startswith("set_multicycle_path -setup 2 / -hold 3 ") for L in rec["landings"])


def test_mcp_hold_absent_is_unchanged_and_small_hold_refused():
    row = {"name": "a", "c": 3, "from": ["a*"], "to": ["b*"]}
    assert emit.mcp_path_lines(row)[1] == "set_multicycle_path -hold 2 -from [get_cells {a*}] -to [get_cells {b*}]"
    try:
        emit.mcp_path_lines(dict(row, hold=1))
    except SystemExit:
        return
    raise AssertionError("hold below c - 1 must be refused")

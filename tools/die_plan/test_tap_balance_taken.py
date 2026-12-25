"""TAPBAL-NULL 12-05 (C-TAPBAL-GRT-NULL): the GRT-RC tap pre-pass re-run on its own 4_cts.odb died as
'tapbal_grt.tcl, 46 invalid command name "NULL"' (odb *_create of an existing name returns NULL).  tapbal_grt.tcl now
leaves such a database unchanged; tap_balance.tcl names the tap / pin and skips a chain whose names exist."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TB = (HERE / "tap_balance.tcl").read_text()
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")

# a minimal odb: the block holds named nets / instances; *_create of an existing name returns NULL, as OpenDB does
MOCK = r"""
namespace eval odb {}
namespace eval ord {}
set NETS {}; set INSTS {}; set PROPS {}; set EDITS {}
proc mknet {name} { proc $name {m} "return [list $name]"; return $name }
proc blk {m args} {
  set n [lindex $args 0]
  switch $m {
    findNet { return [expr {$n in $::NETS ? $n : "NULL"}] }
    findInst { return [expr {$n in $::INSTS ? $n : "NULL"}] }
    getNets { return [lmap n $::NETS {mknet $n}] }
  }
}
proc ord::get_db_block {} { return blk }
proc odb::dbNet_create {b n} { lappend ::EDITS create; if {$n in $::NETS} {return NULL}; return $n }
proc odb::dbBoolProperty_find {b n} { return [expr {$n in $::PROPS ? $n : "NULL"}] }
proc odb::dbBoolProperty_create {b n v} { lappend ::PROPS $n }
"""


def _proc(name):
    i = TB.index(f"proc {name} ")
    first = TB[i:TB.index("\n", i)]
    if first.count("{") == first.count("}"):
        return first + "\n"
    return TB[i:TB.index("\n}\n", i) + 3]


def _tcl(script, tmp_path, env=None):
    f = tmp_path / "t.tcl"
    f.write_text(script)
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, env=dict(os.environ, **(env or {})))


@pytest.mark.parametrize("call", ["tb_hang it0 src 3 u_c5_0_clk_cep0 0 0", "tb_hang_path it0 src 3 u_c5_0_clk_cep0 {} 0 0"])
@pytest.mark.parametrize("kind,obj", [("net", "u_c5_0_clk_cep0_tree"), ("net", "u_c5_0_clk_cep0_n1"),
                                      ("instance", "u_c5_0_clk_cep0_d2")])
def test_core_chain_with_a_taken_name_is_named_and_skipped(tmp_path, call, kind, obj):
    s = MOCK + _proc("tb_name_taken") + _proc("tb_pin_name") + _proc(call.split()[0]) + f"""
lappend {"NETS" if kind == "net" else "INSTS"} {obj}
set tb_blk blk; set tb_master m; set tb_taken 0
proc it0 {{m args}} {{ switch $m {{ getInst {{return inst0}} getMTerm {{return mterm0}} default {{lappend ::EDITS $m}} }} }}
proc inst0 {{m}} {{ return u_c5_0 }}
proc mterm0 {{m}} {{ return clk }}
puts "ADDED [{call}] TAKEN $tb_taken EDITS [llength $EDITS]"
"""
    r = _tcl(s, tmp_path)
    assert r.returncode == 0, r.stderr
    assert "ADDED 0 TAKEN 1 EDITS 0" in r.stdout
    assert f"OT_TAP_NAME_TAKEN core pin u_c5_0/clk: {kind} {obj} already exists" in r.stdout


def test_free_names_are_not_refused(tmp_path):
    s = MOCK + _proc("tb_name_taken") + 'set tb_blk blk; set tb_taken 0; lappend NETS other_tree\nputs "R [tb_name_taken x t_cep0 3] $tb_taken"\n'
    r = _tcl(s, tmp_path)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "R 0 0"


def test_every_chain_builder_checks_before_it_edits():
    for name in ("tb_hang", "tb_hang_path"):
        body = _proc(name)
        assert body.index("tb_name_taken") < body.index("odb::dbNet_create") < body.index("$it disconnect")
    body = _proc("tb_tap_pass")
    assert body.index('tb_name_taken "tap $n pass $it"') < body.index("odb::dbNet_create") < body.index("$t disconnect")
    assert TB.count('odb::dbNet_create $tb_blk "') == 6     # 3 chain builders (tree + n<b>): a new one needs the same check


def _prepass(tmp_path, nets=(), props=(), env=None):
    """tapbal_grt.tcl on the mock database; global_route is a stop marker, so REACHED_GRT means the pass would run."""
    (tmp_path / "load.tcl").write_text("proc load_design {a b} {}\n")
    s = MOCK + f"""
set NETS {{{' '.join(nets)}}}; set PROPS {{{' '.join(props)}}}
set ::env(SCRIPTS_DIR) {tmp_path}
proc set_propagated_clock {{a}} {{}}
proc all_clocks {{}} {{}}
proc global_route {{args}} {{ puts REACHED_GRT; exit 0 }}
proc write_db {{f}} {{ puts WROTE }}
source {HERE / "tapbal_grt.tcl"}
puts RETURNED
"""
    r = _tcl(s, tmp_path, env)
    assert r.returncode == 0, r.stderr
    return r.stdout


@pytest.mark.parametrize("net", ["clk_t1_tbp0_tree", "clk_t1_tbp3_n2", "u_bound_u_u_c5_0_clk_cep0_tree",
                                 "u_x_clk_cbp1_n0", "u_x_clk_ccp0_tree", "ot_prp_n7"])
def test_prepass_leaves_its_own_output_unchanged(tmp_path, net):
    out = _prepass(tmp_path, nets=["clk", net])
    assert f"OT_TAP_GRT_PRE SKIP: 4_cts.odb already carries the GRT pre-pass (net {net})" in out
    # ends the openroad run with status 0 (a top-level return is an error there: replay 12-05)
    assert "RETURNED" not in out and "REACHED_GRT" not in out and "WROTE" not in out


def test_prepass_skips_on_the_block_property(tmp_path):
    assert "(block property OT_TAP_GRT_PRE)" in _prepass(tmp_path, nets=["clk"], props=["OT_TAP_GRT_PRE"])


def test_prepass_runs_on_a_post_cts_database(tmp_path):
    # the post-CTS pass (empty tag) and the post-GRT pass (tag g) chain names do not count
    out = _prepass(tmp_path, nets=["clk", "clk_t1_tb1_n5", "u_x_clk_cb1_tree", "u_x_clk_ce0_tree", "clk_t2_tbg0_tree"])
    assert "REACHED_GRT" in out and "SKIP" not in out


def test_forced_rerun(tmp_path):
    out = _prepass(tmp_path, nets=["clk_t1_tbp0_tree"], env={"OT_TAP_GRT_PRE_RERUN": "1"})
    assert "RERUN forced" in out and "REACHED_GRT" in out


def test_property_is_set_before_the_database_is_written():
    s = (HERE / "tapbal_grt.tcl").read_text()
    assert s.index("odb::dbBoolProperty_create") < s.index("write_db $::env(RESULTS_DIR)/4_cts.odb")

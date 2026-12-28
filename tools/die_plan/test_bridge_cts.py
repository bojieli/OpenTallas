"""OT_GEN_BRIDGE_CTS (SVC-LO-C 12-25): three extra clock-tree steps for the phy_bridge kits, opt-in; every condition of bridge_cts.install has a red case."""
import hashlib
import json
import re
from pathlib import Path

import pytest

import bridge_cts as B

HERE = Path(__file__).resolve().parent
CFG = "export DESIGN_NAME = d\nexport POST_CTS_TCL = /work/cts_post.tcl\nexport X = 1\n"


def kit(tmp_path, cfg=CFG, post=True):
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "config.mk").write_text(cfg)
    if post:
        (kd / "cts_post.tcl").write_text("# the kit's own hook\n")
    return kd


def snap(kd):
    return {p.name: p.read_bytes() for p in kd.iterdir()}


@pytest.mark.parametrize("tn", ["phy_bridge__eng", "svc_lo__t3"])
def test_unset_leaves_the_kit_byte_equal(tmp_path, tn):
    kd = kit(tmp_path)
    before = snap(kd)
    assert B.install(kd, tn, None) is None
    assert snap(kd) == before


def test_the_four_scripts_and_the_registry_line():
    import kit_flags
    assert B.SCRIPTS == ("bridge_cts_post.tcl", "bridge_cts_short_branch.tcl", "bridge_cts_rrl_pad.tcl", "bridge_cts_port_hold.tcl")
    assert kit_flags.KIT_FLAGS[B.KEY]["consumer"] == B.WRAPPER


def test_the_five_types():
    assert set(B.TYPES) == {"phy_bridge__2", "phy_bridge__4", "phy_bridge__6", "phy_bridge__8_12", "phy_bridge__eng"}


@pytest.mark.parametrize("tn", B.TYPES)
def test_on_copies_the_files_names_the_wrapper_and_records_the_shas(tmp_path, tn):
    kd = kit(tmp_path)
    before = snap(kd)
    B.install(kd, tn, "1")
    after = snap(kd)
    assert set(after) - set(before) == set(B.SCRIPTS) | {B.RECORD}
    assert after["cts_post.tcl"] == before["cts_post.tcl"]
    assert after["config.mk"] == before["config.mk"] + b"override export POST_CTS_TCL = /work/bridge_cts_post.tcl\nexport OT_GEN_BRIDGE_CTS = 1\n"
    rec = json.loads(after[B.RECORD])
    assert rec["option"] == "OT_GEN_BRIDGE_CTS" and rec["value"] == "1" and rec["type"] == tn
    assert rec["scripts_sha256"] == {f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in B.SCRIPTS}
    assert all(after[f] == (HERE / f).read_bytes() for f in B.SCRIPTS)


@pytest.mark.parametrize("tn", ["phy__t1", "phy_bridge__8", "phy_bridge", "svc_lo_dsdv_svc_rs__t1"])
def test_another_type_stops_and_writes_nothing(tmp_path, tn):
    kd = kit(tmp_path)
    before = snap(kd)
    with pytest.raises(SystemExit, match="is not one of"):
        B.install(kd, tn, "1")
    assert snap(kd) == before


@pytest.mark.parametrize("value", ["", "0", "2", "yes", " 1"])
def test_another_value_stops_and_writes_nothing(tmp_path, value):
    kd = kit(tmp_path)
    before = snap(kd)
    with pytest.raises(SystemExit, match="only 1 is allowed"):
        B.install(kd, "phy_bridge__eng", value)
    assert snap(kd) == before


@pytest.mark.parametrize("cfg", ["export X = 1\n", CFG + "override export POST_CTS_TCL = /work/post_cts_sinklat.tcl\n"])
def test_a_missing_or_foreign_hook_stops(tmp_path, cfg):
    kd = kit(tmp_path, cfg)
    before = snap(kd)
    with pytest.raises(SystemExit, match="POST_CTS_TCL is"):
        B.install(kd, "phy_bridge__eng", "1")
    assert snap(kd) == before


def test_a_kit_without_its_own_hook_file_stops(tmp_path):
    kd = kit(tmp_path, post=False)
    before = snap(kd)
    with pytest.raises(SystemExit, match="not in the kit"):
        B.install(kd, "phy_bridge__eng", "1")
    assert snap(kd) == before


def test_wrapper_order_and_guard():
    lines = [ln.split("#")[0] if ln.startswith("#") else ln for ln in (HERE / B.WRAPPER).read_text().splitlines()]
    steps = re.findall(r"source /work/(\S+?)\]|^(ot_pg_\w+) bridge_cts$", "\n".join(lines), re.M)
    assert [a or b for a, b in steps] == ["bridge_cts_short_branch.tcl", "cts_post.tcl", "bridge_cts_rrl_pad.tcl", "bridge_cts_port_hold.tcl",
                                          "ot_pg_connect_all", "ot_pg_require_bound"]
    guard = next(ln for ln in lines if ln.strip())
    assert guard.startswith("if {![info exists ::env(OT_GEN_BRIDGE_CTS)] || $::env(OT_GEN_BRIDGE_CTS) ne \"1\"}") and "error" in guard


def test_wrapper_runs_in_order_and_refuses_without_the_option(tmp_path):
    tkinter = pytest.importorskip("tkinter")
    body = (HERE / B.WRAPPER).read_text().replace("/work/", f"{tmp_path}/")
    for f in ("bridge_cts_short_branch.tcl", "cts_post.tcl", "bridge_cts_rrl_pad.tcl", "bridge_cts_port_hold.tcl"):
        (tmp_path / f).write_text(f"lappend ::seen {f}\n")
    for on in (True, False):
        t = tkinter.Tcl()
        t.eval("set ::seen {}; proc ot_pg_connect_all x {lappend ::seen all}; proc ot_pg_require_bound x {lappend ::seen bound}; array unset ::env OT_GEN_BRIDGE_CTS")
        if on:
            t.eval("set ::env(OT_GEN_BRIDGE_CTS) 1")
            t.eval(body)
            assert t.eval("set ::seen").split() == ["bridge_cts_short_branch.tcl", "cts_post.tcl", "bridge_cts_rrl_pad.tcl", "bridge_cts_port_hold.tcl", "all", "bound"]
        else:
            with pytest.raises(tkinter.TclError, match="without OT_GEN_BRIDGE_CTS"):
                t.eval(body)
            assert t.eval("set ::seen") == ""


def test_a_failed_hold_repair_is_an_error():
    s = (HERE / "bridge_cts_port_hold.tcl").read_text()
    assert s.index("set ph_rc [catch {repair_timing") < s.index("$n setDoNotTouch 0") < s.index('if {$ph_rc} { error "OT_PH hold repair failed')


def test_the_generator_calls_it_once_after_the_hook_copies():
    src = (HERE / "gen_phys.py").read_text()
    call = '_BC.install(kd, tn, os.environ.get("OT_GEN_BRIDGE_CTS"))'
    assert src.count(call) == 1
    i = src.index(call)
    assert src.rindex('(kd / "config.mk").write_text("\\n".join(cfg) + "\\n")', 0, i) < src.rindex("shutil.copyfile(Path(__file__).with_name(f), kd / f)", 0, i) < i


def _checked_kit(tmp_path):
    """a kit with the option ON plus what the generator's hold constraint check reads"""
    kd = kit(tmp_path)
    (kd / "constraint.sdc").write_text("set_output_delay -min 1 [all_outputs]\n")
    sha = hashlib.sha256((kd / "constraint.sdc").read_bytes()).hexdigest()
    with (kd / "config.mk").open("a") as f:
        f.write(f"export OT_SIGNOFF_SDC_SHA = {sha[:16]}\n")
    (kd / "hold_sdc_guard.tcl").write_bytes((HERE / "hold_sdc_guard.tcl").read_bytes())
    B.install(kd, "phy_bridge__eng", "1")
    return kd


def test_option_on_passes_the_generators_hold_constraint_check(tmp_path):
    import hold_sdc_check as H
    assert H.kit_findings(_checked_kit(tmp_path)) == []


def test_without_the_guard_the_same_check_refuses_the_kit(tmp_path):
    import hold_sdc_check as H
    kd = _checked_kit(tmp_path)
    f = kd / "bridge_cts_port_hold.tcl"
    f.write_text("\n".join(l for l in f.read_text().splitlines() if "hold_sdc_guard.tcl" not in l) + "\n")
    assert [x.split()[0] for x in H.kit_findings(kd)] == ["HOLD-SDC-NOGUARD"]


def test_the_guard_is_loaded_before_the_hold_repair():
    ls = [l for l in (HERE / "bridge_cts_port_hold.tcl").read_text().splitlines() if not l.lstrip().startswith("#")]
    g = next(i for i, l in enumerate(ls) if l.startswith("source ") and "hold_sdc_guard.tcl" in l)
    assert g < next(i for i, l in enumerate(ls) if "repair_timing -hold" in l)


def test_input_pins_get_their_delay_cells():
    """ip_run (bridge_cts_rrl_pad.tcl): 4 cells on arst_n, 2 on each ft0_i bit, between the pin and every load; other pins untouched."""
    tkinter = pytest.importorskip("tkinter")
    src = (HERE / "bridge_cts_rrl_pad.tcl").read_text()
    body = src[src.index("proc ip_run"):]
    t = tkinter.Tcl()
    t.eval(r"""
set ::net(arst_n) arst_n; set ::net(ft0_i\[0\]) f0; set ::net(ft0_i\[1\]) f1; set ::net(ft1_i\[0\]) g0
foreach {n l} {arst_n {a b} f0 c f1 d g0 e} { foreach x $l { set ::load($x) $n } }
namespace eval ord { proc get_db_block {} {return blk}; proc get_db {} {return db} }
proc db {m a} {return hb4}
proc btn {p m} { if {$m eq "getName"} {return $p}; return $::net($p) }
proc blk {m} { set r {}; set k 0; foreach p [array names ::net] { set c bt_[incr k]; interp alias {} $c {} btn $p; lappend r $c }; return $r }
namespace eval odb {}
proc odb::dbInst_create {blk ms name} { interp alias {} $name {} inst $name; return $name }
proc odb::dbNet_create {blk name} { interp alias {} $name {} netm $name; return $name }
proc netm {n m args} { if {$m eq "getITerms"} { set r {}; foreach x [array names ::load] { if {$::load($x) eq $n} {lappend r [term $x]} }; return $r } }
foreach n {arst_n f0 f1 g0} { interp alias {} $n {} netm $n }
proc term {x} { set c t_$x; interp alias {} $c {} termm $x; return $c }
proc termm {x m args} { switch $m { isInputSignal {return 1} getInst {return iload} disconnect {unset ::load($x)} connect {set ::load($x) [lindex $args 0]} } }
proc iload {m} {return {1 2}}
proc inst {i m args} { switch $m { findITerm { set c p_${i}_[lindex $args 0]; interp alias {} $c {} pinm $i [lindex $args 0]; return $c } default {return} } }
proc pinm {i p m args} { set ::pin($i,$p) [lindex $args 0] }
""")
    t.eval(body)
    pin = lambda i, p: t.eval(f"set ::pin({i},{p})")

    def chain(load):
        net, n = t.eval(f"set ::load({load})"), 0
        while net.startswith("ot_inpad_n_"):
            i = "ot_inpad_" + net.rsplit("_", 1)[1]
            assert pin(i, "Y") == net
            net, n = pin(i, "A"), n + 1
        return net, n

    assert chain("a") == chain("b") == ("arst_n", 4)
    assert chain("c") == ("f0", 2) and chain("d") == ("f1", 2) and chain("e") == ("g0", 0)

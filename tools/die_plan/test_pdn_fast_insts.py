"""PDN-FAST-INSTS: the direct lookup of macro names returns what OpenROAD's scan over all instance names returns.
python3 -m pytest -q tools/die_plan/test_pdn_fast_insts.py"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402

# a block of named instances and OpenROAD's own ::pdn::get_insts (26Q3), with a counter for its scans
STUB = r"""
set ::names [list {u_a.g\[0\].u_m} {u_a.g\[1\].u_m} {u_axg\[0\].u_m} {u_a.g\[0\].u_m2} {xu_a.g\[0\].u_m} {a+b} {aab} {u$x} {p/q}]
foreach n $::names { interp alias {} "I$n" {} inst $n }
proc inst {n what} { return $n }
proc blk {what args} { if {$what eq "getInsts"} { set r {}; foreach n $::names { lappend r "I$n" }; return $r }
  set n [lindex $args 0]; return [expr {$n in $::names ? "I$n" : "NULL"}] }
namespace eval ord {}; proc ord::get_db_block {} { return blk }
namespace eval pdn {}; set ::scans 0
proc pdn::get_insts {pattern} { incr ::scans; set insts {}
  foreach inst [[ord::get_db_block] getInsts] { if {[regexp $pattern [$inst getName]] != 0} { lappend insts $inst } }
  return $insts }
"""
PATTERNS = [r"^u_a\.g\\\[0\\\]\.u_m$", r"^u_a\.g\\\[1\\\]\.u_m$", r"^p/q$", r"^a\+b$", r"^u\$x$",         # literal
            r"^u_a.g\\\[0\\\]\.u_m$", r"u_a\.g\\\[0\\\]\.u_m", r"^a+b$", r"^u_a", r"u_m$", ".*", r"^(p/q|aab)$",   # real patterns
            r"^\w+$", r"^[a]ab$", r"^missing$"]


def run(edit=None):
    fast = (HERE / "pdn_fast_insts.tcl").read_text()
    if edit:
        assert fast.count(edit[0]) == 1
        fast = fast.replace(*edit)
    prog = STUB + "set pats [list " + " ".join("{%s}" % p for p in PATTERNS) + "]\n" + """
foreach p $pats { lappend want [pdn::get_insts $p] }
""" + fast + fast + """
set ::scans 0; set k 0
foreach p $pats { set s $::scans; set got [pdn::get_insts $p]; puts "[expr {$got eq [lindex $want $k]}] [expr {$::scans - $s}] [llength $got]"; incr k }
"""
    out = subprocess.run(["tclsh"], input=prog, capture_output=True, text=True)
    return [tuple(int(x) for x in ln.split()) for ln in out.stdout.splitlines()], out.stderr


def test_same_instances_and_no_scan_for_literal_names():
    rows, err = run()
    assert len(rows) == len(PATTERNS), err
    assert all(same for same, _, _ in rows), rows
    assert [scans for _, scans, _ in rows] == [0] * 5 + [1] * 10     # literal: looked up; the rest: the original scan
    assert [n for _, _, n in rows[:5]] == [1] * 5


def test_a_lookup_that_takes_patterns_for_literals_is_caught():
    rows, _ = run(("{.*+?[](){}|^$}", "{@}"))
    assert len(rows) < len(PATTERNS) or not all(s == 1 and n == (0 if i < 5 else 1) for i, (s, n, _) in enumerate(rows))


def test_head_only_for_many_patterns():
    def pdn(n):
        return "define_pdn_grid -name {top}\n" + "define_pdn_grid -macro -name {g} -instances {" + " ".join(
            "{^u%d$}" % i for i in range(n)) + "} -halo {0}\n"
    assert gen_phys.pdn_fast_insts_head(pdn(gen_phys.PDN_FAST_INSTS_MIN - 1)) == ""
    assert gen_phys.pdn_fast_insts_head(pdn(60)).startswith("source /work/pdn_fast_insts.tcl")


def test_kit_of_a_type_with_many_macros(tmp_path, monkeypatch):
    """the file is staged with the line, and a kit below the limit has neither"""
    import copy
    import json
    import schema
    tiny = json.loads((HERE / "examples" / "tiny_plan.json").read_text())

    def mk(d):
        return Path(gen_phys.write_type_kit(schema.Plan(copy.deepcopy(tiny)), "mid", d, [], util=0.5))
    kd = mk(tmp_path / "few")
    few = (kd / "pdn.tcl").read_text()
    assert "pdn_fast_insts" not in few and not (kd / "pdn_fast_insts.tcl").exists()
    monkeypatch.setattr(gen_phys, "PDN_FAST_INSTS_MIN", 0)
    kd = mk(tmp_path / "many")
    text = (kd / "pdn.tcl").read_text()
    assert text.startswith("source /work/pdn_fast_insts.tcl") and text.split("\n", 1)[1] == few
    assert (kd / "pdn_fast_insts.tcl").read_bytes() == (HERE / "pdn_fast_insts.tcl").read_bytes()

"""QC-DRTMASS 12-06: pack_check.tcl predicts a mass detail-route failure from the placed database (net-box wire demand per 5.7 um bin);
sourced by grt_pre.tcl before global route, advisory unless OT_PACK_CHECK_STOP=1."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent

STUB = r'''
namespace eval ord { proc get_db_block {} { return BLK } }
proc BLK {m args} { switch $m { getDbUnitsPerMicron {return 1000} getInsts {return $::insts} getNets {return $::nets} } }
proc MS {m} { switch $m { getName {return DFFHQNx1_ASAP7_75t_R} getType {return CORE} isBlock {return 0} getWidth {return 1080} getHeight {return 270} getMTermCount {return 5} } }
proc TAP {m} { switch $m { getName {return TAPCELL_ASAP7_75t_R} getType {return CORE_WELLTAP} isBlock {return 0} getWidth {return 108} getHeight {return 270} getMTermCount {return 2} } }
proc MM {m} { switch $m { getName {return mac} getType {return BLOCK} isBlock {return 1} getWidth {return 57000} getHeight {return 57000} getMTermCount {return 50} } }
proc mkinst {name master x y} { proc $name {m args} [format { switch $m { getMaster {return %s} isPlaced {return 1} getLocation {return {%d %d}} getBBox {return BB_%s} } } $master $x $y $name]
  proc BB_$name {m} [format { switch $m { xMin {return %d} yMin {return %d} xMax {return %d} yMax {return %d} } } $x $y [expr {$x + 57000}] [expr {$y + 57000}]]
  lappend ::insts $name }
proc mknet {name x0 y0 x1 y1} { proc $name {m} [format { switch $m { isSpecial {return 0} getITermCount {return 2} getBTermCount {return 0} getTermBBox {return RB_%s} } } $name]
  proc RB_$name {m} [format { switch $m { xMin {return %d} yMin {return %d} xMax {return %d} yMax {return %d} } } $x0 $y0 $x1 $y1]
  lappend ::nets $name }
set ::insts {}; set ::nets {}
'''


def run(tmp_path, body, env=None, stage="grt", call="ot_pack_check", post=""):
    tcl = tmp_path / "t.tcl"
    tcl.write_text(STUB + body + f"\nsource {HERE / 'pack_check.tcl'}\n{post}\nputs \"RET [{call} {stage}]\"\n")
    import os
    e = {k: v for k, v in os.environ.items() if not k.startswith("OT_PACK")}
    e.pop("REPORTS_DIR", None)
    e.update(env or {})
    return subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True, timeout=300, env=e)


# one row of 20 bins (114 um), 300 nets whose boxes are one cell row high: 300 x 5.7 um of horizontal wire per bin against
# 5.7 x 5.7 x (1/0.039 + 1/0.048) = 1510 um of M2+M4 track -> demand 1.13 in 20 bins; cells packed at density 1.0 in the same bins
PACKED = '''
for {set k 0} {$k < 300} {incr k} { mknet N$k 0 0 114000 270 }
for {set r 0} {$r < 21} {incr r} { for {set c 0} {$c < 105} {incr c} { mkinst I${r}_$c MS [expr {$c * 1080}] [expr {$r * 270}] } }
mkinst T0 TAP 200000 200000
mkinst MAC0 MM 300000 300000
for {set k 0} {$k < 400} {incr k} { mknet NM$k 300000 300000 357000 300270 }
'''
SPARSE = '''
for {set k 0} {$k < 30} {incr k} { mknet N$k 0 0 114000 270 }
for {set c 0} {$c < 10} {incr c} { mkinst I$c MS [expr {$c * 10800}] 0 }
'''

needs_tclsh = pytest.mark.skipif(not shutil.which("tclsh"), reason="needs tclsh")


@needs_tclsh
def test_packed_cluster_is_predicted_and_macro_bins_do_not_count(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "REPORTS_DIR": str(tmp_path)})
    assert r.returncode == 0, r.stderr
    line = [l for l in r.stdout.splitlines() if l.startswith("OT_PACK_CHECK stage=grt")][0]
    assert "hot_bins=20 " in line and "verdict=PACKED" in line          # the 400 nets over the macro add no hot bin
    assert "RET PACKED 20 " in r.stdout
    j = json.loads((tmp_path / "pack_check_grt.json").read_text())
    assert j["verdict"] == "PACKED" and j["hot_bins"] == 20 and j["dense_bins"] >= 18 and j["worst"][0]["hot_bins"] >= 10
    assert "OT_PACK_CHECK worst 57 um windows" in r.stdout


@needs_tclsh
def test_default_limit_is_the_calibrated_300_and_advisory(tmp_path):
    r = run(tmp_path, PACKED)
    assert r.returncode == 0 and "verdict=OK (PACKED = hot_bins >= 300 or vertical >= 600" in r.stdout      # 20 hot bins: far under the limit
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20"})
    assert r.returncode == 0 and "verdict=PACKED" in r.stdout                           # advisory: PACKED does not stop


@needs_tclsh
def test_stop_mode_and_off_switch(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "OT_PACK_CHECK_STOP": "1"})
    assert r.returncode != 0 and "OT_PACK_CHECK: PACKED at stage grt, 20 bins" in r.stderr
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "OT_PACK_CHECK_STOP": "1", "OT_PACK_CHECK": "0"})
    assert r.returncode == 0 and "OT_PACK_CHECK off" in r.stdout


@needs_tclsh
def test_vertical_demand_counts_too(tmp_path):
    body = "for {set k 0} {$k < 320} {incr k} { mknet N$k 0 0 270 114000 }\nmkinst I0 MS 0 0\n"     # 320 x 5.7 um vertical against 1589 um of M3+M5
    r = run(tmp_path, body, {"OT_PACK_VBINS": "20"})
    assert r.returncode == 0 and "hot_bins=0 " in r.stdout and "vertical >= 1.0 of M3+M5: 20)" in r.stdout and "verdict=PACKED" in r.stdout


@needs_tclsh
def test_sparse_block_is_ok(tmp_path):
    r = run(tmp_path, SPARSE, {"OT_PACK_HBINS": "1"})
    assert r.returncode == 0 and "hot_bins=0 " in r.stdout and "verdict=OK" in r.stdout


def test_grt_pre_and_pre_cts_call_the_guarded_check_and_generators_stage_it():
    s = (HERE / "grt_pre.tcl").read_text()
    i = s.index("source [file join $gp_dir pack_check.tcl]")
    assert i < s.index("ot_pack_check_guarded grt") < s.index("source [file join $gp_dir vclk_corner.tcl]")   # before any repair / global route of the stage
    assert "catch {ot_pack_check grt}" not in s                                  # the catch lives in the proc under test below
    g = (HERE / "gen_phys.py").read_text()
    assert "ot_pack_check_guarded place" in g and "hc_hook = pack_hook + hc_hook" in g   # stage=place hook at the start of pre_cts.tcl
    for f in ("gen_phys.py", "core_flow.py"):
        assert '"pack_check.tcl"' in (HERE / f).read_text(), f


def header_runs():
    import re
    return re.search(r"Calibration [0-9-]+, same script, ([0-9]+) databases", (HERE / "pack_check.tcl").read_text()).group(1)


def classify(tmp_path, h, v, env=None, lim=(300, 600)):
    e = env or {}
    args = " ".join(str(x) for x in (h, v, lim[0], lim[1], e.get("STOP", 0), "{%s}" % e.get("HOT", ""), "{%s}" % e.get("VERT", "")))
    tcl = tmp_path / "c.tcl"
    tcl.write_text(f"source {HERE / 'pack_check.tcl'}\nputs [ot_pack_classify {args}]\n")
    r = subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return dict(zip(*[iter(r.stdout.split())] * 2))


@needs_tclsh
@pytest.mark.parametrize("h,v,verdict,severe", [(554, 1190, "PACKED", "1"), (227, 513, "OK", "0"), (343, 270, "PACKED", "0"),
                                                 (475, 0, "PACKED", "1"), (474, 0, "PACKED", "0"), (0, 1000, "PACKED", "1"), (0, 999, "PACKED", "0"),
                                                 (475, 1000, "PACKED", "1"), (474, 999, "PACKED", "0")])
def test_classification_and_severe_boundaries(tmp_path, h, v, verdict, severe):
    c = classify(tmp_path, h, v)
    assert (c["verdict"], c["severe"], c["stop"]) == (verdict, severe, "0")      # no default stop, whatever the numbers


@needs_tclsh
def test_severe_is_or_of_the_two_numbers_not_and(tmp_path):
    assert classify(tmp_path, 500, 0)["severe"] == "1" and classify(tmp_path, 0, 1500)["severe"] == "1"
    assert classify(tmp_path, 400, 0)["severe"] == "0" and classify(tmp_path, 0, 900)["severe"] == "0"


@needs_tclsh
def test_stop_env_and_thresholds_stop_only_at_the_threshold(tmp_path):
    assert classify(tmp_path, 343, 270, {"STOP": 1})["stop"] == "1"              # PACKED + STOP=1
    assert classify(tmp_path, 227, 513, {"STOP": 1})["stop"] == "0"              # OK stays OK under STOP=1
    assert classify(tmp_path, 554, 1190, {"STOP": 0})["stop"] == "0"             # severe alone never stops
    assert classify(tmp_path, 554, 10, {"HOT": 554})["stop"] == "1" and classify(tmp_path, 553, 10, {"HOT": 554})["stop"] == "0"
    assert classify(tmp_path, 10, 1190, {"VERT": 1190})["stop"] == "1" and classify(tmp_path, 10, 1189, {"VERT": 1190})["stop"] == "0"
    assert classify(tmp_path, 10, 1190, {"HOT": 554})["stop"] == "0"             # the hot threshold looks at hot bins only
    assert classify(tmp_path, 554, 10, {"VERT": 1190})["stop"] == "0"            # and the vertical one at vertical only
    for off in ("", "0", "abc"):                                                 # empty / 0 / junk = off
        assert classify(tmp_path, 554, 1190, {"HOT": off, "VERT": off})["stop"] == "0"


SEVERE_BODY = PACKED          # 20 hot bins / 0 vertical; severe limits are lowered through the file's own variables below


@needs_tclsh
def test_check_stops_on_threshold_env_and_not_by_default(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20"})
    assert r.returncode == 0                                                      # default: no stop
    r = run(tmp_path, PACKED, {"OT_PACK_CHECK_STOP_HOT": "20"})
    assert r.returncode != 0 and "OT_PACK_CHECK:" in r.stderr and "stage grt" in r.stderr   # stops at the threshold even though verdict is OK (lim 300)
    r = run(tmp_path, PACKED, {"OT_PACK_CHECK_STOP_HOT": "21"})
    assert r.returncode == 0                                                      # below the threshold: no stop
    r = run(tmp_path, PACKED, {"OT_PACK_CHECK_STOP_VERT": "1"})
    assert r.returncode == 0                                                      # vertical threshold ignores hot bins


@needs_tclsh
def test_severe_log_line_and_json(tmp_path):
    r = run(tmp_path, PACKED, post="set ::ot_pack_sev_hot 20", env={"OT_PACK_HBINS": "20", "REPORTS_DIR": str(tmp_path), "OT_PACK_CHECK_STOP_HOT": "999"}, stage="place")
    assert r.returncode == 0, r.stderr
    sev = [l for l in r.stdout.splitlines() if l.startswith("OT_PACK_CHECK PACKED-SEVERE")]
    assert len(sev) == 1 and "stage=place" in sev[0] and "hot_bins=20 " in sev[0] and f"{header_runs()} earlier calibration runs" in sev[0]
    assert (tmp_path / "pack_check_place.json").exists() and not (tmp_path / "pack_check_grt.json").exists()
    j = json.loads((tmp_path / "pack_check_place.json").read_text())
    assert j["stage"] == "place" and j["verdict"] == "PACKED" and j["severe"] is True and j["hot_bins"] == 20 and j["vertical_hot_bins"] == 0
    assert j["limit_hot_bins"] == 20 and j["limit_vertical_hot_bins"] == 600 and j["severe_hot_bins"] == 20 and j["severe_vertical_hot_bins"] == 1000
    assert j["calibration_runs"] == header_runs() == "15" and j["stop_hot"] == "999" and j["worst"][0]["hot_bins"] >= 10
    # the grt run of the same kit writes its own file
    r = run(tmp_path, PACKED, {"REPORTS_DIR": str(tmp_path)}, stage="grt")
    assert json.loads((tmp_path / "pack_check_grt.json").read_text())["stage"] == "grt"
    assert "PACKED-SEVERE" not in r.stdout and json.loads((tmp_path / "pack_check_grt.json").read_text())["severe"] is False


@needs_tclsh
def test_stop_error_is_written_to_json_first(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_CHECK_STOP_HOT": "20", "REPORTS_DIR": str(tmp_path)}, stage="place")
    assert r.returncode != 0 and json.loads((tmp_path / "pack_check_place.json").read_text())["hot_bins"] == 20


@needs_tclsh
def test_failure_inside_the_check_never_stops_but_its_own_stop_does(tmp_path):
    broken = "proc BLK {m args} { error {boom inside the check} }\n"          # getDbUnitsPerMicron raises
    r = run(tmp_path, broken, stage="place", call="ot_pack_check_guarded")
    assert r.returncode == 0 and "OT_PACK_CHECK skipped: boom inside the check" in r.stdout and "RET " in r.stdout
    r = run(tmp_path, broken, {"OT_PACK_CHECK_STOP": "1", "OT_PACK_CHECK_STOP_HOT": "1"}, stage="place", call="ot_pack_check_guarded")
    assert r.returncode == 0                                                      # a broken check does not stop even with every stop set
    r = run(tmp_path, PACKED, {"OT_PACK_CHECK_STOP_HOT": "20"}, stage="place", call="ot_pack_check_guarded")
    assert r.returncode != 0 and "OT_PACK_CHECK:" in r.stderr                     # the deliberate stop passes through the guard
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20"}, stage="place", call="ot_pack_check_guarded")
    assert r.returncode == 0


VERT = "for {set k 0} {$k < 320} {incr k} { mknet N$k 0 0 270 114000 }\nmkinst I0 MS 0 0\n"      # 0 hot bins, 20 vertical hot bins


@needs_tclsh
def test_vertical_threshold_env_stops_only_at_the_threshold(tmp_path):
    assert run(tmp_path, VERT, {"OT_PACK_CHECK_STOP_VERT": "20"}).returncode != 0
    assert run(tmp_path, VERT, {"OT_PACK_CHECK_STOP_VERT": "21"}).returncode == 0
    assert run(tmp_path, VERT, {"OT_PACK_CHECK_STOP_HOT": "1"}).returncode == 0          # hot threshold does not look at vertical bins
    assert run(tmp_path, VERT).returncode == 0


@needs_tclsh
def test_calibration_count_comes_from_the_header_and_is_never_invented(tmp_path):
    src = (HERE / "pack_check.tcl").read_text()
    odd = tmp_path / "odd"
    odd.mkdir()
    (odd / "pack_check.tcl").write_text(src.replace("same script, 15 databases", "same script, 7 databases"))
    tcl = tmp_path / "h.tcl"
    tcl.write_text(f"source {odd / 'pack_check.tcl'}\nputs CALIB=$::ot_pack_calib_runs\n")
    assert "CALIB=7" in subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True).stdout
    (odd / "pack_check.tcl").write_text(src.replace("same script, 15 databases", "same script"))
    assert "CALIB=unknown" in subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True).stdout


def family(tmp_path, fam, h, v, stage="place"):
    tcl = tmp_path / "f.tcl"
    tcl.write_text(f"source {HERE / 'pack_check.tcl'}\nputs [dict get [ot_pack_family {{{fam}}} {h} {v} {stage}] text]\n")
    r = subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


@needs_tclsh
def test_family_reference_cites_ratio_and_says_routed_vs_placed(tmp_path):
    t = family(tmp_path, "c1x_t6", 836, 440)
    assert t.startswith("vs family ref c1x_t6 1672/880: ratio h 0.50 v 0.50") and "routed database" in t and "stage=place" in t
    t = family(tmp_path, "c1x_t9ext", 1834, 1159)
    assert "ratio h 1.00 v 1.00" in t and "placed database" in t
    assert "ratio h 1.00 v n/a" in family(tmp_path, "lepe_nh_mus_t1", 123, 50)          # reference 0 -> no division


@needs_tclsh
def test_family_never_guessed(tmp_path):
    assert family(tmp_path, "", 1, 1) == "no family reference"
    assert family(tmp_path, "c1x", 1, 1) == "no family reference (unknown family c1x)"       # no prefix matching either


@needs_tclsh
def test_family_in_log_and_json_and_verdict_unchanged(tmp_path):
    base = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "REPORTS_DIR": str(tmp_path)}, stage="place")
    vb = [l for l in base.stdout.splitlines() if l.startswith("OT_PACK_CHECK stage=place")][0]
    assert "OT_PACK_CHECK FAMILY stage=place hot_bins=20 vertical_hot_bins=0 no family reference" in base.stdout
    j = json.loads((tmp_path / "pack_check_place.json").read_text())
    assert j["family"] == "" and j["family_text"] == "no family reference" and j["family_ratio_hot"] == ""
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "REPORTS_DIR": str(tmp_path), "OT_PACK_FAMILY": "c1x_t6"}, stage="place")
    assert r.returncode == 0, r.stderr
    assert "vs family ref c1x_t6 1672/880: ratio h 0.01 v 0.00" in r.stdout
    j = json.loads((tmp_path / "pack_check_place.json").read_text())
    assert j["family"] == "c1x_t6" and j["family_ref_hot"] == "1672" and j["family_ref_vertical"] == "880" and j["family_ratio_hot"] == "0.01"
    assert j["family_ref_state"] == "routed" and j["verdict"] == "PACKED" and j["hot_bins"] == 20     # the reference never changes the verdict
    assert [l for l in r.stdout.splitlines() if l.startswith("OT_PACK_CHECK stage=place")][0] == vb
    r = run(tmp_path, PACKED, {"OT_PACK_FAMILY": 'x"y', "REPORTS_DIR": str(tmp_path)}, stage="place")
    json.loads((tmp_path / "pack_check_place.json").read_text())                                   # a odd key keeps the JSON valid


def test_pack_hook_is_first_in_pre_cts_and_pack_check_is_copied_into_the_kit():
    """pre_cts.tcl sources /work/pack_check.tcl; /work is the kit dir (hold_cap.tcl, regdup.tcl, cell_census.tcl reach it the same way: copied into kd by gen_phys)"""
    g = (HERE / "gen_phys.py").read_text()
    assert "source /work/pack_check.tcl" in g and "ot_pack_check_guarded place" in g
    i = g.index("hc_hook = pack_hook + hc_hook")
    assert g.index("pack_hook = (") < i < g.index('(kd / "pre_cts.tcl").write_text(hc_hook + rd_hook + clock_phase_tcl')
    cp = g[g.index("for f in hook_closure((\"face_flops.tcl\""):]
    cp = cp[:cp.index("shutil.copyfile(Path(__file__).with_name(f), kd / f)")]
    assert '"pack_check.tcl"' in cp                                              # the file that pre_cts.tcl sources is copied to the kit


def test_generated_kit_pre_cts_sources_pack_check_first(tmp_path):
    """the real generator (write_type_kit on the PAIR fixture): pre_cts.tcl sources /work/pack_check.tcl before anything else, and the
    file it sources is in the kit directory (= /work in the container, like hold_cap.tcl / cell_census.tcl)"""
    import copy
    import sys
    sys.path.insert(0, str(HERE))
    import gen_phys
    import schema
    from test_g2 import PAIR
    gen_phys.write_type_kit(schema.Plan(copy.deepcopy(PAIR)), "fa", str(tmp_path), [])
    kd = tmp_path / "fa"
    pre = (kd / "pre_cts.tcl").read_text()
    assert "source /work/pack_check.tcl" in pre and "ot_pack_check_guarded place" in pre
    assert pre.index("PACK-SEVERE") < pre.index("clock_phase") if "clock_phase" in pre else True
    assert pre.lstrip().startswith("# PACK-SEVERE")                              # first thing in the file, before hold_cap / regdup / clock taps
    assert (kd / "pack_check.tcl").read_bytes() == (HERE / "pack_check.tcl").read_bytes()
    # sourced for real: the kit copy defines the procs the hook calls
    assert "proc ot_pack_check_guarded" in (kd / "pack_check.tcl").read_text()


def _run_tcl(tmp_path, text):
    f = tmp_path / "h.tcl"
    f.write_text(text)
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60)


BROKEN = "proc ot_pack_check_guarded {stage} { puts hello\n"        # unbalanced brace: `source` itself raises "missing close-brace"


@needs_tclsh
def test_syntax_error_in_pack_check_does_not_stop_pre_cts_or_grt_pre(tmp_path):
    """both entry points source pack_check.tcl inside catch: a broken file prints 'OT_PACK_CHECK skipped' and the flow goes on"""
    import copy
    import sys
    sys.path.insert(0, str(HERE))
    import gen_phys
    import schema
    from test_g2 import PAIR
    gen_phys.write_type_kit(schema.Plan(copy.deepcopy(PAIR)), "fa", str(tmp_path / "k"), [])
    line = next(l for l in (tmp_path / "k/fa/pre_cts.tcl").read_text().splitlines() if "source /work/pack_check.tcl" in l)
    assert "catch {uplevel #0 {source /work/pack_check.tcl}}" in line                 # the wrapped form
    bad = tmp_path / "pack_check.tcl"
    bad.write_text(BROKEN)
    r = _run_tcl(tmp_path, line.replace("/work/pack_check.tcl", str(bad)) + "\nputs FLOW_CONTINUES\n")
    assert r.returncode == 0 and "OT_PACK_CHECK skipped: missing close-brace" in r.stdout and "FLOW_CONTINUES" in r.stdout, r.stderr + r.stdout
    g = (HERE / "grt_pre.tcl").read_text()
    blk = g[g.index("if {[file exists [file join $gp_dir pack_check.tcl]]}"):g.index("source [file join $gp_dir vclk_corner.tcl]")]
    r = _run_tcl(tmp_path, f"set gp_dir {tmp_path}\n{blk}\nputs FLOW_CONTINUES\n")
    assert r.returncode == 0 and "OT_PACK_CHECK skipped: missing close-brace" in r.stdout and "FLOW_CONTINUES" in r.stdout, r.stderr + r.stdout
    # a healthy file still runs the check (the guard did not swallow the call)
    bad.write_text((HERE / "pack_check.tcl").read_text() + "\nproc ot_pack_check {args} { puts CHECK_CALLED }\n")
    r = _run_tcl(tmp_path, f"set gp_dir {tmp_path}\n{blk}\nputs FLOW_CONTINUES\n")
    assert "CHECK_CALLED" in r.stdout and "skipped" not in r.stdout


def _hook_line(tmp_path):
    import copy
    import sys
    sys.path.insert(0, str(HERE))
    import gen_phys
    import schema
    from test_g2 import PAIR
    gen_phys.write_type_kit(schema.Plan(copy.deepcopy(PAIR)), "fa", str(tmp_path / "k"), [])
    return next(l for l in (tmp_path / "k/fa/pre_cts.tcl").read_text().splitlines() if "source /work/pack_check.tcl" in l)


def _run_hook(tmp_path, env=None, pc=None):
    """execute the REAL generated hook line (only /work/pack_check.tcl is re-pointed) on the stub database of PACKED (20 hot bins)"""
    import os
    line = _hook_line(tmp_path).replace("/work/pack_check.tcl", str(pc or HERE / "pack_check.tcl"))
    tcl = tmp_path / "hook.tcl"
    tcl.write_text(STUB + PACKED + "\n" + line + "\nputs FLOW_CONTINUES\n")
    e = {k: v for k, v in os.environ.items() if not k.startswith("OT_PACK")}
    e.pop("REPORTS_DIR", None)
    e.update(env or {})
    return subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True, timeout=300, env=e)


@needs_tclsh
def test_generated_hook_runs_the_check_advisory_stop_and_off(tmp_path):
    r = _run_hook(tmp_path, {"OT_PACK_HBINS": "20"})
    assert r.returncode == 0 and "FLOW_CONTINUES" in r.stdout, r.stderr                       # advisory by default, even PACKED
    assert "OT_PACK_CHECK stage=place" in r.stdout and "hot_bins=20 " in r.stdout and "verdict=PACKED" in r.stdout   # the check really ran
    r = _run_hook(tmp_path, {"OT_PACK_CHECK_STOP_HOT": "20"})
    assert r.returncode != 0 and "OT_PACK_CHECK: " in r.stderr and "FLOW_CONTINUES" not in r.stdout       # 20 hot bins >= 20 stops
    r = _run_hook(tmp_path, {"OT_PACK_CHECK_STOP_HOT": "21"})
    assert r.returncode == 0 and "FLOW_CONTINUES" in r.stdout and "hot_bins=20 " in r.stdout
    r = _run_hook(tmp_path, {"OT_PACK_CHECK": "0", "OT_PACK_CHECK_STOP_HOT": "1"})
    assert r.returncode == 0 and "OT_PACK_CHECK off" in r.stdout and "stage=place bin_um" not in r.stdout


@needs_tclsh
def test_generated_hook_missing_pack_check_is_visible_not_silent(tmp_path):
    r = _run_hook(tmp_path, pc=tmp_path / "not_there.tcl")
    assert r.returncode == 0 and "FLOW_CONTINUES" in r.stdout
    assert "OT_PACK_CHECK WARN stage=place: pack_check.tcl is not in the kit" in r.stdout and "skipped" not in r.stdout

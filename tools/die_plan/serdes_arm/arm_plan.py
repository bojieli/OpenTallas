#!/usr/bin/env python3
"""arm_plan.py: the plan / insert-script generators of the serdes capture-skew ECO "arm4".

Origin: CODEX-R (arm.py, build_hooks.py, guarded_plan.py, 12-05), logic kept as is; only the file arguments became function arguments and
the generated text is returned instead of written.  Packaged by SERDES-ECO 12-06.

  arm1_plan(ep_tt_tsv, ep_ff_tsv)   base sign-off endpoint tables -> plan rows [kind, instance, pin, "cell,cell"]:
                                    CK rows: TT setup < -42 ps -> capture-clock delay chain (BUFx4 / HB4xp67 ladder sized from the deficit to -28 ps);
                                    D rows : every FF hold endpoint -> ceil((10 - slack) / 29.8) HB4xp67 pads in front of the D pin
  guarded_plan(arm1_rows, routed_tt, routed_ff, pred_tt, pred_ff)
                                    second round: adds a hold guard (HB4xp67 pads) to setup-safe D pins whose routed FF slack < 12 ps, to D pins
                                    the preview still predicts negative, and one more BUFx4 on clock chains whose preview TT slack < -31 ps
  patch_insert(capskew_eco_insert_tcl)  arm.py: the data pad may sit on an input-port net (INPUT bterm kept on the original net, only the D sink
                                    moves) and instance names resolve through an escaped-name lookup table
  patch_sites(insert_tcl)           build_hooks.py: every new cell takes the site chosen by seat.py (sites.tsv), no detailed_placement
"""
import csv
import gzip
import json
import math
import sys
from pathlib import Path

HB = "HB4xp67_ASAP7_75t_R"
BUF = "BUFx4_ASAP7_75t_R"
LADDER = [(20, [BUF]), (42, [BUF, BUF]), (65, [HB]), (86, [HB, BUF]), (107, [HB, BUF, BUF]), (130, [HB, HB])]


def min_slack(path, column, key="endpoint"):
    path = Path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    out = {}
    with opener(path, "rt") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            pin = r[key]
            slack = float(r[column])
            out[pin] = min(out.get(pin, slack), slack)
    return out


def arm1_plan(ep_tt, ep_ff):
    rows = []
    for pin, slack in min_slack(ep_tt, "tt_setup_slack_ps").items():
        if slack < -42:
            inst, _ = pin.rsplit("/", 1)
            deficit = -28 - slack
            cells = next(c for delay, c in LADDER if delay >= deficit)
            rows.append(["CK", inst, "CLK", ",".join(cells)])
    for pin, slack in min_slack(ep_ff, "ff_hold_slack_ps").items():
        inst, term = pin.rsplit("/", 1)
        assert term == "D"
        count = math.ceil((10 - slack) / 29.8)
        rows.append(["D", inst, term, ",".join([HB] * count)])
    return rows


def guarded_plan(arm1_rows, routed_tt, routed_ff, pred_tt, pred_ff):
    """routed_*: {endpoint: min slack}; pred_*: {endpoint: min slack} of the preview; arm1_rows as arm1_plan returns."""
    plan = {(kind, inst, pin): cells.split(",") for kind, inst, pin, cells in arm1_rows}
    tt, ff = routed_tt, routed_ff
    for pin, slack in ff.items():
        if slack >= 12 or not pin.endswith("/D"):
            continue
        inst = pin.rsplit("/", 1)[0]
        key = ("D", inst, "D")
        current = len(plan.get(key, []))
        if tt.get(pin, -999) < 130 + 70 * current:
            continue
        count = max(current, math.ceil((28 - slack) / 29.8))
        plan[key] = [HB] * count
    for pin, slack in pred_ff.items():
        if slack < 0 and tt[pin] > 150:
            inst, term = pin.rsplit("/", 1)
            assert term == "D"
            plan.setdefault(("D", inst, term), [HB])
    for pin, slack in pred_tt.items():
        if slack < -31:
            assert ff[pin] > 150
            inst, term = pin.rsplit("/", 1)
            assert term == "D"
            plan.setdefault(("CK", inst, "CLK"), []).append(BUF)
    return [[*key, ",".join(cells)] for key, cells in plan.items()]


def libs_text(libraries_json):
    """libs.tcl of route_changed.tcl: the sign-off TT library set (signoff/tt/libraries.json), in its order"""
    libs = json.loads(Path(libraries_json).read_text())["libraries"]
    return "".join("read_liberty {%s}\n" % x["path"] for x in libs)


def plan_text(rows):
    return "".join("\t".join(r) + "\n" for r in rows)


def taps_text(ot_clock_taps_json):
    taps = json.loads(Path(ot_clock_taps_json).read_text())["sinks"]
    return "\n".join(sorted(taps)) + "\n"


OLD_NET_CHECK = 'if {[llength [$net getBTerms]] || [$net getSigType] ne "SIGNAL"}'
NEW_NET_CHECK = '''foreach bt [$net getBTerms] {
      if {[$bt getIoType] ne "INPUT"} {error "non-input boundary on data ECO: [$bt getName]"}
    }
    if {$pin ne "D" || ![$it isInputSignal] || [$net getSigType] ne "SIGNAL"}'''
LOOKUP = r'''set lookup {}
foreach i [$blk getInsts] {
    set name [regsub -all {\\([][/])} [$i getName] {\1}]
    if {[dict exists $lookup $name]} {dict set lookup $name ambiguous} else {dict set lookup $name $i}
}
proc ot_cs_inst {blk name} {
    if {![dict exists $::lookup $name]} {return NULL}
    set i [dict get $::lookup $name]
    if {$i eq "ambiguous"} {error "ambiguous instance: $name"}
    return $i
}
'''
SLOTS = '''set slots {}
set fp [open /out/sites.tsv r]
foreach line [split [string trim [read $fp]] "\n"] {
    lassign [split $line "\t"] nm xx yy orient
    dict set slots $nm [list $xx $yy $orient]
}
close $fp
set new {};'''
SITE_OLD = '$ni setOrient $orient; $ni setLocation $x $y;'
SITE_NEW = '''lassign [dict get $slots [$ni getName]] xsite ysite osite
    $ni setOrient $osite; $ni setLocation $xsite $ysite;'''


def patch_insert(tcl):
    assert tcl.count(OLD_NET_CHECK) == 1
    tcl = tcl.replace(OLD_NET_CHECK, NEW_NET_CHECK)
    start = tcl.index("proc ot_cs_inst")
    end = tcl.index("set rows {};", start)
    return tcl[:start] + LOOKUP + tcl[end:]


def patch_sites(tcl):
    for old in ("set new {};", SITE_OLD, "\ndetailed_placement\n"):
        assert tcl.count(old) == 1, old
    tcl = tcl.replace("set new {};", SLOTS)
    tcl = tcl.replace(SITE_OLD, SITE_NEW)
    return tcl.replace("\ndetailed_placement\n", "\n")


def check_sites(plan_rows, sites_tsv):
    sites = Path(sites_tsv).read_text().splitlines()
    need = sum(len(r[3].split(",")) for r in plan_rows)
    assert len(sites) == need and len({s.split("\t")[0] for s in sites}) == len(sites), (len(sites), need)


if __name__ == "__main__":
    sys.exit("library module; driver: serdes_arm/run.py")

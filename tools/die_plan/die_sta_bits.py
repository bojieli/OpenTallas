#!/usr/bin/env python3
"""die_sta_bits.py: per-BIT seam timing of a finished die_sta.py run (die_sta.json keeps only the worst per bus).

    die_sta_bits.py gen  RUN_DIR --corner FF        write RUN_DIR/bits_FF.tcl (libs / netlists / SPEF / constraints of
                                                    sta_ilm_FF.tcl, the run's own seam list, one TSV row per seam bit)
    die_sta_bits.py run  RUN_DIR --corner FF        gen, then OpenSTA (die_sta.run_sta) (RUN_DIR must be intact:
                                                    ILMs and OUT/stitch still present); -> RUN_DIR/bits_FF.tsv
    die_sta_bits.py sum  TSV... [--top N]           per (seam group): bits, violating bits, worst slack, arrivals

Row: seam, dst pin, src pin, worst capture register, worst launch register (max/min fan-in by CK arrival), min slack
and max slack at the destination port's leaf pins, data arrival at the port (min / max), capture CK arrival of the
register behind the min-slack leaf pin, launch CK arrival.  No gate and no verdict: it is the input of per-bit repair
(hold demand) and diagnosis.  The corner's constraints are exactly the run's (nothing is relaxed or added)."""
import argparse
import collections
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEEP_PROCS = ("ot_leaf", "ot_ck", "ot_ckpin", "ot_arr", "ot_ckmin")
COLS = ("seam", "dst_pin", "src_pin", "slack_min", "slack_max", "port_arr_min", "port_arr_max", "cap_reg",
        "cap_ck", "lau_reg", "lau_ck_min", "lau_ck_max")

BODY = r"""
proc ot_prop {q p} { if {[catch {set x [get_property $q $p]}] || $x eq "" || [string match *INF* $x]} { return NA }; return $x }
proc ot_pick {pins prop better} { set bv NA; set bq ""; foreach q $pins { set x [ot_prop $q $prop]; if {$x eq "NA"} { continue }
  if {$bv eq "NA" || [expr $x $better $bv]} { set bv $x; set bq $q } }; return [list $bv $bq] }
proc ot_end {q fan} { if {[catch {set r [all_fanin -to $q -startpoints_only -flat]}] && $fan eq "in"} { return {} }
  if {$fan eq "out" && [catch {set r [all_fanout -from $q -endpoints_only -flat]}]} { return {} }; return $r }
set out [open $ot_bits_out w]
puts $out [join $ot_cols \t]
set t1 [clock milliseconds]
set ot_w [sta::worst_slack_cmd max]; set ot_w [sta::worst_slack_cmd min]
foreach g $OT_SEAMS { lassign $g gname bits
  foreach b $bits { lassign $b d s; set lv [ot_leaf $d input]; set lo [ot_leaf $s output]
    if {![llength $lv]} { continue }
    lassign [ot_pick $lv slack_min <] smin qmin
    lassign [ot_pick $lv slack_max <] smax qmax
    if {$smin eq "NA" && $smax eq "NA"} { continue }
    set q [expr {$qmin ne "" ? $qmin : $qmax}]
    set amin [lindex [ot_pick $lv arrival_min_rise <] 0]; set b2 [lindex [ot_pick $lv arrival_min_fall <] 0]
    if {$b2 ne "NA" && ($amin eq "NA" || $b2 < $amin)} { set amin $b2 }
    set amax [lindex [ot_pick $lv arrival_max_rise >] 0]; set b2 [lindex [ot_pick $lv arrival_max_fall >] 0]
    if {$b2 ne "NA" && ($amax eq "NA" || $b2 > $amax)} { set amax $b2 }
    set creg ""; set cck NA; set c [ot_ckpin [get_full_name $q]]
    if {$c ne ""} { set creg [get_full_name $q]; set cck [ot_ck $c] } else {
      foreach e [ot_end $q out] { set n [get_full_name $e]; set c [ot_ckpin $n]; if {$c ne ""} { set creg $n; set cck [ot_ck $c]; break } } }
    set lreg ""; set lmin NA; set lmax NA
    if {[llength $lo]} { set n [get_full_name [lindex $lo 0]]; set c [ot_ckpin $n]
      if {$c eq ""} { foreach e [ot_end [lindex $lo 0] in] { set n [get_full_name $e]; set c [ot_ckpin $n]; if {$c ne ""} { break } } }
      if {$c ne ""} { set lreg [file dirname $n]; set lmin [ot_ckmin $c]; set lmax [ot_ck $c] } }
    puts $out [join [list $gname $d $s $smin $smax $amin $amax $creg $cck $lreg $lmin $lmax] \t] } }
close $out
puts "OT_BITS [expr {([clock milliseconds]-$t1)/1000.0}] s"
"""


def script(run, corner):
    """the bits tcl of RUN_DIR/sta_ilm_<corner>.tcl: everything up to the first report statement, the run's seam procs,
    its seam list, then BODY."""
    run = Path(run).resolve()
    src = (run / f"sta_ilm_{corner}.tcl").read_text().splitlines()
    cut = next((i for i, l in enumerate(src) if l.startswith("set fh [open ")), None)
    seams = next((l for l in src if l.startswith("source ") and l.rstrip().endswith("_seams.tcl")), None)
    if cut is None or seams is None:
        raise SystemExit(f"die_sta_bits: {run}/sta_ilm_{corner}.tcl: report start / seam source line not found")
    head = [l for l in src[:cut] if not l.startswith("proc ") or l.split()[1] in KEEP_PROCS]
    procs = [l for l in src[cut:] if l.startswith("proc ") and l.split()[1] in KEEP_PROCS]
    missing = set(KEEP_PROCS) - {l.split()[1] for l in head + procs if l.startswith("proc ")}
    if missing:
        raise SystemExit(f"die_sta_bits: procs {sorted(missing)} not found in sta_ilm_{corner}.tcl")
    return "\n".join(head + procs + [seams, f"set ot_bits_out {run}/bits_{corner}.tsv",
                                     "set ot_cols {" + " ".join(COLS) + "}"]) + BODY


def cmd_run(a):
    run = Path(a.dir).resolve()
    tcl = run / f"bits_{a.corner}.tcl"
    tcl.write_text(script(run, a.corner))
    if a.cmd == "gen":
        return 0
    sys.path.insert(0, str(HERE))
    import die_sta                                  # the engine of the run itself (OpenSTA, die_sta.run_sta)
    die_sta.THREADS = a.threads
    rc, seconds, rss = die_sta.run_sta(tcl, run / f"bits_{a.corner}.log")
    print(f"die_sta_bits {a.corner}: exit {rc} {seconds} s {rss} GB -> {run}/bits_{a.corner}.tsv")
    return rc


def read(paths):
    for p in paths:
        with open(p) as f:
            head = f.readline().rstrip("\n").split("\t")
            for line in f:
                yield dict(zip(head, line.rstrip("\n").split("\t")))


def num(x):
    return None if x in ("NA", "") else float(x)


def cmd_sum(a):
    g = collections.defaultdict(list)
    for r in read(a.tsv):
        g[r["seam"]].append(r)
    rows = []
    for k, v in g.items():
        mins = [num(r["slack_min"]) for r in v if num(r["slack_min"]) is not None]
        maxs = [num(r["slack_max"]) for r in v if num(r["slack_max"]) is not None]
        rows.append((min(mins) if mins else 0.0, k, len(v), sum(x < 0 for x in mins), min(maxs) if maxs else None,
                     sum(x < -42 for x in maxs)))
    for w, k, n, nneg, s, sneg in sorted(rows)[:a.top]:
        print(f"{k}\tbits {n}\thold_neg {nneg}\thold_worst {w}\tsetup_worst {s}\tsetup_below_-42 {sneg}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("gen", "run"):
        p = sub.add_parser(n)
        p.add_argument("dir"); p.add_argument("--corner", required=True, choices=("TT", "FF"))
        p.add_argument("--threads", type=int, default=4)
    p = sub.add_parser("sum")
    p.add_argument("tsv", nargs="+"); p.add_argument("--top", type=int, default=60)
    a = ap.parse_args(argv)
    return cmd_sum(a) if a.cmd == "sum" else cmd_run(a)


if __name__ == "__main__":
    raise SystemExit(main())

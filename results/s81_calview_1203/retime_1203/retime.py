#!/usr/bin/env python3
"""S81-CALVIEW2: STA-only old/new base566 view comparison on a saved column-frame database.  Reads the kit read-only, writes only OUT.
usage: retime.py KIT OUT NEWLIBDIR STAGE   (STAGE = odb basename without .odb, e.g. 4_cts)"""
import json, re, subprocess, sys, hashlib, glob, os, time
from pathlib import Path
K, O, N = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
stage = sys.argv[4]
M = 'ot_s81_sstn_base566'
odb = sorted(glob.glob(str(K / 'run/results/asap7/*/base' / (stage + '.odb'))))[0]
base = Path(odb).parent
pref = stage.split('_')[0]
sdc = None
for c in (stage + '.sdc', {'3': '3_place', '4': '4_cts', '5': '5_1_grt', '6': '6_final'}[pref] + '.sdc', '4_cts.sdc', '3_place.sdc'):
    if (base / c).is_file():
        sdc = base / c; break
O.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]
res = dict(kit=str(K), odb=odb, odb_sha=sha(odb), sdc=str(sdc), stage=stage)
TCL = r'''
set corner $::env(CORNER_); set which $::env(WHICH)
set field [expr {$corner eq "TT" ? "TC_LIB_FILES" : "BC_LIB_FILES"}]
set out [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; make --no-print-directory -s -C /OpenROAD-flow-scripts/flow DESIGN_CONFIG=/work/config.mk print-$1} x $field]
regexp "$field\\s*\[:=\]\\s*(\[^\n\]*)" $out -> v
foreach f [regexp -all -inline {\S+} $v] {
  set b [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
  set use $f
  if {[file isfile $b]} {set use $b}
  if {$which eq "new" && [string match *ot_s81_sstn_base566_* [file tail $f]]} {set use /new/[file tail $f]}
  if {[string match *sstn_base566* $f]} {puts "RT lib $use [lindex [exec sha256sum $use] 0]"}
  read_liberty $use
}
read_db /base/$::env(STAGE).odb
read_sdc /base/$::env(SDC)
if {[file isfile /work/setRC_rcx.tcl]} {source /work/setRC_rcx.tcl}
estimate_parasitics -placement
if {$::env(CTS) eq "1"} {set_propagated_clock [all_clocks]}
set mm [expr {$corner eq "TT" ? "max" : "min"}]
puts "RT wns [sta::time_sta_ui [sta::worst_slack_cmd $mm]]"
puts "RT tns [sta::time_sta_ui [sta::total_negative_slack_cmd $mm]]"
set block [ord::get_db_block]
set n 0
foreach i [$block getInsts] {
  if {[[$i getMaster] getName] ne "ot_s81_sstn_base566"} continue
  incr n
  foreach t [$i getITerms] {
    set mt [$t getMTerm]
    if {[$mt getSigType] ne "SIGNAL"} continue
    set nm "[$i getName]/[$mt getName]"
    set p [sta::get_port_pin_error x [get_pins [string map {\\ {}} $nm]]]
    if {$p eq ""} continue
    puts "PIN [$mt getIoType] [$mt getName] [get_property $p slack_$mm]"
  }
}
puts "RT stations $n"
report_checks -path_delay $mm -group_path_count 3 -format full_clock_expanded
'''
(O / 'rt.tcl').write_text(TCL)
cts = '1' if pref in ('4', '5', '6') else '0'
for which in ('old', 'new'):
    for c in ('TT', 'FF'):
        name = 's81cv2_%s_%s_%d_%d' % (which, c, os.getpid(), int(time.time()))
        argv = ['docker', 'run', '--rm', '--name', name, '--memory', '40g', '-v', '%s:/base:ro' % base, '-v', '%s:/work:ro' % K, '-v', '%s:/new:ro' % N, '-v', '%s:/out' % O,
                '-e', 'CORNER_=' + c, '-e', 'WHICH=' + which, '-e', 'STAGE=' + stage, '-e', 'SDC=' + sdc.name, '-e', 'CTS=' + cts, '-e', 'OT_NOMCAP_DIR=/work/nomcap',
                'openroad/orfs:asap7lock', '/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad', '-no_init', '-exit', '/out/rt.tcl']
        r = subprocess.run(argv, capture_output=True, text=True)
        log = r.stdout + r.stderr
        (O / ('%s_%s.log' % (which, c))).write_text(log)
        d = dict(rc=r.returncode)
        for k in ('wns', 'tns', 'stations'):
            m = re.findall(r'^RT %s (\S+)' % k, log, re.M)
            d[k] = float(m[-1]) if m else None
        m = re.findall(r'^RT lib \S+ (\S+)', log, re.M)
        d['lib'] = m[0][:12] if m else None
        for dr, key in (('INPUT', 'in'), ('OUTPUT', 'out')):
            v = []
            for pn, s in re.findall(r'^PIN %s (\S+) (\S+)' % dr, log, re.M):
                try:
                    f = float(s)
                except ValueError:
                    continue
                if abs(f) < 1e20 and not re.search('inf', s, re.I):
                    v.append((f, pn))
            if v:
                d[key] = dict(n=len(v), wns=round(min(v)[0], 2), worst=min(v)[1], tns=round(sum(min(0, a) for a, _ in v), 1), nviol=sum(a < 0 for a, _ in v), median=round(sorted(v)[len(v) // 2][0], 1))
        res['%s_%s' % (which, c)] = d
        (O / 'result.json').write_text(json.dumps(res, indent=1) + '\n')
        print(which, c, json.dumps(d), flush=True)
        if r.returncode:
            print(log[-2000:]); sys.exit(1)

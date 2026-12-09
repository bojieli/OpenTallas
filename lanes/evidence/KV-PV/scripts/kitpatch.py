#!/usr/bin/env python3
"""kitpatch.py KIT STRIDE [KEY=VAL ...]: QC-DRTMASS arm prep on a PRIVATE kit copy: add the OT_FF_GRID_STRIDE comb to the kit's face_flops.tcl
(same hunks as main), set config.mk keys (replace or append), refresh the 1_* synth stamps (RESYNTH-GUARD)."""
import os, re, subprocess, sys
K = sys.argv[1].rstrip("/"); stride = sys.argv[2]; kv = [a.split("=", 1) for a in sys.argv[3:]]
p = f"{K}/face_flops.tcl"; s = open(p).read()
if "ff_grid_rs" not in s:
    a = "set ff_ns_stride 1; set ff_ns_inset 0\n"; assert s.count(a) == 1, "anchor 1"
    s = s.replace(a, a + '''set ff_grid_rs 1; set ff_grid_cs 1
if {[info exists ::env(OT_FF_GRID_STRIDE)] && [string trim $::env(OT_FF_GRID_STRIDE)] ne ""} {
  lassign [string trim $::env(OT_FF_GRID_STRIDE)] ff_grid_rs ff_grid_cs
  if {$ff_grid_cs eq ""} { set ff_grid_cs 1 }
  puts "OT_FACE_FLOPS station-grid comb: interior seats on every $ff_grid_rs row(s) x every $ff_grid_cs column(s) (OT_FF_GRID_STRIDE)"
}
''')
    a = '''  for {set rad 0} {$rad < 200} {incr rad} {
    for {set dr [expr {-$rad}]} {$dr <= $rad} {incr dr} {
      foreach dc [lsort -unique [list [expr {$rad - abs($dr)}] [expr {abs($dr) - $rad}]]] {
        set c [expr {$c0 + $dc}]; set r [expr {$r0 + $dr}]
        if {$c < 0 || $r < 0 || $c > $cmax || $r > $rmax || [dict exists $ff_gocc "$c,$r"] || [ff_pair_row_blocked $r]} continue
'''
    assert s.count(a) == 1, "anchor 2"
    s = s.replace(a, '''  global ff_grid_rs ff_grid_cs ff_grid_fallback
  if {![info exists ff_grid_rs]} { set ff_grid_rs 1; set ff_grid_cs 1 }
  foreach ff_try_g [expr {$ff_grid_rs > 1 || $ff_grid_cs > 1 ? [list [list $ff_grid_rs $ff_grid_cs] {1 1}] : [list {1 1}]}] {
  lassign $ff_try_g ff_grs ff_gcs
  for {set rad 0} {$rad < 200} {incr rad} {
    for {set dr [expr {-$rad}]} {$dr <= $rad} {incr dr} {
      foreach dc [lsort -unique [list [expr {$rad - abs($dr)}] [expr {abs($dr) - $rad}]]] {
        set c [expr {$c0 + $dc}]; set r [expr {$r0 + $dr}]
        if {$c < 0 || $r < 0 || $c > $cmax || $r > $rmax || $r % $ff_grs || $c % $ff_gcs || [dict exists $ff_gocc "$c,$r"] || [ff_pair_row_blocked $r]} continue
''')
    m = re.search(r"        \$f setPlacementStatus FIRM\n        return \[list \$cx \$cy\]\n      \}\n    \}\n  \}\n  return \"\"\n\}\n", s)
    assert m and len(re.findall(re.escape(m[0]), s)) == 1, "anchor 3"
    s = s.replace(m[0], '''        $f setPlacementStatus FIRM
        if {$ff_grs != $ff_grid_rs || $ff_gcs != $ff_grid_cs} { if {![info exists ff_grid_fallback]} { set ff_grid_fallback 0 }; incr ff_grid_fallback }
        return [list $cx $cy]
      }
    }
  }
  }
  return ""
}
''')
    os.unlink(p); open(p, "w").write(s)
c = f"{K}/config.mk"; t = open(c).read()
if not os.path.exists(c + ".pre_drtmass"): open(c + ".pre_drtmass", "w").write(t)
kv.append(["OT_FF_GRID_STRIDE", stride])
for k, v in kv:
    line = f"export {k} = {v}"
    t2, n = re.subn(rf"(?m)^export {re.escape(k)} [?:]?=.*$", line, t)
    t = t2 if n else t + ("" if t.endswith("\n") else "\n") + f"# QC-DRTMASS 12-06 arm\n{line}\n"
os.unlink(c); open(c, "w").write(t)
subprocess.run(f"find {K}/run -name '1_*' -exec touch {{}} +", shell=True, check=True)
print("patched", K, "stride", stride, dict(kv))

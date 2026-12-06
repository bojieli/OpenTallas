#!/usr/bin/env python3
# private tile-kit additions after gen.py phys (REDESIGN-COL): (1) seam nets (col3_c <-> bf16_half) dont_touch from PRE_CTS on, so no
# hold / repair cell can split them; (2) input-port hold stays in the pre-GRT FF hold build (face hold is the tile's job).
import sys
K=sys.argv[1]
p=K+'/pre_cts.tcl'; s=open(p).read()
assert 'OT_TILE_SEAM_DNT' not in s
s+='''
# REDESIGN-COL tile: seam nets (hard col3_c <-> bf16_half) are one net pin to pin: never buffered or padded
set ot_n 0
foreach net [[ord::get_db_block] getNets] {
  if {[$net getSigType] ne "SIGNAL" || [llength [$net getBTerms]]} continue
  set c 0; set h 0; set o 0
  foreach it [$net getITerms] {
    set m [[[$it getInst] getMaster] getName]
    if {$m eq "ot_v41_bf_col3_c"} {set c 1} elseif {$m eq "ot_v41_bf16_half"} {set h 1} else {incr o}
  }
  if {$c && $h && !$o} { $net setDoNotTouch 1; incr ot_n }
}
puts "OT_TILE_SEAM_DNT nets $ot_n"
if {$ot_n != 1242} { error "OT_TILE_SEAM_DNT expected 1242 seam nets, found $ot_n" }
'''
open(p,'w').write(s)
c=K+'/config.mk'; t=open(c).read()
assert 'OT_PREGRT_HOLD_PORTS' not in t
t+='\n# REDESIGN-COL tile: face hold is closed inside the tile (stock option: input ports stay in the pre-GRT FF hold build)\nexport OT_PREGRT_HOLD_PORTS = 1\n'
open(c,'w').write(t)
print('tile posthook ok')

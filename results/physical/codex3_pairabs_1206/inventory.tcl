read_db $::env(PAIR_DB)
set db [ord::get_db]
set b [ord::get_db_block]
puts "dbu [$b getDbUnitsPerMicron]"
set d [$b getDieArea]
puts "die [$d xMin] [$d yMin] [$d xMax] [$d yMax]"
foreach i [$b getInsts] {
  set m [$i getMaster]
  if {![$m isBlock]} continue
  set bb [$i getBBox]
  puts [list macro [$i getName] [$m getName] [$i getOrient] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
}
foreach l [$db getLibs] {
  foreach m [$l getMasters] {
    set n [$m getName]
    if {![regexp {^(kv3_pv_pair|kv3_head_eighth.*|ot_qwen_tp8_pv_join_t)$} $n]} continue
    set obs [dict create]
    foreach o [$m getObstructions] {
      set layer [$o getTechLayer]
      if {$layer eq "NULL"} continue
      dict incr obs [$layer getName]
    }
    set pins [dict create]
    foreach t [$m getMTerms] {
      foreach p [$t getMPins] {
        foreach box [$p getGeometry] {
          set layer [$box getTechLayer]
          if {$layer ne "NULL"} { dict incr pins [$layer getName] }
        }
      }
    }
    puts [list master $n [$m getWidth] [$m getHeight] obs $obs pins $pins]
  }
}

# TOOLPLACE-BOUNDED 11-29: station reach projection (bounded seat release) and post-placement hop-length check.
# Solver and model: stn_reach.py.  Hooks (gen_phys.install_stn_reach):
#   PRE_RESIZE   (after global placement and the stage balancer)  OT_TOOLPLACE_BOUND_UM set: project the released stations
#                so every hop is within the limit, re-seat the cells on those arcs; repair_design then buffers them there.
#   POST_DETAIL_PLACE   check every hop (report); with the bound on, a station hop over the limit after legalisation is
#                re-projected from the legalised positions and legalised again (OT_STNREACH_REPAIR_ROUNDS, default 2).
# Outputs in RESULTS_DIR: stn_reach_project.json, stn_reach_check.json (always), stn_reach_check_bound.json.
# Advisory: a failure here prints OT_STNREACH_FAILED and leaves the placement as it was; residual violations are WARN lines.
set ::ot_sr_script [info script]
proc ot_sr_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }

# -> list of station instance names: what the release freed (ot_toolplace_unseat.txt), else the seat rows it would free
proc ot_sr_station_names {} {
  set f $::env(RESULTS_DIR)/ot_toolplace_unseat.txt
  set names {}
  if {[file exists $f] && [file size $f] > 0} {
    set fh [open $f r]
    foreach ln [split [read $fh] "\n"] { if {$ln ne ""} { lappend names [lindex [split $ln "\t"] 0] } }
    close $fh
    return $names
  }
  set re [ot_sr_env OT_TOOLPLACE_UNSEAT_RE {^(st[0-9]+|lst[0-9]+|st0_explicit|hl|relay|rank|rrl:.*|cst:.*|ist:.*|cland:collector:.*)$}]
  set f $::env(RESULTS_DIR)/ot_face_flops.txt
  if {[file exists $f]} {
    set fh [open $f r]
    foreach ln [split [read $fh] "\n"] { set c [split $ln "\t"]; if {[regexp -- $re [lindex $c 1]]} { lappend names [lindex $c 0] } }
    close $fh
  }
  set f $::env(RESULTS_DIR)/ot_relay_mid.txt
  if {[file exists $f]} {
    set fh [open $f r]
    foreach ln [split [read $fh] "\n"] { if {$ln ne ""} { lappend names $ln } }
    close $fh
  }
  return $names
}

# write the dump; -> list of instances by id
proc ot_sr_dump {path} {
  set blk [ord::get_db_block]
  set u [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set mov {}
  foreach nm [ot_sr_station_names] {
    set i [$blk findInst $nm]
    if {$i eq "NULL" || $i eq ""} { set i [$blk findInst [string map {"\[" "\\[" "\]" "\\]"} $nm]] }
    if {$i ne "NULL" && $i ne ""} { dict set mov [$i getName] 1 }
  }
  set fh [open $path w]
  set c [$blk getCoreArea]
  puts $fh "CORE\t[expr {[$c xMin]/$u}]\t[expr {[$c yMin]/$u}]\t[expr {[$c xMax]/$u}]\t[expr {[$c yMax]/$u}]"
  set insts {}; set id [dict create]; set kinds {}; set n 0
  foreach i [$blk getInsts] {
    set m [$i getMaster]
    set mn [$m getName]
    set b [$i getBBox]
    set w [expr {([$b xMax] - [$b xMin]) / $u}]; set h [expr {([$b yMax] - [$b yMin]) / $u}]
    set x [expr {[$b xMin]/$u + $w/2.0}]; set y [expr {[$b yMin]/$u + $h/2.0}]
    if {[$m isBlock]} {
      set k M
      puts $fh "BLK\t[expr {[$b xMin]/$u}]\t[expr {[$b yMin]/$u}]\t[expr {[$b xMax]/$u}]\t[expr {[$b yMax]/$u}]"
    } elseif {[regexp {^(BUF|INV|HB|CKINV|CLKBUF)} $mn]} { set k R
    } elseif {[regexp {DFF|DHL|DLL|LATCH|SDF} $mn]} { set k S
    } elseif {[regexp {^(TAPCELL|FILLER|DECAP|ANTENNA|TIE)} $mn]} { continue
    } else { set k L }
    set nm [$i getName]
    dict set id $nm $n
    lappend insts $i
    lappend kinds $k
    puts $fh "I\t$n\t$k\t$x\t$y\t[expr {$w*$h}]\t[dict exists $mov $nm]\t$nm"
    incr n
  }
  set p 0
  set ports [dict create]
  foreach bt [$blk getBTerms] {
    set st [$bt getSigType]
    if {$st eq "POWER" || $st eq "GROUND"} continue
    set b [$bt getBBox]
    puts $fh "P\tp$p\t[expr {([$b xMin]+[$b xMax])/2.0/$u}]\t[expr {([$b yMin]+[$b yMax])/2.0/$u}]\t[$bt getName]"
    dict set ports [$bt getName] p$p
    incr p
  }
  foreach net [$blk getNets] {
    set st [$net getSigType]
    if {$st eq "POWER" || $st eq "GROUND"} continue
    set pins {}
    set data 0
    foreach it [$net getITerms] {
      set i [$it getInst]
      set nm [$i getName]
      if {![dict exists $id $nm]} continue
      set k [dict get $id $nm]
      set mt [[$it getMTerm] getName]
      if {[$it isOutputSignal]} {
        set role o
      } elseif {$mt eq "CLK"} {
        set role c
      } elseif {[regexp {^(RESETN|SETN|RESET|SET)$} $mt]} {
        set role a
      } else {
        set role d; set data 1
      }
      if {[lindex $kinds $k] eq "M"} {
        if {![catch {$it getAvgXY} xy] && [llength $xy] == 3 && [lindex $xy 0]} {
          lappend pins "$k:$role:[expr {[lindex $xy 1]/$u}]:[expr {[lindex $xy 2]/$u}]"
          continue
        }
      }
      lappend pins "$k:$role"
    }
    foreach bt [$net getBTerms] {
      if {![dict exists $ports [$bt getName]]} continue
      if {[$bt getIoType] eq "INPUT"} { lappend pins "[dict get $ports [$bt getName]]:o" } else { lappend pins "[dict get $ports [$bt getName]]:d"; set data 1 }
    }
    if {$data && [llength $pins] > 1} { puts $fh "N\t[join $pins \t]" }
  }
  close $fh
  return $insts
}

proc ot_sr_run_py {args} {
  set py [file join [file dirname [file normalize $::ot_sr_script]] stn_reach.py]
  set out [exec python3 -I $py {*}$args 2>@1]
  puts $out
}

# move cells (PLACED ones only: a FIRM seat is an anchor); -> number moved
proc ot_sr_apply {moves insts} {
  set u [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set fh [open $moves r]
  set n 0; set firm 0
  foreach ln [split [read $fh] "\n"] {
    if {$ln eq ""} continue
    lassign [split $ln "\t"] k x y
    set i [lindex $insts $k]
    if {[$i isFixed]} { incr firm; continue }
    set b [$i getBBox]
    $i setLocation [expr {int(round($x*$u - ([$b xMax]-[$b xMin])/2.0))}] [expr {int(round($y*$u - ([$b yMax]-[$b yMin])/2.0))}]
    $i setPlacementStatus PLACED
    incr n
  }
  close $fh
  puts "OT_STNREACH moved $n cells ($firm fixed cells left in place)"
  return $n
}

proc ot_sr_check {insts_var out dump} {
  ot_sr_run_py check $dump --report $out --limit [ot_sr_env OT_TOOLPLACE_BOUND_UM 405] --hard [ot_sr_env OT_STNREACH_HARD_UM 580]
}

proc ot_sr_project {tag} {
  set r $::env(RESULTS_DIR)
  set dump $r/stn_reach_$tag.dump
  set insts [ot_sr_dump $dump]
  ot_sr_run_py project $dump --moves $r/stn_reach_$tag.moves --report $r/stn_reach_$tag.json \
    --limit [ot_sr_env OT_TOOLPLACE_BOUND_UM 405] --hard [ot_sr_env OT_STNREACH_HARD_UM 580] \
    --solve-frac [ot_sr_env OT_STNREACH_SOLVE_FRAC 0.92] --level-um [ot_sr_env OT_STNREACH_LEVEL_UM 30]
  set n [ot_sr_apply $r/stn_reach_$tag.moves $insts]
  file delete $dump
  return $n
}

# stage = resize (project) | dpl (check, and repair when the bound is on)
proc ot_stn_reach {stage} {
  set t0 [clock seconds]
  set bound [ot_sr_env OT_TOOLPLACE_BOUND_UM ""]
  set r $::env(RESULTS_DIR)
  if {$stage eq "resize"} {
    if {$bound eq ""} return
    if {[catch {ot_sr_project project} err]} { puts "OT_STNREACH_FAILED project: $err (placement unchanged unless moves were applied above)" }
    puts "OT_STNREACH project took [expr {[clock seconds] - $t0}] s"
    return
  }
  if {[catch {
    set dump $r/stn_reach_check.dump
    ot_sr_dump $dump
    ot_sr_run_py check $dump --report $r/stn_reach_check.json --limit [expr {$bound eq "" ? 405 : $bound}] --hard [ot_sr_env OT_STNREACH_HARD_UM 580]
    file delete $dump
    if {$bound ne ""} {
      set rounds [ot_sr_env OT_STNREACH_REPAIR_ROUNDS 2]
      for {set k 1} {$k <= $rounds} {incr k} {
        set fh [open $r/stn_reach_check.json r]; set js [read $fh]; close $fh
        if {![regexp {"station": \{.*?"direct_over_limit": ([0-9]+),} $js - over] || $over == 0} break
        puts "OT_STNREACH repair round $k: $over station hops over $bound um end to end after legalisation"
        if {[ot_sr_project repair$k] == 0} break
        detailed_placement
        check_placement
        ot_sr_dump $dump
        ot_sr_run_py check $dump --report $r/stn_reach_check.json --limit $bound --hard [ot_sr_env OT_STNREACH_HARD_UM 580]
        file delete $dump
      }
      set fh [open $r/stn_reach_check.json r]; set js [read $fh]; close $fh
      if {[regexp {"station": \{.*?"direct_over_limit": ([0-9]+),} $js - over] && $over > 0} {
        puts "OT_STNREACH_RESIDUAL WARNING: $over station hops still over $bound um end to end after detailed placement (stn_reach_check.json)"
      }
    }
  } err]} { puts "OT_STNREACH_FAILED check: $err" }
  puts "OT_STNREACH check took [expr {[clock seconds] - $t0}] s"
}

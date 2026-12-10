# QC-TTC-R2 TAP-RELAY-COHORT 11-23 (default off, OT_TAP_RELAY_COHORT=1): consecutive reset/run relays of one chain that sit at the
# SAME site (<= OT_TAP_RELAY_COHORT_UM, default 24 um) form a clock cohort. Plan the whole connected cohort before
# updating any clock pins. Prefer a tail tap within the existing clock domain, subject to cap and sink span.  Why: the cap pass evicts relays
# from an over-full tap one by one, the pair pass never moves a relay, and ct_follow runs only with tap groups (QC tt_ctlm probe
# p_pofix: u_rrl_78 -> u_rrl_79 1.6 um apart on t46 / t26, FF hold -43.26; u_srl_141 -> u_srl_142 2.7 um on t65 / t47, -29.87).
# Clock pins only: no data, reset, cell or timing change.  Long relay hops (a different site) keep their own tap.
namespace eval ::ot_tap_relay {
 # Graph keys are relay names. Only taps already present in a cohort can
 # receive it, so no clock source outside the selected grid domain is used.
 proc plan {succ relay_pins pin_taps by points cap span protected} {
  set adj {}
  dict for {n next} $succ {
   foreach s $next {
    dict lappend adj $n $s
    dict lappend adj $s $n
   }
  }
  set done {}
  set moves {}
  set blocked {}
  foreach start [lsort [dict keys $adj]] {
   if {[dict exists $done $start]} continue
   set todo [list $start]
   set members {}
   set tail_taps {}
   set member_taps {}
   while {[llength $todo]} {
    set n [lindex $todo 0]
    set todo [lrange $todo 1 end]
    if {[dict exists $done $n]} continue
    dict set done $n 1
    set pin [dict get $relay_pins $n]
    set tap [dict get $pin_taps $pin]
    lappend members $pin
    lappend member_taps $tap
    if {![dict exists $succ $n]} { lappend tail_taps $tap }
    lappend todo {*}[dict get $adj $n]
   }
   set preferences [lsort -unique $tail_taps]
   foreach tap [lsort -unique $member_taps] {
    if {$tap ni $preferences} { lappend preferences $tap }
   }
   if {[llength $preferences] < 2} continue
   set chosen {}
   set moving {}
   foreach tap $preferences {
    set needed {}
    set fixed 0
    foreach pin $members {
     if {[dict get $pin_taps $pin] eq $tap} continue
     if {[dict exists $protected $pin]} { set fixed 1; break }
     lappend needed $pin
    }
    set present [dict get $by $tap]
    if {$fixed || ($cap > 0 && [llength $present] + [llength $needed] > $cap)} continue
    if {$span > 0} {
     set old {}
     foreach pin $present { lappend old [dict get $points $pin] }
     set upcoming {}
     foreach pin $needed { lappend upcoming [dict get $points $pin] }
     if {![ct_span_fits [ct_span_grow {} $old] $upcoming $span]} continue
    }
    set chosen $tap
    set moving $needed
    break
   }
   if {$chosen eq {}} {
    lappend blocked [list $start [llength $members] $preferences]
    continue
   }
   foreach pin $moving {
    set from [dict get $pin_taps $pin]
    set sinks [dict get $by $from]
    set i [lsearch -exact $sinks $pin]
    if {$i < 0} { error "OT_TAP_RELAY missing clock input in $from" }
    dict set by $from [lreplace $sinks $i $i]
    dict lappend by $chosen $pin
    dict set pin_taps $pin $chosen
    dict set moves $pin $chosen
   }
  }
  list $moves $blocked
 }
 proc run {} {
  global ct_taps ct_cap ct_span ct_hlu ct_pinned ct_hcap
  set blk [ord::get_db_block]
  set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set lim [expr {([info exists ::env(OT_TAP_RELAY_COHORT_UM)] ? $::env(OT_TAP_RELAY_COHORT_UM) : 24.0) * $dbu}]
  set tapn {}
  foreach tp $ct_taps { dict set tapn [[lindex $tp 1] getName] [lindex $tp 1] }
  set rel {}
  foreach inst [$blk getInsts] {
   if {![regexp {(^|[/.])(u_[rs]rl_[0-9]+)(_[rgb])?[/.]} [$inst getName]] || ![string match DFF* [[$inst getMaster] getName]]} continue
   set ck [$inst findITerm CLK]
   if {$ck eq "NULL" || [$ck getNet] eq "NULL" || ![dict exists $tapn [[$ck getNet] getName]]} continue
   dict set rel [$inst getName] [list $inst $ck]
  }
  # feed edges relay -> relay through buffers/inverters only
  set succ {}
  dict for {n row} $rel {
   lassign $row inst ck
   set todo {}; set seen {}
   foreach o [$inst getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} { lappend todo [list [$o getNet] 0] } }
   while {[llength $todo]} {
    lassign [lindex $todo 0] net d; set todo [lrange $todo 1 end]
    if {[dict exists $seen [$net getName]]} continue
    dict set seen [$net getName] 1
    foreach s [$net getITerms] {
     if {![$s isInputSignal]} continue
     set si [$s getInst]; set sn [$si getName]
     if {[dict exists $rel $sn] && [[$s getMTerm] getName] eq "D"} {
      lassign [$inst getLocation] x0 y0; lassign [$si getLocation] x1 y1
      if {abs($x0-$x1)+abs($y0-$y1) <= $lim} { dict lappend succ $n $sn }
      continue
     }
     if {$d < 3 && [regexp {^(BUF|INV|HB|CKINV)} [[$si getMaster] getName]]} {
      foreach o [$si getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} { lappend todo [list [$o getNet] [expr {$d+1}]] } }
     }
    }
   }
  }
  set pin_taps {}
  set by {}
  set points {}
  dict for {name net} $tapn {
   dict set by $name {}
   foreach pin [$net getITerms] {
    if {[[$pin getMTerm] getIoType] ne "INPUT"} continue
    dict set pin_taps $pin $name
    dict lappend by $name $pin
    dict set points $pin [[$pin getInst] getLocation]
   }
  }
  set relay_pins {}
  dict for {name row} $rel { dict set relay_pins $name [lindex $row 1] }
  set protected {}
  foreach ledger {ct_pinned ct_hcap} {
   if {[info exists $ledger]} {
    dict for {pin _} [set $ledger] { dict set protected $pin 1 }
   }
  }
  if {[info exists ct_hlu]} {
   dict for {lat drv} $ct_hlu {
    if {[$lat getNet] eq [$drv getNet]} {
     dict set protected $lat 1
     dict set protected $drv 1
    }
   }
  }
  set cap [expr {[info exists ct_cap] ? $ct_cap : 0}]
  set span [expr {[info exists ct_span] ? $ct_span : 0}]
  lassign [plan $succ $relay_pins $pin_taps $by $points $cap $span $protected] moves blocked
  foreach failure $blocked {
   lassign $failure name count candidates
   puts "OT_TAP_RELAY WARN UNPLACED_COHORT $name ($count sinks) candidate taps [join $candidates ,]"
  }
  if {[llength $blocked] && [info exists ::env(OT_TAP_RELAY_COHORT_STRICT)] && $::env(OT_TAP_RELAY_COHORT_STRICT) eq "1"} {
   error "OT_TAP_RELAY [llength $blocked] complete cohorts could not meet tap capacity/span"
  }
  dict for {pin tap} $moves {
   $pin disconnect
   $pin connect [dict get $tapn $tap]
  }
  puts "OT_TAP_RELAY relays [dict size $rel], same-site feeding relays [dict size $succ], clock pins moved [dict size $moves], unchanged infeasible cohorts [llength $blocked] (site [expr {$lim/$dbu}] um)"
 }
}
::ot_tap_relay::run

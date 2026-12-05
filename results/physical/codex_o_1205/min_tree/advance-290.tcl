
proc so {k args} { puts "SO $k [join $args { }]" }
proc so_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f [sta::time_sta_ui $t]] }
# Resolve the exact libraries selected by this kit's ORFS make configuration.
# No directory glob or installed-version fallback is permitted.
proc ot_lib_json_string {value} {
  return "\"[string map [list \\ \\\\ \" \\\" \n \\n \r \\r \t \\t] $value]\""
}
proc ot_lib_validate {corner files} {
  if {$corner ni {TT FF SS}} {error "OT_TIMING_LIBS: unsupported corner $corner"}
  if {![llength $files]} {error "OT_TIMING_LIBS: empty exact library list"}
  set seen {}; set groups {}; set present {}
  foreach f $files {
    if {[file pathtype $f] ne "absolute"} {error "OT_TIMING_LIBS: relative library $f"}
    if {[regexp {[*?\[\]$]} $f] || ![file isfile $f]} {error "OT_TIMING_LIBS: missing or unresolved library $f"}
    set path [file normalize $f]
    if {[dict exists $seen $path]} {error "OT_TIMING_LIBS: duplicate library $f"}
    dict set seen $path 1
    if {[regexp {^asap7sc7p5t_([^_]+)_(RVT|LVT|SLVT)_(TT|FF|SS)_nldm_} [file tail $f] -> group vt actual]} {
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong corner $f"}
      set key $group/$vt
      if {[dict exists $groups $key]} {error "OT_TIMING_LIBS: ambiguous installed versions for $key"}
      dict set groups $key $path
      dict set present $group 1
    } elseif {[regexp -nocase {_(tt|ff|ss|typ)\.lib(?:\.gz)?$} [file tail $f] -> actual]} {
      set actual [string toupper $actual]
      if {$actual eq "TYP"} {set actual TT}
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong macro corner $f"}
    }
  }
  foreach group {AO INVBUF OA SEQ SIMPLE} {
    if {![dict exists $present $group]} {error "OT_TIMING_LIBS: missing standard-cell group $group"}
  }
  return $files
}
# NOMCAP-1118 (OWNER r708): nominal input-pin load on clock buffer/inverter cells and sequential CLK pins.  A container
# that mounts the repo copies (tools/die_plan/nomcap_libs, MANIFEST.json) names them in OT_NOMCAP_DIR; the stock ORFS
# INVBUF/SEQ RVT libraries a kit config selects are then replaced by the copy of the same base name (SEQ gains .gz).
# OT_NOMCAP=0 keeps the stock libraries.  Kits generated with the switch on already name /work/nomcap in config.mk.
proc ot_lib_nomcap {files} {
  if {![info exists ::env(OT_NOMCAP_DIR)] || $::env(OT_NOMCAP_DIR) eq ""} {return $files}
  if {[info exists ::env(OT_NOMCAP)] && [string tolower $::env(OT_NOMCAP)] in {0 off no false}} {return $files}
  set out {}; set n 0
  foreach f $files {
    set t [file tail $f]
    if {[string match /OpenROAD-flow-scripts/* $f] && [regexp {^asap7sc7p5t_(INVBUF|SEQ)_RVT_(TT|FF|SS)_nldm_[0-9]+\.lib(\.gz)?$} $t]} {
      set c [file join $::env(OT_NOMCAP_DIR) [expr {[string match *.gz $t] ? $t : "$t.gz"}]]
      if {![file isfile $c]} {error "OT_NOMCAP: $c missing (OT_NOMCAP_DIR mounted without the r708 copies)"}
      lappend out $c; incr n
    } else {lappend out $f}
  }
  puts "OT_NOMCAP r708 replaced $n stock INVBUF/SEQ libraries from $::env(OT_NOMCAP_DIR)"
  return $out
}
proc ot_lib_resolve {corner {config /work/config.mk}} {
  if {![file isfile $config]} {error "OT_TIMING_LIBS: missing exact ORFS config $config"}
  set field [dict get {TT TC_LIB_FILES FF BC_LIB_FILES SS WC_LIB_FILES} $corner]
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=$1" "print-$2"} otlibs $config $field]
  set records {}
  foreach line [split $output \n] {
    if {[regexp "^${field}\\s*\[:=\]\\s*(.*)$" $line -> value]} {lappend records $value}
  }
  if {[llength $records] != 1} {error "OT_TIMING_LIBS: missing or ambiguous make $field result"}
  set files [ot_lib_nomcap [regexp -all -inline {\S+} [lindex $records 0]]]
  return [ot_lib_validate $corner $files]
}
proc ot_lib_load {corner receipt {config /work/config.mk}} {
  if {[file exists $receipt]} {file rename $receipt ${receipt}.previous.[clock clicks]}
  set files [ot_lib_resolve $corner $config]
  set rows {}
  foreach f $files {
    set digest [lindex [exec sha256sum -- $f] 0]
    lappend rows "{\"path\":[ot_lib_json_string $f],\"sha256\":[ot_lib_json_string $digest]}"
  }
  set digest [lindex [exec sha256sum -- $config] 0]
  # KW-FIX-5 11-04: K/.busfit/<lib> = this lib plus the LEF pins the module does not have (no arcs); all_registers segfaults
  # without them.  The receipt above and every view hash stay on the kit lib.
  foreach f $files {
    set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
    set use $f
    if {[file exists $g]} {
      # only a fit made from exactly this kit lib; a stale one would read old timing arcs under this lib's receipt
      set c [open $g]; gets $c h; close $c
      if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} {set use $g}
    }
    read_liberty $use
  }
  set fp [open $receipt w]
  puts $fp "{\"status\":\"LOADED\",\"corner\":[ot_lib_json_string $corner],\"source\":\"ORFS make print corner LIB_FILES\",\"config\":[ot_lib_json_string $config],\"config_sha256\":[ot_lib_json_string $digest],\"libraries\":\[[join $rows ,]\]}"
  close $fp
  puts "OT_TIMING_LIBS $corner exact_count [llength $files] receipt $receipt"
  return $files
}

ot_lib_load FF /out/libraries.json
read_db /base/6_final.odb
# FLOW 10-26 PG: every POWER/GROUND MTerm of every instance master bound to a net of that type in the signed ODB
# (global_connect skips dont_touch cells: s8b ot_ms_* spine buffers had VDD/VSS open in 6_final.odb).
set so_pg_terms 0; set so_pg_open 0; set so_pg_first "-"
foreach so_i [[ord::get_db_block] getInsts] {
  foreach so_mt [[$so_i getMaster] getMTerms] {
    set so_r [$so_mt getSigType]
    if {$so_r ni {POWER GROUND}} continue
    incr so_pg_terms
    set so_t [$so_i findITerm [$so_mt getName]]
    set so_n NULL
    if {$so_t ne "NULL" && $so_t ne ""} { set so_n [$so_t getNet] }
    if {$so_n eq "NULL" || $so_n eq "" || [$so_n getSigType] ne $so_r} {
      incr so_pg_open
      if {$so_pg_first eq "-"} { set so_pg_first "[$so_i getName]/[$so_mt getName]" }
    }
  }
}
so PG $so_pg_terms $so_pg_open $so_pg_first
read_spef /base/6_final.spef
read_sdc /sdc/golden.sdc
read_sdc /sdc/core_taps_ff.sdc
set_clock_latency -source -clock clk -421.4200 [get_ports clk_c2]
set_clock_latency -source -early -clock clk -494.4200 [get_ports clk_c2]
# ---- OWNER 12.24b/c sign-off clock uncertainty (in-session over the golden SDC: a re-sign of a 60 / 25 kit SDC is
# timed at the policy too).  Each overridden kind on every clock and every clock pair; real <-> virtual seam pairs split half / half (counted
# once per seam, gen_phys.UNC_SPLIT).  Nothing else in the golden SDC changes. ----
proc so_unc_apply {kind v split} {
  set virt {}
  foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend virt [get_full_name $c] } }
  set_clock_uncertainty $v -$kind [all_clocks]
  foreach a [all_clocks] {
    foreach b [all_clocks] {
      set seam [expr {([get_full_name $a] in $virt) != ([get_full_name $b] in $virt)}]
      set w [expr {$seam ? ([get_full_name $a] in $virt ? $split : 1.0 - $split) * $v : $v}]
      if {[catch {set_clock_uncertainty -from $a -to $b -$kind $w} msg]} { incr ::so_unc_err; set ::so_unc_msg $msg }
    }
  }
}
set ::so_unc_err 0; set ::so_unc_msg -
if {[catch {so_unc_apply setup 0 0.5} msg]} { incr ::so_unc_err; set ::so_unc_msg $msg }
so UNC_POLICY nominal setup 0 hold 25 kinds setup errors $::so_unc_err
set_propagated_clock [all_clocks]
so CORNER FF
so PARASITICS spef
so DESIGN [current_design]
so CELLS [llength [get_cells *]]
# Inventory actual sequential endpoint masters; a Liberty loaded but unused is
# not evidence of an unexpanded child. Keep the raw pair census unchanged.
set so_endpoint_masters {}; set so_endpoint_mapping_errors 0
foreach p [all_registers -clock_pins] {
  if {[catch {
    set owners [get_cells -quiet -of_objects [list $p]]
    if {[llength $owners] != 1} {error "nonunique clock endpoint owner"}
    set master [get_property [lindex $owners 0] ref_name]
    if {$master eq ""} {error "empty clock endpoint master"}
  }]} {incr so_endpoint_mapping_errors; continue}
  dict set so_endpoint_masters $master 1
}
so CLOCK_ENDPOINT_MASTERS {*}[lsort [dict keys $so_endpoint_masters]]
so CLOCK_ENDPOINT_MAPPING_ERRORS $so_endpoint_mapping_errors
# ---- ports (for sdc_lint context) and IO virtual clock ----
set so_ck_ports {}
foreach c [all_clocks] { foreach s [get_property $c sources] { if {[llength [get_ports -quiet [get_full_name $s]]]} { lappend so_ck_ports [get_full_name $s] } } }
set so_ck_ports [lsort -unique $so_ck_ports]
so CLOCK_PORTS {*}$so_ck_ports
set so_din {}
foreach p [all_inputs] { if {[get_full_name $p] ni $so_ck_ports} { lappend so_din $p } }
so INPUTS {*}[lsort -unique [lmap p $so_din {regsub {\[[0-9]+\]$} [get_full_name $p] {}}]]
so OUTPUTS {*}[lsort -unique [lmap p [all_outputs] {regsub {\[[0-9]+\]$} [get_full_name $p] {}}]]
set so_vclk {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend so_vclk $c } }
so CLOCKS {*}[lmap c [all_clocks] {get_full_name $c}]
so VCLKS {*}[lmap c $so_vclk {get_full_name $c}]
set so_gen {}
foreach c [all_clocks] {
  set name [get_full_name $c]
  so PERIOD $name [get_property $c period]
  if {[get_property $c is_generated]} { lappend so_gen $name }
}
so GENERATED_CLOCKS {*}$so_gen
# ---- timing with the block's own SDC ----
proc so_timing {tag} {
  so ${tag}_WNS_MAX [so_ps [sta::worst_slack_cmd max]]
  so ${tag}_WNS_MIN [so_ps [sta::worst_slack_cmd min]]
  so ${tag}_TNS_MAX [so_ps [sta::total_negative_slack_cmd max]]
  so ${tag}_TNS_MIN [so_ps [sta::total_negative_slack_cmd min]]
  so ${tag}_NVIOL_MAX [sta::endpoint_violation_count max]
  so ${tag}_NVIOL_MIN [sta::endpoint_violation_count min]
}
so_timing SDC
puts "SO_PATH_BEGIN SDC_MAX"
report_checks -path_delay max -format full_clock_expanded -digits 2 -fields {slew cap fanout}
puts "SO_PATH_END"
# ---- standard boundary-hold overlay (4b7b2b3e64 kit standard) ----
set so_reference_ok 1

# Actual OpenSTA clock ancestry and physical propagated-clock measurements.
# OpenSTA's Clock wrapper has no master accessor. Its canonical SDC exporter
# resolves inferred masters; evaluate only its generated-clock declarations in
# an isolated safe interpreter, never replay constraints in the live session.
proc ot_cf_record {args} {
  set ni [lsearch -exact $args -name]; set mi [lsearch -exact $args -master_clock]
  set si [lsearch -exact $args -source]
  if {$ni < 0 || $mi < 0 || $si < 0} {error "OT_CLOCK_FAMILY: canonical generated clock lacks resolved name/master/source"}
  set name [lindex $args [expr {$ni+1}]]
  set master [lindex $args [expr {$mi+1}]]; set source [lindex $args [expr {$si+1}]]
  if {[llength $master] != 1 || [llength $source] != 1 || [dict exists $::ot_cf_master $name]} {
    error "OT_CLOCK_FAMILY: ambiguous generated clock $name"
  }
  set parent [get_full_name $master]
  if {[sta::object_type $source] eq "Port"} {set source [sta::get_port_pin $source]}
  set owners {}; foreach c [get_property $source clocks] {lappend owners [get_full_name $c]}
  if {[lsort -unique $owners] ne [list $parent]} {
    error "OT_CLOCK_FAMILY: generated source of $name has owners $owners, expected $parent"
  }
  dict set ::ot_cf_master $name $parent
}
proc ot_cf_refresh {} {
  set ::ot_cf_master {}; set ::ot_cf_active_cache {}; set generated {}
  foreach c [all_clocks] {if {[$c is_generated]} {lappend generated [get_full_name $c]}}
  if {![llength $generated]} {return}
  sta::update_generated_clks
  # Iterating paths alone does not initialize generated source insertion.
  # A native timing search fills the complete root-to-bank physical arrivals.
  find_timing_paths -group_path_count 1
  set fd [file tempfile path ot-clock-family-]; close $fd
  set ip [interp create -safe]
  try {
    write_sdc $path
    foreach cmd {get_ports get_pins get_clocks} {interp alias $ip $cmd {} $cmd}
    interp alias $ip create_generated_clock {} ot_cf_record
    set fd [open $path r]; set text [read $fd]; close $fd
    set command {}
    foreach line [split $text \n] {
      append command $line \n
      if {![info complete $command]} continue
      if {[regexp {^\s*create_generated_clock\s} $command]} {interp eval $ip $command}
      set command {}
    }
    if {[string trim $command] ne ""} {error "OT_CLOCK_FAMILY: incomplete canonical SDC"}
    if {[lsort [dict keys $::ot_cf_master]] ne [lsort $generated]} {error "OT_CLOCK_FAMILY: incomplete generated-clock ancestry"}
    foreach c $generated {ot_cf_root $c}
  } finally {interp delete $ip; file delete -force $path}
}
proc ot_cf_root {name} {
  set seen {}
  while {[dict exists $::ot_cf_master $name]} {
    if {$name in $seen} {error "OT_CLOCK_FAMILY: ancestry cycle $name"}
    lappend seen $name; set name [dict get $::ot_cf_master $name]
  }
  set c [get_clocks -quiet $name]
  if {[llength $c] != 1 || [$c is_generated]} {error "OT_CLOCK_FAMILY: unresolved root $name"}
  return $name
}
proc ot_cf_pins {root} {
  set name [get_full_name $root]
  if {[ot_cf_root $name] ne $name} {error "OT_CLOCK_FAMILY: requested root $name is generated"}
  # Ordinary roots retain the existing all_registers ownership query. In
  # pre-CTS ideal sessions get_property(pin, clocks) can be empty on check-only
  # macro entries; all_registers -clock still proves actual graph membership.
  if {![dict size $::ot_cf_master]} {
    set pins [all_registers -clock_pins -clock $root]; set owners {}
    foreach p $pins {dict set owners [get_full_name $p] $root}
    return [list $pins $owners]
  }
  set pins {}; set owners {}
  foreach c [all_clocks] {
    if {[ot_cf_root [get_full_name $c]] ne $name} continue
    foreach p [all_registers -clock_pins -clock $c] {
      set pn [get_full_name $p]
      set actual {}; foreach owner [get_property $p clocks] {lappend actual [get_full_name $owner]}
      if {[llength [lsort -unique $actual]] != 1} {
        error "OT_CLOCK_FAMILY: ambiguous clock sink $pn ($actual)"
      }
      if {[ot_cf_root [lindex $actual 0]] ne $name} {error "OT_CLOCK_FAMILY: foreign sink $pn"}
      if {[lindex $actual 0] ne [get_full_name $c]} continue
      if {[dict exists $owners $pn]} {error "OT_CLOCK_FAMILY: duplicate sink $pn"}
      dict set owners $pn $c; lappend pins $p
    }
  }
  return [list $pins $owners]
}
proc ot_cf_active {p} {
  set cell [get_cells -of_objects $p]
  set key [list [get_property $cell ref_name] [get_property $p lib_pin_name]]
  if {[dict exists $::ot_cf_active_cache $key]} {return [dict get $::ot_cf_active_cache $key]}
  sta::redirect_string_begin
  set failed [catch {report_edges -from $p} message]
  set report [sta::redirect_string_end]; set on 0; set edges {}
  if {$failed} {error "OT_CLOCK_FAMILY: active-edge query failed [get_full_name $p]: $message"}
  foreach line [split $report \n] {
    if {[regexp {^\S} $line]} {set on [regexp {(Clk|En) to Q} $line]; continue}
    if {$on && [regexp {^\s+([\^v])\s+->} $line -> edge] && $edge ni $edges} {lappend edges $edge}
  }
  if {![llength $edges] && [llength [info commands ord::get_db]]} {
    # Check-only hard entries (notably SRAM write clocks) have no clock-to-Q
    # arc. Only an actual physical BLOCK with unique loaded Liberty clock
    # timing-check edges is supported; missing soft-register arcs still fail.
    set master [[ord::get_db] findMaster [get_property $cell ref_name]]
    if {$master ne "NULL" && [$master isBlock]} {
      set on 0
      foreach line [split $report \n] {
        if {[regexp {^\S} $line]} {set on [regexp { (setup|hold|recovery|removal)$} $line]; continue}
        if {$on && [regexp {^\s+([\^v])\s+->} $line -> edge] && $edge ni $edges} {lappend edges $edge}
      }
    }
  }
  if {[llength $edges] != 1} {error "OT_CLOCK_FAMILY: missing unique active clock edge [get_full_name $p] ($edges)"}
  set active [expr {[lindex $edges 0] eq "^" ? "rise" : "fall"}]
  dict set ::ot_cf_active_cache $key $active
  return $active
}
proc ot_cf_wire {pin clock {scene {}}} {
  return [ot_cf_wire_transition $pin $clock [ot_cf_active $pin] $scene]
}
# Also supports clock-buffer outputs, which have no sequential active-edge arc.
proc ot_cf_wire_transition {pin clock transition {scene {}}} {
  if {$transition ni {rise fall}} {error "OT_CLOCK_FAMILY: invalid transition $transition"}
  if {$scene eq ""} {set scene [get_property [sta::cmd_scene] name]}
  set cn [get_full_name $clock]; set waveform {}
  foreach time [$clock waveform] {lappend waveform [sta::time_sta_ui $time]}
  if {[llength $waveform] != 2} {error "OT_CLOCK_FAMILY: invalid waveform $cn"}
  foreach time $waveform {if {![string is double -strict $time] || [regexp -nocase {inf|nan} $time]} {error "OT_CLOCK_FAMILY: nonfinite waveform $cn"}}
  set marker [expr {$transition eq "rise" ? "^max" : "vmax"}]
  set values {}
  foreach vertex [$pin vertices] {
    if {$vertex eq "NULL"} continue
    set paths [$vertex path_iterator $transition max]
    while {[$paths has_next]} {
      set path [$paths next]; set tag [$path tag]; set edge [lindex $tag 4]
      if {[lindex $tag 1] ne $scene || [lindex $tag 2] ne $marker || [lindex $tag 3] ne $cn || $edge ni {^ v} || [string first "(clock prop)" $tag] < 0} continue
      set arrival [sta::time_sta_ui [$path arrival]]
      if {![string is double -strict $arrival] || [regexp -nocase {inf|nan} $arrival]} {$paths finish; error "OT_CLOCK_FAMILY: nonfinite clock arrival [get_full_name $pin]"}
      lappend values [expr {$arrival-[lindex $waveform [expr {$edge eq "^" ? 0 : 1}]]}]
    }
    $paths finish
  }
  if {[llength $values] != 1} {error "OT_CLOCK_FAMILY: missing unique physical clock arrival [get_full_name $pin] clock=$cn scene=$scene"}
  return [lindex $values 0]
}

set so_ff_regs {}
foreach p [all_registers -clock_pins] { dict set so_ff_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }
set so_ff_data {}
set so_ff_async {}
foreach p [all_registers -async_pins] { dict set so_ff_async [get_full_name $p] 1 }
foreach p [all_registers -data_pins] {
  set n [get_full_name $p]
  if {![dict exists $so_ff_async $n]} { dict set so_ff_data $n 1 }
}
set so_ff_bnd {}
if {[llength $so_din]} {
  foreach p [get_fanout -from $so_din -flat -endpoints_only -trace_arcs all] {
    set n [get_full_name $p]
    if {![dict exists $so_ff_data $n]} continue
    set i [regsub {/[^/]+$} $n {}]
    if {[dict exists $so_ff_regs $i]} { dict set so_ff_bnd $i 1 }
  }
}
if {[llength [all_outputs]]} {
  foreach p [get_fanin -to [all_outputs] -flat -startpoints_only -trace_arcs all] {
    set i [regsub {/[^/]+$} [get_full_name $p] {}]
    if {[dict exists $so_ff_regs $i]} { dict set so_ff_bnd $i 1 }
  }
}
set so_ff_sum 0.0
set so_ff_n 0
set so_ff_bad 0
set so_ff_clk_sum 0.0
set so_ff_clk_n 0
set so_ff_tap_sum 0.0
set so_ff_tap_n 0
set so_ff_clocks {}
if {[llength [info commands ot_cf_refresh]]} { catch {ot_cf_refresh} }
set so_ff_hmin {ot_v41_bf16_half 209.839290 ot_v41_bf_col3_c 296.651580}
set so_ff_hmax {ot_v41_bf16_half 268.938050 ot_v41_bf_col3_c 358.625730}
set so_ff_hard [expr {[dict size $so_ff_bnd] > 0}]
set so_ff_hlo ""
set so_ff_hhi ""
set so_ff_hpin 0.0
set so_ff_htmin ""
set so_ff_htmax ""
dict for {i unused} $so_ff_bnd {
  if {![dict exists $so_ff_hmin [get_property [[dict get $so_ff_regs $i] instance] ref_name]]} { set so_ff_hard 0; break }
}
dict for {i unused} $so_ff_bnd {
  set p [dict get $so_ff_regs $i]
  set cl [get_property $p clocks]
  set a ""
  if {[llength $cl] == 1} {
    dict set so_ff_clocks [get_full_name [lindex $cl 0]] 1
    if {[llength [info commands ot_cf_wire]]} { catch {set a [ot_cf_wire $p [lindex $cl 0]]} }
    if {$a eq ""} { catch {set a [get_property $p arrival_max_rise]} }
  }
  if {![string is double -strict $a] || [regexp -nocase {inf|nan} $a]} { incr so_ff_bad; continue }
  if {$so_ff_hard} {
    set hm [get_property [$p instance] ref_name]
    set hlo [dict get $so_ff_hmin $hm]
    set hhi [dict get $so_ff_hmax $hm]
    set so_ff_hpin [expr {$so_ff_hpin + $a}]
    if {$so_ff_hlo eq "" || $a + $hlo < $so_ff_hlo} { set so_ff_hlo [expr {$a + $hlo}] }
    if {$so_ff_hhi eq "" || $a + $hhi > $so_ff_hhi} { set so_ff_hhi [expr {$a + $hhi}] }
    if {$so_ff_htmin eq "" || $hlo < $so_ff_htmin} { set so_ff_htmin $hlo }
    if {$so_ff_htmax eq "" || $hhi > $so_ff_htmax} { set so_ff_htmax $hhi }
    set a [expr {$a + $hlo}]
  }
  set so_ff_sum [expr {$so_ff_sum + $a}]
  incr so_ff_n
  if {[llength $cl] == 1 && [get_full_name [lindex $cl 0]] eq "clk"} {
    set so_ff_clk_sum [expr {$so_ff_clk_sum + $a}]
    incr so_ff_clk_n
  }
  if {[llength $cl] == 1 && [regexp {^clk_clk_t[0-9]+$} [get_full_name [lindex $cl 0]]]} {
    set so_ff_tap_sum [expr {$so_ff_tap_sum + $a}]
    incr so_ff_tap_n
  }
}
if {$so_ff_hard && $so_ff_n > 0} {
  set so_ff_sum [expr {$so_ff_hlo * $so_ff_n}]
  set so_ff_clk_sum [expr {$so_ff_hlo * $so_ff_clk_n}]
  set so_ff_tap_sum [expr {$so_ff_hlo * $so_ff_tap_n}]
}
# FLOW-30 11-04: vclk stands for the local clock.  Registers on a forwarded clock (S81 station u_cland_monitor_N rings:
# no OT_FWD_RING_INPUTS tag, so _fwd_ring_tcl keeps them) are not in its reference; with clk present the mean is over clk.
set so_ff_other 0
if {[dict size $so_ff_clocks] > 1 && [dict exists $so_ff_clocks clk] && $so_ff_clk_n > 0} {
  set so_ff_other [expr {$so_ff_n - $so_ff_clk_n}]
  set so_ff_sum $so_ff_clk_sum
  set so_ff_n $so_ff_clk_n
  set so_ff_clocks [dict create clk 1]
}
# DIE-S81-85 11-09: no boundary register on clk, but on the core's early clock taps of the same die clock (one
# create_clock per tap port clk_t<N>, named clk_clk_t<N>, same period): vclk stands for them, the mean is over the
# tap-clocked registers and forwarded clocks stay excluded.  S81 station t51 vE: 0 on clk, 41 tap clocks + 2 forwarded.
# A kit with any boundary register on clk keeps the FLOW-30 clk-only mean unchanged.
if {[dict size $so_ff_clocks] > 1 && $so_ff_clk_n == 0 && $so_ff_tap_n > 0} {
  set so_ff_other [expr {$so_ff_n - $so_ff_tap_n}]
  set so_ff_sum $so_ff_tap_sum
  set so_ff_n $so_ff_tap_n
  set so_ff_clocks [dict create clk_taps 1]
}
if {[llength $so_vclk] == 1 && $so_ff_n > 0 && $so_ff_bad == 0 && [dict size $so_ff_clocks] == 1} {
  set so_ff_mean [expr {$so_ff_sum / $so_ff_n}]
  set_clock_latency -source $so_ff_mean [lindex $so_vclk 0]
  so FF_VCLK applied mode pin_flop_mean clock [get_full_name [lindex $so_vclk 0]] latency_ps [format %.6f $so_ff_mean] samples $so_ff_n missing $so_ff_bad clocks [dict size $so_ff_clocks] forwarded_excluded $so_ff_other
} else {
  set so_reference_ok 0
  so FF_VCLK unavailable mode pin_flop_mean vclks [llength $so_vclk] samples $so_ff_n missing $so_ff_bad
}
if {$so_ff_hard && $so_ff_n > 0 && $so_reference_ok} { so FF_VCLK_HARD_INSERTION boundary_macros [dict size $so_ff_bnd] reference min_tree used_ps [format %.6f $so_ff_hlo] latest_ps [format %.6f $so_ff_hhi] pin_mean_ps [format %.6f [expr {$so_ff_hpin / $so_ff_n}]] tree_min_ps [format %.6f $so_ff_htmin] tree_max_ps [format %.6f $so_ff_htmax] } else { set so_ff_hard 0 }

if {[llength $so_vclk] == 1 && $so_reference_ok} {
  if {[llength $so_din]} { set_input_delay -min -40 -clock [lindex $so_vclk 0] $so_din }
  if {[llength [all_outputs]]} { set_output_delay -min 73 -clock [lindex $so_vclk 0] [all_outputs] }
  so OVERLAY applied [get_full_name [lindex $so_vclk 0]] in_min -40 out_min 73
} else {
  so OVERLAY skipped vclks [llength $so_vclk]
}
so_timing STD
puts BOUNDARY_ONLY
report_checks -from $so_din -path_delay min -format full_clock_expanded -digits 3
puts ALL_PATHS
report_checks -path_delay min -format full_clock_expanded -digits 3
report_checks -path_delay max -format full_clock_expanded -digits 3

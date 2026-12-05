proc codex_check_seams {tag} {
  estimate_parasitics -placement
  foreach side {e w} {
    set inst [get_cells "u_bound.u_u_e13${side}.u_view"]
    set src [get_cells u_bound.u_u_e13]
    set dest {}
    foreach p [get_pins -of_objects $inst] {
      if {[regexp {/(ze_d|issue|a_ctr|i1_v|i1_b[kf]|i1_t|i2x_[qe][01]|so_row|so_idx|so_n)(\[|$)} [get_full_name $p]]} {lappend dest $p}
    }
    if {[llength $dest]!=776} {error "lost receivers $tag $side [llength $dest]"}
    foreach mode {min max} {
      set paths [find_timing_paths -from $src -to $dest -path_delay $mode -group_path_count 1 -sort_by_slack]
      if {![llength $paths]} {error "no STA path $tag $side $mode"}
      set p [lindex $paths 0]
      puts "CODEX_SEAM_MODEL $tag $side $mode [get_full_name [get_property $p startpoint]] [get_full_name [get_property $p endpoint]] [get_property $p slack]"
    }
  }
}
codex_check_seams before
codex_rebind_wings /replacement.lef
codex_check_seams after

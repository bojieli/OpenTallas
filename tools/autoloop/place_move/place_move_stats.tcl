# prints: PM_STATS <tag> wns tns n_below(-42) n_below(0)
proc pm_stats {tag} {
  set w [sta::worst_slack -max]; set t [sta::total_negative_slack -max]
  set n42 [llength [find_timing_paths -path_delay max -slack_max -42 -group_path_count 500000 -endpoint_path_count 1 -unique_paths_to_endpoint]]
  set n0 [llength [find_timing_paths -path_delay max -slack_max 0 -group_path_count 500000 -endpoint_path_count 1 -unique_paths_to_endpoint]]
  puts [format "PM_STATS %s TT wns %.2f tns %.2f below_-42 %d below_0 %d" $tag $w $t $n42 $n0]
}

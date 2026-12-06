read_db /seed.odb
source /m/clk_freeze.tcl
source /m/move.tcl
source /m/cut_disjoint/drop.tcl
source /trim/s34_attach.tcl
source /m/cut_disjoint/prune.tcl
prune_col3_bridge
move_points /m/cut_disjoint/moves.tsv
drop_terminal_vias /m/cut_disjoint/drop.tsv
apply_joined_rects /m/cut_disjoint/attach.tsv /m/clk_freeze.tcl
puts "CUT_DISJOINT_OK"

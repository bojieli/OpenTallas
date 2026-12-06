read_db /input/parent.odb
source /work/s34_grow.tcl
source /work/s34_attach.tcl
apply_grow /work/grow.tsv /work/clk_freeze.tcl
apply_joined_rects /work/attach.tsv /work/clk_freeze.tcl

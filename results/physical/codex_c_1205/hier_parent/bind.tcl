read_db $::env(HIER_IN)
source /work/clock_ports.tcl
source /work/io.tcl
set blk [ord::get_db_block]
puts "HIER_BOUND bterms [llength [$blk getBTerms]]"
write_db $::env(HIER_OUT)

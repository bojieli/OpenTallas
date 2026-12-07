set_routing_layers -signal M1-M8
set blk [ord::get_db_block]
if {[$blk getMinRoutingLayer] != 1 || [$blk getMaxRoutingLayer] != 8} {
  error "DRT routing bounds should be M1-M8 on the loaded grid."
}
puts "CODEX3_PHASE_DRT_LAYERS M1-M8"

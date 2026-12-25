# bridge_cts_post.tcl (SVC-LO-C 12-25; installed by bridge_cts.py with OT_GEN_BRIDGE_CTS=1): POST_CTS wrapper of the phy_bridge kits.
# Order matters: short clock branches first (on the raw tree), then the kit's own cts_post.tcl (tap balance), then the reset relay delay cells
# (they need the final relay clocks), then the hold repair that lists every end, last the supplies of all new cells.
if {![info exists ::env(OT_GEN_BRIDGE_CTS)] || $::env(OT_GEN_BRIDGE_CTS) ne "1"} { error "bridge_cts_post.tcl is in use without OT_GEN_BRIDGE_CTS = 1" }
uplevel #0 [list source /work/bridge_cts_short_branch.tcl]
uplevel #0 [list source /work/cts_post.tcl]
uplevel #0 [list source /work/bridge_cts_rrl_pad.tcl]
uplevel #0 [list source /work/bridge_cts_port_hold.tcl]
ot_pg_connect_all bridge_cts
ot_pg_require_bound bridge_cts

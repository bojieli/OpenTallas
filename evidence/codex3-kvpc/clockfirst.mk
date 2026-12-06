include /work/config.mk
override export PRE_GLOBAL_ROUTE_TCL = /scripts/clockfirst_pre.tcl
override export POST_GLOBAL_ROUTE_TCL = /scripts/post_grt.tcl
override export SKIP_INCREMENTAL_REPAIR = 1
override export OPT_POST_GRT_WNS = 1
override export SKIP_ANTENNA_REPAIR = 1
override export GLOBAL_ROUTE_ARGS = -congestion_report_iter_step 5 -verbose -congestion_iterations 24 -allow_congestion
override export OT_GRT_CLOCK_FIRST = 1
override export OT_GRT_CLOCK_FIRST_RES_AWARE = 1

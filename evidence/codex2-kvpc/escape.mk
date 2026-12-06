include /work/config.mk
override export PRE_GLOBAL_ROUTE_TCL = /scripts/preserve_grt.tcl
override export POST_GLOBAL_ROUTE_TCL = /scripts/post_grt.tcl
override export SKIP_INCREMENTAL_REPAIR = 1
override export OPT_POST_GRT_WNS = 1
override export SKIP_ANTENNA_REPAIR = 1
override export GLOBAL_ROUTE_USE_CUGR = 1
override export GLOBAL_ROUTE_ARGS = -congestion_report_iter_step 1 -verbose -congestion_iterations 1 -allow_congestion

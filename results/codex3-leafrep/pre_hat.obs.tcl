set ::seam_obs {}
lappend ::seam_obs [odb::dbObstruction_create [ord::get_db_block] [[ord::get_db_tech] findLayer M4] 311148 934236 311149 934260]
lappend ::seam_obs [odb::dbObstruction_create [ord::get_db_block] [[ord::get_db_tech] findLayer M4] 451547 859068 451548 859092]
set ::seam_nets {{net177588} {u_bound.w_u_lf4_u_cst_rar_0_Y\[20\]}}
set ::seam_trim {}
lappend ::seam_trim [list {u_bound.w_u_lf4_u_cst_rar_0_Y\[20\]} 0 {23 -12 37 12} {23 -12 36 12}]
lappend ::seam_trim [list {u_bound.w_u_lf4_u_cst_rar_0_Y\[20\]} 1 {23 -12 37 12} {23 -12 36 12}]
lappend ::seam_trim [list {net177588} 2 {-46 -12 -20 12} {-45 -12 -20 12}]

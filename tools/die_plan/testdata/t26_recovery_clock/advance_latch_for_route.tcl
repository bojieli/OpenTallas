set block [ord::get_db_block]
set sink [$block findInst {u_bound.u_lk_xd_u_vp_u_rr_rst_n_in_0_1/q$_DLATCH_N_}]
set pin [$sink findITerm CLK]
set source [$block findInst clkbuf_1_1_1_clk_t31]
set net [[$source findITerm Y] getNet]
puts "H2_MOVE [$sink getName] from [[$pin getNet] getName] to [$net getName]"
$pin disconnect
$pin connect $net

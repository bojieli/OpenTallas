# Late K-region reset on s_0N / s_0S: can a word reach the LP slice before lpr_K?   (SVC-RTL, 12-25)
Read in the RTL, NOT simulated. Commit read: origin/main 6108770711ba626a4d8131551a4fd6deb2cc0b69.
Scope: lanes kd and lepf (word ro, 1,104 bits; valid = ro[0]). NOT covered: distance between lpr_K and the resets of lane regions N0..N3
(u_lnl0..3), other lanes, and whether the counted databases were built from exactly these file versions.

T = clock edge at which lpr_S and lpr_K release (same lpr_root, three registers each; phase between ck_S and ck_K ignored).
| register stages on the way to the first valid word | stages | edge |
|---|---|---|
| u_sl root pad (u_lpr_root, N=1) | 1 | T+1 |
| u_sl reset forest region C (u_lpr_C, DEPTH=5) | 5 | T+6 |
| holding registers before u_xg (u_lprc_u_xg, N=7) | 7 | T+13 |
| ot_rst_relay in ot_s81sl_rstopt_xo (SYNC_STAGES 2 + TREE_STAGES 1) | 3 | T+16 |
| valid register row0, cleared by rs_b, first possible 1 | 1 | T+17 |
| landing S -> K (u_lpl_1_w / u_lpl_1_r); counted as 1 only, has at least its output register | 1 | T+18 |
Any XOUT stage would add to this. It is counted as 0.

Lane lengths (plan T27, epyc8 DIE-S81/o/t27r.json 954f0fbe6034, from SVC-RTL's reading of t27r_lat.json; S81-SLICE and DIE-S81 give the same):
| | kd | lpc | first word at LP | lpr_K at LP | reserve | minus 3 stages of u_lep's own reset relay |
|---|---|---|---|---|---|---|
| s_0N | 6 | 10 | T+18+6 = T+24 | T+10 | 14 | 11 |
| s_0S | 2 | 5 | T+18+2 = T+20 | T+5 | 15 | 12 |
lpc carries $9.Y = lpr_K and $12.Y = sf__l_K (cells traced in the elaborated T27 design,
epyc14 /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/out/asbuilt.json).
lepf / sf: registered OR of ten fault bits (ot_s81sl_sflt), feeds a fault register only; high only if a block reports a fault.
K alone cannot be reset: lpr_K's only source is lpr_root = the slice's rst_n.

## Files and lines

rtl/dsrom_sys/s81_dv/slice/mu72/ot_s81sl_slice_lepw_mab_hbc_prod_mu_72.sv  sha256 3a634bf171a4
  96: wire lpr_root;  ot_pl_pad #(.W(1), .N(1)) u_lpr_root (.ck(ck_S), .d(rst_n), .q(lpr_root));
  100: ot_pl_land_reset_forest #(.DEPTH(3), .LEAVES(LPR_LEAVES_S), .ROOT_LOADS(2)) u_lpr_S (.ck(ck_S), .d(lpr_root), .q(lpr_S_leaves)); // same reset age; physical reach unproved
  102: ot_pl_land_reset_forest #(.DEPTH(3), .LEAVES(LPR_LEAVES_K), .ROOT_LOADS(2)) u_lpr_K (.ck(ck_K), .d(lpr_root), .q(lpr_K_leaves)); // same reset age; physical reach unproved
  118: wire lpr_c_u_sl;  ot_pl_pad #(.W(1), .N((MUT == 4) ? 1 : 0)) u_lprc_u_sl (.ck(ck_S), .d(lpr_S), .q(lpr_c_u_sl));   // t(u_sl) = 0
  111: ot_pl_land_vector_reset_r #(.W(((1103) - (0) + 1)), .D(4), .K(2), .CHUNK_BITS(8)) u_lpl_1_r (.ck(ck_K), .rsi(lpr_K_leaves[(1+(((((1103) - (0) + 1))+8-1)/8)) +: (((((1103) - (0) + 1))+8-1)/8)
  118: wire lpr_c_u_sl;  ot_pl_pad #(.W(1), .N((MUT == 4) ? 1 : 0)) u_lprc_u_sl (.ck(ck_S), .d(lpr_S), .q(lpr_c_u_sl));   // t(u_sl) = 0
  143: ot_s81sl_slice_c1x_k8_cap5r_lp #(.DLK0(1), .DLK1(1), .DLK2(4), .DLK3(1), .DLK4(1), .DLF0(0), .DLF1(0), .DLF2(0), .DLF3(0), .DLF4(0), .LF_CS_HI_D(LF_CS_HI_D), .LF_CS_HI_GS(LF_CS_HI_GS), .LF_C
  117: assign sf__l_K = lpl_2_o;

rtl/dsrom_sys/s81_dv/slice/mu72/ot_s81sl_slice_lepw_mab_tp_mu_72.sv  sha256 3beac27b2803
  77: wire lpr_root;  ot_pl_pad #(.W(1), .N(1)) u_lpr_root (.ck(ck_S), .d(rst_n), .q(lpr_root));
  81: ot_pl_land_reset_forest #(.DEPTH(3), .LEAVES(LPR_LEAVES_S), .ROOT_LOADS(2)) u_lpr_S (.ck(ck_S), .d(lpr_root), .q(lpr_S_leaves)); // same reset age; physical reach unproved
  83: ot_pl_land_reset_forest #(.DEPTH(3), .LEAVES(LPR_LEAVES_K), .ROOT_LOADS(2)) u_lpr_K (.ck(ck_K), .d(lpr_root), .q(lpr_K_leaves)); // same reset age; physical reach unproved
  99: wire lpr_c_u_sl;  ot_pl_pad #(.W(1), .N((MUT == 4) ? 1 : 0)) u_lprc_u_sl (.ck(ck_S), .d(lpr_S), .q(lpr_c_u_sl));   // t(u_sl) = 0
  92: ot_pl_land_vector_reset_r #(.W(((1103) - (0) + 1)), .D(4), .K(2), .CHUNK_BITS(8)) u_lpl_1_r (.ck(ck_K), .rsi(lpr_K_leaves[(1+(((((1103) - (0) + 1))+8-1)/8)) +: (((((1103) - (0) + 1))+8-1)/8)
  99: wire lpr_c_u_sl;  ot_pl_pad #(.W(1), .N((MUT == 4) ? 1 : 0)) u_lprc_u_sl (.ck(ck_S), .d(lpr_S), .q(lpr_c_u_sl));   // t(u_sl) = 0
  124: ot_s81sl_slice_c1x_k8_cap5r_lp_e6 #(.DLK0(1), .DLK1(1), .DLK2(4), .DLK3(1), .DLK4(1), .DLF0(0), .DLF1(0), .DLF2(0), .DLF3(0), .DLF4(0), .LF_CS_HI_D(LF_CS_HI_D), .LF_CS_HI_GS(LF_CS_HI_GS), .L

rtl/dsrom_sys/s81_dv/slice/landed/c1x_k8_cap5r/ot_s81sl_slice_c1x_k8_cap5r_lp.sv  sha256 0941abffef36
  92: wire lpr_root;  ot_pl_pad #(.W(1), .N(1)) u_lpr_root (.ck(ck_C), .d(rst_n), .q(lpr_root));
  99: ot_pl_land_reset_forest #(.DEPTH(5), .LEAVES(LPR_LEAVES_C), .ROOT_LOADS(5)) u_lpr_C (.ck(ck_C), .d(lpr_root), .q(lpr_C_leaves)); // same reset age; physical reach unproved
  153: wire lpr_c_u_xg;  ot_pl_pad #(.W(1), .N(7)) u_lprc_u_xg (.ck(ck_C), .d(lpr_C), .q(lpr_c_u_xg));   // reference schedule: held 7 past the landing epochs
  153: wire lpr_c_u_xg;  ot_pl_pad #(.W(1), .N(7)) u_lprc_u_xg (.ck(ck_C), .d(lpr_C), .q(lpr_c_u_xg));   // reference schedule: held 7 past the landing epochs
  179: ot_s81sl_xgt_xo u_xg (.clk(ck_C), .rst_n(lpr_c_u_xg), .sid(sid), .ri_w(ri_w), .ri_e(ri_e), .ro_e(ro_e), .ro_w(ro_w), .vi(vi), .vo(vo), .xf_v(xfv_x), .xf_s(xfs_x), .xf(xf_x), .nx_wi(nx_wi), .
  277: ot_s81sl_sflt u_flt (.clk(ck_C), .f({f_l4, f_l3, f_l2, f_l1, f_l0, f_xg, f_xr, f_cap, f_xf, f_eg}), .q(fault));   // region C, t = 0

rtl/dsrom_sys/s81_dv/slice/landed/c1x_k8_cap5r/ot_s81sl_slice_c1x_k8_cap5r_lp_e6.sv  sha256 f6537952340b
  96: wire lpr_root;  ot_pl_pad #(.W(1), .N(1)) u_lpr_root (.ck(ck_C), .d(rst_n), .q(lpr_root));
  103: ot_pl_land_reset_forest #(.DEPTH(5), .LEAVES(LPR_LEAVES_C), .ROOT_LOADS(5)) u_lpr_C (.ck(ck_C), .d(lpr_root), .q(lpr_C_leaves)); // same reset age; physical reach unproved
  157: wire lpr_c_u_xg;  ot_pl_pad #(.W(1), .N(7)) u_lprc_u_xg (.ck(ck_C), .d(lpr_C), .q(lpr_c_u_xg));   // reference schedule: held 7 past the landing epochs
  157: wire lpr_c_u_xg;  ot_pl_pad #(.W(1), .N(7)) u_lprc_u_xg (.ck(ck_C), .d(lpr_C), .q(lpr_c_u_xg));   // reference schedule: held 7 past the landing epochs
  183: ot_s81sl_xgt_xo u_xg (.clk(ck_C), .rst_n(lpr_c_u_xg), .sid(sid), .ri_w(ri_w), .ri_e(ri_e), .ro_e(ro_e), .ro_w(ro_w), .vi(vi), .vo(vo), .xf_v(xfv_x), .xf_s(xfs_x), .xf(xf_x), .nx_wi(nx_wi), .
  281: ot_s81sl_sflt u_flt (.clk(ck_C), .f({f_l4, f_l3, f_l2, f_l1, f_l0, f_xg, f_xr, f_cap, f_xf, f_eg}), .q(fault));   // region C, t = 0

rtl/dsrom_sys/s81_dv/slice/ot_s81sl_rstopt_xo.sv  sha256 4ce3aad79f1f
  129: ot_rst_relay #(.REGIONS(8), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rr (.clk(clk), .rst_n_in(rst_n), .rst_n(rr));
  130: wire rs_a = rr[0], rs_b = rr[1];
  439: if (!rs_b) begin roe0 <= 1'b0; row0 <= 1'b0; end
  440: else begin roe0 <= e_nx[0]; row0 <= w_nx[0]; end
  460: if (!rs_b) begin xe_v <= 1'b0; xw_v <= 1'b0; end
  506: if (!rs_b) begin g_v <= 3'b000; dl_ev <= 1'b0; dl_wv <= 1'b0; dl_vv <= 1'b0; nxw_v <= 1'b0; nxe_v <= 1'b0; end
  467: assign ro_e = xe_c[XO_N]; assign ro_w = xw_c[XO_N];

rtl/dsrom_sys/s81_dv/slice/ot_s81sl_slice_glue.sv  sha256 fc306fb6bea8
  27: module ot_s81sl_sflt #(parameter integer N = 10) (

rtl/common/landed_parent/ot_pl_land_reset_forest.sv  sha256 17eb061c1ad0
  4: module ot_pl_land_reset_forest #(
  92: module ot_pl_land_reset_forest3 #(

ADDED 04:15 PST: DIE-S81 names reset relays (4 in lepw_mu_LP t2, 2 in lepw_mus_LP t2) at u_land.rst_n. If the same relays also sat in front of u_lep, the reserve would
be 7 (s_0N) and 10 (s_0S) instead of 11 and 12: the result stays.

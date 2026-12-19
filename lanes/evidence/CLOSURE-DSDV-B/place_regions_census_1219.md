CENSUS [CLOSURE-DSDV-B -> COORD; cc S81-DSDV-PREFLOOR, S81-OVFSTOP-10, S81-SVC-PLAN] plan 33aebeb712b4 place_regions inst_re against each type's placement log / synthesized netlist (read-only). 19 rows on 17 types. Result: 1 DEFECT (0 match), 16 matched, 2 NOT VERIFIED.

| type | region | inst_re | verdict | evidence |
|---|---|---|---|---|
| dsdv_slice_lepe_nh_mus_C__t1 | lp_xf_driver | u_lp_u_xf[._] | **DEFECT: 0 match** | epyc9 S81-DSDV-PREFLOOR/lepe_nh_mus_t1_live/m11 3_3 log "matches no movable standard cell"; 1_2_yosys.v: 0 lines; `u_sl_u_xf[._]` 26,646 lines. Fix: replace-only op place_regions/0/inst_re -> `u_sl_u_xf[._]` (row copied from t10; centre [712, 612] never exercised) |
| dsdv_slice_lepe_nh_mus_C__t1 | xg_ring_router | u_xg\.u_r\. | match (netlist only) | same netlist 35,186 lines; no log line because the run died on row 0 |
| dsdv_slice_c1x_C__t10 | lp_xf_driver | u_lp_u_xf[._] | match | epyc9 t10_m11 3_3 log: 6,714 members, fence 52,786 cells |
| dsdv_slice_c1x_C__t10 | xg_ring_router | u_xg\.u_r\. | match | same log: fence 44,159 cells |
| dsdv_slice_c1x_C__t1 | xg_ring_router | u_xg\.u_r\. | match | intel2 t1x_m11: 44,844 cells |
| dsdv_slice_c1x_C__t3 | xg_ring_router | u_xg\.u_r\. | match (netlist only) | epyc7 S81-DSDV-PREFLOOR/c1x_t3.dcap020 1_2_yosys.v 35,634 lines; that kit's 3_3 log prints no region line (kit without the row) |
| dsdv_slice_c1x_C__t4 | xg_ring_router | u_xg\.u_r\. | match | epyc9 S81-DSDV-OUTLINE/arm_xout_m11: 19,516 members, 53,683 cells |
| dsdv_slice_c1x_C__t5 | xg_ring_router | u_xg\.u_r\. | match | epyc9 t5_m11: 15,096 members, 44,840 cells |
| dsdv_slice_c1x_C__t6 | xg_ring_router | u_xg\.u_r\. | match | epyc7 S81-DSDV-PREFLOOR/t6_live/m11 (12-19 17:26Z): 15,096 members, 44,845 cells |
| dsdv_slice_c1x_C__t7 | xg_ring_router | u_xg\.u_r\. | match | intel2 t7x_m11: 44,856 cells |
| dsdv_slice_c1x_C__t8 | xg_ring_router | u_xg\.u_r\. | match | intel2 t8x_m11: 44,847 cells |
| dsdv_slice_c1x_C__t9 | xg_ring_router | u_xg\.u_r\. | match | intel2 t9pr_m11: 44,845 cells |
| dsdv_slice_c3x_C__t1 | xg_ring_router | u_xg\.u_r\. | match | epyc9 c3x_t1_m11: 44,843 cells |
| dsdv_slice_iq_C__t1 | xg_ring_router | u_xg\.u_r\. | match | intel2 iqx_m11: 58,533 cells |
| dsdv_slice_kv512_C__t1 | xg_ring_router | u_xg\.u_r\. | match | intel2 kv512x_m11 / epyc9 kv512_t1_m11: 18,395 members, 58,703 cells |
| dsdv_slice_lepe_mu_C__t1 | xg_ring_router | u_xg\.u_r\. | match | epyc9 lepe_mu_t1_m11: 15,026 members, 44,268 cells |
| dsdv_slice_lepw_mu_C__t1 | xg_ring_router | u_xg\.u_r\. | match | intel2 lepwx_m11: 44,884 cells |
| dsdv_slice_lepw_mus_C__t1 | xg_ring_router | u_xg\.u_r\. | NOT VERIFIED | the kit paths named in hub posts are gone (intel2 XSTREET/resetRows1217_mus, kw43 attempt_4); no live container found on epyc8. ESTIMATE match: the pattern has no u_lp/u_sl prefix and matched 34-57k lines in all 8 slice netlists read |
| seqhost__t1 | l2_cw_seat | ^u_bound\.u_u_seqhost\.u\.u_u\.u_l2\.cw_d\[(0..41)\] | NOT VERIFIED | no seqhost__t1 kit at the two paths in hub posts (intel2 kw43 attempt_2, epyc9 S81-OWN-SEQHOST 1202); not an open unit. Anchored pattern, the only non-dsdv row. Owner of seqhost should read its last 3_3_place_gp.log |

Only two rows carry a hierarchy prefix that can differ by type (`u_lp_`): t10 (correct) and lepe_nh_mus (defect). No other row can fail for the same reason.

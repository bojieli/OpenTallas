# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 110, 'NO-DATA': 10, 'KEEP': 102, 'PROGRESS': 12, 'PAUSED': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 9.3 | overflow best 0.2992 last 0.3364 rows 811 | before-window best 0.3011, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3011 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 14.4 | last meaningful line 9.5 h ago (296/1305 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-ot_s81sl_leaf__t8-3319466 | ot_s81sl_leaf__t8 | 3_3_place_gp | 7.7 | overflow best 0.2998 last 0.6071 rows 1117 | before-window best 0.2998, window best 0.2999 | NO-PROGRESS: overflow best 0.2999 vs 0.2998 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 20.8 | overflow best 0.2105 last 0.4114 rows 746 | before-window best 0.2105, window best 0.3937 | NO-PROGRESS: overflow best 0.3937 vs 0.2105 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (SVC-ARRIVAL decides; ne |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_1_grt | 0.1 | grt rounds 2 overflow 5:6315 -> 10:2977 | GRT-LABEL: DESIGN-FAIL: overflow 2977 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 5_1_grt | 10.0 | last meaningful line 0.3 h ago (287/289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_2_route | 14.4 | drt_violations best 4482 last 4482 rows 2 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2173652 | kv3_pc_v1 | 3_3_place_gp | 5.6 | overflow best 0.378 last 0.378 rows 32 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1740805 | ot_s81sl_leaf__t2 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (8764/8764 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2914210 | ot_s81sl_leaf__t28 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 5_2_route | 8.6 | last meaningful line 0.8 h ago (293/294 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 6.4 | last meaningful line 5.0 h ago (70/70 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | so_37111_ff_74747 | so_37111_ff_74747 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_37111_tt_74747 | so_37111_tt_74747 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2373648 | cbn_q11 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2075313 | dsdv_slice_c1x_C__t4 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_2_route | 3.5 | last meaningful line 0.1 h ago (392/393 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t14-2980393 | ot_s81sl_leaf__t14 | 3_3_place_gp | 0.9 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2698930 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.2 | overflow best 0.2974 last 0.5423 rows 206 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2069420 | sle_fw_v2 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1493522 | sle_sc_v1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1356/1373 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 6_report | 15.3 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-3575534 | slw_su_c | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (11648/11648 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3833532 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.9 | last meaningful line 3.8 h ago (82/82 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | kv_hgeco | kv_hgeco | stack14_go | 2.7 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-3434289-1444 | 3434289 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3630233-26020 | 3630233 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3273332_pg_97831 | so_3273332_pg_97831 | pg_check | 0.4 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 9.1 | last meaningful line 0.3 h ago (288/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | 5_2_route | 5.5 | drt_violations best 53805 last 53805 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | 5_2_route | 5.5 | drt_violations best 53749 last 53749 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 5.6 | drt_violations best 45985 last 45985 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 5.8 | drt_violations best 154204 last 154204 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 5.2 | drt_violations best 221098 last 221098 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 5.6 | drt_violations best 207543 last 207543 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2198717 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2200446 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2187035 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2183898 | kv3_pc_v1 | postplace_setup | 4.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-2187494 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2186183 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (66/66 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2180400 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2189255 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 0.8 h ago (67/67 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2186365 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (78/78 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v3-2202840 | kv3_pc_v3 | 2_1_floorplan | 0.4 | repair_Viol best 8506 last 8506 rows 887 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_pc_v3-2514684 | kv3_pc_v3 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t42-2471543 | ot_s81sl_leaf__t42 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t57-1719231 | ot_s81sl_leaf__t57 | 3_3_place_gp | 5.3 | overflow best 0.2996 last 0.3035 rows 940 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t61-1685267 | ot_s81sl_leaf__t61 | 3_3_place_gp | 5.3 | overflow best 0.219 last 0.2652 rows 779 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1766475 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.2 | last meaningful line 1.8 h ago (73/73 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1761723 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.2 | last meaningful line 2.3 h ago (98/98 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1758626 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.2 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2501250-25015 | 2501250 | probe_pre | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2356243_short_0f4e2d8f26 | so_2356243_short_0f4e2d8f26 | stage1 | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-1188930 | dsdv_slice_c1x_C__t7 | 4_1_cts | 7.2 | last meaningful line 0.3 h ago (6616/6616 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2163163 | dsdv_slice_c1x_C__t8 | 4_1_cts | 6.4 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 5_1_grt | 8.7 | last meaningful line 2.3 h ago (287/1293 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1741125 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 6.8 | last meaningful line 0.3 h ago (10693/10693 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-751054 | ot_s81_spine_h9r2__t1 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2963426 | ot_s81sl_leaf__t33 | 3_3_place_gp | 5.8 | overflow best 0.3002 last 0.537 rows 1244 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-376998 | ot_s81sl_leaf__t40 | 5_2_route | 4.4 | drt_violations best 28778 last 28778 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | abstract_exact | 18.8 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2909724 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.8 | last meaningful line 2.3 h ago (99/99 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1092913-16199 | 1092913 | ck_move | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-686274-27176 | 686274 | STAGE1_ADVISORY | 0.5 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-708483-21233 | 708483 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | tiles_headv3_tiles_t0_10 | tiles_headv3_tiles_t0_10 | drt | 0.3 | last meaningful line 0.0 h ago (795/795 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_11 | tiles_headv3_tiles_t0_11 | drt | 0.3 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_12 | tiles_headv3_tiles_t0_12 | drt | 0.3 | last meaningful line 0.0 h ago (980/980 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_13 | tiles_headv3_tiles_t0_13 | drt | 0.3 | last meaningful line 0.0 h ago (608/608 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_14 | tiles_headv3_tiles_t0_14 | drt | 0.3 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_15 | tiles_headv3_tiles_t0_15 | drt | 0.3 | last meaningful line 0.0 h ago (748/748 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_16 | tiles_headv3_tiles_t0_16 | drt | 0.3 | last meaningful line 0.0 h ago (823/823 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_17 | tiles_headv3_tiles_t0_17 | drt | 0.3 | last meaningful line 0.0 h ago (799/799 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_18 | tiles_headv3_tiles_t0_18 | drt | 0.3 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_19 | tiles_headv3_tiles_t0_19 | drt | 0.3 | last meaningful line 0.0 h ago (1007/1007 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_2 | tiles_headv3_tiles_t0_2 | drt | 0.3 | last meaningful line 0.0 h ago (771/771 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_20 | tiles_headv3_tiles_t0_20 | drt | 0.3 | last meaningful line 0.0 h ago (666/666 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_21 | tiles_headv3_tiles_t0_21 | drt | 0.3 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_22 | tiles_headv3_tiles_t0_22 | drt | 0.3 | last meaningful line 0.0 h ago (827/827 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_23 | tiles_headv3_tiles_t0_23 | drt | 0.3 | last meaningful line 0.0 h ago (768/768 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_24 | tiles_headv3_tiles_t0_24 | drt | 0.3 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_26 | tiles_headv3_tiles_t0_26 | drt | 0.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_27 | tiles_headv3_tiles_t0_27 | drt | 0.1 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_28 | tiles_headv3_tiles_t0_28 | drt | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_5 | tiles_headv3_tiles_t0_5 | drt | 0.3 | last meaningful line 0.0 h ago (951/951 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_6 | tiles_headv3_tiles_t0_6 | drt | 0.3 | last meaningful line 0.0 h ago (618/618 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_7 | tiles_headv3_tiles_t0_7 | drt | 0.3 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_8 | tiles_headv3_tiles_t0_8 | drt | 0.3 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_t0_9 | tiles_headv3_tiles_t0_9 | drt | 0.3 | last meaningful line 0.0 h ago (853/853 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 11.8 | drt_violations best 55315 last 55315 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_2_route | 12.8 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2483954 | kv3_pc_v1 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (7202/7202 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2484352 | kv3_pc_v1 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (7727/7727 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-651561 | kv3_pc_v1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (7804/7804 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-234037 | ot_s81sl_leaf__t1 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (278/1285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-trim-check-3117670 | ot_s81sl_leaf__t11-trim-check | short_scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-2880048 | ot_s81sl_leaf__t51 | 5_2_route | 8.0 | drt_violations best 3307 last 3307 rows 3 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 7.8 | last meaningful line 2.0 h ago (279/1286 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (22/22 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | practical_pare | practical_pare | short_scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3110064_ff_96319 | so_3110064_ff_96319 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3110064_tt_96319 | so_3110064_tt_96319 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_5_place_dp | 13.5 | last meaningful line 1.8 h ago (84/84 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1649182 | ot_s81_spine_h9r0a__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1649941 | ot_s81_spine_h9r0b1__t1 | 4_1_cts | 0.1 | repair_Violations best 4774 last 4774 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b2__t1-1650243 | ot_s81_spine_h9r0b2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (1285/1285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1650912 | ot_s81_spine_h9r0c__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3880911 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 7.3 | last meaningful line 5.3 h ago (81/81 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-3668718 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (8387/8387 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-4051877-3870 | 4051877 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-436885-29640 | 436885 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | abstract_exact | 15.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 6_report | 14.6 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-2062594 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 4.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 5_1_grt | 13.1 | last meaningful line 3.0 h ago (284/1290 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 4.0 | overflow best 0.2179 last 0.2179 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-1115990 | dsdv_slice_c1x_C__t6 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-241531 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 4.0 | overflow best 0.4517 last 0.4517 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3051710 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (1582/1588 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2593220 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (10518/10518 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | so_1703446_pg_40751 | so_1703446_pg_40751 | pg_check | 1.1 | last meaningful line 0.5 h ago (2022/2022 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-448326 | col_h10_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-456273 | col_h10_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2008495 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-808466 | col_h9_r0_p1__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-454192 | col_h9_r0_p2__t1 | 5_1_grt | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-1320271 | col_h9_r0_p2__t1 | 5_1_grt | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3934970 | col_h9_r0_p2__t1 | 5_1_grt | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1736754 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-69226 | col_h9_r0_p4__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-805677 | col_h9_r0_p5__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3609543 | col_h9_r2__t1 | s2close.queue | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-3944788 | col_h9_r2__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3612564 | col_h9_r2__t1 | abstract_exact | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-81601 | col_h9_r2__t1 | abstract_exact | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3619032 | col_h9_r2__t1 | abstract_exact | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-78121 | col_h9_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3948781 | col_h9_r2__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3622999 | col_h9_r2__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-81970 | col_h9_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1674835-19256 | 1674835 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_158880_short_a69d39d7b0 | so_158880_short_a69d39d7b0 | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_4136349_short_59da89519c | so_4136349_short_59da89519c | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_1_grt | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 5_2_route | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1652762 | col_h10_r0_p4__t1 | 3_5_place_dp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-2479403 | col_h10_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2476466 | col_h10_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2470727 | col_h10_r2__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-2521348 | col_h10_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2513242 | col_h9_r0_p4__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-2495051 | col_h9_r0_p5__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2472196 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2508608 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2469528 | col_h9_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2519522 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1912885 | col_h9_r1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2000989 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2507269 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2503424 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2015816 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2513768 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2505027 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2510907 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1455036 | col_h10_r1__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1153032 | col_h10_r1__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1256618 | col_h10_r1__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-2340715 | col_h9_r0_p1__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2423663 | col_h9_r0_p1__t1 | 5_1_grt | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-2158808 | col_h9_r0_p2__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-874507 | col_h9_r0_p5__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1006070 | col_h9_r0_p5__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-958786 | col_h9_r2__t1 | abstract_exact | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_831988_pg_19316 | so_831988_pg_19316 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-187408 | col_h9_r0_p2__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-873056 | col_h9_r0_p3__t1 | 5_1_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-317986 | col_h9_r0_p3__t1 | 5_1_grt | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-321194 | col_h9_r0_p3__t1 | 5_1_grt | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-921246 | col_h9_r0_p4__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-288368 | col_h9_r0_p5__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-874692 | col_h9_r0_p5__t1 | 5_1_grt | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-887517 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-964910 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1004403 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-926337 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1018109 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1041510 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1015216 | col_h9_r2__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-308148 | col_h10_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-312037 | col_h10_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-922371 | col_h9_r0_p1__t1 | 5_1_grt | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3942978 | col_h9_r0_p2__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3945196 | col_h9_r0_p2__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv8995e794-40319 | col_h9_r0_p5__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-51734 | col_h9_r0_p5__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1272789 | col_h9_r0_p5__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3409564 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-3424055 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-238420 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-246160 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-249626 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-246144 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 5_1_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1041146 | col_h9_r0_p5__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-665401 | col_h9_r2__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4135074 | col_h9_r2__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1993583 | col_h9_r2__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1447231-11382 | 1447231 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 5_2_route | 9.0 | drt_violations best 38541 last 38541 rows 1 | before-window best 38541, window best 38541 | PROGRESS: drt_violations: active iteration at 9060 < best completed total 38541 (in-iterat |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 26.6 | drt_violations best 484 last 2113 rows 26 | before-window best 484, window best 646 | PROGRESS: drt_violations: falling inside the active iteration (2113 -> 1861) |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 9.9 | drt_violations best 8694 last 8694 rows 13 | before-window best 198812, window best 8694 | PROGRESS: drt_violations improved 95.6 % in window |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 4_1_cts | 6.9 | last meaningful line 0.2 h ago (11980/11980 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-960490 | cbx_q10 | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 12.8 | drt_violations best 27337 last 27337 rows 1 | before-window best 27337, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 12.7 | drt_violations best 1916 last 1916 rows 8 | before-window best 133632, window best 1916 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 23.4 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.0 | last meaningful line 0.0 h ago (841/841 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 9.2 | drt_violations best 100777 last 100777 rows 1 | before-window best 100777, window best 100777 | PROGRESS: drt_violations: active iteration at 63395 < best completed total 100777 (in-iter |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-4030867 | ot_s81sl_leaf__t75 | 3_3_place_gp | 7.2 | overflow best 0.2163 last 0.3134 rows 1020 | before-window best 0.3077, window best 0.2163 | PROGRESS: overflow improved 29.7 % in window |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 14.3 | drt_violations best 151945 last 151945 rows 1 | before-window best 151945, window best 151945 | PROGRESS: drt_violations: active iteration at 57579 < best completed total 151945 (in-iter |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2226235 | kv3_pc_v1 | 3_3_place_gp | 5.5 | overflow best 0.7712 last 0.7712 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-1512067 | native59 | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (5661/5661 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (156/156 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1724701 | sle_fw_v1 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (120/120 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 4_1_cts | 6.8 | last meaningful line -0.0 h ago (5748/5748 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3717185 | sle_hc0 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (121/121 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 6.8 | last meaningful line 0.1 h ago (139/139 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fw_v3-2889382 | slw_fw_v3 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (114/114 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2216816 | slw_su_l1 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (5976/5976 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 22.5 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 4.0 | last meaningful line 1.0 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1919524 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1908627 | kv3_pc_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (172/172 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t16-1813124 | ot_s81sl_leaf__t16 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (136/136 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t65-3983808 | ot_s81sl_leaf__t65 | 3_3_place_gp | 2.1 | overflow best 0.3244 last 0.5667 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3872662 | sle_hc0 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (195/195 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

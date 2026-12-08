# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 86, 'NO-DATA': 38, 'KEEP': 124, 'PROGRESS': 18, 'PAUSED': 68}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 8.1 | overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2985, window best - | NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 7.5 | last meaningful line 7.3 h ago (1064/1064 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t74-1352961 | ot_s81sl_leaf__t74 | 2_1_floorplan | 7.5 | last meaningful line 7.3 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc13 | dpkit-hd_lep0N-1958154 | hd_lep0N | 5_1_grt | 1.6 | grt rounds 1 overflow 5:29673 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-865902 | dsdv_slice_iq_C__t1 | 5_1_grt | 6.2 | last meaningful line 2.0 h ago (348/1356 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 5_2_route | 8.7 | last meaningful line 0.3 h ago (276/276 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2513174 | ot_s81sl_leaf__t28 | 5_2_route | 5.0 | drt_violations best 75014 last 75014 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (14062/14063 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 8.7 | last meaningful line 3.0 h ago (2462/3469 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-412052 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.1 | repair_Viol best 4036 last 4036 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | otc-128775-10524 | 128775 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3944897-32762 | 3944897 | lec | 0.3 | LEC last write -0.0 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc10 | otc-4170534-1277 | 4170534 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4178024-12179 | 4178024 | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc10 | otc-4193212-12008 | 4193212 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3672958_pg_66188 | so_3672958_pg_66188 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_742657_pg_43857 | so_742657_pg_43857 | abstract_exact | 1.2 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f--3653306 | ap-render-dpkit-kv3_pc_v1 | dump | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1917994 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.9 | last meaningful line 1.5 h ago (351/1359 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-474870 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.3 | last meaningful line 3.3 h ago (337/1347 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-glue-3641919 | glue | 5_2_route | 3.4 | last meaningful line 0.1 h ago (325/326 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-515063 | gunit__t1 | 6_report | 6.2 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_ctl-3835847 | hd_ctl | 5_2_route | 3.3 | drt_violations best 6640 last 6640 rows 2 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_host_e-3879528 | hd_host_e | abstract_exact | 3.3 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_mesh-2880246 | hd_mesh | 5_2_route | 4.0 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-3057626 | kv3_hgi_v1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-3058453 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2 last 0.2 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 6_report | 19.6 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 6_report | 19.6 | last meaningful line 0.2 h ago (145/145 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 6_report | 8.8 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t25__cl431c660f-2349806 | ot_s81sl_leaf__t25 | 5_2_route | 1.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 6.1 | overflow best 0.2993 last 0.3371 rows 180 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-3398073-4678 | 3398073 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3656635-30875 | 3656635 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3662155-5172 | 3662155 | drc_base | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2068666 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2466340_short_ce9a8eaacc | so_2466340_short_ce9a8eaacc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2866317_tt_46281 | so_2866317_tt_46281 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | so_2956631_short_d043fb8c00 | so_2956631_short_d043fb8c00 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3476979_pg_17785 | so_3476979_pg_17785 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3829610_pg_64837 | so_3829610_pg_64837 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1067763-4018 | 1067763 | ot_s81hd_st_str | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1099116-8213 | 1099116 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1114488-23415 | 1114488 | ot_s81hd_st_str | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3015766-5690 | 3015766 | 5_2_route | 2.7 | drt_violations best 412 last 412 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-3576549-28855 | 3576549 | 5_2_route | 2.3 | drt_violations best 440 last 440 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-385268-9849 | 385268 | 5_2_route | 1.4 | last meaningful line 0.3 h ago (397/398 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3894483-10182 | 3894483 | 5_2_route | 2.0 | last meaningful line 0.3 h ago (404/405 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-719186-4021 | 719186 | lec | 0.8 | LEC last write 0.0 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc14 | s81disp-tap-t53b-drt-364588 | s81disp-tap-t53b-drt | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | s81disp-tap-t71-drt-360502 | s81disp-tap-t71-drt | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | generate_abstract | 10.7 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1250584-30117 | 1250584 | drt | 0.6 | last meaningful line 0.0 h ago (1000/1000 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2260210-4916 | 2260210 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2570960-26329 | 2570960 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-634396-29697 | 634396 | drt | 0.8 | last meaningful line 0.0 h ago (1119/1119 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-635539-19352 | 635539 | drt | 0.8 | last meaningful line 0.1 h ago (1358/1358 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_2303126_short_64ca9989ec | so_2303126_short_64ca9989ec | stage1 | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | tiles_head13o_tiles_t2_21 | tiles_head13o_tiles_t2_21 | drt | 0.2 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_12 | tiles_head13o_tiles_t3_12 | drt | 0.5 | last meaningful line 0.0 h ago (1086/1086 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_14 | tiles_head13o_tiles_t3_14 | drt | 0.4 | last meaningful line 0.0 h ago (1012/1012 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_17 | tiles_head13o_tiles_t3_17 | drt | 0.0 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_19 | tiles_head13o_tiles_t3_19 | drt | 0.2 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13o_tiles_t3_7 | tiles_head13o_tiles_t3_7 | drt | 0.5 | last meaningful line 0.0 h ago (1194/1194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_plan | tiles_head13s_tiles_plan | plan | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_ftm-33928 | coll_ftm | generate_abstract | 4.7 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3481001 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (336/1345 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2289046 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 4.3 | last meaningful line 1.0 h ago (336/1341 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-170038 | kv3_hgi_v5 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (6627/6627 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-173774 | kv3_hgi_v5 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (6566/6566 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (409/410 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (414/415 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_2_route | 14.1 | drt_violations best 64152 last 64152 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3189310 | ot_s81sl_leaf__t25 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (310/311 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t29-516403 | ot_s81sl_leaf__t29 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (319/1332 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 5_2_route | 10.2 | drt_violations best 36095 last 36095 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t52-6577 | ot_s81sl_leaf__t52 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1466/1466 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3186525 | ot_s81sl_leaf__t66 | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (6890/6890 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-4133131 | ot_s81sl_leaf__t9 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1472/1472 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_2_route | 10.5 | drt_violations best 52028 last 52028 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | otc-2601115-22708 | 2601115 | shorts | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2601290-29844 | 2601290 | shorts | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2617257-20716 | 2617257 | shorts | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2882135-20368 | 2882135 | lec | 0.7 | LEC last write 0.0 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc8 | otc-334710-9212 | 334710 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3629625 | s2eco-dp_sle_fe_v2 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-f9d83226 | s2eco-slw_hc2 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | so_337787_short_21c66bd587 | so_337787_short_21c66bd587 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.7 | last meaningful line 0.1 h ago (95/95 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 7.1 | drt_violations best 62468 last 62468 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-790772 | hd_lep0N | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1217/1217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3908300 | ot_s81sl_leaf__t10 | 5_2_route | 4.6 | drt_violations best 37317 last 37317 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-1123899 | ot_s81sl_leaf__t37 | 2_3_floorplan_tapcell | 0.1 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3496944 | ot_s81sl_leaf__t39 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (307/1322 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t5-669824 | ot_s81sl_leaf__t5 | 3_3_place_gp | 0.3 | last meaningful line -0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 5_2_route | 10.2 | drt_violations best 51122 last 51122 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-s81dsdv-probe-y16 | s81dsdv-probe-y16 | grt | 0.1 | last meaningful line 0.0 h ago (51/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4189479 | sle_ctl | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7575 last 0.759 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 9.7 | last meaningful line 0.0 h ago (13469/13469 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 12.9 | last meaningful line 1.0 h ago (154/154 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.2 | overflow best 0.4599 last 0.4599 rows 33 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-1208653-5225 | 1208653 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1218588-32010 | 1218588 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1247830-3498 | 1247830 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1254124-8735 | 1254124 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1254127-16663 | 1254127 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-848666-28652 | 848666 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-939766-17595 | 939766 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_289783_ff_73819 | so_289783_ff_73819 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_289783_tt_73819 | so_289783_tt_73819 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_983408_ff_41357 | so_983408_ff_41357 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_983408_tt_41357 | so_983408_tt_41357 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 19.5 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3116622-5258 | 3116622 | lec | 0.4 | LEC last write 0.0 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| intel2 | otc-3357949-22404 | 3357949 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3362911-2452 | 3362911 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3450306-5598 | 3450306 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3529429-6508 | 3529429 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 11.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t27-df183825 | s2eco-ot_s81sl_leaf__t27-df183825 | - | 2.6 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-709089 | col_h10_r1__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cld01bb4ae-59900 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-466518 | col_h10_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-725643 | col_h9_r0_p1__t1 | rtl_lint | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 17.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 17.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-385594 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 5_1_grt | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-129656 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 1_synth | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-100263 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 5_1_grt | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-78912 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-207660 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-449196 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-4150296 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv082a7609-139215 | col_h9_r0_p6__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-713254 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-579461 | col_h9_r0_p6__t1 | 1_synth | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-609505 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-630360 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-679634 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-652160 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-562019 | col_h9_r0_p6__t1 | synth_odb_v | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-572520 | col_h9_r0_p6__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-735108 | col_h9_r0_p6__t1 | 1_1_yosys_canonicalize | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-586245 | col_h9_r1__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 17.5 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 17.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 17.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 17.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4162104 | col_h9_r2__t1 | 3_3_place_gp | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 18.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 18.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 15.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_1_grt | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_3_fillcell | 20.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1408932 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1367174 | col_h9_r1__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1410936 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1525354 | col_h9_r1__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1572271 | col_h9_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1712873 | col_h9_r1__t1 | 5_2_route | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 14.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_2_route | 14.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1005133_short_bd7616390c | so_1005133_short_bd7616390c | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1048399_ff_61916 | so_1048399_ff_61916 | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1048399_tt_61916 | so_1048399_tt_61916 | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_2_route | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_1_grt | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_1_grt | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 14.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | abstract_exact | 17.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 14.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-232906-20147 | 232906 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-525166-24040 | 525166 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-544106-28306 | 544106 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3629114_pg_32744 | so_3629114_pg_32744 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 18.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 5_1_grt | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | abstract_exact | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_1_grt | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1049874-21903 | 1049874 | apply | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | otc-1094083-10937 | 1094083 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1101440-11028 | 1101440 | apply | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1248151-31236 | 1248151 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 17.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 17.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 21.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 14.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 18.6 | drt_violations best 217 last 217 rows 20 | before-window best 68638, window best 217 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 19.0 | drt_violations best 214 last 259 rows 26 | before-window best 69690, window best 214 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 18.6 | drt_violations best 207 last 207 rows 21 | before-window best 69087, window best 207 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 19.5 | drt_violations best 208 last 208 rows 22 | before-window best 67275, window best 208 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 17.3 | last meaningful line 6.2 h ago (1475/2481 lines) | PROGRESS: computing (0.98 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 11.5 | drt_violations best 239 last 239 rows 13 | before-window best 68381, window best 239 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 11.8 | drt_violations best 240 last 240 rows 11 | before-window best 69778, window best 240 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 14.7 | drt_violations best 204 last 204 rows 22 | before-window best 69228, window best 204 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-631404 | ot_s81sl_leaf__t38 | 5_1_grt | 2.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 17.3 | last meaningful line 9.7 h ago (328/1337 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 19.5 | last meaningful line 1.8 h ago (14715/14715 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 12.9 | last meaningful line 1.0 h ago (160/160 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 12.9 | last meaningful line 1.5 h ago (160/160 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 12.9 | last meaningful line 0.1 h ago (172/172 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 19.5 | drt_violations best 67920 last 67920 rows 1 | before-window best 67920, window best 67920 | PROGRESS: drt_violations: active iteration at 39544 < best completed total 67920 (in-itera |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 19.5 | drt_violations best 67718 last 67718 rows 1 | before-window best 67718, window best 67718 | PROGRESS: drt_violations: active iteration at 24446 < best completed total 67718 (in-itera |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 19.5 | drt_violations best 70560 last 70560 rows 1 | before-window best 70560, window best 70560 | PROGRESS: drt_violations: active iteration at 25766 < best completed total 70560 (in-itera |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 19.0 | drt_violations best 90242 last 90242 rows 1 | before-window best 90242, window best 90242 | PROGRESS: drt_violations: active iteration at 46465 < best completed total 90242 (in-itera |  |
| epyc10 | kqc-qfd_dv_s8_crh_rp1_mif1-3823674 | qfd_dv_s8_crh_rp1_mif1 | 5_2_route | 0.4 | drt_violations best 5165 last 5165 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-3874198 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (167/187 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4161434-30266 | 4161434 | eco | 0.2 | last meaningful line 0.2 h ago (13/13 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 4_1_cts | 1.7 | last meaningful line 1.2 h ago (5303/5303 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-native59-1699392 | native59 | 5_2_route | 5.3 | last meaningful line 0.3 h ago (333/334 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 6_report | 7.9 | last meaningful line 0.0 h ago (115/115 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 5.1 | overflow best 0.2992 last 0.6333 rows 922 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_stm_v2__cl7b3062fa-1703506 | sle_stm_v2 | 5_2_route | 5.3 | drt_violations best 54077 last 54077 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc1__cl68f9248e__cle683a076-192535 | slw_hc1 | 5_2_route | 1.7 | last meaningful line 0.0 h ago (178/178 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-fbe803c6 | s2eco-cbx_q10 | sqh_s2 | 1.5 | last meaningful line 1.3 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-bk_sel__t2-189874 | bk_sel__t2 | 5_2_route | 4.0 | last meaningful line 0.8 h ago (345/346 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.4 | last meaningful line 3.3 h ago (335/1344 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v4-2676755 | kv3_hgi_v4 | 5_2_route | 5.1 | drt_violations best 53259 last 53259 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 15.9 | drt_violations best 67545 last 67545 rows 1 | before-window best 67545, window best 67545 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 5_2_route | 11.0 | drt_violations best 0 last 0 rows 8 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 10.6 | drt_violations best 28778 last 28778 rows 1 | before-window best 28778, window best - | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2681770 | ot_s81sl_leaf__t40 | 5_2_route | 5.1 | drt_violations best 31849 last 31849 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 7.9 | last meaningful line 0.5 h ago (368/369 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:3662 -> 10:1318 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 4.1 | last meaningful line 0.3 h ago (1331/1333 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1875017 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 2.6 | last meaningful line 0.8 h ago (1315/1316 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4122998 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 8.3 | last meaningful line 0.3 h ago (1334/2344 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-51927 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 4.1 | grt rounds 2 overflow 5:34216 -> 10:18674 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-39436 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 4.1 | last meaningful line 1.0 h ago (2462/3467 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-45626 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 4.1 | last meaningful line 1.8 h ago (9364/9364 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-39920 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (10487/10487 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_3_place_gp | 3.4 | overflow best 0.3032 last 0.5229 rows 169 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 19.6 | drt_violations best 110868 last 110868 rows 1 | before-window best 110868, window best 110868 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-122690-28333 | 122690 | lec | 0.1 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 5.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3033507-16325 | 3033507 | lec | 0.6 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3041524-11806 | 3041524 | lec | 0.6 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3043991-22136 | 3043991 | lec | 0.6 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-305063-16994 | 305063 | lec | 0.1 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898205-13478 | 3898205 | lec | 0.3 | LEC last write 0.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898250-23840 | 3898250 | lec | 0.3 | LEC last write 0.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898258-5246 | 3898258 | lec | 0.3 | LEC last write 0.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898277-19754 | 3898277 | lec | 0.3 | LEC last write 0.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 10.2 | last meaningful line 6.5 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-1453467 | ot_s81sl_leaf__t32 | 3_3_place_gp | 8.3 | overflow best 0.3011 last 0.5169 rows 443 | before-window best 0.384, window best 0.3011 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 3_3_place_gp | 8.9 | overflow best 0.3028 last 0.5887 rows 504 | before-window best 0.3071, window best 0.3028 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2550690 | ot_s81sl_leaf__t61 | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (201/201 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_3_place_gp | 8.8 | overflow best 0.2998 last 0.6164 rows 409 | before-window best 0.3194, window best 0.2998 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-2228966-0-iter0 | ot-rb-2228966-0-iter0 | iter0 | 2.4 | last meaningful line 0.8 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-3052845-0-iter0 | ot-rb-3052845-0-iter0 | iter0 | 1.5 | last meaningful line 0.2 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_1_floorplan | 1.0 | last meaningful line 0.3 h ago (1434/1434 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 17.1 | last meaningful line 0.3 h ago (9537/9537 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | klegacy-dsdv_eng_rr_h0_rfpr-3042919 | dsdv_eng_rr_h0_rfpr | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805035-14127 | 3805035 | build_s81_srx0_m0_hc | 1.6 | last meaningful line 0.3 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805041-21312 | 3805041 | build_s81_srx0_m0_hc | 1.6 | last meaningful line 0.3 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-kv3_pc_v3-4113454-3483266 | ppr-dpkit-kv3_pc_v3-4113454 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 10.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

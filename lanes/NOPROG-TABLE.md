# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 4, 'YOUNG': 103, 'NO-DATA': 25, 'KEEP': 102, 'PROGRESS': 23, 'PAUSED': 69}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 9.6 | overflow best 0.2985 last 0.5194 rows 63 | before-window best 0.2985, window best - | NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 9.0 | last meaningful line 8.8 h ago (1064/1064 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1661745 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:90758 -> 10:66396 | GRT-LABEL: DESIGN-FAIL: overflow 66396 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3186525 | ot_s81sl_leaf__t66 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:33559 -> 10:16357 | GRT-LABEL: DESIGN-FAIL: overflow 16357 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-790772 | hd_lep0N | 5_1_grt | 1.5 | grt rounds 1 overflow 5:29673 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 5_2_route | 10.2 | last meaningful line 0.5 h ago (283/284 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2513174 | ot_s81sl_leaf__t28 | 5_2_route | 6.5 | drt_violations best 11432 last 11432 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-2273400 | ot_s81sl_leaf__t33 | 3_3_place_gp | 0.8 | overflow best 0.3052 last 0.47 rows 66 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2262405 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.8 | overflow best 0.3004 last 0.345 rows 107 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-2392344 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (563/563 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 6.8 | last meaningful line 0.3 h ago (14439/14439 lines) | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 10.2 | last meaningful line 4.5 h ago (2462/3471 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-412052 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.6 | overflow best 0.795 last 0.8056 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-3786363-2425 | 3786363 | route | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3787442-24250 | 3787442 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc10 | prd-s2eco-hc_qkd_ectlk_q0__216x172_8-3816728 | s2eco-hc_qkd_ectlk_q0__216x172_8 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2924824_pg_66941 | so_2924824_pg_66941 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3672958_pg_66188 | so_3672958_pg_66188 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-glue-3641919 | glue | 5_2_route | 4.7 | drt_violations best 42041 last 42041 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-3058453 | kv3_hgi_v8 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6421/6422 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | abstract_exact | 20.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | abstract_exact | 20.9 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t25__cl431c660f-2349806 | ot_s81sl_leaf__t25 | 5_2_route | 2.5 | drt_violations best 29037 last 29037 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-631404 | ot_s81sl_leaf__t38 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (324/325 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (9395/9395 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-3398073-4678 | 3398073 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2068666 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fw_v3-1dcaeacc | s2eco-sle_fw_v3-1dcaeacc | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | so_177896_pg_54844 | so_177896_pg_54844 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3476979_pg_17785 | so_3476979_pg_17785 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | so_4072395_pg_50945 | so_4072395_pg_50945 | abstract_exact | 0.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_4141381_pg_15405 | so_4141381_pg_15405 | abstract_exact | 0.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_507135_short_ce9a8eaacc | so_507135_short_ce9a8eaacc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_57306_pg_20577 | so_57306_pg_20577 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3529 last 0.3529 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-native59-1699392 | native59 | 5_2_route | 6.8 | drt_violations best 85441 last 85441 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v2__cl7b3062fa-1703506 | sle_stm_v2 | 5_2_route | 6.8 | drt_violations best 54077 last 54077 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-1801891-15852 | 1801891 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3015766-5690 | 3015766 | 5_2_route | 4.2 | drt_violations best 412 last 412 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-3576549-28855 | 3576549 | 5_2_route | 3.8 | drt_violations best 440 last 440 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-385268-9849 | 385268 | 5_2_route | 2.9 | drt_violations best 514 last 514 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-3894483-10182 | 3894483 | 5_2_route | 3.5 | drt_violations best 680 last 680 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | s81disp-tap-t53b-drt-364588 | s81disp-tap-t53b-drt | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | s81disp-tap-t71-drt-360502 | s81disp-tap-t71-drt | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1650667_pg_51252 | so_1650667_pg_51252 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v4-2676755 | kv3_hgi_v4 | 5_2_route | 6.6 | drt_violations best 53259 last 53259 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | abstract_exact | 12.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2681770 | ot_s81sl_leaf__t40 | 6_report | 6.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 9.4 | last meaningful line 0.7 h ago (378/379 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 9.4 | last meaningful line 3.2 h ago (375/1416 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 5.6 | last meaningful line 1.8 h ago (1331/2336 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-51927 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 5.6 | last meaningful line 0.7 h ago (350/1357 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-39436 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 5.6 | last meaningful line 2.5 h ago (2462/3469 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-3982228-8329 | 3982228 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | tiles_head13s_tiles_t1_10 | tiles_head13s_tiles_t1_10 | drt | 0.6 | last meaningful line 0.0 h ago (781/781 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_12 | tiles_head13s_tiles_t1_12 | drt | 0.3 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_14 | tiles_head13s_tiles_t1_14 | drt | 0.7 | last meaningful line 0.0 h ago (787/787 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_17 | tiles_head13s_tiles_t1_17 | drt | 0.3 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_19 | tiles_head13s_tiles_t1_19 | drt | 0.3 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_21 | tiles_head13s_tiles_t1_21 | drt | 0.1 | last meaningful line 0.0 h ago (659/659 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_7 | tiles_head13s_tiles_t1_7 | drt | 0.7 | last meaningful line 0.0 h ago (937/937 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t2_10 | tiles_head13s_tiles_t2_10 | drt | 0.0 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2289046 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.8 | last meaningful line 2.5 h ago (336/1345 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-170038 | kv3_hgi_v5 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-173774 | kv3_hgi_v5 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (421/422 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (426/427 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4139744 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 0.8 | overflow best 0.2987 last 0.5793 rows 78 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t14-691907 | ot_s81sl_leaf__t14 | 3_3_place_gp | 1.5 | overflow best 0.7468 last 0.7486 rows 12 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-3948126 | ot_s81sl_leaf__t17 | 3_3_place_gp | 0.8 | overflow best 0.6395 last 0.6395 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 6_report | 11.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t52-3650804 | ot_s81sl_leaf__t52 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5279/5279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-1020055 | ot_s81sl_leaf__t69 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (240/248 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_2_route | 12.0 | drt_violations best 52028 last 52028 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1294825 | slw_hc3 | 5_2_route | 1.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3252257-3190 | 3252257 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-982968-29739 | 982968 | deck_pin | 1.3 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-990271-26630 | 990271 | landing | 1.3 | last meaningful line 1.1 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_3109547_ff_60625 | so_3109547_ff_60625 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3109547_tt_60625 | so_3109547_tt_60625 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.0 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3386942 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 8.4 | drt_violations best 8 last 8 rows 13 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_ctl-3299149 | hd_ctl | 2_1_floorplan | 0.2 | repair_Viol best 947 last 947 rows 574 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_host_e-3133183 | hd_host_e | 3_3_place_gp | 0.3 | overflow best 0.0903 last 0.2593 rows 99 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_spn_wshim_rx-3133387 | hd_spn_wshim_rx | 3_3_place_gp | 0.3 | overflow best 0.4916 last 0.4953 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_st_n3_turn-3133870 | hd_st_n3_turn | 3_3_place_gp | 0.3 | overflow best 0.1237 last 0.1237 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_tile-3132691 | hd_tile | 3_3_place_gp | 0.3 | overflow best 0.5487 last 0.5487 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3908300 | ot_s81sl_leaf__t10 | 5_2_route | 5.9 | drt_violations best 6224 last 6224 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-2002966 | ot_s81sl_leaf__t11 | 3_3_place_gp | 0.9 | overflow best 0.3017 last 0.5166 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-2648490 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (595/595 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2641234 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.6 | overflow best 0.6388 last 0.6388 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3170508 | ot_s81sl_leaf__t37 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-1271332 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.2 | overflow best 0.3219 last 0.4546 rows 69 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-1414209 | ot_s81sl_leaf__t43 | 3_3_place_gp | 1.2 | overflow best 0.2965 last 0.3874 rows 135 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1550860 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.1 | overflow best 0.3016 last 0.5942 rows 121 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1612547 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.1 | overflow best 0.3094 last 0.5881 rows 48 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t5-2431577 | ot_s81sl_leaf__t5 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (316/320 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1627157 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.1 | overflow best 0.3006 last 0.4759 rows 87 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-1761111 | ot_s81sl_leaf__t57 | 3_3_place_gp | 1.0 | overflow best 0.2958 last 0.3449 rows 88 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-1976931 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.9 | overflow best 0.2423 last 0.2423 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-1800117 | ot_s81sl_leaf__t68 | 3_4_place_resized | 1.0 | last meaningful line -0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-1784360 | ot_s81sl_leaf__t71 | 3_3_place_gp | 1.0 | overflow best 0.2993 last 0.5158 rows 123 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 5_2_route | 11.5 | drt_violations best 51122 last 51122 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-s81dsdv-probe-y16 | s81dsdv-probe-y16 | grt | 1.4 | last meaningful line 0.5 h ago (59/60 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4189479 | sle_ctl | 3_3_place_gp | 2.0 | overflow best 0.2368 last 0.5652 rows 121 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 10.9 | last meaningful line 0.8 h ago (13479/13479 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.5 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | otc-3101260-17788 | 3101260 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 8.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3427631-18457 | 3427631 | sle_stm_v1__clbe630b9c | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3427781-29943 | 3427781 | sle_stm_v1__clbe630b9c | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3436263-25050 | 3436263 | sle_stm_v1__clbe630b9c | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3451928-27704 | 3451928 | sle_stm_v1__clbe630b9c | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3484413-21952 | 3484413 | sle_stm_v1__clbe630b9c | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3503130-7568 | 3503130 | sle_stm_v1__clbe630b9c | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | pdaudit2-hd_tile.84a870.fp_-3545923 | pdaudit2-hd_tile.84a870.fp_ | 3_3_place_gp | 0.0 | overflow best 0.5487 last 0.5487 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1730187 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.5 | last meaningful line 0.2 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-1422217 | ot_s81sl_leaf__t45 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2738 last 0.2738 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1442383 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (291/291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5498 last 0.5498 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 21.0 | last meaningful line 0.3 h ago (340/341 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-2042556-30684 | 2042556 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2075090-12696 | 2075090 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_1258370_short_80b32f9147 | so_1258370_short_80b32f9147 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2171301_ff_7457 | so_2171301_ff_7457 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2171301_tt_7457 | so_2171301_tt_7457 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ap-ageom-kw-col-h10-r1--t1--cl95b37463--pv799da6f8-dump-3616596 | col-h10-r1--t1--cl95b37463--pv799da6f8-dump | - | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | ap-ageom-kw-col-h9-r0-p2--t1--cl9f71e63d--pvef55eb84-dump-3630179 | col-h9-r0-p2--t1--cl9f71e63d--pvef55eb84-dump | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1017346 | col_h9_r0_p1__t1 | 3_3_place_gp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-725643 | col_h9_r0_p1__t1 | 3_3_place_gp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 18.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 18.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1016412 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 3_4_place_resized | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-100263 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 6_report | 18.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-3561162 | col_h9_r0_p6__t1 | sdc_lint | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-3567366 | col_h9_r0_p6__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-3572127 | col_h9_r0_p6__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8d617470-2811692 | col_h9_r0_p6__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-3571371 | col_h9_r0_p6__t1 | selrange | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | abstract_exact | 19.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 6_report | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | phscan-3597250 | phscan | col_h10_r1__t1__cl95b37463__pv74ebbc00-place-civil-redfish-852959-1796762769.placed_raw | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 6_report | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 17.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_1_grt | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1665901 | col_h9_r0_p6__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1712873 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 15.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_2_route | 15.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1734207_ff_6982 | so_1734207_ff_6982 | stage1 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1734207_tt_6982 | so_1734207_tt_6982 | stage1 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_1_grt | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_2_route | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 15.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | abstract_exact | 19.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | abstract_exact | 16.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 19.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-2694584 | col_h9_r0_p3__t1 | 5_1_grt | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 5_1_grt | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | abstract_exact | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 19.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3207026 | col_h9_r0_p4__t1 | 1_2_yosys | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3501555-12342 | 3501555 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3523817-9479 | 3523817 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3545101-4881 | 3545101 | defswap | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 18.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | abstract_exact | 18.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 23.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 15.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | abstract_exact | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 15.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 20.1 | drt_violations best 201 last 201 rows 22 | before-window best 68638, window best 201 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 20.5 | drt_violations best 196 last 196 rows 29 | before-window best 247, window best 196 | PROGRESS: drt_violations improved 20.6 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 20.1 | drt_violations best 207 last 319 rows 26 | before-window best 69087, window best 207 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 21.0 | drt_violations best 197 last 296 rows 26 | before-window best 67275, window best 197 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 18.8 | last meaningful line 7.7 h ago (1475/2482 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 12.7 | drt_violations best 229 last 302 rows 18 | before-window best 68381, window best 229 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 13.1 | drt_violations best 217 last 287 rows 18 | before-window best 69778, window best 217 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 15.9 | drt_violations best 204 last 314 rows 26 | before-window best 69228, window best 204 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 7.4 | overflow best 0.2993 last 0.3371 rows 180 | before-window best 0.3109, window best 0.2993 | PROGRESS: overflow improved 3.7 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 18.6 | last meaningful line 11.0 h ago (328/1338 lines) | PROGRESS: computing (1.01 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 20.8 | last meaningful line 3.0 h ago (14715/14715 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 6.6 | overflow best 0.2992 last 0.4172 rows 1233 | before-window best 0.3141, window best 0.2992 | PROGRESS: overflow improved 4.7 % in window |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 17.4 | drt_violations best 245 last 245 rows 11 | before-window best 67545, window best 245 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_2_route | 15.6 | drt_violations best 64152 last 64152 rows 1 | before-window best 64152, window best 64152 | PROGRESS: drt_violations: active iteration at 33434 < best completed total 64152 (in-itera |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 21.1 | drt_violations best 110868 last 110868 rows 1 | before-window best 110868, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 14.1 | last meaningful line 2.3 h ago (154/154 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 14.1 | last meaningful line 0.5 h ago (165/165 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 14.1 | last meaningful line 0.5 h ago (163/163 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 14.2 | last meaningful line 0.1 h ago (185/185 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 21.0 | drt_violations best 67920 last 67920 rows 1 | before-window best 67920, window best 67920 | PROGRESS: drt_violations: active iteration at 11911 < best completed total 67920 (in-itera |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 21.0 | drt_violations best 7021 last 7021 rows 2 | before-window best 67718, window best 7021 | PROGRESS: drt_violations improved 89.6 % in window |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 21.0 | drt_violations best 7081 last 7081 rows 2 | before-window best 70560, window best 7081 | PROGRESS: drt_violations improved 90.0 % in window |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 20.5 | drt_violations best 90242 last 90242 rows 1 | before-window best 90242, window best 90242 | PROGRESS: drt_violations: active iteration at 14603 < best completed total 90242 (in-itera |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_3_place_gp | 1.6 | overflow best 0.3475 last 0.4514 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hub_Wo-3425656 | kv3_hub_Wo | 1_synth | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-947270 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.4 | overflow best 0.3076 last 0.3921 rows 32 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (202/202 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69.landing-spacing-1728554 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_b_v1__pv0e7b1dcc-1765894 | sle_st_b_v1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (420/420 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc1__cl68f9248e__cle683a076-192535 | slw_hc1 | 5_2_route | 3.2 | drt_violations best 73915 last 73915 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1644322-13508 | 1644322 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1803134-7503 | 1803134 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1842591-11939 | 1842591 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-fbe803c6 | s2eco-cbx_q10 | sqh_s2 | 3.0 | last meaningful line 2.8 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-28710-20697 | 28710 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_3_place_gp | 4.9 | overflow best 0.2995 last 0.4854 rows 258 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t29-2337481 | ot_s81sl_leaf__t29 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9034 last 0.9171 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2191220-4186 | 2191220 | lec | 1.1 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 6.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2345603-15036 | 2345603 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3041524-11806 | 3041524 | lec | 2.1 | LEC last write 0.1 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3043991-22136 | 3043991 | lec | 2.1 | LEC last write 0.1 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3552661-8587 | 3552661 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898205-13478 | 3898205 | lec | 1.8 | LEC last write 1.7 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898250-23840 | 3898250 | lec | 1.8 | LEC last write 1.7 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898258-5246 | 3898258 | lec | 1.8 | LEC last write 1.7 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3898277-19754 | 3898277 | lec | 1.8 | LEC last write 1.7 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-710980-17218 | 710980 | lec | 1.5 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3629625 | s2eco-dp_sle_fe_v2 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 11.5 | last meaningful line 7.8 h ago (335/335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2550690 | ot_s81sl_leaf__t61 | 5_1_grt | 6.3 | last meaningful line 1.3 h ago (201/201 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-1703026-0-seed.drc | ot-rb-1703026-0-seed.drc | seed.drc | 1.0 | last meaningful line 0.8 h ago (127/127 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-2228966-0-iter0 | ot-rb-2228966-0-iter0 | iter0 | 3.6 | last meaningful line 2.0 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-3052845-0-iter0 | ot-rb-3052845-0-iter0 | iter0 | 2.7 | last meaningful line 1.3 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3207703-32705 | 3207703 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3246962-21251 | 3246962 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | pinland-21d4fbb38e4e3cbe | pinland-21d4fbb38e4e3cbe | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ppr-otc-2730711-16995-3160632 | ppr-otc-2730711-16995 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-2401546 | cbn_q11 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_1_floorplan | 2.5 | last meaningful line 1.8 h ago (1434/1434 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1470880 | ot_s81sl_leaf__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.3 h ago (1110/1110 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-823869 | ot_s81sl_leaf__t21 | 3_3_place_gp | 0.8 | overflow best 0.6355 last 0.6355 rows 23 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1528188 | ot_s81sl_leaf__t36 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (252/252 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-819803 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.0 | overflow best 0.7143 last 0.7152 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-781286 | ot_s81sl_leaf__t67 | 3_3_place_gp | 1.0 | overflow best 0.6384 last 0.6384 rows 20 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1467/1467 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_1_grt | 18.6 | last meaningful line 0.1 h ago (190/190 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | klegacy-dsdv_eng_rr_h0_rfpr-3042919 | dsdv_eng_rr_h0_rfpr | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (804/810 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-2028240-20483 | 2028240 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3116622-5258 | 3116622 | lec | 1.9 | LEC last write 0.0 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805035-14127 | 3805035 | build_s81_srx0_m0_hc | 3.1 | last meaningful line 1.8 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-3805041-21312 | 3805041 | build_s81_srx0_m0_hc | 3.1 | last meaningful line 1.8 h ago (526/526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | pdaudit2-ot_s81sl_leaf__t36.23a684.fp_-2357813 | pdaudit2-ot_s81sl_leaf__t36.23a684.fp_ | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (252/252 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 12.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81-eng-e-source-2454992 | s81-eng-e-source | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81svc-gunit-pg-write-1208 | s81svc-gunit-pg-write | bridge_write | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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

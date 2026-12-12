# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 76, 'NO-DATA': 41, 'KEEP': 41, 'PROGRESS': 3, 'PAUSED': 70}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 21.2 | last meaningful line 20.2 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (HEAD-CTL decides; never |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 15.3 | overflow best 0.2183 last 0.4309 rows 1549 | before-window best 0.2183, window best 0.3648 | NO-PROGRESS: overflow best 0.3648 vs 0.2183 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 19.7 | last meaningful line 19.5 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 18.4 | last meaningful line 18.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 18.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc10 | acl-1785686 | acl | s2close.queue | 1.6 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 5_2_route | 30.5 | last meaningful line 0.0 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-3321936 | ot_s81sl_leaf__t22 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-337501 | ot_s81sl_leaf__t52 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (309/310 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3321524-13832 | 3321524 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3858822-13729 | 3858822 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4105286-20151 | 4105286 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbf_q00__cl1b5a6458-1989994 | s2eco-dp_cbf_q00 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 13.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-3533003 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3392696 | s2eco-dp_ot_s81sl_leaf__t47 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-2197758 | s2eco-dp_ot_s81sl_leaf__t62 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-1390938 | s2eco-dp_ot_s81sl_leaf__t71 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-2094829 | s2eco-dp_slw_st_a_v2 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1760453_pg_56123 | so_1760453_pg_56123 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | so_3449920_ff_38161 | so_3449920_ff_38161 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3449920_tt_38161 | so_3449920_tt_38161 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3686231_ff_95176 | so_3686231_ff_95176 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3686231_tt_95176 | so_3686231_tt_95176 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-2547485 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8709 last 0.8709 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 5_1_grt | 12.3 | last meaningful line 0.1 h ago (1472/1478 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-706939 | ot_s81sl_leaf__t65 | 5_2_route | 2.9 | last meaningful line 0.5 h ago (316/317 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1129184-22674 | 1129184 | session | 2.4 | last meaningful line 0.1 h ago (424/424 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-1571306-7648 | 1571306 | session | 1.9 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1709939-18067 | 1709939 | session | 1.8 | last meaningful line 0.1 h ago (387/387 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1886111-6528 | 1886111 | session | 1.6 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-2309120-23889 | 2309120 | session | 1.1 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2643515-16853 | 2643515 | session | 0.8 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3359876-32695 | 3359876 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3360736-3612 | 3360736 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3519123-12557 | 3519123 | verify_pins | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_tile-3242014 | s2eco-dp_hd_tile | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2363947 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2165918 | s2eco-dp_kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2871194 | s2eco-dp_kv3_pc_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3373821_ff_56360 | so_3373821_ff_56360 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 31.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-3493128 | cbn_q00 | postcts_gate_FF | 2.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | nostalgic_nightingale | nostalgic_nightingale | drt | 0.3 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1695316-8958 | 1695316 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2169541-11346 | 2169541 | ctree_TT | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2237230-23447 | 2237230 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2268223-5374 | 2268223 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v1__clbe630b9c-133536 | s2eco-dp_sle_stm_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_l1__cla2a78701-1600251 | s2eco-dp_slw_su_l1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_tt_ctlm-296571 | s2eco-dp_tt_ctlm | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_1440845_ff_9786 | so_1440845_ff_9786 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_1440845_tt_9786 | so_1440845_tt_9786 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_1460427_ff_93877 | so_1460427_ff_93877 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_1460427_tt_93877 | so_1460427_tt_93877 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_1907989_ff_87906 | so_1907989_ff_87906 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_1907989_tt_87906 | so_1907989_tt_87906 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_1987562_ff_98909 | so_1987562_ff_98909 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_1987562_tt_98909 | so_1987562_tt_98909 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | strange_heisenberg | strange_heisenberg | drt | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | suspicious_haibt | suspicious_haibt | drt | 0.3 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | zealous_cannon | zealous_cannon | drt | 0.2 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-3613345 | cbf_q00_s2 | 3_3_place_gp | 0.4 | overflow best 0.1533 last 0.1545 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-3631367 | kv3_pc_v1 | 6_report | 3.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-681563 | kv3_pc_v1 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 5_2_route | 19.2 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 5_1_grt | 19.3 | last meaningful line 0.5 h ago (355/1370 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3585021 | ot_s81sl_leaf__t33 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (303/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3638226 | sle_ctl | 3_4_place_resized | 3.9 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 17.5 | last meaningful line 3.7 h ago (1451/2460 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-4065486-25064 | 4065486 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4066268-11704 | 4066268 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_QC-CLOCK-GAPS2_band_r18_19_e7_merge | tiles_QC-CLOCK-GAPS2_band_r18_19_e7_merge | merge | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 3.3 | last meaningful line 0.2 h ago (382/383 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3404317 | sle_hc2 | abstract_exact | 4.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 7.0 | overflow best 0.2969 last 0.5424 rows 436 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | fervent_robinson | fervent_robinson | apply5 | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2103146-15450 | 2103146 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2773833-15992 | 2773833 | session | 0.6 | last meaningful line 0.1 h ago (333/333 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3540258-9881 | 3540258 | session | 0.5 | repair_Violations best 135 last 306 rows 82 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-211018 | s2eco-dp_slw_su_c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | silly_payne | silly_payne | apply5 | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | sliver5_apply | sliver5_apply | apply5 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1211942_pg_35408 | so_1211942_pg_35408 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_1348232_ff_79664 | so_1348232_ff_79664 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1348232_tt_79664 | so_1348232_tt_79664 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1702623_short_724409414f | so_1702623_short_724409414f | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3604369_ff_5388 | so_3604369_ff_5388 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3604369_tt_5388 | so_3604369_tt_5388 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3915047 | ot_s81sl_leaf__t29 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-3896087 | ot_s81sl_leaf__t46 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1089/1089 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3911054-20273 | 3911054 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-616252-15880 | 616252 | - | 10.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl2456157b-1159096 | s2eco-dp_ot_s81sl_leaf__t24 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3054157 | s2eco-dp_slw_su_c | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 1.0 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t0_6 | tiles_chainSb_tiles_t0_6 | drt | 0.0 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_11 | tiles_chainSb_tiles_t1_11 | drt | 0.1 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_12 | tiles_chainSb_tiles_t1_12 | drt | 0.2 | last meaningful line 0.0 h ago (958/958 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_5 | tiles_chainSb_tiles_t1_5 | drt | 0.0 | last meaningful line 0.0 h ago (671/671 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_6 | tiles_chainSb_tiles_t1_6 | drt | 0.0 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t1_7 | tiles_chainSb_tiles_t1_7 | drt | 0.1 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_1 | tiles_chainSb_tiles_t2_1 | drt | 0.1 | last meaningful line 0.0 h ago (755/755 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_15 | tiles_chainSb_tiles_t2_15 | drt | 0.2 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_18 | tiles_chainSb_tiles_t2_18 | drt | 0.1 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t2_7 | tiles_chainSb_tiles_t2_7 | drt | 0.2 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t3_10 | tiles_chainSb_tiles_t3_10 | drt | 0.2 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t3_15 | tiles_chainSb_tiles_t3_15 | drt | 0.0 | last meaningful line 0.0 h ago (510/510 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t3_7 | tiles_chainSb_tiles_t3_7 | drt | 0.1 | last meaningful line 0.0 h ago (599/599 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t4_26 | tiles_chainSb_tiles_t4_26 | drt | 0.0 | last meaningful line 0.0 h ago (667/667 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t4_7 | tiles_chainSb_tiles_t4_7 | drt | 0.1 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_e7fq_t6_9 | tiles_e7fq_t6_9 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-703900 | ot_s81sl_leaf__t8 | 4_1_cts | 5.7 | last meaningful line 0.1 h ago (12373/12373 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | otc-3287874-28156 | 3287874 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2812491 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-4019453 | col_h9_r0_p3__t1 | synth_odb_v | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1093216 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-1472316 | s2eco-dp_col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1646505 | col_h10_r2__t1 | 5_2_route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-930906 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3851987-7903 | 3851987 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2730735_short_c76f51e7b5 | so_2730735_short_c76f51e7b5 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3906254_short_d637d4c0ff | so_3906254_short_d637d4c0ff | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2326391 | s2eco-dp_col_h9_r0_p1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2171751 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2246976 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1662038 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc13 | cm_armA_merge | cm_armA_merge | route | 12.0 | last meaningful line 2.0 h ago (85/86 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3645586 | kv3_pc_v1 | 5_2_route | 3.9 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 3_3_place_gp | 6.6 | overflow best 0.2243 last 0.2245 rows 831 | before-window best 0.6243, window best 0.2243 | PROGRESS: overflow improved 64.1 % in window |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 22.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 30.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 43.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t53__clb66fa5cb-253889 | s2eco-dp_ot_s81sl_leaf__t53 | - | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-3910744 | s2eco-dp_ot_s81sl_leaf__t54 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-296330 | s2eco-dp_ot_s81sl_leaf__t65 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 6.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 29.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 30.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | generate_abstract | 19.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 12.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 23.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-457347 | s2eco-dp_kv3_io_cor_v1 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 25.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 19.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 87.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 87.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 44.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 45.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 25.7 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 28.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h10_r2__t1__cl8b686b3e-2147840 | col_h10_r2__t1 | 5_2_route | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 19.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1020716 | col_h9_r1__t1 | 5_2_route | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 5_1_grt | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 21.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2646233-4247 | 2646233 | run | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3192285-26830 | 3192285 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3370805-27483 | 3370805 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3410306-10221 | 3410306 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3511598-1123 | 3511598 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3796619-27335 | 3796619 | run | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 29.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 29.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 43.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-3367423 | s2eco-dp_ot_s81sl_leaf__t10 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-3921362 | s2eco-dp_ot_s81sl_leaf__t37 | s2close.queue | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t39-3156543 | s2eco-dp_ot_s81sl_leaf__t39 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 64.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 9.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 11.6 |  | PAUSED: Docker reports the container paused |  |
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

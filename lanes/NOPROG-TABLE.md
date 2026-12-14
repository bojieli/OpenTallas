# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 45, 'NO-DATA': 32, 'KEEP': 11, 'PROGRESS': 36}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 28.4 | last meaningful line 20.2 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | WOULD-CANCEL (report mode) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 52.5 | overflow best 0.2268 last 0.4896 rows 5003 | before-window best 0.2268, window best 0.3881 | NO-PROGRESS: overflow best 0.3881 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 18.9 | repair_TNS best 912078 last 912078 rows 6 | before-window best 920980, window best 912078 | NO-PROGRESS: repair_TNS best 912078 vs 920980 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 44.8 | overflow best 0.2186 last 0.427 rows 3350 | before-window best 0.2186, window best 0.3664 | NO-PROGRESS: overflow best 0.3664 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 89.4 | last meaningful line 77.2 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.2 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1051053 | dsdv_slice_c1x_C__t9 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:55049 -> 10:7479 | GRT-LABEL: DESIGN-FAIL: overflow 7479 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 4_1_cts | 12.6 | last meaningful line 0.3 h ago (7046/7046 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-722829 | kv3_hub_Wo | 5_2_route | 1.5 | last meaningful line 0.5 h ago (416/416 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_1_grt | 12.6 | last meaningful line 1.3 h ago (364/1383 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-411024 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (9372/9372 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2248875-27448 | 2248875 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-702746-23435 | 702746 | route | 1.5 | last meaningful line 0.3 h ago (307/307 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-706313-23004 | 706313 | route | 1.5 | last meaningful line 0.2 h ago (307/307 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-707861-10556 | 707861 | route | 1.5 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-744682-28829 | 744682 | place | 1.5 | last meaningful line 1.3 h ago (680/680 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-838383-32574 | 838383 | place | 1.4 | last meaningful line 1.0 h ago (557/557 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-856096-24252 | 856096 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (47/47 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-4177246 | s2eco-dp_hd_lep0N | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4038727 | s2eco-dp_kv3_pc_v1 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3489256 | s2eco-dp_kv3_pc_v1 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-1324665 | s2eco-dp_ot_s81sl_leaf__t26 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-3811815 | s2eco-dp_ot_s81sl_leaf__t62 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3946115_pg_27458 | so_3946115_pg_27458 | pg_check | 1.1 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-1243550 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1289066_ff_91750 | so_1289066_ff_91750 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1289066_tt_91750 | so_1289066_tt_91750 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 8.8 | drt_violations best 112414 last 112414 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | abstract_exact | 18.6 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1094839-14359 | 1094839 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1115558-10520 | 1115558 | scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1143580-27252 | 1143580 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 5.6 | last meaningful line 5.5 h ago (10/10 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (14/14 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-761501-29376 | 761501 | abstract_exact | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_sys_c-1084703 | s2eco-dp_kv3_sys_c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | stage1 | 15.3 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-8306 | kv3_pv_v3 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | abstract_exact | 23.2 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t36-1268508 | ot_s81sl_leaf__t36 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (245/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvlane_trim_pv_v6e | kvlane_trim_pv_v6e | trim | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1350027-0-digest | ot-rb-1350027-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-20069-14619 | 20069 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-798948-20120 | 798948 | session | 5.3 | last meaningful line 0.0 h ago (1448/1448 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-527937 | s2eco-dp_kv3_pc_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6e-3420939 | s2eco-dp_kv3_pv_v6e | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8-2915916 | s2eco-dp_kv3_pv_v8 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 3.6 | last meaningful line 3.5 h ago (5/5 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 6.3 | drt_violations best 106523 last 106523 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | s2close.queue | 17.3 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.3 | last meaningful line 2.0 h ago (303/1310 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-2918420 | s2eco-dp_ot_s81sl_leaf__t32 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 13.6 |  | NO-DATA: no log found |  |
| epyc8 | so_262725_ff_18906 | so_262725_ff_18906 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_262725_tt_18906 | so_262725_tt_18906 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.1 | overflow best 0.6444 last 0.6444 rows 34 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1347222 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2068402-3588 | 2068402 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-384404-20012 | 384404 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-936948-23470 | 936948 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 7.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-4020581 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 9.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-2304205 | s2eco-dp_ot_s81sl_leaf__t69 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-3149772 | s2eco-eng__t1 | route | 1.8 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_1318216_short_4c996bbc24 | so_1318216_short_4c996bbc24 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-188981 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.5 | overflow best 0.1988 last 0.1988 rows 43 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2901286 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 4.3 | last meaningful line 2.8 h ago (1290/2301 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | abstract_exact | 6.9 | last meaningful line 5.7 h ago (9/9 lines) | YOUNG: evidence 6.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 5.9 | last meaningful line 4.2 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | abstract_exact | 7.0 | last meaningful line 5.7 h ago (9/9 lines) | YOUNG: evidence 7.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 3.6 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | abstract_exact | 18.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-798123-3746 | 798123 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 12.6 | drt_violations best 89049 last 89049 rows 1 | before-window best 89049, window best 89049 | PROGRESS: drt_violations: active iteration at 53365 < best completed total 89049 (in-itera |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 17.3 | drt_violations best 54 last 54 rows 34 | before-window best 86833, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.5 | last meaningful line 8.3 h ago (99/99 lines) | PROGRESS: computing (0.99 cores), quiet 8.26 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 10.7 | grt_hold_TNS best 1.76699e+06 last 1.76699e+06 rows 25 | before-window best 3.22516e+06, window best 1.76699e+06 | PROGRESS: grt_hold_TNS improved 45.2 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 10.7 | drt_violations best 112790 last 112790 rows 1 | before-window best 112790, window best 112790 | PROGRESS: drt_violations: active iteration at 58098 < best completed total 112790 (in-iter |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 6.7 | drt_violations best 115972 last 115972 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 21.4 | last meaningful line 0.0 h ago (7664/7664 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 21.4 | grt_hold_TNS best 757036 last 757036 rows 40 | before-window best 919743, window best 757036 | PROGRESS: grt_hold_TNS improved 17.7 % in window |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 15.1 | drt_violations best 39 last 39 rows 51 | before-window best 77211, window best 39 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 9.6 | drt_violations best 117916 last 117916 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 15.1 | drt_violations best 14115 last 14115 rows 2 | before-window best 99868, window best 14115 | PROGRESS: drt_violations improved 85.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 15.9 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 24899 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 15.9 | drt_violations best 125889 last 125889 rows 1 | before-window best 125889, window best 125889 | PROGRESS: drt_violations: active iteration at 73722 < best completed total 125889 (in-iter |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 15.7 | drt_violations best 12148 last 12148 rows 2 | before-window best 97396, window best 12148 | PROGRESS: drt_violations improved 87.5 % in window |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 8.6 | last meaningful line 0.0 h ago (1201/1201 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 13.1 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best 84057 | PROGRESS: drt_violations: active iteration at 39415 < best completed total 84057 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 13.1 | drt_violations best 86773 last 86773 rows 1 | before-window best 86773, window best 86773 | PROGRESS: drt_violations: active iteration at 20883 < best completed total 86773 (in-itera |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 11.0 | overflow best 0.217 last 0.3907 rows 690 | before-window best 0.2979, window best 0.217 | PROGRESS: overflow improved 27.2 % in window |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 8.0 | last meaningful line 0.1 h ago (377/377 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 10.6 | last meaningful line 10.5 h ago (147/147 lines) | PROGRESS: computing (0.99 cores), quiet 10.5 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 9.9 | last meaningful line 9.8 h ago (175/175 lines) | PROGRESS: computing (0.98 cores), quiet 9.75 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-902751-25997 | 902751 | route | 8.5 | last meaningful line 0.4 h ago (357/357 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-907127-16704 | 907127 | route | 8.5 | last meaningful line 0.2 h ago (488/488 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 38.2 | last meaningful line 6.6 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.63 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 38.5 | last meaningful line 5.5 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 38.2 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 38.7 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

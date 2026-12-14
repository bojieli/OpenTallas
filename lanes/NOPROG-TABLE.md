# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 32, 'KEEP': 13, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 28.9 | last meaningful line 20.5 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | WOULD-CANCEL (report mode) |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 45.3 | overflow best 0.2186 last 0.4442 rows 3386 | before-window best 0.2186, window best 0.3664 | NO-PROGRESS: overflow best 0.3664 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 89.9 | last meaningful line 20.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_1_grt | 13.1 | grt rounds 2 overflow 5:23578 -> 10:2730 | GRT-LABEL: DESIGN-FAIL: overflow 2730 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 4_1_cts | 13.1 | last meaningful line 0.8 h ago (7046/7046 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-722829 | kv3_hub_Wo | 5_2_route | 2.0 | last meaningful line 0.3 h ago (419/420 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-411024 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2342/2342 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | kvlane_pv6_place | kvlane_pv6_place | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2695166-1715 | 2695166 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2963568-30728 | 2963568 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-707861-10556 | 707861 | route | 2.0 | last meaningful line 0.2 h ago (295/295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-744682-28829 | 744682 | place | 2.0 | last meaningful line 1.8 h ago (680/680 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-838383-32574 | 838383 | place | 1.9 | last meaningful line 1.5 h ago (557/557 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-856096-24252 | 856096 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (47/47 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-4177246 | s2eco-dp_hd_lep0N | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4038727 | s2eco-dp_kv3_pc_v1 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3489256 | s2eco-dp_kv3_pc_v1 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-1324665 | s2eco-dp_ot_s81sl_leaf__t26 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2469541_ff_78837 | so_2469541_ff_78837 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2469541_tt_78837 | so_2469541_tt_78837 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3946115_pg_27458 | so_3946115_pg_27458 | pg_check | 1.6 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-1243550 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | so_1289066_pg_91750 | so_1289066_pg_91750 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1419877 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.2991 last 0.2991 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1437314 | kv3_pv_v2ne | 2_1_floorplan | 0.1 | repair_Viol best 130 last 130 rows 39 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | stage1 | 19.1 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvtrim_scan_pv_v2 | kvpvtrim_scan_pv_v2 | scan | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1367391-17251 | 1367391 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1373280-6618 | 1373280 | ff | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 4.1 | last meaningful line 4.0 h ago (14/14 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_ctl-1143454 | s2eco-dp_hd_ctl | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-1288718 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.1978 last 0.1978 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-753816 | kv3_hg_v1p2 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | stage1 | 15.8 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | abstract_exact | 23.7 | last meaningful line 1.9 h ago (9/9 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t36-1268508 | ot_s81sl_leaf__t36 | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (319/1336 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | kvlane_scan_pv_v6e | kvlane_scan_pv_v6e | scan | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | kvpvtrim_scan_pv_v2n | kvpvtrim_scan_pv_v2n | scan | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1204996-29862 | 1204996 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-798948-20120 | 798948 | session | 5.8 | last meaningful line 0.0 h ago (1512/1512 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-527937 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6e-3420939 | s2eco-dp_kv3_pv_v6e | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8-2915916 | s2eco-dp_kv3_pv_v8 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 4.1 | last meaningful line 4.0 h ago (5/5 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | so_1400262_short_cf10c5dd6f | so_1400262_short_cf10c5dd6f | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_444876_ff_95248 | so_444876_ff_95248 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_444876_tt_95248 | so_444876_tt_95248 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 0.4 | last meaningful line 0.3 h ago (71/71 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 6.8 | drt_violations best 106523 last 106523 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 6_report | 15.6 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | abstract_exact | 17.8 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.8 | last meaningful line 2.5 h ago (303/1312 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-2918420 | s2eco-dp_ot_s81sl_leaf__t32 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | so_1489908_ff_73972 | so_1489908_ff_73972 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (238/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1489908_tt_73972 | so_1489908_tt_73972 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (238/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1490612_ff_20100 | so_1490612_ff_20100 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1490612_tt_20100 | so_1490612_tt_20100 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1715910_short_2031a973db | so_1715910_short_2031a973db | s2close.queue | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2008670_ff_3259 | so_2008670_ff_3259 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2008670_tt_3259 | so_2008670_tt_3259 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2016002_ff_9006 | so_2016002_ff_9006 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2016002_tt_9006 | so_2016002_tt_9006 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_262725_ff_18906 | so_262725_ff_18906 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (14/14 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_262725_tt_18906 | so_262725_tt_18906 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (14/14 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-3194506 | dsdv_slice_iq_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (326/1337 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.6 | repair_Remaining best 229347 last 229347 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1347222 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvpvtrim_scan_pv_v6n | kvpvtrim_scan_pv_v6n | scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (203/203 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2759344-31970 | 2759344 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-936948-23470 | 936948 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 8.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-4020581 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068240 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-3149772 | s2eco-eng__t1 | route | 2.3 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | so_3244741_ff_28879 | so_3244741_ff_28879 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3244741_tt_28879 | so_3244741_tt_28879 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-188981 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | abstract_exact | 7.4 | last meaningful line 6.2 h ago (9/9 lines) | YOUNG: evidence 7.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 6.4 | last meaningful line 4.7 h ago (9/9 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | abstract_exact | 7.5 | last meaningful line 6.2 h ago (9/9 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 4.1 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1327152 | col_h10_r2__t1 | 5_2_route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | abstract_exact | 19.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-798123-3746 | 798123 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1629965_short_b4a2cb20ef | so_1629965_short_b4a2cb20ef | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 13.1 | drt_violations best 89049 last 89049 rows 1 | before-window best 89049, window best 89049 | PROGRESS: drt_violations: active iteration at 47480 < best completed total 89049 (in-itera |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 17.8 | drt_violations best 54 last 54 rows 41 | before-window best 86833, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.0 | last meaningful line 8.8 h ago (99/99 lines) | PROGRESS: computing (0.99 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 11.2 | grt_hold_TNS best 1.69504e+06 last 1.69504e+06 rows 27 | before-window best 3.09712e+06, window best 1.69504e+06 | PROGRESS: grt_hold_TNS improved 45.3 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 9.3 | drt_violations best 112414 last 112414 rows 1 | before-window best 112414, window best 112414 | PROGRESS: drt_violations: active iteration at 27388 < best completed total 112414 (in-iter |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 11.2 | drt_violations best 112790 last 112790 rows 1 | before-window best 112790, window best 112790 | PROGRESS: drt_violations: active iteration at 35623 < best completed total 112790 (in-iter |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 7.2 | last meaningful line 0.0 h ago (509/509 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 21.9 | grt_hold_TNS best 302037 last 302037 rows 56 | before-window best 432533, window best 302037 | PROGRESS: grt_hold_TNS improved 30.2 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 21.9 | grt_hold_TNS best 746470 last 746470 rows 41 | before-window best 907357, window best 746470 | PROGRESS: grt_hold_TNS improved 17.7 % in window |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 10.1 | drt_violations best 117916 last 117916 rows 1 | before-window best 117916, window best 117916 | PROGRESS: drt_violations: active iteration at 106398 < best completed total 117916 (in-ite |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 15.6 | drt_violations best 95 last 95 rows 5 | before-window best 99868, window best 95 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 16.4 | drt_violations best 14413 last 14413 rows 2 | before-window best 99868, window best 14413 | PROGRESS: drt_violations improved 85.6 % in window |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 16.4 | drt_violations best 125889 last 125889 rows 1 | before-window best 125889, window best 125889 | PROGRESS: drt_violations: active iteration at 58165 < best completed total 125889 (in-iter |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 16.2 | drt_violations best 19 last 33 rows 18 | before-window best 97396, window best 19 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 9.1 | last meaningful line 0.0 h ago (1239/1239 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 19.4 | grt_hold_TNS best 901709 last 901709 rows 24 | before-window best 1.0186e+06, window best 901709 | PROGRESS: grt_hold_TNS improved 11.5 % in window |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 13.6 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best 84057 | PROGRESS: drt_violations: active iteration at 31530 < best completed total 84057 (in-itera |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 11.5 | overflow best 0.217 last 0.4261 rows 728 | before-window best 0.2979, window best 0.217 | PROGRESS: overflow improved 27.2 % in window |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 8.5 | last meaningful line 0.2 h ago (379/379 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 11.1 | last meaningful line 11.0 h ago (147/147 lines) | PROGRESS: computing (0.94 cores), quiet 11 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 10.4 | last meaningful line 10.3 h ago (175/175 lines) | PROGRESS: computing (0.93 cores), quiet 10.25 h < 12 h: silence is not a stall while the C |  |
| epyc9 | otc-902751-25997 | 902751 | route | 9.0 | last meaningful line 0.4 h ago (359/359 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-907127-16704 | 907127 | route | 9.0 | last meaningful line 0.2 h ago (490/490 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 38.7 | last meaningful line 7.1 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.12 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 39.0 | last meaningful line 6.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 38.7 | last meaningful line 7.2 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 39.2 | last meaningful line 4.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

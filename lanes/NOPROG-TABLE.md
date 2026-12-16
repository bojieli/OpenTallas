# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 6, 'YOUNG': 33, 'NO-DATA': 28, 'KEEP': 19, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 42.5 | overflow best 0.217 last 0.4759 rows 6933 | before-window best 0.217, window best 0.3705 | NO-PROGRESS: overflow best 0.3705 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 42.6 | overflow best 0.2268 last 0.4163 rows 5357 | before-window best 0.2268, window best 0.3814 | NO-PROGRESS: overflow best 0.3814 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 17.6 | last meaningful line 17.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.6 | overflow best 0.2951 last 0.5091 rows 1031 | before-window best 0.2951, window best 0.3608 | NO-PROGRESS: overflow best 0.3608 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 18.2 | last meaningful line 15.8 h ago (100/100 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-SVC-HI-RELAUNCH dec |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 8.0 | grt rounds 2 overflow 5:108557 -> 10:90834 | GRT-LABEL: DESIGN-FAIL: overflow 90834 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:42260 -> 10:1362 | GRT-LABEL: DESIGN-FAIL: overflow 1362 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hub_Wi-4057553 | kv3_hub_Wi | 5_1_grt | 4.9 | grt rounds 1 overflow 5:47718 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kv3_pv_v3ne-1998506 | kv3_pv_v3ne | 5_1_grt | 4.0 | grt rounds 2 overflow 5:54625 -> 10:4261 | GRT-LABEL: DESIGN-FAIL: overflow 4261 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-807140 | ot_s81sl_leaf__t7 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:6385 -> 10:2369 | GRT-LABEL: DESIGN-FAIL: overflow 2369 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:61673 -> 10:55498 | GRT-LABEL: DESIGN-FAIL: overflow 55498 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 6_report | 9.6 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 5_2_route | 6.9 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 14.8 | last meaningful line 2.0 h ago (1516/2525 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 15.5 | last meaningful line 5.5 h ago (352/1361 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 6.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2545625 | ot_s81sl_leaf__t7 | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (320/1333 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2953903-31421 | 2953903 | landing | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2999896-25211 | 2999896 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-1263444 | s2eco-dp_kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1631376 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_3_place_gp | 8.6 | overflow best 0.0978 last 0.0986 rows 97 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 4_1_cts | 0.8 | last meaningful line 0.5 h ago (111/111 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-1097614 | kv3_pv_v3 | 5_1_grt | 4.4 | last meaningful line 1.3 h ago (292/1305 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_2_route | 7.7 | drt_violations best 114400 last 114400 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2470664 | kv3_pv_v6 | 3_3_place_gp | 1.3 | overflow best 0.099 last 0.099 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | 5_2_route | 3.9 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-2229138 | kv3_pv_v7 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (295/296 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 12.1 | last meaningful line 1.8 h ago (361/1370 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 12.4 | last meaningful line 4.0 h ago (1335/2352 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 12.9 | last meaningful line 4.5 h ago (1327/2344 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-195338-8608 | 195338 | merged_0 | 0.4 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v1-3262841 | s2eco-dp_kv3_pv_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 5_1_grt | 7.1 | last meaningful line 1.0 h ago (317/323 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2187165 | slw_st_a_v2 | 5_2_route | 6.0 | drt_violations best 228 last 228 rows 11 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 6.8 | last meaningful line 4.8 h ago (1449/2456 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | otc-1291937-31188 | 1291937 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_glue-214418 | s2eco-dp_glue | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 12.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-988009 | s2eco-dp_kv3_pv_v5e | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-3718080 | s2eco-dp_ot_s81sl_leaf__t36 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-1051336 | s2eco-dp_slw_st_a_v2 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-948872 | s2eco-dp_slw_su_c | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_l1__cla2a78701-2905409 | s2eco-dp_slw_su_l1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_1442905_ff_89147 | so_1442905_ff_89147 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_1442905_tt_89147 | so_1442905_tt_89147 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_1488332_short_7279ab882f | so_1488332_short_7279ab882f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 5_1_grt | 16.7 | last meaningful line 0.2 h ago (281/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | ot-rb-1456537-0-digest | ot-rb-1456537-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1822733-29108 | 1822733 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2891211 | s2eco-dp_kv3_pc | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2159952 | s2eco-dp_kv3_pc_v1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2401714 | s2eco-dp_kv3_pc_v1 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-3599580 | s2eco-dp_kv3_pv_v6e | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3074295 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3635687 | s2eco-dp_ot_s81sl_leaf__t56 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2342738 | s2eco-dp_ot_s81sl_leaf__t6 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_ctl__cla4f6f12f-4038140 | s2eco-dp_sle_ctl | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-3293316 | s2eco-dp_sle_fw_v3 | route | 1.8 | last meaningful line 0.1 h ago (430/430 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_1095216_ff_47726 | so_1095216_ff_47726 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2790/2790 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_1095216_tt_47726 | so_1095216_tt_47726 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2790/2790 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_1095277_ff_18799 | so_1095277_ff_18799 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2102/2102 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3550524_short_ad97eed3fe | so_3550524_short_ad97eed3fe | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 10.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 10.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 16.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | otc-3003864-27108 | 3003864 | merged.clip | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3020714-4745 | 3020714 | parent | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 10.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 11.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 13.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 12.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 13.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 14.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 16.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 16.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 5_2_route | 7.1 | drt_violations best 0 last 0 rows 20 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 17.2 | drt_violations best 21 last 21 rows 60 | before-window best 116331, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 16.4 | drt_violations best 142 last 142 rows 4 | before-window best 117127, window best 142 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 15.3 | last meaningful line 0.3 h ago (178/178 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 15.2 | last meaningful line 0.1 h ago (177/177 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 17.8 | last meaningful line 0.3 h ago (1791/1791 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.7 | last meaningful line 0.1 h ago (1119/1119 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

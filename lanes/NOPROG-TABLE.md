# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 29, 'NO-DATA': 19, 'KEEP': 15, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 47.0 | overflow best 0.217 last 0.4345 rows 7698 | before-window best 0.217, window best 0.3705 | NO-PROGRESS: overflow best 0.3705 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 47.1 | overflow best 0.2268 last 0.4036 rows 6056 | before-window best 0.2268, window best 0.3814 | NO-PROGRESS: overflow best 0.3814 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 22.1 | last meaningful line 20.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 17.1 | overflow best 0.2951 last 0.4287 rows 1634 | before-window best 0.2951, window best 0.3584 | NO-PROGRESS: overflow best 0.3584 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 12.5 | grt rounds 2 overflow 5:108557 -> 10:90834 | GRT-LABEL: DESIGN-FAIL: overflow 90834 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.6 | grt rounds 4 overflow 5:42260 -> 10:1362 -> 15:666 -> 20:662 | GRT-LABEL: DESIGN-FAIL: overflow 1362 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 5_1_grt | 11.6 | grt rounds 1 overflow 5:9345 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 12.3 | grt rounds 1 overflow 5:62624 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | stage1 | 20.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 5_2_route | 11.4 | drt_violations best 12 last 12 rows 32 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | otc-3498513-26123 | 3498513 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2955305 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.7 | overflow best 0.2949 last 0.5217 rows 163 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | otc-3100854-2098 | 3100854 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-3111093-13670 | 3111093 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | so_3530183_ff_80741 | so_3530183_ff_80741 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3530183_tt_80741 | so_3530183_tt_80741 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1631376 | dsdv_slice_c1x_C__t4 | 5_1_grt | 4.5 | last meaningful line 2.0 h ago (291/1306 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_4_place_resized | 13.1 | last meaningful line 2.0 h ago (655/655 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1434101 | kv3_hub_Wi | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 4_1_cts | 5.3 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | abstract_exact | 12.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | 5_2_route | 8.4 | drt_violations best 57 last 57 rows 29 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-2229138 | kv3_pv_v7 | 6_1_fill | 8.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-640950-21313 | 640950 | abstract_exact | 0.6 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_1312662_short_0191423414 | so_1312662_short_0191423414 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_446423_ff_5750 | so_446423_ff_5750 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_446423_tt_5750 | so_446423_tt_5750 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1291937-31188 | 1291937 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | so_60512_ff_71725 | so_60512_ff_71725 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_60512_tt_71725 | so_60512_tt_71725 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_60707_ff_42249 | so_60707_ff_42249 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1855/1855 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_60707_tt_42249 | so_60707_tt_42249 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1855/1855 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 5_1_grt | 21.2 | last meaningful line 3.8 h ago (408/1423 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-1672025-15352 | 1672025 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1939196-20868 | 1939196 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-3599580 | s2eco-dp_kv3_pv_v6e | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3074295 | s2eco-dp_ot_s81sl_leaf__t3 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-742824 | s2eco-dp_ot_s81sl_leaf__t6 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_ctl__cla4f6f12f-4038140 | s2eco-dp_sle_ctl | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1785176 | s2eco-dp_sle_fw_v3 | route | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-374532 | s2eco-dp_slw_stm_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1179492_ff_9347 | so_1179492_ff_9347 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1179492_tt_9347 | so_1179492_tt_9347 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1454259_ff_77609 | so_1454259_ff_77609 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2242/2242 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_1454259_tt_77609 | so_1454259_tt_77609 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2242/2242 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_357064_pg_19450 | so_357064_pg_19450 | pg_check | 1.2 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_988812_pg_94535 | so_988812_pg_94535 | pg_check | 0.8 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 14.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 15.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | otc-3077684-23113 | 3077684 | def | 0.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 14.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 17.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 17.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 17.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 18.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 21.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 19.3 | last meaningful line 6.5 h ago (1516/2535 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 22.3 | last meaningful line 0.1 h ago (2272/2272 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 16.6 | last meaningful line 6.3 h ago (361/1378 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 11.3 | last meaningful line 9.3 h ago (1449/2459 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | s2close.queue | 17.4 | last meaningful line 1.4 h ago (94/94 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

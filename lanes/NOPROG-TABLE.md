# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 20, 'NO-DATA': 22, 'KEEP': 15, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 46.0 | overflow best 0.217 last 0.4254 rows 7535 | before-window best 0.217, window best 0.3705 | NO-PROGRESS: overflow best 0.3705 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 46.1 | overflow best 0.2268 last 0.5079 rows 5905 | before-window best 0.2268, window best 0.3814 | NO-PROGRESS: overflow best 0.3814 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 21.1 | last meaningful line 20.2 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 16.1 | overflow best 0.2951 last 0.4783 rows 1470 | before-window best 0.2951, window best 0.3584 | NO-PROGRESS: overflow best 0.3584 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:108557 -> 10:90834 | GRT-LABEL: DESIGN-FAIL: overflow 90834 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.6 | grt rounds 4 overflow 5:42260 -> 10:1362 -> 15:666 -> 20:662 | GRT-LABEL: DESIGN-FAIL: overflow 1362 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 5_1_grt | 10.6 | grt rounds 3 overflow 5:14164 -> 10:3863 -> 15:2497 | GRT-LABEL: DESIGN-FAIL: overflow 3863 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 11.3 | grt rounds 3 overflow 5:61673 -> 10:55498 -> 15:46625 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | stage1 | 19.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 5_2_route | 10.4 | drt_violations best 1026 last 1026 rows 12 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | ot-rb-872783-0-digest | ot-rb-872783-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-1214673-8213 | 1214673 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-2009118 | s2eco-dp_kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1631376 | dsdv_slice_c1x_C__t4 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (291/1301 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_4_place_resized | 12.1 | last meaningful line 1.0 h ago (655/655 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1434101 | kv3_hub_Wi | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 4_1_cts | 4.3 | last meaningful line 0.6 h ago (118/118 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | generate_abstract | 11.2 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | 5_2_route | 7.4 | drt_violations best 827 last 827 rows 5 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-2229138 | kv3_pv_v7 | 5_2_route | 7.3 | drt_violations best 16647 last 16647 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 15.6 | last meaningful line 5.3 h ago (361/1376 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v1-3262841 | s2eco-dp_kv3_pv_v1 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3932197_short_4ba838fc1e | so_3932197_short_4ba838fc1e | generate_abstract | 0.2 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1291937-31188 | 1291937 | s2close.queue | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-800152 | s2eco-dp_ot_s81sl_leaf__t36 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 5_1_grt | 20.2 | last meaningful line 2.8 h ago (408/1421 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-3599580 | s2eco-dp_kv3_pv_v6e | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3074295 | s2eco-dp_ot_s81sl_leaf__t3 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-742824 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_ctl__cla4f6f12f-4038140 | s2eco-dp_sle_ctl | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-374532 | s2eco-dp_slw_stm_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2457572 | s2wide_2457572 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1884535_short_83da8c7d6e | so_1884535_short_83da8c7d6e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2091803_tt_20938 | so_2091803_tt_20938 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_2330337_ff_9743 | so_2330337_ff_9743 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2932/2932 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_2330337_tt_9743 | so_2330337_tt_9743 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (2932/2932 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_357064_pg_19450 | so_357064_pg_19450 | pg_check | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_911508_short_48652e4ce1 | so_911508_short_48652e4ce1 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_988812_ff_94535 | so_988812_ff_94535 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | so_988812_tt_94535 | so_988812_tt_94535 | - | 1.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 13.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 14.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 20.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 13.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 16.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 16.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 17.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 20.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 18.3 | last meaningful line 5.5 h ago (1516/2535 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 21.3 | last meaningful line 0.1 h ago (2152/2152 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 10.3 | last meaningful line 8.3 h ago (1449/2459 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | s2close.queue | 16.4 | last meaningful line 0.4 h ago (94/94 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 39, 'NO-DATA': 18, 'KEEP': 16, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 49.0 | overflow best 0.217 last 0.4217 rows 8089 | before-window best 0.217, window best 0.3811 | NO-PROGRESS: overflow best 0.3811 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 49.1 | overflow best 0.2268 last 0.4365 rows 6416 | before-window best 0.2268, window best 0.377 | NO-PROGRESS: overflow best 0.377 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 24.1 | last meaningful line 20.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 19.1 | overflow best 0.2951 last 0.513 rows 1949 | before-window best 0.2951, window best 0.3733 | NO-PROGRESS: overflow best 0.3733 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 14.5 | grt rounds 3 overflow 5:108557 -> 10:90834 -> 15:80224 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 14.3 | grt rounds 2 overflow 5:62624 -> 10:54788 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 22.9 | last meaningful line 2.1 h ago (7/7 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-820552-8928 | 820552 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-714792 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.0 | overflow best 0.6054 last 0.6073 rows 8 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | so_1567307_ff_3870 | so_1567307_ff_3870 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1567307_tt_3870 | so_1567307_tt_3870 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2715793 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 0.3 | last meaningful line 0.2 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 15.1 | last meaningful line 1.3 h ago (97/97 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1596111 | kv3_hub_Wi | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-2639188 | kv3_pv_v1 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-1486558 | kv3_pv_v1e | 3_3_place_gp | 0.6 | overflow best 0.5927 last 0.5927 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3-2088799 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4-2026719 | kv3_pv_v4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7062 last 0.7096 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4n-2024534 | kv3_pv_v4n | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2376528 | kv3_pv_v6 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2723439 | kv3_pv_v6 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | generate_abstract | 10.4 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-3836335-0-digest | ot-rb-3836335-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-2684294-2771 | 2684294 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3036676-19396 | 3036676 | stats_before | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-1714658 | s2eco-dp_hd_lep0N_w | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2557694_short_13848b5290 | so_2557694_short_13848b5290 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3127549_ff_21984 | so_3127549_ff_21984 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3127549_tt_21984 | so_3127549_tt_21984 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | sqh2_rescan_3174580 | sqh2_rescan_3174580 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | sqh2_rescan_3174613 | sqh2_rescan_3174613 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2602167-17450 | 2602167 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1864/1864 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1286188 | s2eco-dp_kv3_pv_v6ne | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1006275 | s2eco-dp_ot_s81sl_leaf__t36 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-518013-0-digest | ot-rb-518013-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-518483-1-seed.drc | ot-rb-518483-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1672025-15352 | 1672025 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (35/35 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-1788419-13207 | 1788419 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2303/2303 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1788421-10025 | 1788421 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2303/2303 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1937503 | s2eco-dp_kv3_pc | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1271650 | s2eco-dp_sle_fw_v3 | route | 0.2 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-1550840 | s2eco-dp_slw_stm_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_ff_72359 | so_2609116_ff_72359 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_tt_72359 | so_2609116_tt_72359 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_517205_ff_638 | so_517205_ff_638 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517205_tt_638 | so_517205_tt_638 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517431_ff_79910 | so_517431_ff_79910 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517431_tt_79910 | so_517431_tt_79910 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517579_ff_73237 | so_517579_ff_73237 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (57/57 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517579_tt_73237 | so_517579_tt_73237 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (57/57 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517731_ff_10951 | so_517731_ff_10951 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_517731_tt_10951 | so_517731_tt_10951 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_518327_ff_61093 | so_518327_ff_61093 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (273/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_518327_tt_61093 | so_518327_tt_61093 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (273/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 16.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 17.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | otc-1469628-7019 | 1469628 | def | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 16.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 5_1_grt | 13.6 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 19.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 19.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 19.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 20.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 23.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 5_2_route | 13.4 | drt_violations best 8 last 8 rows 57 | before-window best 312286, window best 8 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 24.3 | last meaningful line 0.0 h ago (2507/2507 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 4_1_cts | 7.3 | last meaningful line 0.0 h ago (167/167 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | s2close.queue | 19.4 | last meaningful line 3.4 h ago (94/94 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

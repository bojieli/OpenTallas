# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 28, 'NO-DATA': 17, 'KEEP': 15, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 48.0 | overflow best 0.217 last 0.4558 rows 7884 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 48.1 | overflow best 0.2268 last 0.439 rows 6232 | before-window best 0.2268, window best 0.377 | NO-PROGRESS: overflow best 0.377 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 23.1 | last meaningful line 20.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 18.1 | overflow best 0.2951 last 0.4428 rows 1797 | before-window best 0.2951, window best 0.3584 | NO-PROGRESS: overflow best 0.3584 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 13.5 | grt rounds 3 overflow 5:108557 -> 10:90834 -> 15:80224 | GRT-LABEL: DESIGN-FAIL: overflow 90834 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:62624 -> 10:54788 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | stage1 | 21.9 | last meaningful line 2.8 h ago (2/2 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 5_2_route | 12.4 | drt_violations best 9 last 9 rows 53 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 3.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3464609_ff_68165 | so_3464609_ff_68165 | signoff_stage2_20261216_194317 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3464609_tt_68165 | so_3464609_tt_68165 | signoff_stage2_20261216_194317 | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3100854-2098 | 3100854 | deck_pin | 1.6 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3111093-13670 | 3111093 | merged_9 | 1.6 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-4126936 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | acl-3293146 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | awesome_bell | awesome_bell | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1631376 | dsdv_slice_c1x_C__t4 | 5_1_grt | 5.5 | last meaningful line 3.0 h ago (291/1310 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2507940 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.5 | overflow best 0.7093 last 0.7093 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 14.1 | last meaningful line 0.3 h ago (97/97 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1434101 | kv3_hub_Wi | 3_5_place_dp | 3.7 | last meaningful line 0.2 h ago (172/172 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-2376528 | kv3_pv_v6 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7233 last 0.7333 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6-2723439 | kv3_pv_v6 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-2229138 | kv3_pv_v7 | abstract_exact | 9.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3036676-19396 | 3036676 | stats_before | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3933225-29155 | 3933225 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-1714658 | s2eco-dp_hd_lep0N_w | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_3836335_ff_70034 | so_3836335_ff_70034 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3836335_tt_70034 | so_3836335_tt_70034 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1006282-10991 | 1006282 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_60707_pg_42249 | so_60707_pg_42249 | pg_check | 0.5 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1672025-15352 | 1672025 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (35/35 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1937503 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-3599580 | s2eco-dp_kv3_pv_v6e | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1785176 | s2eco-dp_sle_fw_v3 | route | 1.2 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_1179492_short_5ba69cd376 | so_1179492_short_5ba69cd376 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2438599_ff_95931 | so_2438599_ff_95931 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_2438599_tt_95931 | so_2438599_tt_95931 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_ff_72359 | so_2609116_ff_72359 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_tt_72359 | so_2609116_tt_72359 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_3393002_ff_11038 | so_3393002_ff_11038 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (3055/3055 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3393002_tt_11038 | so_3393002_tt_11038 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (3055/3055 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3590611_ff_86063 | so_3590611_ff_86063 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3590611_tt_86063 | so_3590611_tt_86063 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 15.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 16.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 15.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 18.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 18.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 18.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 19.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 22.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 23.3 | last meaningful line 0.2 h ago (2452/2452 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.6 | last meaningful line 8.0 h ago (321/348 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 4_1_cts | 6.3 | last meaningful line 1.0 h ago (125/125 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | 5_2_route | 9.4 | drt_violations best 54 last 54 rows 54 | before-window best 136514, window best 54 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 17.6 | last meaningful line 7.3 h ago (361/1380 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | otc-1291937-31188 | 1291937 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | s2close.queue | 18.4 | last meaningful line 2.4 h ago (94/94 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 5_1_grt | 22.2 | last meaningful line 4.8 h ago (408/1425 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

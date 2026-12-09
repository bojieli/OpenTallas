# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 85, 'NO-DATA': 24, 'KEEP': 45, 'PROGRESS': 11, 'PAUSED': 134}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 10.6 | overflow best 0.2992 last 0.6741 rows 2028 | before-window best 0.2992, window best 0.2993 | NO-PROGRESS: overflow best 0.2993 vs 0.2992 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-PLACE decides; never |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-1957132 | hd_lep0N | 5_1_grt | 2.6 | grt rounds 2 overflow 5:8273 -> 10:2563 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-hd_lep0N-2415344 | hd_lep0N | 5_1_grt | 2.2 | grt rounds 1 overflow 5:18192 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3897296 | ot_s81sl_leaf__t26 | 5_2_route | 4.0 | drt_violations best 34370 last 34370 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2923764 | ot_s81sl_leaf__t53 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-353435 | ot_s81sl_leaf__t8 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 10.8 | last meaningful line 0.1 h ago (1413/1413 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-689966-2187 | 689966 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (51/51 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_391738_short_b4c927be33 | so_391738_short_b4c927be33 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_672912_short_7b871f8d53 | so_672912_short_7b871f8d53 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_794115_pg_41645 | so_794115_pg_41645 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 10.2 | last meaningful line 2.5 h ago (1320/2329 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-4119630-26407 | 4119630 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4126403-23869 | 4126403 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4126404-30104 | 4126404 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t34-3115350 | s2eco-dp_ot_s81sl_leaf__t34 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fw_v3-b84769f5 | s2eco-sle_fw_v3-b84769f5 | sqh_s2 | 0.5 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_4038159_ff_99587 | so_4038159_ff_99587 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_4038159_tt_99587 | so_4038159_tt_99587 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_4094731_ff_92938 | so_4094731_ff_92938 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_4094731_tt_92938 | so_4094731_tt_92938 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_4116446_ff_26875 | so_4116446_ff_26875 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_4116446_tt_26875 | so_4116446_tt_26875 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q00_s2-42375 | cbf_q00_s2 | 3_3_place_gp | 0.4 | overflow best 0.1963 last 0.1963 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.4 | last meaningful line 1.5 h ago (335/1341 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_sc_v1__cl7479a5ec-196037 | sle_sc_v1 | 3_3_place_gp | 0.2 | overflow best 0.335 last 0.335 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-sle_stm_v2__cl55be2264-64817 | sle_stm_v2 | 2_1_floorplan | 0.4 | repair_Viol best 467 last 467 rows 64 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-230582 | slw_sc_v1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-197549 | slw_sc_v1 | 3_3_place_gp | 0.2 | overflow best 0.3377 last 0.3377 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-slw_sc_v3-199092 | slw_sc_v3 | 3_3_place_gp | 0.2 | overflow best 0.3586 last 0.3586 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t2_att-375474 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.1 | repair_Viol best 4034 last 4034 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | otc-253679-19537 | 253679 | grt | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-272200-16120 | 272200 | gate_b.ys | 0.2 | last meaningful line 0.1 h ago (44928/44928 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-327854-1083 | 327854 | gate_b.ys | 0.1 | last meaningful line 0.0 h ago (112435/112435 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-348338-14152 | 348338 | gold.ys | 0.1 | last meaningful line 0.0 h ago (155341/155341 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-348933-13160 | 348933 | gate_b.ys | 0.1 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4098883-31201 | 4098883 | drc | 0.5 | last meaningful line 0.3 h ago (166/166 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4133241-25057 | 4133241 | gate_b.ys | 0.5 | last meaningful line 0.3 h ago (51882/51882 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-433448-815 | 433448 | gold.ys | 0.1 | last meaningful line 0.0 h ago (62341/62341 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-463793-5937 | 463793 | pg | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-5990-7176 | 5990 | gate.ys | 0.4 | last meaningful line 0.3 h ago (57332/57332 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-65105-26455 | 65105 | psm | 0.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-3835082 | s2eco-dp_hd_lep0N_w | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-bk_sel__t2-1984721 | bk_sel__t2 | 5_2_route | 0.6 | last meaningful line 0.1 h ago (331/332 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-2109265 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 3.0 | last meaningful line 0.3 h ago (335/337 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3630393 | sle_ctl | 2_1_floorplan | 0.1 | repair_Viol best 2599 last 2599 rows 168 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 4.6 | overflow best 0.3023 last 0.6176 rows 523 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 0.6 | last meaningful line 0.0 h ago (1300/1300 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3598006 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.1 | repair_Viol best 4034 last 4034 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-2581740-5097 | 2581740 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_spn-1339846 | s2eco-dp_hd_spn | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2748010 | cbx_q10 | 3_3_place_gp | 0.6 | overflow best 0.1257 last 0.1257 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-3428218 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222474 | dsdv_slice_lepw_mus_C__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222650 | dsdv_slice_lepw_mus_C__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2655192 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.6 | overflow best 0.7925 last 0.7948 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2702892 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.6 | overflow best 0.7693 last 0.7693 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v5-3301478 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_2_route | 7.7 | drt_violations best 5956 last 5956 rows 2 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | abstract_exact | 19.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_2_route | 3.3 | last meaningful line 0.5 h ago (312/313 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-125946 | ot_s81sl_leaf__t17 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (305/306 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_sc_v3-3575564 | sle_sc_v3 | 3_3_place_gp | 0.4 | overflow best 0.4136 last 0.4136 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-3593897 | sle_stm_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1294825 | slw_hc3 | 5_2_route | 5.2 | drt_violations best 5 last 5 rows 47 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-3596883 | slw_sc_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3595834 | slw_sc_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9834 last 0.9834 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v1__cle34a73c3-3674378 | slw_stm_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1713706-23609 | 1713706 | route | 1.0 | last meaningful line 0.2 h ago (346/346 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3155293-20253 | 3155293 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1282913_short_5f1a7c4a2a | so_1282913_short_5f1a7c4a2a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3124333_short_9f446be56c | so_3124333_short_9f446be56c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3370744_pg_52155 | so_3370744_pg_52155 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 5_1_grt | 12.2 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_ctl-3299149 | hd_ctl | 5_2_route | 4.4 | drt_violations best 98 last 98 rows 6 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-948043 | hd_lep0N | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-963936 | hd_lep0N | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3598910 | hd_mesh | 5_2_route | 4.2 | drt_violations best 46994 last 46994 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-109776 | ot_s81sl_leaf__t11 | 5_2_route | 3.8 | drt_violations best 31254 last 31254 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-372233 | ot_s81sl_leaf__t37 | 3_3_place_gp | 0.6 | overflow best 0.1994 last 0.1994 rows 92 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-375240 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.6 | overflow best 0.298 last 0.5345 rows 55 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (309/310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 4.0 | drt_violations best 31773 last 31773 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (309/310 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-s81dsdv-probe-ctl9 | s81dsdv-probe-ctl9 | grt | 1.4 | last meaningful line 0.5 h ago (51/52 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 10.7 | last meaningful line 0.5 h ago (151/151 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 13.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3207703-32705 | 3207703 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-714892-7188 | 714892 | part2 | 0.4 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-714895-11611 | 714895 | part2 | 0.4 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_297907_ff_11980 | so_297907_ff_11980 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_297907_tt_11980 | so_297907_tt_11980 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | abstract_exact | 25.0 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_2_route | 22.6 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | kvpc-clk-cl23f6a148 | kvpc-clk-cl23f6a148 | reroute | 0.2 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | kvpc-clk-pc_v3 | kvpc-clk-pc_v3 | reroute | 0.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | kvpc-clk-r877307f5d | kvpc-clk-r877307f5d | reroute | 0.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | kvpc-clk-r882954158 | kvpc-clk-r882954158 | reroute | 0.2 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2311315_ff_25246 | so_2311315_ff_25246 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2311315_tt_25246 | so_2311315_tt_25246 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2563699_ff_15228 | so_2563699_ff_15228 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2563699_tt_15228 | so_2563699_tt_15228 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2659383_ff_42253 | so_2659383_ff_42253 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2659383_tt_42253 | so_2659383_tt_42253 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_3083897_pg_96461 | so_3083897_pg_96461 | abstract_exact | 0.6 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | 5_2_route | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 21.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3969624-10262 | 3969624 | drc | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_67053_short_a2b944e0ac | so_67053_short_a2b944e0ac | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_2_route | 14.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 12.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 6_report | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_2_route | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | abstract_exact | 23.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 16.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 23.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 23.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 6_report | 19.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 22.8 | last meaningful line 11.8 h ago (1475/2484 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 25.0 | last meaningful line 7.3 h ago (14715/14715 lines) | PROGRESS: computing (1.04 cores), quiet 7.25 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 13.4 | drt_violations best 10 last 13 rows 17 | before-window best 55640, window best 10 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 13.4 | last meaningful line 7.2 h ago (375/1442 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 9.6 | last meaningful line 5.8 h ago (1331/2340 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 7.7 | drt_violations best 7586 last 7586 rows 2 | before-window best 53779, window best 7586 | PROGRESS: drt_violations improved 85.9 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 15.2 | last meaningful line 5.0 h ago (13479/13479 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 18.4 | last meaningful line 0.5 h ago (165/165 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 18.4 | last meaningful line 0.5 h ago (181/181 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 18.4 | last meaningful line 0.8 h ago (172/172 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 18.4 | last meaningful line 1.9 h ago (12655/12655 lines) | PROGRESS: log still growing |  |
| epyc10 | ap-render-1fd1b1fed94f-956185 | ap-render-1fd1b1fed94f | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | ap-render-675dbbee077e-983527 | ap-render-675dbbee077e | dump | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-345438 | cbn_q11 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 5_2_route | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_1_grt | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_1_grt | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3244645 | col_h9_r0_p2__t1 | 4_1_cts | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 5_1_grt | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_1_grt | 4.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 5_2_route | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-870500 | col_h9_r0_p6__t1 | 5_2_route | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | 5_2_route | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-891892 | col_h9_r0_p6__t1 | 5_2_route | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 5_2_route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 5_2_route | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | 5_2_route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 5_2_route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_3_place_gp | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 5_1_grt | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3786363-2425 | 3786363 | route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 11.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | acl-504370 | acl | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ap-render-e9ba4e271bee-431815 | ap-render-e9ba4e271bee | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_2_route | 7.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 14.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2935647 | col_h10_r0_p4__t1 | 5_1_grt | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-4074603 | col_h10_r2__t1 | 4_1_cts | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_2_route | 12.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3009383 | col_h9_r0_p4__t1 | 5_1_grt | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3716724 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-2348647 | col_h9_r0_p6__t1 | 5_2_route | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_3_fillcell | 11.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 11.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 11.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hub_Wo-2539476 | kv3_hub_Wo | 3_5_place_dp | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1951534-17930 | 1951534 | route | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2565159-31576 | 2565159 | - | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2813756-23961 | 2813756 | - | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2965589-30528 | 2965589 | 4_1_cts | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3080510-26867 | 3080510 | merged_19 | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-343553-8468 | 343553 | lec | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-400782-4070 | 400782 | lec | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4133100-16716 | 4133100 | gate_b.ys | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-467187-11335 | 467187 | lec | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-467203-28569 | 467203 | lec | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-468403-3577 | 468403 | lec | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-473309-5409 | 473309 | lec | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | s81-serdes-parent-place-3660705 | s81-serdes-parent-place | 3_3_place_gp | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 12.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hroot-3914040 | kv3_hroot | 5_2_route | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 13.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 13.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2555357-603 | 2555357 | - | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2985475-3201 | 2985475 | hit | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2986182-16978 | 2986182 | hit | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-3280881-22177 | 3280881 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-kvt3-drt-1778591 | s81disp-tap-kvt3-drt | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1779429 | s81disp-tap-t23-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t25-drt-1777213 | s81disp-tap-t25-drt | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-1781858 | s81disp-tap-t4-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-1780060 | s81disp-tap-t50-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t53-rip-1781115 | s81disp-tap-t53-rip | - | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t55-drt-1782139 | s81disp-tap-t55-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t70-drt-1782621 | s81disp-tap-t70-drt | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-afc33b7ca638-329160 | ap-render-afc33b7ca638 | dump | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 19.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 15.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_5_place_dp | 8.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1004731 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-1445715 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1080818-7498 | 1080818 | route | 3.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-606978-15239 | 606978 | lec | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-613225-24303 | 613225 | lec | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-614045-17671 | 614045 | lec | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-624789-6809 | 624789 | lec | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-64522b00 | s2eco-slw_hc2 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t51-drt-2810857 | s81disp-tap-t51-drt | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 4_1_cts | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 12.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-149708 | ot_s81sl_leaf__t41 | 3_2_place_iop | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-707602 | ot_s81sl_leaf__t44 | 3_3_place_gp | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1029740-232 | 1029740 | rel | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-782644-26759 | 782644 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-947604-4360 | 947604 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-418699 | s81disp-tap-t10-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | ap-render-dpkit-ot_s81sl_leaf__t1-1717573-2416029 | ap-render-dpkit-ot_s81sl_leaf__t1-1717573 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | bold_goldstine | bold_goldstine | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1534172 | col_h10_r1__t1 | 4_1_cts | 0.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1285858 | col_h10_r2__t1 | 3_3_place_gp | 0.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1499491 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 19.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 19.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_1_floorplan | 6.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | s2close.queue | 24.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 3_3_place_gp | 0.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-1603083 | ot_s81sl_leaf__t21 | 3_3_place_gp | 0.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t33-3842494 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1652642 | ot_s81sl_leaf__t36 | 3_3_place_gp | 0.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-3968293 | ot_s81sl_leaf__t45 | 5_2_route | 1.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_3_place_gp | 4.4 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1688230 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 4.4 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 25.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-2150534-6816 | 2150534 | 4_1_cts | 2.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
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

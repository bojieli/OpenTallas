# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 155, 'NO-DATA': 17, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 1.5 | grt rounds 3 overflow 5:10641 -> 10:5707 -> 15:3363 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 1.9 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3555883 | cbn_q01 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Ei-3123145 | kv3_hub_Ei | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drd_head_24ed_cong_drt | drd_head_24ed_cong_drt | drt | 1.1 | last meaningful line 0.0 h ago (442/442 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2886099-1487 | 2886099 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 3_3_place_gp | 0.3 | overflow best 0.1688 last 0.1688 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2224106 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2086900 | col_h10_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.3407 last 0.3407 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2093436 | col_h10_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.3115 last 0.3115 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2097590 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.4448 last 0.4448 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2129306 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.3658 last 0.419 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (10678/10678 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | tt_setup_repair | 0.3 | repair_Violations best 110 last 110 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Ei-673074 | kv3_hub_Ei | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_3_place_gp | 0.3 | overflow best 0.7782 last 0.7782 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4688/4688 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3766/3766 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-1935296 | tt_ctlm | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dproto-s81-c085_r3-otclk | dproto-s81-c085_r3-otclk | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dr-s81-kit | dr-s81-kit | kit | 0.1 | last meaningful line 0.0 h ago (4997/4997 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | headlep0nr3-grtdump0-2326701 | headlep0nr3-grtdump0 | grtdump0 | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | headlep0nr3-grtdump0-2327550 | headlep0nr3-grtdump0 | grtdump0 | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | tt_setup_measure_grt | 1.9 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-2816278 | coll_ft | 5_2_route | 1.9 | drt_violations best 2713 last 2713 rows 2 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | hat_gate_after_TT | 2.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 5_2_route | 2.1 | drt_violations best 12679 last 12679 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_hg_v1__r889141819-392436 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.5 | overflow best 0.5379 last 0.5379 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-78968 | serdes__t12 | 3_3_place_gp | 0.7 | overflow best 0.4251 last 0.4251 rows 90 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-serdes__t14-18069 | serdes__t14 | 3_3_place_gp | 0.8 | overflow best 0.8856 last 0.8865 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8696/8696 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8336/8336 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (12393/12393 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8320/8320 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-835284-19277 | 835284 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6945/6945 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 2.5 | drt_violations best 101204 last 101204 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1101559 | cbn_q01 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.877 last 0.883 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1593/1617 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 2.1 | repair_TNS best 24890.1 last 24890.1 rows 3 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-1328831 | kv3_hgi_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.0994 last 0.0994 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v4-1337514 | kv3_hgi_v4 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v8-1381541 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 3382 last 3382 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3757978 | kv3_hub_Wo | 3_3_place_gp | 1.2 | overflow best 0.0966 last 0.1 rows 179 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1685529 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.3185 last 0.3185 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2106 last 0.2106 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8510 last 8510 rows 832 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.7712 last 0.772 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3835031 | kv3_pv_v12e | 3_3_place_gp | 1.2 | overflow best 0.0989 last 0.0989 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3n-185417 | kv3_pv_v3n | 3_4_place_resized | 0.9 | repair_Remaining best 246867 last 246867 rows 86 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-3629390 | kv3_pv_v6n | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-1308510 | slw_st_a_v1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (7073/7073 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eco2-base-1334518 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | fdqrr002j_7b32-kit | fdqrr002j_7b32-kit | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1576847-3352 | 1576847 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (1881/1919 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-eng__t1-143293 | eng__t1 | 3_3_place_gp | 0.5 | overflow best 0.2406 last 0.2406 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-eng__t1-655732 | eng__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.894 last 0.9299 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cl2862d491-445604 | kv3_hgi_v2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6692 last 0.6808 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-3517810 | kv3_pc | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8519 last 8519 rows 363 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-3996975 | seqhost__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9216 last 0.9239 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-2595131 | sle_fw_v1 | 3_3_place_gp | 0.9 | overflow best 0.2023 last 0.2023 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1318/2049 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3639/3639 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.9 | last meaningful line 0.1 h ago (441/441 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3999131 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.6 | repair_Viol best 4327 last 4327 rows 1165 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.4 | last meaningful line 1.8 h ago (45/45 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 1.2 | repair_Remaining best 139239 last 139239 rows 184 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.4 | last meaningful line 1.0 h ago (50/50 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.6 | overflow best 0.5172 last 0.5172 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | eco2-base-3700584 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | eco2-base-386402 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | pregrt_ff_hold | 1.2 | repair_Violations best 6102 last 6102 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 2.1 | repair_TNS best 40428.6 last 40428.6 rows 718 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3526655 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 0.3 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-3319463 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3563 last 0.3563 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r81da466fe-3326681 | kv3_hg_v1p3__r81da466fe | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6045 last 0.6045 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7461/7461 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-3305763 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6661 last 0.6661 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-3449334 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7071 last 0.7152 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p5-3120355 | kv3_hg_v1p5 | 3_3_place_gp | 0.5 | overflow best 0.6474 last 0.6474 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p6-2957769 | kv3_hg_v1p6 | 3_3_place_gp | 0.6 | overflow best 0.4884 last 0.4884 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v3-3104413 | kv3_hg_v3 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6095/6095 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 1.2 | last meaningful line 0.8 h ago (1426/1426 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3794444 | kv3_pv_v2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2226352 | kv3_pv_v3 | 3_3_place_gp | 0.9 | overflow best 0.2342 last 0.2342 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5-2000689 | kv3_pv_v5 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2095238 | kv3_pv_v7 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6729/6730 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-native59-1953656 | native59 | 3_3_place_gp | 1.1 | overflow best 0.0988 last 0.0988 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-13181 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8531/8531 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5981/5981 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3506489 | sle_st_a_v2 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4751/4751 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | pregrt_ff_hold | 1.0 | repair_TNS best 2985.77 last 2985.77 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (603/618 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7102/7102 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7374/7374 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-3591444 | slw_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.5217 last 0.5217 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (9726/9726 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9112/9112 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3851710-5813 | 3851710 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3900229-20939 | 3900229 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.0985 last 0.0985 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6327/6327 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-2939859 | ot_s81sl_leaf__t32 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1829362 | serdes__t15 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9571 last 0.9571 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-serdes__t16-1839212 | serdes__t16 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9601 last 0.9601 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-serdes__t1__clb45db5be-1844496 | serdes__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9552 last 0.9552 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-2250090 | sle_fw_v1 | 3_3_place_gp | 0.5 | overflow best 0.4272 last 0.4272 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7619/7619 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (7403/7403 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (8006/8006 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7239/7239 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3726/3726 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-2709049 | slice_station__t24 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t28-2701914 | slice_station__t28 | 3_3_place_gp | 0.3 | overflow best 0.3181 last 0.3245 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (2518/2518 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-2536460 | slw_st_a_v1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | drdfull_full4_kv_c0d7_ck | drdfull_full4_kv_c0d7_ck | combo | 0.0 | last meaningful line 0.0 h ago (2257/2258 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | headc-mgd-lepw | headc-mgd-lepw | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| intel1 | otc-2872369-12472 | 2872369 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | otc-2918761-12980 | 2918761 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | ap-ageom-kw-serdes--t13-dump-3825996 | serdes--t13-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-gunit__t1-3126796 | gunit__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9947 last 0.9947 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v3-3482485 | kv3_hgi_v3 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.7352 last 0.7352 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_3_place_gp | 0.6 | overflow best 0.6367 last 0.6367 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_3_place_gp | 0.6 | overflow best 0.6603 last 0.6603 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8516 last 8516 rows 815 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-1879879 | kv3_pv_v2n | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1173792 | sle_st_b_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t27-1991870 | slice_station__t27 | 3_3_place_gp | 0.3 | overflow best 0.3135 last 0.3135 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-4176268 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.6 | repair_Viol best 4326 last 4326 rows 939 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.2 | overflow best 0.3077 last 0.5037 rows 160 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9219 last 0.9219 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-172824 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.2 | overflow best 0.1926 last 0.1926 rows 49 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3091134 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3058151 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.5 | last meaningful line 0.5 h ago (45/45 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.5 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.2702 last 0.2702 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | otc-3051653-21434 | 3051653 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3304518-7939 | 3304518 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | tt_setup_repair | 0.8 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | pregrt_ff_hold | 1.5 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair | 1.5 | repair_TNS best 0 last 0 rows 234 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_1_grt | 1.9 | grt_overflow best 0 last 344 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 03:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 66, 'NO-DATA': 18, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2002418 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:10290 -> 10:5846 | GRT-LABEL: DESIGN-FAIL: overflow 5846 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-glue-799843 | glue | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-1085121 | kv3_hub_C | 2_1_floorplan | 2.7 | last meaningful line 2.0 h ago (1424/1424 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-436830 | kv3_pc | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (4381/4381 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-994554 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.8 h ago (32/32 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-2193139 | kv3_pv_v1n | 3_3_place_gp | 2.1 | overflow best 0.6166 last 0.6486 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-849140 | kv3_pv_v6ne | 3_1_place_gp_skip_io | 0.2 | overflow best 0.708 last 0.7478 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | postcts_gate_TT | 3.4 | last meaningful line 0.1 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1997783 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.3 | repair_TNS best 867525 last 867525 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3218629 | ot_s81sl_leaf__t12 | 5_1_grt | 4.2 | repair_Remaining best 111765 last 111765 rows 213 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3266706 | ot_s81sl_leaf__t12 | 5_1_grt | 4.1 | repair_Remaining best 111034 last 111034 rows 214 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 4.0 | repair_Remaining best 291758 last 291758 rows 33 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | eco2-base-3761335 | eco2-base | tt_setup_repair_grt | 1.2 | last meaningful line 1.0 h ago (982/982 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | otproto_659349_1795950349 | otproto_659349_1795950349 | repair | 0.4 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otproto_685594_1795950433 | otproto_685594_1795950433 | grt | 0.4 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | p3-t12-H1-3003488 | p3-t12-H1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | p3-t12-H2-3347830 | p3-t12-H2 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | p3-t12-H3-3038788 | p3-t12-H3 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | p3-t12-H4-228496 | p3-t12-H4 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | p3-t12-H5-229057 | p3-t12-H5 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | ot-canary-3276661 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_st_k5-355478 | hd_st_k5 | abstract_exact | 2.5 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-400091 | hd_st_turn | abstract_exact | 2.5 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1547845 | kv3_sys_c | rtl_lint | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t30-1298437 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.1 | overflow best 0.6338 last 0.6338 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t5-1118294 | ot_s81sl_leaf__t5 | 3_3_place_gp | 0.2 | overflow best 0.5091 last 0.5163 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-1308335 | ot_s81sl_leaf__t51 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8425 last 0.856 rows 12 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (15602/15602 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-34976 | slw_fw_v3 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eco2-base-3612894 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | eco2-fin-1540998 | eco2-fin | 5_3_fillcell | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3814449 | hd_lep0N | port_bind | 0.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-123276 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6968/6968 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9014/9014 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-101500 | ot_s81sl_leaf__t25 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (263/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2024098 | ot_s81sl_leaf__t27 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t55-80817 | ot_s81sl_leaf__t55 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-591253 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | eco2-fin-4087553 | eco2-fin | 6_1_fill | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-153565-25739 | 153565 | ot_bind_native_7852915acd5e3cbecdcea99a | 0.0 | last meaningful line -0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2781915-28392 | 2781915 | asbuilt.yosys | 0.6 | last meaningful line 0.2 h ago (242584/242584 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otproto_3383548_1795950496 | otproto_3383548_1795950496 | steps | 0.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otproto_3403812_1795945020 | otproto_3403812_1795945020 | grt | 1.9 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otproto_3593763_1795950781 | otproto_3593763_1795950781 | repair | 0.3 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_478407_1795946595 | otproto_478407_1795946595 | grt | 1.4 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q00__cl1b5a6458-953313 | cbf_q00 | 5_1_grt | 1.1 | grt_overflow best 201 last 201 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | pregrt_ff_hold | 1.1 | repair_Violations best 54117 last 54122 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-glue-946209 | glue | pregrt_ff_hold | 1.1 | repair_TNS best 5801.39 last 5801.39 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-2208758 | kv3_pv_v6ne | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-2248291 | kv3_pv_v6ne | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-2684590 | ot_s81sl_kv_leaf__t3 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1054/1054 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8277/8277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8208/8208 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8159/8159 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2710703 | ot_s81sl_leaf__t12 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5283/5283 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (8487/8487 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | eco2-base-753359 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_A | lecguide-hdm_A | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otproto_2165567_1795950020 | otproto_2165567_1795950020 | repair | 0.5 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otproto_2217586_1795950130 | otproto_2217586_1795950130 | tapbal | 0.5 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otproto_2231129_1795950161 | otproto_2231129_1795950161 | ffh | 0.5 | repair_TNS best 144720 last 144720 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | otproto_2244756_1795950191 | otproto_2244756_1795950191 | ffh | 0.4 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 2.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pv_v4-212850 | kv3_pv_v4 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (6645/6645 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t69-2415488 | ot_s81sl_leaf__t69 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t1-3617362 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 3.2 | last meaningful line 2.0 h ago (669/669 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t2-3760129 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 3.1 | last meaningful line 2.0 h ago (615/615 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t5-4005028 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 3.0 | last meaningful line 1.8 h ago (624/624 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-3831196 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 3.1 | last meaningful line 2.0 h ago (683/683 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | eco2-base-3898745 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3903683 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3905388 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | lecguide-q_4cec | lecguide-q_4cec | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | otproto_857488_1795950061 | otproto_857488_1795950061 | repair | 0.5 | repair_Viol best 49 last 49 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2627607 | kv3_pc_v1 | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (32/32 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t3-3746216 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 2.0 | last meaningful line 1.0 h ago (620/620 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-3181193 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 2.1 | last meaningful line 1.3 h ago (650/650 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | cts-rd-349052 | cts-rd | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-kv3_sys_c-2089149 | kv3_sys_c | 5_1_grt | 2.2 | repair_TNS best 0 last 0 rows 55 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-2087945 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.2 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | eco2-base-3796559 | eco2-base | tt_setup_repair_grt | 1.2 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otproto_694531_1795950470 | otproto_694531_1795950470 | cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-tt_ctlm-1069374 | tt_ctlm | tt_setup_repair_grt | 2.2 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otproto_776847_1795950207 | otproto_776847_1795950207 | cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otproto_777524_1795950208 | otproto_777524_1795950208 | tapbal | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3306469_1795950384 | otproto_3306469_1795950384 | cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3428813_1795950564 | otproto_3428813_1795950564 | cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3431210_1795950567 | otproto_3431210_1795950567 | cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3449462_1795950593 | otproto_3449462_1795950593 | cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otproto_3642968_1795950851 | otproto_3642968_1795950851 | cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otproto_2239160_1795950177 | otproto_2239160_1795950177 | tapbal | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

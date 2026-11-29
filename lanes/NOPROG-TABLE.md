# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 99, 'NO-DATA': 17, 'KEEP': 2, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 4.6 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2258303 | coll_core | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-glue-1562911 | glue | 3_3_place_gp | 0.6 | overflow best 0.4733 last 0.4733 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-glue-2517826 | glue | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5408/5408 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1534106 | hd_lep0N | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (57/69 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2251409 | hd_lep0N_w | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3294/3294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 1.4 | last meaningful line 0.3 h ago (14897/14897 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-809252 | kv3_pv_v2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-827204 | kv3_pv_v2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 3.2 | last meaningful line 1.3 h ago (272/1280 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-860228 | kv3_pv_v6ne | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 6.8 | drt_violations best 181635 last 181635 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6179/6179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.7 | repair_Violations best 3432 last 3445 rows 131 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 7.5 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-1023569 | ot_s81sl_leaf__t27 | 5_1_grt | 0.8 | repair_Remaining best 57800 last 57800 rows 63 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc10 | lecguide-rs_dsdv_gunit_l5f | lecguide-rs_dsdv_gunit_l5f | gold.ys | 0.7 | last meaningful line 0.2 h ago (26309/26309 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | orp-resab-RES-2390401 | orp-resab-RES | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | orp-resab-TRK-2392165 | orp-resab-TRK | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2566607-368 | 2566607 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 1.1 | last meaningful line 0.3 h ago (620/620 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-slw-fe-v1--clfe325744--cl08d14f0d-dump-2328463 | slw-fe-v1--clfe325744--cl08d14f0d-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_Violations best 73657 last 73657 rows 11 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 3_3_place_gp | 1.5 | overflow best 0.0983 last 0.0983 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-hd_lep0N_w-2012527 | hd_lep0N_w | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-1824048 | hd_spn | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-2023917 | hd_spn | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_wshim_tx-2309648 | hd_spn_wshim_tx | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | hat_gate_after_FF | 2.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-2308001 | kv3_pv_v2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-146711 | kv3_sys_c | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1746345 | kv3_sys_c | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-native59-1676631 | native59 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-147280 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 0.7 | repair_TNS best 3629.88 last 3629.88 rows 301 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 1.1 | repair_Violations best 1231 last 1349 rows 88 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.1 | repair_TNS best 448331 last 448331 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.1 | repair_TNS best 473816 last 473816 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2011975 | ot_s81sl_leaf__t17 | 1_2_yosys | 0.1 | last meaningful line 0.1 h ago (300/300 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-4093476 | ot_s81sl_leaf__t27 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8323/8323 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8146/8146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | pregrt_ff_hold | 4.1 | repair_TNS best 704388 last 704388 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3605215 | sle_st_b_v1 | 1_synth | 1.0 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2013460 | sle_su_l1 | 1_synth | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3562470 | sle_su_l1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-3078533 | slw_fw_v3 | 3_3_place_gp | 1.2 | overflow best 0.0992 last 0.0992 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3489433 | slw_st_b_v1 | 2_1_floorplan | 1.0 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 3.1 | last meaningful line 2.3 h ago (700/700 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | eco2-fin-265822 | eco2-fin | 6_report | 0.7 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_ftm-1391439 | coll_ftm | 3_3_place_gp | 0.3 | overflow best 0.2583 last 0.274 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-coll_s-1478996 | coll_s | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (46/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1633004 | hd_lep0N_w | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1709817 | hd_lep0N_w | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1770015 | hd_lep0N_w | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1116595 | kv3_pv | 2_1_floorplan | 0.4 | repair_Viol best 129 last 129 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-1548783 | kv3_pv | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-3338382 | kv3_pv | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 4.3 | last meaningful line 1.0 h ago (272/1278 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-1800193 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.2 | repair_Viol best 2898 last 2898 rows 406 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.3 | repair_Viol best 133 last 133 rows 26 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3612202 | ot_s81sl_leaf__t24 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 4.4 | drt_violations best 56395 last 56395 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-3299163 | ot_s81sl_leaf__t43 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2187047 | ot_s81sl_leaf__t61 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3331467 | sle_fe_v2 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-119759 | sle_fw_v1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v2__cl8f84514c-2206955 | slw_fw_v2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3000590 | slw_sc_v2 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v3-121015 | slw_sc_v3 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2080374-22333 | 2080374 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | ff | 1.9 | last meaningful line 0.2 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3711439 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (46/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (57/68 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 1.8 | last meaningful line 0.3 h ago (10918/10918 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (11102/11102 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3187220 | kv3_pv_v5ne | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3257278 | kv3_pv_v5ne | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (335/335 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.4 | repair_Viol best 445 last 445 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 4.3 | repair_Viol best 65 last 65 rows 6 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 4.3 | repair_Viol best 72 last 72 rows 6 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | tt_setup_repair_grt | 4.6 | last meaningful line 0.0 h ago (1557/1557 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-357426 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3804/3804 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-318720 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 2.1 | last meaningful line 2.0 h ago (336/336 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 5.6 |  | NO-DATA: no log found |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (53/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t27-230054 | ot_s81sl_leaf__t27 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3583/3583 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.9 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 2.9 | last meaningful line 2.0 h ago (626/626 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | otc-1146600-19567 | 1146600 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-2532081-185 | 2532081 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_3_place_gp | 1.9 | last meaningful line 0.2 h ago (470/470 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 1.7 | last meaningful line 0.3 h ago (669/669 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 1.6 | last meaningful line 0.3 h ago (615/615 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 1.1 | last meaningful line 0.0 h ago (453/453 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 1.3 | last meaningful line 0.2 h ago (624/624 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | tt_setup_repair_grt | 2.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-kv3_sys_c-3604554 | kv3_sys_c | 3_3_place_gp | 1.0 | overflow best 0 last 0 rows 6 | PROGRESS: overflow reached 0 |  |

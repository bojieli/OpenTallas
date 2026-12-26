# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-25 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 77, 'NO-DATA': 50, 'KEEP': 8, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | kvleaf-lt | kvleaf-lt | net | 17.7 | last meaningful line 17.5 h ago (509/509 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KVLEAF decides; never a |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t6-987487 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.7 | repair_Viol best 59592 last 59592 rows 45 | before-window best 59592, window best 59592 | NO-PROGRESS: repair_Viol best 59592 vs 59592 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CLOSURE-SVC-LO decides; |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-2938985 | dsdv_eng_rr_e_hw16 | 5_1_grt | 0.0 | grt rounds 2 overflow 5:25705 -> 10:26571 | GRT-LABEL: DESIGN-FAIL: overflow 26571 at round 10 > 1000 |  |
| epyc10 | dhq_gap_v1_b_728259 | dhq_gap_v1_b_728259 | make | 0.3 | last meaningful line 0.0 h ago (2168/2168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-517764 | kv3_sys_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3651034 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | iqlk-dgrt-dgrt_kv2 | iqlk-dgrt-dgrt_kv2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | iqlk-gdens | iqlk-gdens | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | kvleaf-sib-epyc10 | kvleaf-sib-epyc10 | t3 | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1191692-16664 | 1191692 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1226605-6664 | 1226605 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1343223-23290 | 1343223 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1373424-17082 | 1373424 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1668665-15511 | 1668665 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1672103-17148 | 1672103 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1672625-21679 | 1672625 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1673262-18453 | 1673262 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1676408-19559 | 1676408 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1677304-13829 | 1677304 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1684866-32242 | 1684866 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-620571-3909 | 620571 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | qcrb-ff-1674383 | qcrb-ff | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | qcrb-gl-2948374 | qcrb-gl | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | s81capc5r_lecrc_good | s81capc5r_lecrc_good | lec | 0.6 | LEC last write 0.6 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc10 | so_3190863_pg_77976 | so_3190863_pg_77976 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tp-ot_s81sl_kv_leaf__t4 | tp-ot_s81sl_kv_leaf__t4 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | tp-ot_s81sl_leaf__t24__cl2456157b | tp-ot_s81sl_leaf__t24 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | box-2745000 | box | run | 0.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | box-2748029 | box | run | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-3556458 | glue | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-glue-3944011 | glue | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2179894 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8126 last 0.8126 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-2427157 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 0.9 | repair_Violations best 1222 last 1222 rows 15 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 96.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1304879-0-check | ot-rb-1304879-0-check | check | 0.5 | last meaningful line 0.1 h ago (11171/11171 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1013954-24940 | 1013954 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1016358-28984 | 1016358 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1275680-28798 | 1275680 | gate_b.ys | 0.5 | last meaningful line 0.3 h ago (37205/37205 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2605023-16011 | 2605023 | gate.ys | 0.2 | last meaningful line 0.2 h ago (24852/24852 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2825492-32331 | 2825492 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2845920-15197 | 2845920 | gold.ys | 0.1 | last meaningful line 0.1 h ago (20285/20285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2850358-5424 | 2850358 | gold.ys | 0.8 | last meaningful line 0.5 h ago (31394/31394 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2855320-8930 | 2855320 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2866896-12798 | 2866896 | gold.ys | 0.1 | last meaningful line 0.1 h ago (29124/29124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2973725-27136 | 2973725 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3673767-15474 | 3673767 | gold_b.ys | 0.7 | last meaningful line 0.3 h ago (36127/36127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3677759-25249 | 3677759 | gold_b.ys | 0.7 | last meaningful line 0.3 h ago (42073/42073 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3936663-29623 | 3936663 | gate_b.ys | 0.7 | last meaningful line 0.5 h ago (37218/37218 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-4089629-8254 | 4089629 | gate_b.ys | 0.6 | last meaningful line 0.5 h ago (45481/45481 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t15-3314484 | s2eco-dp_ot_s81sl_leaf__t15 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | svcloA_grtp_t4 | svcloA_grtp_t4 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | box-2437315 | box | run | 0.2 | last meaningful line 0.0 h ago (1443/1443 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | box-2440984 | box | run | 0.2 | last meaningful line 0.0 h ago (1440/1440 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | box-2501178 | box | run | 0.2 | last meaningful line 0.0 h ago (697/697 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | box-2504257 | box | run | 0.2 | last meaningful line 0.0 h ago (674/674 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hgi_WN_0__1-904928 | kv3_bb_hgi_WN_0__1 | tt_setup_measure | 0.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_pc_WN_0__1-1023553 | kv3_bb_pc_WN_0__1 | 5_1_grt | 0.7 | repair_Remaining best 93619 last 93619 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-651861 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kqc-l0_t1-957530-lec | l0_t1 | lec | 0.7 | LEC last write -0.0 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc14 | kqc-l0_t2-2222813 | l0_t2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l1_t2-2225750 | l1_t2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l1_t2-2225750-lec | l1_t2 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc14 | kqc-l2_t2-2221286 | l2_t2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kqc-l2_t2-2221286-lec | l2_t2 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 96.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-720420-0-check | ot-rb-720420-0-check | check | 0.9 | last meaningful line 0.1 h ago (332396/332396 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1140835-27054 | 1140835 | gold_b.ys | 0.7 | last meaningful line 0.5 h ago (40633/40633 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1145729-15897 | 1145729 | gold_b.ys | 0.7 | last meaningful line 0.5 h ago (40469/40469 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1678146-25654 | 1678146 | lec | 0.5 | LEC last write 0.5 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc14 | otc-1679472-25314 | 1679472 | lec | 0.5 | LEC last write 0.5 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc14 | otc-2192281-17896 | 2192281 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-2251387-14883 | 2251387 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2492107-18760 | 2492107 | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2530837-356 | 2530837 | w2_tt | 0.2 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2530838-31472 | 2530838 | w2_tt | 0.2 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2628937-5669 | 2628937 | build_s81_srx7_m0_hc_xs_bc_a4951_mpr2 | 0.2 | last meaningful line 0.0 h ago (756/756 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3037151-29443 | 3037151 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3078991-32746 | 3078991 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3089001-15027 | 3089001 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-662058-32028 | 662058 | gate_b.ys | 0.9 | last meaningful line 0.8 h ago (41295/41295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-678074-4747 | 678074 | gate_b.ys | 0.9 | last meaningful line 0.8 h ago (41295/41295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-729150-6406 | 729150 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-732232-31926 | 732232 | macros_only_0 | 0.9 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-813038-2439 | 813038 | macros_only_23 | 0.8 | last meaningful line -0.0 h ago (767/767 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | qcrbcoll-kt7 | qcrbcoll-kt7 | 3_3_place_gp | 0.5 | overflow best 0.4675 last 0.4675 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | so_2844145_pg_9875 | so_2844145_pg_9875 | pg_check | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-3857387 | cbf_q00_s2 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (386/1397 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3850817 | cbf_q01_s2 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (2041/2041 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-3844146 | cbn_q00 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1994/1994 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-454717 | hd_lep0N | 5_2_route | 0.5 | last meaningful line 0.1 h ago (376/377 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | kvleaf-sib-epyc7 | kvleaf-sib-epyc7 | t1 | 0.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-2122971 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 9.0 | repair_TNS best 79433.3 last 79433.3 rows 1798 | YOUNG: current repair table younger than 2 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-3692474 | dsdv_slice_c1x_C__t7 | pregrt_ff_hold | 0.9 | repair_TNS best 228464 last 228464 rows 723 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-3893012 | dsdv_slice_c1x_C__t9 | pregrt_ff_hold | 0.8 | repair_TNS best 528870 last 528870 rows 283 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t15-4104447 | ot_s81sl_leaf__t15 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (358/358 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1752826-30019 | 1752826 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1755276-969 | 1755276 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1758113-31017 | 1758113 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1759542-8144 | 1759542 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2288410-19269 | 2288410 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2289779-27515 | 2289779 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2296191-14029 | 2296191 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2303810-3765 | 2303810 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3740676_short_66feaea5ef | so_3740676_short_66feaea5ef | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-925825 | sle_ctl | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | klegacy-ot_s81sl_cap_rt_rfdc2-2019932 | ot_s81sl_cap_rt_rfdc2 | 5_1_grt | 0.3 | repair_TNS best 6.411 last 6.411 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | klegacy-ot_s81sl_cap_tr_r1t-2221269 | ot_s81sl_cap_tr_r1t | 5_2_route | 0.2 | drt_violations best 6582 last 6582 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | kvcore-qkd_kvs_pcc__293.76x267.84_-2185418 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 3_3_place_gp | 0.2 | overflow best 0.6595 last 0.6595 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | kvcore-qkd_kvs_pcc__293.76x267.84_-2185418-lec | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-2186293 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 3_3_place_gp | 0.2 | overflow best 0.6513 last 0.6513 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-2186293-lec | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc9 | otc-2680382-21453 | 2680382 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | qcrb-gl-2025152 | qcrb-gl | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | s81capc5r_lecrc_red | s81capc5r_lecrc_red | lec | 0.3 | LEC last write 0.3 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc9 | svcloc-pairtest | svcloc-pairtest | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9906 last 0.9906 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel3 | iqlk-dgrt-dgrt_iq | iqlk-dgrt-dgrt_iq | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | kvleaf-lock | kvleaf-lock | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 96.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2341110-29935 | 2341110 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| intel3 | otc-2392442-15231 | 2392442 | parent | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2555548-11742 | 2555548 | gate.ys | 0.2 | last meaningful line 0.1 h ago (31584/31584 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2589361-31023 | 2589361 | gold.ys | 0.1 | last meaningful line 0.0 h ago (137641/137641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2660800-778 | 2660800 | gold.ys | 0.1 | last meaningful line 0.0 h ago (137641/137641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2836531-22460 | 2836531 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2836540-2759 | 2836540 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2895746-4879 | 2895746 | landchk | 0.0 |  | NO-DATA: empty log |  |
| intel3 | prd-s2eco-dp_ot_s81sl_leaf__t27-1344190 | s2eco-dp_ot_s81sl_leaf__t27 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_ot_s81sl_leaf__t74-1337550 | s2eco-dp_ot_s81sl_leaf__t74 | route | 0.6 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | rb-t6-local | rb-t6-local | bench | 0.5 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | xs4rtl_embpd_c | xs4rtl_embpd_c | 3_3_place_gp | 0.2 | overflow best 0.305 last 0.3914 rows 75 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-1937510-13550 | 1937510 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1937519-14452 | 1937519 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2201059-21089 | 2201059 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2830211-24889 | 2830211 | col_h9_r0_p6__t1__pv8d617470 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2830361-27733 | 2830361 | col_h9_r0_p6__t1__pv8d617470 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2830400-5049 | 2830400 | col_h9_r0_p6__t1__pv8d617470 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2830442-1500 | 2830442 | col_h9_r0_p6__t1__pv8d617470 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-2159548 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_bb_hgi_EN_0__1-2844530 | kv3_bb_hgi_EN_0__1 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | otc-2821948-14776 | 2821948 | 3_5_place_dp | 0.8 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | kqc-l0_t1-957530 | l0_t1 | 4_1_cts | 0.8 | repair_TNS best 0 last 0 rows 81 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-3557065 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 8.4 | last meaningful line 0.0 h ago (37088/37089 lines) | PROGRESS: log still growing |  |

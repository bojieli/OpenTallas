# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-26 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 60, 'NO-DATA': 22, 'KEEP': 7, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-304870 | dsdv_eng_rr_e_hw16 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:25705 -> 10:26571 | GRT-LABEL: DESIGN-FAIL: overflow 26571 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2322995 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7994 last 0.8088 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kit-3353333 | kit | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (12172/12172 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | kqc-l4_t2-2035022 | l4_t2 | 5_2_route | 0.5 | drt_violations best 83 last 83 rows 4 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | kqc-l7_t2-1994553 | l7_t2 | 6_report | 0.5 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvcore-qkd_kvs_pcc__293.76x267.84_-1563732 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 6_report | 0.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-1566193 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 6_report | 0.8 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2987603-9622 | 2987603 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3025239-20766 | 3025239 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t27-3960938 | s2eco-dp_ot_s81sl_leaf__t27 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | viewgap-par.list-2919344 | viewgap-par.list | db244bd7f5fb | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-2241783 | dsdv_slice_c3x_C__t1 | 1_2_yosys | 1.1 | last meaningful line 0.1 h ago (476/476 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-glue-1879146 | glue | 5_1_grt | 6.6 | last meaningful line 0.3 h ago (1090/1126 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-871868 | kv3_sys_c | 3_2_place_iop | 3.7 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-4091658 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 2.3 | last meaningful line 1.0 h ago (352/352 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-4091658-lec | ot_s81sl_kv_leaf__t4 | lec | 2.1 | LEC last write 0.0 h ago | YOUNG: evidence 2.1 h < 6 h |  |
| epyc13 | dpkit-phy_bridge__2-2820601 | phy_bridge__2 | hat_gate_after_TT | 3.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__6-722329 | phy_bridge__6 | kit_views | 1.9 |  | NO-DATA: empty log |  |
| epyc13 | drcfix_recip | drcfix_recip | short | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 109.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-12011-1826 | 12011 | deck | 0.2 | last meaningful line 0.1 h ago (694/694 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1474804-21773 | 1474804 | merged.clip | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-1503662-15188 | 1503662 | macros_only.clip | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-1503759-17278 | 1503759 | merged.clip | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-15825-26552 | 15825 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2047135-25646 | 2047135 | merged.clip | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2059691-26197 | 2059691 | gold_b.ys | 1.2 | last meaningful line 0.8 h ago (56867/56867 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-235702-17672 | 235702 | drc | 2.2 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-334916-27147 | 334916 | x | 0.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3587619-25144 | 3587619 | gold.ys | 0.5 | last meaningful line 0.1 h ago (36551/36551 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-360371-16146 | 360371 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3715332-16325 | 3715332 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3725387-6876 | 3725387 | deck | 0.4 | last meaningful line 0.0 h ago (2065/2065 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3735-25177 | 3735 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3943534-26586 | 3943534 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-4020718-17876 | 4020718 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-403419-15569 | 403419 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc13 | otc-4174139-32580 | 4174139 | route_binding.5982278210e8f386.router | 0.2 | last meaningful line 0.2 h ago (1597/1597 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t60-522833 | s2eco-dp_ot_s81sl_leaf__t60 | route | 1.7 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prr-pgcl2 | prr-pgcl2 | run | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | viewgap-par.list-270580 | viewgap-par.list | 2181cf1b5bc1 | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 109.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1578167-20403 | 1578167 | deck | 1.1 | last meaningful line 1.0 h ago (670/670 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1788362-6267 | 1788362 | deck | 0.9 | last meaningful line 0.7 h ago (670/670 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2265600-12783 | 2265600 | gold.ys | 0.5 | last meaningful line 0.3 h ago (75440/75440 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2456258-6457 | 2456258 | deck | 0.4 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2526208-3847 | 2526208 | deck | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2738197-11085 | 2738197 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2939590-14421 | 2939590 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2957458-4635 | 2957458 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2965013-13907 | 2965013 | core | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-438409-14275 | 438409 | deck | 1.8 | last meaningful line 0.0 h ago (2002/2002 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-86786-7321 | 86786 | deck | 1.9 | last meaningful line 0.1 h ago (2065/2065 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | viewgap-par.list-2861730 | viewgap-par.list | par.list | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-3933107 | cbf_q00_s2 | 3_4_place_resized | 0.5 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-297786-4934 | 297786 | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-305214-31286 | 305214 | extract | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-66695-3846 | 66695 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | viewgap-par.list-240717 | viewgap-par.list | 726b1a0dd863 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | elated_babbage | elated_babbage | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1627426-0-check | ot-rb-1627426-0-check | check | 0.8 | last meaningful line 0.1 h ago (176690/176690 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2471993-5614 | 2471993 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-925825 | sle_ctl | postcts_gate_FF | 13.6 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 11.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1470372-2-check | ot-rb-1470372-2-check | check | 0.1 | last meaningful line 0.0 h ago (673559/673559 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1500367-30313 | 1500367 | merged_0 | 1.6 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2409574-5552 | 2409574 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3859979-25682 | 3859979 | prep291 | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3989669-2487 | 3989669 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | viewgap-par.list-3812668 | viewgap-par.list | nk2 | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | kvcore-qkd_ectlk_q1__243.648x172.8_-3916628 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (170/178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1548422-1566 | 1548422 | gate_b.ys | 1.5 | last meaningful line 1.5 h ago (68958/68958 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-1555491-5381 | 1555491 | gate.ys | 1.5 | last meaningful line 1.5 h ago (28896/28896 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-1832880-27106 | 1832880 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3928543-13675 | 3928543 | x | 0.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3170485_short_c53a5583e2 | so_3170485_short_c53a5583e2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | viewgap-par.list-3901434 | viewgap-par.list | 3ac4e60d61f7 | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 109.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3998336-0-iter0 | ot-rb-3998336-0-iter0 | iter0 | 0.5 | last meaningful line 0.2 h ago (276/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-201151-12901 | 201151 | gate_b.ys | 0.1 | last meaningful line 0.0 h ago (37205/37205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-224126-26459 | 224126 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2474218-565 | 2474218 | gold.ys | 2.6 | last meaningful line 1.0 h ago (86112/86112 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | viewgap-par.list-180913 | viewgap-par.list | 362766d5e376 | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2940885-23380 | 2940885 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2941968-432 | 2941968 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2942868-5917 | 2942868 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2958271-4929 | 2958271 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2961280-24581 | 2961280 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-1528801 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv0713a75a-3634185-2 | s81col-c3-pv0713a75a-3634185 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-1385736 | dsdv_slice_lepw_mus_LP__t2 | 3_5_place_dp | 0.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | kqc-l1_t2-1980768 | l1_t2 | 5_2_route | 0.6 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t15-4104447 | ot_s81sl_leaf__t15 | 5_2_route | 13.5 | drt_violations best 54 last 54 rows 19 | before-window best 32420, window best 54 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | kqc-l0_t2-3519095 | l0_t2 | 5_1_grt | 2.9 | repair_TNS best 0 last 0 rows 210 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

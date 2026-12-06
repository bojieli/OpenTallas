# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 158, 'NO-DATA': 26, 'PROGRESS': 26}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 7.8 | last meaningful line 6.3 h ago (56/69 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 6.1 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 15.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 14.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 1.3 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 1.8 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 0.9 | last meaningful line 0.0 h ago (567/567 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 2.6 | last meaningful line 0.0 h ago (910/910 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_3 | codex2-headdie-route-t26_3 | drt | 0.3 | last meaningful line -0.0 h ago (889/889 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_7 | codex2-headdie-route-t26_7 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_12 | codex2-headdie-route-t28_12 | drt | 0.4 | last meaningful line -0.0 h ago (344/344 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_2 | codex2-headdie-route-t28_2 | drt | 0.0 | last meaningful line -0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 0.3 | last meaningful line -0.0 h ago (516/516 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_17 | codex2-headdie-route-t2_17 | drt | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_20 | codex2-headdie-route-t2_20 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 16.4 | last meaningful line 0.4 h ago (163/163 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 3_3_place_gp | 0.6 | overflow best 0.5159 last 0.5313 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 3_3_place_gp | 0.6 | overflow best 0.5145 last 0.5145 rows 15 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 6.4 | last meaningful line 0.2 h ago (172/172 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | stage_odb_guard | 5.7 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 9.2 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 9.5 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 13.6 | repair_Remaining best 132 last 132 rows 462 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 9.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 2.9 | LEC last write 0.0 h ago | YOUNG: evidence 2.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 2.9 | LEC last write 0.0 h ago | YOUNG: evidence 2.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 3.2 | repair_TNS best 9.682 last 9.682 rows 195 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 2.6 | repair_TNS best 9.682 last 9.682 rows 106 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-1091603-16611 | 1091603 | route | 0.6 | last meaningful line 0.5 h ago (231/231 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (1151/1151 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1384148-13094 | 1384148 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-558640-19644 | 558640 | route | 1.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 8.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 0.8 | last meaningful line 0.3 h ago (155/155 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-A-svc_lo_dsdv_svc_rs__t3 | svc-arrival-lad-A-svc_lo_dsdv_svc_rs__t3 | gpe3.launch | 0.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-A-svc_lo_dsdv_svc_rs_w__t1 | svc-arrival-lad-A-svc_lo_dsdv_svc_rs_w__t1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | svc-arrival-lad-B-svc_hi_dsdv_svc_pvso_entry__t2 | svc-arrival-lad-B-svc_hi_dsdv_svc_pvso_entry__t2 | gpe3.launch | 0.6 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-B-svc_hi_dsdv_svc_rs__t3 | svc-arrival-lad-B-svc_hi_dsdv_svc_rs__t3 | gpe3.launch | 0.6 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-B-svc_lo_dsdv_svc_rs__t3 | svc-arrival-lad-B-svc_lo_dsdv_svc_rs__t3 | gpe3.launch | 0.6 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-B-svc_lo_dsdv_svc_rs_w__t1 | svc-arrival-lad-B-svc_lo_dsdv_svc_rs_w__t1 | gpe3.launch | 0.6 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-D-svc_hi_dsdv_svc_rs__t4_att | svc-arrival-lad-D-svc_hi_dsdv_svc_rs__t4_att | gpe3.launch | 0.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | svc-arrival-lad-D-svc_lo_dsdv_svc_rs__t3 | svc-arrival-lad-D-svc_lo_dsdv_svc_rs__t3 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | svc-arrival-lad-D-svc_lo_dsdv_svc_rs_w__t1 | svc-arrival-lad-D-svc_lo_dsdv_svc_rs_w__t1 | gpe3.launch | 0.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1487520 | cbn_q01 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_2_route | 5.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | postcts_gate_FF | 5.1 | last meaningful line -0.0 h ago (709/709 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 8.1 | repair_TNS best 3.08288e+06 last 3.08288e+06 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-1721042 | kv3_hg_v3 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (9458/9458 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v2__cle312294d-2665728 | slw_fe_v2 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 4.2 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 6_report | 2.1 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1107781-30690 | 1107781 | 5_1_grt | 1.8 | last meaningful line 1.5 h ago (328/1347 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1457709-301 | 1457709 | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (1277/2286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 6_report | 2.7 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2880215-26913 | 2880215 | gen_lint_yosys | 0.7 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3013268-3042 | 3013268 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3350000-9947 | 3350000 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3350469-21198 | 3350469 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3460945-26294 | 3460945 | deck_pin | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3727792-29765 | 3727792 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3738637-3883 | 3738637 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3787869-14690 | 3787869 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3910813-809 | 3910813 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3945633-18192 | 3945633 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-40128-31133 | 40128 | post-launch | 2.7 | last meaningful line 0.1 h ago (1124/1124 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-4055075-6575 | 4055075 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4056612-16715 | 4056612 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4085108-1197 | 4085108 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4087158-21434 | 4087158 | gen_lint_check | 0.0 | last meaningful line -0.0 h ago (48/48 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | otc-566091-27986 | 566091 | run | 2.1 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-566362-17346 | 566362 | parent_only_2 | 2.1 | last meaningful line 0.0 h ago (1326/1326 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-738754-454 | 738754 | macros_only_3 | 2.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-744042-14243 | 744042 | merged_0 | 2.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-770241-17161 | 770241 | merged_1 | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-770704-32656 | 770704 | macros_only_3 | 2.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-774264-12113 | 774264 | merged_1 | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-781917-29892 | 781917 | macros_only_2 | 2.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-790890-6830 | 790890 | merged_0 | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-802344-179 | 802344 | macros_only_3 | 2.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-905565-14062 | 905565 | run | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 2.2 | last meaningful line 0.0 h ago (744/744 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_3 | codex2-headdie-route-t4_3 | drt | 1.0 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t5_22 | codex2-headdie-route-t5_22 | drt | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t5_5 | codex2-headdie-route-t5_5 | drt | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7156/7156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 8.5 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | postcts_gate_FF | 5.3 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | tt_setup_repair_grt | 3.9 | repair_Remaining best 68788 last 68788 rows 220 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | hat_gate_before_FF | 4.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 8.7 | last meaningful line 0.0 h ago (11517/11517 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (2793/2836 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | tt_setup_repair_grt | 1.3 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t2-724611 | ot_s81_etile__t2 | 6_report | 2.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_3_place_gp | 1.7 | overflow best 0.7722 last 0.7723 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_3_place_gp | 1.7 | overflow best 0.7692 last 0.7692 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | tt_setup_repair | 5.4 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | pregrt_ff_hold | 6.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (5862/5862 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 6.1 | last meaningful line 0.2 h ago (2075/2131 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | postcts_gate_FF | 5.6 | last meaningful line -0.0 h ago (25424/25424 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 5_1_grt | 6.0 | last meaningful line 0.5 h ago (300/1306 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | tt_setup_repair | 5.6 | repair_TNS best 6275.7 last 6275.7 rows 1586 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 5.6 | repair_Remaining best 440353 last 440353 rows 6 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 8.4 | drt_violations best 2551 last 2551 rows 4 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | lec | 0.9 | LEC last write 0.0 h ago | YOUNG: evidence 0.9 h < 6 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 0.4 | last meaningful line 0.3 h ago (90/90 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2058848-6875 | 2058848 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 12.2 | last meaningful line 0.7 h ago (281/282 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 11.8 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 9.7 | drt_violations best 48246 last 48246 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 9.6 | drt_violations best 35120 last 35120 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 12.6 | drt_violations best 4676 last 4676 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 16.0 | last meaningful line 3.8 h ago (293/1302 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 11.4 | drt_violations best 57936 last 57936 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2646289 | ot_s81sl_leaf__t10 | 4_1_cts | 1.3 | repair_Viol best 2243 last 2243 rows 1070 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1827220 | ot_s81sl_leaf__t53 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 11.8 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 9.6 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 17.0 | grt_hold_TNS best 1.39288e+06 last 1.39288e+06 rows 4 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | postcts_gate_TT | 9.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_TT | 20.6 | last meaningful line 0.1 h ago (1892/1892 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1772993-15222 | 1772993 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 2.4 | last meaningful line 0.6 h ago (286/287 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 20.6 | repair_TNS best 50607.6 last 50607.6 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (1245/1245 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 3.6 | last meaningful line 2.0 h ago (56/62 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2757632 | kv3_hg_v1p2 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | generate_abstract | 3.0 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 15.4 | last meaningful line 0.7 h ago (306/307 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | hat_gate_before_TT | 19.2 | last meaningful line 0.7 h ago (48/48 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 8.6 | last meaningful line 2.0 h ago (38452/38452 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | postcts_gate_TT | 4.8 | last meaningful line -0.0 h ago (5689/5689 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_FF | 20.7 | last meaningful line -0.0 h ago (16654/16654 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | hat_gate_before_FF | 10.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 0.9 | last meaningful line 0.3 h ago (283/283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2329668-12336 | 2329668 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2355701-7842 | 2355701 | route | 0.6 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2440699-3075 | 2440699 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (244/244 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2603561-7036 | 2603561 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | summary | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-3035214-7963 | 3035214 | signoffA | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | so_1607264_pg_8219 | so_1607264_pg_8219 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3035208_ff_60705 | so_3035208_ff_60705 | signoffA | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_3035208_tt_60705 | so_3035208_tt_60705 | signoffA | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | svc-arrival-fable-bind24S3 | svc-arrival-fable-bind24S3 | nonroot-probe.retry | 0.8 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-1269927 | kv3_hub_Eo | 3_4_place_resized | 1.8 | last meaningful line 0.3 h ago (344/344 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-1269062 | kv3_hub_Wo | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (340/340 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-1295298 | kv3_pc_v3 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | pregrt_ff_hold | 1.1 | repair_TNS best 26.644 last 26.644 rows 706 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5892/5893 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-123294-28431 | 123294 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 14.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 8.5 | last meaningful line 1.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | postplace_setup | 8.7 | last meaningful line 1.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 8.7 | last meaningful line 1.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | postplace_setup | 9.0 | last meaningful line 1.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 3.2 | repair_TNS best 0 last 0 rows 99 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 5_1_grt | 3.2 | repair_TNS best 0 last 0 rows 161 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 8.6 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 23 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 24.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 119507, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 8.7 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 188502 < best completed total 197382 (in-ite |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l2__t1-1480787 | ot_s81_spine_h10r2l2__t1 | pregrt_ff_hold | 1.5 | repair_Violations best 0 last 0 rows 28 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l3__t1-1482151 | ot_s81_spine_h10r2l3__t1 | pregrt_ff_hold | 1.5 | repair_Violations best 0 last 0 rows 29 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 8.7 | last meaningful line 2.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 8.7 | last meaningful line 2.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 8.2 | drt_violations best 53 last 57 rows 50 | before-window best 165962, window best 53 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 8.8 | last meaningful line 0.1 h ago (11426/11426 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native59-3329889 | native59 | pregrt_ff_hold | 4.4 | repair_TNS best 0 last 0 rows 92 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | tt_setup_repair | 4.2 | repair_TNS best 0 last 0 rows 1027 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | pregrt_ff_hold | 5.2 | repair_TNS best 0 last 0 rows 122 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 14.7 | repair_TNS best 1597.59 last 1597.59 rows 9 | before-window best 1941.53, window best 1597.59 | PROGRESS: repair_TNS improved 17.7 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 71.9 | drt_violations best 20 last 20 rows 33 | before-window best 6642, window best 20 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 8.2 | last meaningful line 0.1 h ago (5724/5724 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 16.2 | drt_violations best 10477 last 10477 rows 9 | before-window best 54692, window best 10477 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 17.2 | drt_violations best 38674 last 38674 rows 2 | before-window best 151586, window best 38674 | PROGRESS: drt_violations improved 74.5 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 14.9 | last meaningful line 0.2 h ago (2906/2906 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2832260-30959 | 2832260 | 3_5_place_dp | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 15.2 | last meaningful line 0.2 h ago (564/564 lines) | PROGRESS: log still growing |  |

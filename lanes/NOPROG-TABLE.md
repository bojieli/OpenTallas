# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 07:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'GRT-LABEL': 7, 'YOUNG': 139, 'NO-DATA': 15, 'PROGRESS': 21}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 22.4 | drt_violations best 26022 last 26022 rows 11 | before-window best 40954, window best 26022 | R5 iteration 10 report: 137 | DRT-BOX-STALL: iteration 10 report: 13792 of 25559 markers inside one 100 um box at x650 y1200  | REPORTED (cancel next pass) |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 13.7 | drt_violations best 4488 last 4488 rows 11 | before-window best 182808, window best 4488 | R5 iteration 10 report: 2424  | DRT-BOX-STALL: iteration 10 report: 2424 of 4488 markers inside one 100 um box at x450 y1150 (> | REPORTED (cancel next pass) |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 4.9 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 22.6 | grt rounds 2 overflow 5:59745 -> 10:53140 | GRT-LABEL: DESIGN-FAIL: overflow 53140 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 13.0 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:58017 -> 10:8012 | GRT-LABEL: DESIGN-FAIL: overflow 8012 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 12.4 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 16.7 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc9 | otc-1758176-30045 | 1758176 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:13819 -> 10:10534 | GRT-LABEL: DESIGN-FAIL: overflow 10534 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 3.3 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 2.8 | last meaningful line 0.0 h ago (1500/1500 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_3 | codex2-headdie-route-t23_3 | drt | 0.7 | last meaningful line 0.0 h ago (682/682 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_11 | codex2-headdie-route-t24_11 | drt | 0.3 | last meaningful line 0.0 h ago (941/941 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_2 | codex2-headdie-route-t24_2 | drt | 0.2 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_23 | codex2-headdie-route-t24_23 | drt | 0.2 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_6 | codex2-headdie-route-t24_6 | drt | 0.1 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_1 | codex2-headdie-route-t25_1 | drt | 0.1 | last meaningful line 0.0 h ago (493/493 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 0.4 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_23 | codex2-headdie-route-t26_23 | drt | 0.2 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_27 | codex2-headdie-route-t26_27 | drt | 0.1 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_6 | codex2-headdie-route-t26_6 | drt | 0.0 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | tt_setup_repair_grt | 14.2 | repair_Violations best 312 last 312 rows 12 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | tt_setup_repair_grt | 6.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 7.3 | drt_violations best 11741 last 11741 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 4.1 | last meaningful line 0.4 h ago (1317/1814 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | hat_gate_after_TT | 7.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (1716/1761 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 11.4 | last meaningful line 0.5 h ago (280/1305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 7.1 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 1.0 | overflow best 0.2996 last 0.4186 rows 48 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.6 | LEC last write 0.0 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 0.9 | overflow best 0.3043 last 0.4611 rows 66 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.6 | LEC last write 0.0 h ago | YOUNG: evidence 0.6 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.0 | repair_Remaining best 14804 last 14804 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 3_3_place_gp | 0.3 | overflow best 0.6363 last 0.6363 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_3_place_gp | 0.9 | overflow best 0.3069 last 0.4811 rows 108 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_3_place_gp | 0.9 | overflow best 0.3069 last 0.4944 rows 98 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.9 | overflow best 0.3082 last 0.5878 rows 117 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-2606956 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.3 | overflow best 0.4166 last 0.4166 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 0.6 | last meaningful line 0.2 h ago (188/188 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 3.3 | last meaningful line 2.0 h ago (203/207 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (1743/1743 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1299/1652 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 5.9 | repair_Viol best 2486 last 2486 rows 11 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (6074/6074 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9142/9142 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 1.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | eco2-scan-382896 | eco2-scan | eco2_short_scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-142390-11117 | 142390 | merged_1 | 0.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (250/251 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2686948-7201 | 2686948 | merged_1 | 2.0 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 6.0 | drt_violations best 14020 last 14020 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-2846306-8025 | 2846306 | merged_3 | 1.9 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2852567-11366 | 2852567 | macros_only_0 | 1.9 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2934946-23088 | 2934946 | run | 1.8 | last meaningful line 1.2 h ago (2/2 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-39759-27567 | 39759 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-40128-31133 | 40128 | post-launch | 0.5 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-40848-2908 | 40848 | post-launch | 0.5 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-58597-23184 | 58597 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_272656_ff_62103 | so_272656_ff_62103 | sta | 0.2 | last meaningful line 0.0 h ago (50447/50447 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_272656_tt_62103 | so_272656_tt_62103 | sta | 0.2 | last meaningful line 0.0 h ago (50443/50443 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | vigorous_swirles | vigorous_swirles | fresh | 1.7 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_jemison | admiring_jemison | drt | 1.0 | last meaningful line 0.1 h ago (835/835 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_2 | codex2-headdie-route-t2_2 | drt | 0.7 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_5 | codex2-headdie-route-t2_5 | drt | 0.4 | last meaningful line 0.0 h ago (679/679 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_12 | codex2-headdie-route-t3_12 | drt | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_16 | codex2-headdie-route-t3_16 | drt | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 6.2 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 3.8 | last meaningful line 1.2 h ago (272/1281 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | tt_setup_repair_grt | 3.1 | repair_Remaining best 113215 last 113215 rows 174 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | hold_after_tt_grt | 3.4 | last meaningful line 0.0 h ago (1896/1896 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | pregrt_ff_hold | 1.7 | repair_TNS best 258144 last 258144 rows 177 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (11309/11309 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 6.5 | last meaningful line 0.2 h ago (11034/11034 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (6209/6209 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (5893/5893 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 3.8 | last meaningful line 0.2 h ago (5962/5962 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (5704/5704 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (2114/2120 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (2086/2086 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | tt_setup_repair | 3.8 | repair_Remaining best 105873 last 105873 rows 334 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (5967/5967 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (5655/5655 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (9031/9031 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (4607/4607 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1083509-1783 | 1083509 | signoff_s1 | 0.9 |  | NO-DATA: empty log |  |
| epyc7 | otc-141440-31979 | 141440 | after.client | 1.3 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1609535-4116 | 1609535 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-3768456-31402 | 3768456 | build | 0.0 | last meaningful line -0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3768466-6826 | 3768466 | build | 0.0 | last meaningful line -0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3768473-27127 | 3768473 | build | 0.0 | last meaningful line -0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3768475-3658 | 3768475 | build | 0.0 | last meaningful line -0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3823043-4377 | 3823043 | after.client | 1.7 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | so_1760238_pg_48596 | so_1760238_pg_48596 | signoff_cur | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | so_2567929_ff_40794 | so_2567929_ff_40794 | signoff_cur | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | so_2567929_tt_40794 | so_2567929_tt_40794 | signoff_cur | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | so_3233199_pg_3908 | so_3233199_pg_3908 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1921/1961 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | postcts_gate_FF | 10.0 | last meaningful line -0.0 h ago (6444/6444 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 9.6 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 7.4 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 10.4 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 13.7 | last meaningful line 1.5 h ago (293/1299 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 9.2 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-1465019 | kv3_hgi | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_sys_c-1553818 | kv3_sys_c | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (865/865 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_etile__t3-1428952 | ot_s81_etile__t3 | postcts_gate_FF | 0.3 | last meaningful line -0.0 h ago (359/359 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-1417220 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2465668 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.6 | overflow best 0.2998 last 0.4595 rows 211 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-1556254 | ot_s81sl_leaf__t3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1492/1492 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.9 | overflow best 0.2078 last 0.2227 rows 383 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.8 | overflow best 0.3204 last 0.4988 rows 69 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 9.6 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | tt_setup_repair | 5.9 | repair_TNS best 330.599 last 330.599 rows 251 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (5849/5849 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 7.3 | last meaningful line 0.5 h ago (280/281 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (9258/9258 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 4.7 | last meaningful line 0.3 h ago (5779/5779 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (5463/5463 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 14.7 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | hat_gate_after_FF | 18.3 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1418050-12991 | 1418050 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-2684507 | cbn_q00 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 18.1 | repair_Viol best 2489 last 2489 rows 55 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | postcts_gate_TT | 20.5 | last meaningful line 0.2 h ago (1611/1611 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 5.3 | last meaningful line 3.8 h ago (56/66 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7949/7949 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 3.1 | repair_TNS best 3.08123e+06 last 3.08123e+06 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81_etile__t4-1745262 | ot_s81_etile__t4 | 6_report | 0.8 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 5_2_route | 3.1 | drt_violations best 22898 last 22898 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 14.7 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 12.9 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (287/1291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (289/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1916/1920 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1976/1991 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_2_route | 6.1 | last meaningful line 0.4 h ago (284/285 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | hat_gate_before_FF | 5.1 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6726/6726 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2019/2019 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_TT | 18.2 | last meaningful line 0.1 h ago (1769/1769 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (3072/3072 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 3.9 | last meaningful line 0.2 h ago (251/251 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 3.4 | last meaningful line 0.8 h ago (301/302 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 11.9 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 6.2 | last meaningful line 0.1 h ago (6041/6041 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (5961/5961 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 6.5 | last meaningful line 0.3 h ago (7278/7278 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 6.8 | last meaningful line 0.3 h ago (5651/5651 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 13.0 | drt_violations best 898 last 898 rows 4 | before-window best 102998, window best 898 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 6.4 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 62 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 16.3 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 22.5 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 6.4 | last meaningful line 1.0 h ago (299/300 lines) | PROGRESS: log still growing |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 18.3 | drt_violations best 19 last 19 rows 22 | before-window best 77351, window best 19 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 6.4 | last meaningful line 0.2 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 6.4 | last meaningful line 0.2 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 6.4 | last meaningful line 0.2 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 12.4 | repair_TNS best 3360.47 last 3360.47 rows 13 | before-window best 4140.89, window best 3360.47 | PROGRESS: repair_TNS improved 18.8 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 12.0 | last meaningful line 0.1 h ago (1199/1199 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 69.6 | drt_violations best 381 last 381 rows 17 | before-window best 103391, window best 381 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 3_5_place_dp | 2.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 13.7 | drt_violations best 13107 last 13107 rows 5 | before-window best 182170, window best 13107 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 12.4 | repair_TNS best 5499.2 last 5499.2 rows 10 | before-window best 6279.41, window best 5499.2 | PROGRESS: repair_TNS improved 12.4 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 12.7 | last meaningful line 0.2 h ago (507/507 lines) | PROGRESS: log still growing |  |

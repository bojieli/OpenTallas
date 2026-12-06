# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 7, 'YOUNG': 144, 'NO-DATA': 19, 'PROGRESS': 11, 'DRT-BOX-STALL': 4}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 6.6 | last meaningful line 6.6 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 6.6 h | REPORTED (cancel next pass) |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 12.1 | repair_TNS best 6197.64 last 6197.64 rows 2 | before-window best 6279.41, window best 6197.64 | NO-PROGRESS: repair_TNS best 6197.64 vs 6279.41 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX2-QCSUC decides; n |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 4.4 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 17.9 | grt rounds 2 overflow 5:57355 -> 10:51411 | GRT-LABEL: DESIGN-FAIL: overflow 51411 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 11.5 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 12.5 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:58017 -> 10:8012 | GRT-LABEL: DESIGN-FAIL: overflow 8012 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 16.4 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 2.8 | last meaningful line 0.1 h ago (999/999 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_25 | codex2-headdie-route-t21_25 | drt | 2.1 | last meaningful line 0.0 h ago (1380/1380 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 2.3 | last meaningful line 0.0 h ago (1270/1270 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_20 | codex2-headdie-route-t23_20 | drt | 0.4 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_3 | codex2-headdie-route-t23_3 | drt | 0.2 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_7 | codex2-headdie-route-t23_7 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_8 | codex2-headdie-route-t23_8 | drt | 0.0 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_12 | codex2-headdie-route-t24_12 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_22 | codex2-headdie-route-t25_22 | drt | 0.2 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_26 | codex2-headdie-route-t25_26 | drt | 0.2 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_5 | codex2-headdie-route-t25_5 | drt | 0.2 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | tt_setup_repair_grt | 13.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1983/1983 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 6.8 | drt_violations best 11741 last 11741 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (280/1284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | pregrt_ff_hold | 2.9 | repair_TNS best 1592.91 last 1592.91 rows 89 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (6014/6014 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 6.0 | last meaningful line 0.3 h ago (5917/5917 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 6.0 | last meaningful line 0.3 h ago (7267/7267 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1638/1638 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (1317/1628 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 10.9 | last meaningful line 0.0 h ago (280/284 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 6.6 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 3_3_place_gp | 0.5 | overflow best 0.3159 last 0.4309 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248-lec | kvcore-qkd_ectlk_q1__243.648x172.8_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_3_place_gp | 0.4 | overflow best 0.3213 last 0.5475 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106-lec | kvcore-qkd_ectlk_q2__243.648x172.8_ | lec | 0.1 | LEC last write -0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_3_place_gp | 0.4 | overflow best 0.366 last 0.366 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239-lec | kvcore-qkd_ectlk_q2__243.648x172.8_ | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.4 | overflow best 0.3099 last 0.5827 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 5.9 | drt_violations best 96 last 96 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 0.1 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 2.8 | last meaningful line 1.5 h ago (203/206 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 5.9 | last meaningful line 1.2 h ago (297/298 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (282/1288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6047/6047 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (8791/8791 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 1.7 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-142390-11117 | 142390 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-16338-29606 | 16338 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (240/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 6.2 | last meaningful line 3.3 h ago (770/770 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 6.2 | last meaningful line 3.3 h ago (770/770 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 6.2 | last meaningful line 3.3 h ago (770/770 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | otc-2686948-7201 | 2686948 | macros_only_2 | 1.8 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 5.7 | drt_violations best 14020 last 14020 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-2846306-8025 | 2846306 | macros_only_2 | 1.7 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2852567-11366 | 2852567 | run | 1.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2934946-23088 | 2934946 | run | 1.6 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-39759-27567 | 39759 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-40128-31133 | 40128 | post-launch | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-40848-2908 | 40848 | post-launch | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-58597-23184 | 58597 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | vigorous_swirles | vigorous_swirles | monitor-retry | 1.4 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_jemison | admiring_jemison | 5_2_route | 0.5 | drt_violations best 3311 last 3311 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | codex2-headdie-route-t27_2 | codex2-headdie-route-t27_2 | drt | 1.1 | last meaningful line 0.0 h ago (1143/1143 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_12 | codex2-headdie-route-t2_12 | drt | 0.3 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_2 | codex2-headdie-route-t2_2 | drt | 0.2 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_23 | codex2-headdie-route-t2_23 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | postcts_gate_FF | 5.7 | last meaningful line -0.0 h ago (11774/11774 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 3.3 | last meaningful line 0.7 h ago (272/1279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (1818/1818 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (292/1302 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7704/7704 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | tt_setup_measure | 1.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 6.0 | last meaningful line 0.3 h ago (11207/11207 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 6.0 | last meaningful line 0.2 h ago (10990/10990 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 22.1 | last meaningful line 4.0 h ago (293/1303 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5966/5966 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t2-581217 | ot_s81_etile__t2 | abstract_exact | 0.6 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (5813/5813 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (5934/5934 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5381/5381 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (2031/2031 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9441/9441 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (5929/5929 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (5557/5557 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 5.6 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (8958/8958 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-1083509-1783 | 1083509 | merged | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-141440-31979 | 141440 | after.client | 0.8 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1609535-4116 | 1609535 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1609537-25118 | 1609537 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3823043-4377 | 3823043 | after.client | 1.2 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-956114-5688 | 956114 | cor_g | 0.5 | last meaningful line 0.3 h ago (158/211 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_1760238_pg_48596 | so_1760238_pg_48596 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | so_2266701_pg_67448 | so_2266701_pg_67448 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2284468_ff_29426 | so_2284468_ff_29426 | sta | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2284468_tt_29426 | so_2284468_tt_29426 | sta | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (1852/1852 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | postcts_gate_TT | 5.3 | last meaningful line 0.0 h ago (1040/1040 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | postcts_gate_FF | 9.5 | last meaningful line 0.1 h ago (545/545 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 9.1 | last meaningful line 0.5 h ago (286/287 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (272/273 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 9.9 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 13.2 | last meaningful line 1.0 h ago (293/1298 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 8.7 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2465668 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.1 | overflow best 0.3145 last 0.5931 rows 83 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-3943914 | ot_s81sl_leaf__t13 | 3_3_place_gp | 2.4 | overflow best 0.3046 last 0.5843 rows 203 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3945623 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.4 | overflow best 0.3072 last 0.6333 rows 182 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.4 | overflow best 0.2973 last 0.5769 rows 324 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7989 last 0.7989 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t7-3952162 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.4 | overflow best 0.3027 last 0.6318 rows 225 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 9.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 3_3_place_gp | 2.4 | overflow best 0.1997 last 0.2155 rows 117 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (6339/6340 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 5.4 | last meaningful line 0.1 h ago (5680/5680 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (9231/9231 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 4.2 | last meaningful line 0.2 h ago (5752/5752 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 5.4 | last meaningful line 0.2 h ago (5419/5419 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 14.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 6.8 | last meaningful line -0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | hat_gate_after_TT | 17.8 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 11.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-1845355 | cbn_q00 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7056/7056 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 17.8 | repair_TNS best 49112.4 last 49112.4 rows 580 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | postcts_gate_TT | 20.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 5.1 | last meaningful line 3.5 h ago (56/65 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7877/7877 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 2.8 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_etile__t4-1745262 | ot_s81_etile__t4 | 5_2_route | 0.6 | drt_violations best 4981 last 4981 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (250/251 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 14.4 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | hat_gate_before_TT | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 12.7 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (1893/1893 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (1897/1897 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_2_route | 5.9 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | hat_gate_before_TT | 4.8 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6676/6676 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | pregrt_ff_hold | 1.6 | repair_TNS best 142.221 last 142.221 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_1_grt | 2.0 | repair_Remaining best 100062 last 100062 rows 57 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_TT | 17.9 | last meaningful line 0.3 h ago (834/834 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (3041/3041 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 3.6 | last meaningful line 0.6 h ago (249/249 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-1758176-30045 | 1758176 | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (185/193 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 3.2 | last meaningful line 0.5 h ago (301/302 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2152552_pg_3844 | so_2152552_pg_3844 | pg_check | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 11.4 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 6.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2196423-10148 | 2196423 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 6.3 | last meaningful line 0.2 h ago (5624/5624 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 12.5 | drt_violations best 13761 last 13761 rows 3 | before-window best 102998, window best 13761 | PROGRESS: drt_violations improved 86.6 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 15.8 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 22.0 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 17.8 | drt_violations best 47 last 47 rows 17 | before-window best 77351, window best 47 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | tt_setup_repair | 1.7 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-glue-898500 | glue | pregrt_ff_hold | 3.3 | repair_TNS best 0 last 0 rows 115 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 11.9 | last meaningful line 0.2 h ago (2742/2742 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 11.0 | last meaningful line 0.1 h ago (442/442 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 13.5 | drt_violations best 13107 last 13107 rows 5 | before-window best 182170, window best 13107 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | 5_2_route | 12.5 | drt_violations best 295267 last 295267 rows 2 | before-window best 751069, window best 295267 | PROGRESS: drt_violations improved 60.7 % in window |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 22.1 | drt_violations best 26022 last 26022 rows 11 | before-window best 40954, window best 26022 | R5 iteration 10 report: 137 | DRT-BOX-STALL: iteration 10 report: 13792 of 25559 markers inside one 100 um box at x650 y1200  | REPORTED (cancel next pass) |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 11.5 | drt_violations best 8660 last 8660 rows 10 | before-window best 216361, window best 8660 | R5 iteration 5 report: 7611 o | DRT-BOX-STALL: iteration 5 report: 7611 of 10772 markers inside one 100 um box at x400 y450 (>  | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 69.1 | drt_violations best 678 last 678 rows 15 | before-window best 156703, window best 678 | R5 iteration 10 report: 1363 of  | DRT-BOX-STALL: iteration 10 report: 1363 of 2384 markers inside one 100 um box at x1050 y250 (> | REPORTED (cancel next pass) |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 13.4 | drt_violations best 5901 last 5901 rows 10 | before-window best 182808, window best 5901 | R5 iteration 5 report: 3918 o | DRT-BOX-STALL: iteration 5 report: 3918 of 9700 markers inside one 100 um box at x450 y1150 (>  | REPORTED (cancel next pass) |

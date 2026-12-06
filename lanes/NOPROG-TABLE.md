# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 5, 'YOUNG': 152, 'NO-DATA': 29, 'PROGRESS': 20}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.9 | grt rounds 4 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.9 | grt rounds 5 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 4.8 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 14.0 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t24_9 | codex2-headdie-route-t24_9 | drt | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_12 | codex2-headdie-route-t25_12 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_16 | codex2-headdie-route-t25_16 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 0.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 0.5 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_14 | codex2-headdie-route-t26_14 | drt | 0.2 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_18 | codex2-headdie-route-t26_18 | drt | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 1.4 | last meaningful line 0.1 h ago (677/677 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_21 | codex2-headdie-route-t26_21 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_20 | codex2-headdie-route-t27_20 | drt | 0.2 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_24 | codex2-headdie-route-t27_24 | drt | 0.1 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_6 | codex2-headdie-route-t27_6 | drt | 0.1 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | hat_gate_before_FF | 15.2 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | postcts_gate_FF | 8.3 | last meaningful line 0.3 h ago (16647/16647 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | stage_odb_guard | 4.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 7.2 | last meaningful line 0.4 h ago (43/43 lines) | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | postplace_setup | 7.5 | last meaningful line 0.4 h ago (43/43 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 7.5 | last meaningful line 0.4 h ago (43/43 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | postcts_gate_TT | 8.0 | last meaningful line 0.0 h ago (42881/42881 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | postcts_gate_FF | 8.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 12.4 | repair_Remaining best 297132 last 297132 rows 165 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 8.1 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.6 | LEC last write 0.0 h ago | YOUNG: evidence 1.6 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1015/1751 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.6 | LEC last write 0.0 h ago | YOUNG: evidence 1.6 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 2.0 | repair_TNS best 9.682 last 9.682 rows 80 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.3 | last meaningful line 0.4 h ago (1204/1936 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.9 | overflow best 0.2977 last 0.5714 rows 288 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-2606956 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.3 | overflow best 0.3082 last 0.5849 rows 153 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1033447-29218 | 1033447 | - | 14.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1908802-823 | 1908802 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 1.6 | last meaningful line 1.0 h ago (188/188 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-67998-29109 | 67998 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1487520 | cbn_q01 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | hat_gate_after_TT | 4.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 7.1 | last meaningful line 0.0 h ago (8427/8427 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-1721042 | kv3_hg_v3 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (6360/6360 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9262/9262 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 3.2 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 6_report | 1.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1107781-30690 | 1107781 | 5_1_grt | 0.8 | last meaningful line 0.5 h ago (328/1347 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1314131-23380 | 1314131 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1457709-301 | 1457709 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (1277/1279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 5_2_route | 1.7 | drt_violations best 4 last 4 rows 15 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1724691-11372 | 1724691 | short_scan | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1920431-29040 | 1920431 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 7.2 | drt_violations best 73 last 73 rows 24 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | otc-40128-31133 | 40128 | post-launch | 1.7 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-566091-27986 | 566091 | deck_pin | 1.1 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-566101-30783 | 566101 | deck_pin | 1.1 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-566362-17346 | 566362 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-574288-5116 | 574288 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-575514-10882 | 575514 | deck_pin | 1.1 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-738754-454 | 738754 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-744042-14243 | 744042 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-770241-17161 | 770241 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-770704-32656 | 770704 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-774264-12113 | 774264 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-781917-29892 | 781917 | deck_pin | 1.0 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-790890-6830 | 790890 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-802344-179 | 802344 | merged.clip | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-905565-14062 | 905565 | merged.clip | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-941157-16812 | 941157 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (241/265 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_272656_short_47799a4845 | so_272656_short_47799a4845 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_2 | codex2-headdie-route-t2_2 | drt | 1.7 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 0.9 | last meaningful line 0.1 h ago (534/534 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_17 | codex2-headdie-route-t4_17 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_20 | codex2-headdie-route-t4_20 | drt | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-128105 | bk_sel__t2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (1837/1837 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (1878/1878 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 4.4 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 5_1_grt | 2.7 | repair_Remaining best 212041 last 212041 rows 46 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (1925/1925 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (2159/2165 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 7.5 | last meaningful line 0.1 h ago (11342/11342 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 7.5 | last meaningful line 0.1 h ago (11176/11176 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | 3_3_place_gp | 0.2 | overflow best 0.6716 last 0.6716 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 3_1_place_gp_skip_io | 0.1 | last meaningful line -0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t5-725968 | ot_s81_etile__t5 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (1227/1228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (5950/5950 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (6259/6259 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (5796/5796 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (1101/1101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (6148/6148 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | tt_setup_repair | 4.4 | repair_TNS best 7084.72 last 7084.72 rows 1510 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 7.1 | drt_violations best 73112 last 73112 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (9140/9140 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | tt_setup_repair | 3.9 | repair_TNS best 10732 last 10732 rows 228 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-292611-1548 | 292611 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_1817240_pg_77059 | so_1817240_pg_77059 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2567929_pg_40794 | so_2567929_pg_40794 | signoff_bind | 0.8 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (151/151 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 10.6 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 8.4 | last meaningful line 0.7 h ago (286/287 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 8.4 | last meaningful line 0.5 h ago (280/281 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 11.4 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 14.7 | last meaningful line 2.5 h ago (293/1300 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 10.2 | drt_violations best 57936 last 57936 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-1465019 | kv3_hgi | 3_3_place_gp | 1.3 | overflow best 0.2086 last 0.2086 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2646289 | ot_s81sl_leaf__t10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.8 | overflow best 0.2998 last 0.3298 rows 331 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 10.6 | last meaningful line 0.3 h ago (275/275 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 8.3 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 15.7 | last meaningful line 0.3 h ago (302/875 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_TT | 19.3 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 1.1 | last meaningful line 0.3 h ago (283/283 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | postplace_setup | 1.5 | last meaningful line 1.0 h ago (43/43 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 19.3 | repair_Violations best 51170 last 51170 rows 72 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 6.6 | last meaningful line 5.0 h ago (56/68 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 2.4 | last meaningful line 0.8 h ago (56/59 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 4.3 | repair_TNS best 2.81127e+06 last 2.81127e+06 rows 300 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | merged_gds_drc | 4.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 15.9 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | postcts_gate_TT | 1.8 | last meaningful line 0.0 h ago (1188/1188 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 14.2 | last meaningful line 0.3 h ago (302/303 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | tt_setup_repair_grt | 17.9 | repair_Remaining best 646884 last 646884 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1994/2000 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | hold_after_tt_grt | 3.3 | last meaningful line 0.0 h ago (2054/2054 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 7.4 | last meaningful line 0.8 h ago (38452/38452 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | postplace_setup | 2.0 | last meaningful line 0.8 h ago (43/43 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | stage_odb_guard | 2.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | stage_odb_guard | 3.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (1308/2032 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_FF | 19.4 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 8.9 | last meaningful line 0.3 h ago (3195/3212 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 5.1 | last meaningful line 0.4 h ago (255/255 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2941118-5036 | 2941118 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (1277/2281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2967560-13226 | 2967560 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3021021-27044 | 3021021 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-970130-5128 | 970130 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | svc-arrival-fable-bind23S | svc-arrival-fable-bind23S | et03-stage1.retry.otrun | 0.7 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-2090839 | kv3_hg | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-1872728 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1469445 | kv3_hg_v1p6 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6814 last 0.6888 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-1966451 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (497/497 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-2187127 | kv3_hgi_v4 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (1316/1316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-1860022 | kv3_hgi_v7 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (498/498 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-1469701 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7097 last 0.7097 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-1269927 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9956 last 0.9956 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-1545547 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 2755 last 2755 rows 1207 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-1269062 | kv3_hub_Wo | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9958 last 0.9958 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v3-1295298 | kv3_pc_v3 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8e-1339981 | kv3_pv_v8e | 3_3_place_gp | 0.6 | overflow best 0.3162 last 0.3162 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pve-1323527 | kv3_pve | 3_3_place_gp | 0.6 | overflow best 0.4032 last 0.4032 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 12.9 |  | NO-DATA: no log found |  |
| intel2 | otc-2326053-5465 | 2326053 | sta | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2326054-7829 | 2326054 | sta | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 5.1 | grt_hold_TNS best 0 last 0 rows 2 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | postplace_setup | 7.8 | last meaningful line 0.4 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 36 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 7.4 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 40 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 23.5 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 7.4 | last meaningful line 1.0 h ago (301/302 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l2__t1-1480787 | ot_s81_spine_h10r2l2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l3__t1-1482151 | ot_s81_spine_h10r2l3__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 7.7 | last meaningful line 1.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 7.7 | last meaningful line 1.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_repair | 3.2 | repair_TNS best 0 last 0 rows 151 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81_etile__t2-724611 | ot_s81_etile__t2 | 5_1_grt | 0.7 | grt_hold_TNS best 0 last 0 rows 3 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 13.4 | last meaningful line 0.2 h ago (2804/2804 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 70.6 | drt_violations best 88 last 88 rows 23 | before-window best 18221, window best 88 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 6.9 | last meaningful line 0.2 h ago (5494/5494 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 8.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 15.0 | drt_violations best 11482 last 11482 rows 7 | before-window best 182170, window best 11482 | PROGRESS: drt_violations improved 93.7 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 13.6 | repair_TNS best 4155.35 last 4155.35 rows 4 | before-window best 4365.63, window best 4155.35 | PROGRESS: repair_TNS improved 4.8 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 14.0 | last meaningful line 0.1 h ago (558/558 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_sys_c-1233315 | kv3_sys_c | 3_3_place_gp | 0.6 | overflow best 0 last 0.303 rows 32 | PROGRESS: overflow reached 0 |  |

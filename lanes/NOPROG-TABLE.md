# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 14, 'YOUNG': 128, 'NO-DATA': 26, 'KEEP': 1, 'PROGRESS': 25}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 24.6 | last meaningful line 23.3 h ago (56/528 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | otc-3273970-31840 | 3273970 | run | 8.6 | last meaningful line 8.3 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.9 | last meaningful line 13.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 17.0 | last meaningful line 15.0 h ago (56/515 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 2.2 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 21.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 10.5 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:21199 -> 10:2139 | GRT-LABEL: DESIGN-FAIL: overflow 2139 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 8.6 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 9.3 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 10.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 15.6 | grt rounds 2 overflow 5:20648 -> 10:14535 | GRT-LABEL: DESIGN-FAIL: overflow 14535 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 18.0 | grt rounds 2 overflow 5:7858 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 9.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 2.6 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 15.7 | grt rounds 2 overflow 5:4118 -> 10:1407 | GRT-LABEL: DESIGN-FAIL: overflow 1407 at round 10 > 1000 |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:82202 -> 10:57772 | GRT-LABEL: DESIGN-FAIL: overflow 57772 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t20_3 | codex2-headdie-route-t20_3 | drt | 0.4 | last meaningful line 0.0 h ago (550/550 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_7 | codex2-headdie-route-t20_7 | drt | 0.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 0.5 | last meaningful line 0.0 h ago (555/555 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_10 | codex2-headdie-route-t21_10 | drt | 0.2 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_14 | codex2-headdie-route-t21_14 | drt | 0.1 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_2 | codex2-headdie-route-t21_2 | drt | 1.3 | last meaningful line 0.0 h ago (887/887 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_20 | codex2-headdie-route-t21_20 | drt | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_24 | codex2-headdie-route-t21_24 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_27 | codex2-headdie-route-t21_27 | drt | 1.1 | last meaningful line 0.0 h ago (744/744 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_1 | codex2-headdie-route-t22_1 | drt | 0.9 | last meaningful line 0.0 h ago (675/675 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_24 | codex2-headdie-route-t22_24 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | pregrt_ff_hold | 3.3 | repair_TNS best 23179.3 last 23179.3 rows 843 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 4.5 | last meaningful line 0.5 h ago (262/263 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8743/8743 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (5789/5790 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (6885/6885 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1690/1707 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (1714/1731 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | pregrt_ff_hold | 8.6 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 5.1 | last meaningful line 5.0 h ago (3/3 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 4.4 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 6.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (148/148 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 3.7 | last meaningful line 0.7 h ago (291/292 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-slw-fe-v1--clfe325744--cl08d14f0d-dump-2258946 | slw-fe-v1--clfe325744--cl08d14f0d-dump | postplace_setup | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5324/5324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5367/5367 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | 5_2_route | 2.6 | drt_violations best 21982 last 21982 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 4.4 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1986104-18769 | 1986104 | route | 0.3 | last meaningful line 0.1 h ago (191/191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 3.9 | last meaningful line 1.0 h ago (770/770 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 3.9 | last meaningful line 1.0 h ago (770/770 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 3.9 | last meaningful line 1.0 h ago (770/770 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 3.9 | last meaningful line 1.0 h ago (770/770 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2252376-11346 | 2252376 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2670556-11555 | 2670556 | run | 3.5 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | run | 3.5 | last meaningful line 2.0 h ago (2/2 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | merged_3 | 3.5 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2916774-18637 | 2916774 | merged_2 | 3.4 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 3.3 | last meaningful line 0.5 h ago (143/143 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-77526-26025 | 77526 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1391644_pg_11450 | so_1391644_pg_11450 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2099135_pg_83000 | so_2099135_pg_83000 | pg_check | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2105904_short_2c8674a397 | so_2105904_short_2c8674a397 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | amazing_curran | amazing_curran | 6_report | 0.8 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_3 | codex2-headdie-route-t22_3 | drt | 2.0 | last meaningful line 0.0 h ago (1220/1220 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_3 | codex2-headdie-route-t24_3 | drt | 0.4 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t25_10 | codex2-headdie-route-t25_10 | drt | 0.2 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t25_14 | codex2-headdie-route-t25_14 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | distracted_mahavira | distracted_mahavira | 5_2_route | 0.5 | drt_violations best 24466 last 24466 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6457/6457 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5386/5386 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (4152/4152 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.7 | last meaningful line 2.3 h ago (293/1301 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (5847/5847 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (10161/10161 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 19.9 | last meaningful line 1.7 h ago (293/1300 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-2743924 | serdes__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6218/6218 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (7500/7500 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (9095/9095 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | postcts_gate_TT | 3.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1760238-1-seed.drc | ot-rb-1760238-1-seed.drc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1635549-22155 | 1635549 | signoff_bind | 3.8 |  | NO-DATA: empty log |  |
| epyc7 | otc-1673984-17057 | 1673984 | route | 0.7 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1728859-31625 | 1728859 | route | 0.7 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 6_report | 15.6 | last meaningful line 1.0 h ago (146/146 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1775571-3705 | 1775571 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | otc-2590317-804 | 2590317 | fresh | 0.2 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 2.6 | last meaningful line 0.8 h ago (143/143 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (1919/1919 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | hat_gate_after_TT | 4.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | hat_gate_after_TT | 4.6 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 11.0 | repair_TNS best 426.21 last 429.153 rows 894 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 6.4 | last meaningful line 0.2 h ago (300/1306 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 7.6 | last meaningful line 1.0 h ago (303/1313 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc8 | dpkit-ot_s81_etile__t3-3949842 | ot_s81_etile__t3 | 3_3_place_gp | 0.1 | overflow best 0.509 last 0.509 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3950564 | ot_s81sl_kv_leaf__t5 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-3943914 | ot_s81sl_leaf__t13 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3945623 | ot_s81sl_leaf__t2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3951742 | ot_s81sl_leaf__t3 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1466/1466 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | postcts_gate_TT | 10.7 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t7-3952162 | ot_s81sl_leaf__t7 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 6.8 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (6028/6028 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (5501/5501 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | hat_gate_after_FF | 4.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (5343/5343 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (5169/5169 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (7557/7557 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | ot-rb-454596-1-seed.drc | ot-rb-454596-1-seed.drc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1616417-11565 | 1616417 | signoff-native | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-2584902-30613 | 2584902 | merged_13 | 0.7 | last meaningful line -0.0 h ago (308/308 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 24.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3934541-2754 | 3934541 | route-finish | 0.1 | last meaningful line 0.1 h ago (619/619 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3982395-14494 | 3982395 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-492607-24101 | 492607 | route-finish | 1.6 | last meaningful line 0.1 h ago (619/619 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | so_2916495_short_6862bebdc8 | so_2916495_short_6862bebdc8 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-3546031 | cbn_q01 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 20.2 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 2.8 | last meaningful line 1.3 h ago (56/61 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | 4_1_cts | 0.6 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | tt_setup_repair | 0.6 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 12.2 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | generate_abstract | 10.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | postcts_gate_TT | 10.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2999236 | sle_ctl | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1433/1433 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 14.2 | last meaningful line 0.2 h ago (315/1322 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3018782 | sle_st_a_v1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2734402 | sle_st_a_v1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 3.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-2848381 | sle_stm_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.902 last 0.902 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2903654 | slw_st_a_v1 | 3_4_place_resized | 0.5 | repair_Remaining best 84984 last 84984 rows 36 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-3209491 | slw_st_a_v2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3104705 | slw_su_c | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2744295 | slw_su_c | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 1.4 | last meaningful line 0.4 h ago (241/241 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-1655648-9714 | 1655648 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (261/262 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 0.9 | last meaningful line 0.3 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | 5_2_route | 1.1 | drt_violations best 42906 last 42906 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 9.2 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2185731-13085 | 2185731 | eco_route_gate | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 15.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 10.3 | drt_violations best 21277 last 21277 rows 2 | before-window best 102998, window best 21277 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 13.5 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 19.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 15.5 | drt_violations best 3541 last 3541 rows 5 | before-window best 314981, window best 3541 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 15.6 | last meaningful line 0.2 h ago (3856/3856 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 19.9 | drt_violations best 32363 last 32363 rows 10 | before-window best 158189, window best 32363 | PROGRESS: drt_violations improved 79.5 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 9.3 | last meaningful line 0.2 h ago (9305/9305 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 9.7 | last meaningful line 0.1 h ago (2649/2649 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 9.3 | drt_violations best 10772 last 10772 rows 6 | before-window best 216361, window best 10772 | PROGRESS: drt_violations improved 95.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 66.9 | drt_violations best 4270 last 4270 rows 9 | before-window best 538865, window best 4270 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 18.6 | last meaningful line 0.0 h ago (8362/8362 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 12.0 | repair_TNS best 109849 last 109849 rows 2293 | before-window best 1.78258e+06, window best 109849 | PROGRESS: repair_TNS improved 93.8 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (7949/7949 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 19.8 | last meaningful line 0.2 h ago (2137/2137 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 8.7 | last meaningful line 0.2 h ago (384/384 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 11.2 | drt_violations best 38496 last 38496 rows 3 | before-window best 182170, window best 38496 | PROGRESS: drt_violations improved 78.9 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 11.2 | drt_violations best 8664 last 8664 rows 7 | before-window best 182808, window best 8664 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 15.6 | last meaningful line 0.2 h ago (8176/8176 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 21.7 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 244847 < best completed total 363237 (in-ite |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 9.9 | repair_TNS best 9721.22 last 9721.22 rows 3 | before-window best 9953, window best 9721.22 | PROGRESS: repair_TNS improved 2.3 % in window |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 10.3 | grt_hold_TNS best 155471 last 155471 rows 10 | before-window best 217753, window best 155471 | PROGRESS: grt_hold_TNS improved 28.6 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 10.2 | last meaningful line 0.4 h ago (445/445 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 25.8 | drt_violations best 9 last 9 rows 31 | before-window best 142073, window best 9 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | abstract_exact | 15.5 | last meaningful line 0.7 h ago (9/9 lines) | PROGRESS: log still growing |  |

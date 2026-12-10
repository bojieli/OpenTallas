# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 46, 'NO-DATA': 26, 'KEEP': 53, 'PROGRESS': 6, 'PAUSED': 89}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 24.7 | overflow best 0.2497 last 0.3632 rows 7835 | before-window best 0.2497, window best 0.3263 | NO-PROGRESS: overflow best 0.3263 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 24.6 | drt_violations best 1080 last 1080 rows 15 | before-window best 5019, window best 1080 | R5 iteration 10 report: 1741 of | DRT-BOX-STALL: iteration 10 report: 1741 of 2915 markers inside one 100 um box at x800 y250 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-cbn_q00__cl622f65d2-3346655 | cbn_q00 | 5_1_grt | 0.8 | last meaningful line 0.3 h ago (359/1370 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3409780 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9705/9706 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-62907 | kv3_pv_v3e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3ne-4105663 | kv3_pv_v3ne | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pve-62349 | kv3_pve | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-2343607 | ot_s81sl_leaf__t16 | 5_2_route | 4.6 | drt_violations best 32430 last 32430 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | abstract_exact | 6.2 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-161399 | ot_s81sl_leaf__t65 | 5_2_route | 3.4 | drt_violations best 47979 last 47979 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | abstract_exact | 6.0 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | epic_cray | epic_cray | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (9705/9706 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-182580-29065 | 182580 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-1175464 | s2eco-dp_cbn_q01 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-1197386 | s2eco-dp_kv3_hgi_v5 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1938081_short_1f91ae6b85 | so_1938081_short_1f91ae6b85 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2858601-13341 | 2858601 | macros_only_0 | 6.3 | last meaningful line 0.1 h ago (262/262 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t66-3051202 | s2eco-dp_ot_s81sl_leaf__t66 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1220342-20335 | 1220342 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1345221-19593 | 1345221 | drt | 0.3 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-1009049 | s2eco-dp_slw_sc_v1 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (33/33 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-1237403 | s2eco-dp_slw_sc_v3 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 12.4 | last meaningful line 0.5 h ago (283/284 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 12.3 | last meaningful line 0.8 h ago (284/285 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-2430630-8838 | 2430630 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-996002-2375 | 996002 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (5/5 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 5.5 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chainSb_tiles_t12_11 | tiles_chainSb_tiles_t12_11 | drt | 0.2 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t14_17 | tiles_chainSb_tiles_t14_17 | drt | 0.1 | last meaningful line 0.0 h ago (864/864 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t15_4 | tiles_chainSb_tiles_t15_4 | drt | 0.1 | last meaningful line 0.0 h ago (825/825 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_23 | tiles_chainSb_tiles_t16_23 | drt | 0.1 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t1_16 | tiles_chainSb_tiles_t1_16 | drt | 0.2 | last meaningful line 0.0 h ago (606/606 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t1_24 | tiles_chainSb_tiles_t1_24 | drt | 0.2 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t20_9 | tiles_chainSb_tiles_t20_9 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t23_24 | tiles_chainSb_tiles_t23_24 | drt | 0.0 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t24_4 | tiles_chainSb_tiles_t24_4 | drt | 0.1 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t4_10 | tiles_chainSb_tiles_t4_10 | drt | 0.2 | last meaningful line 0.0 h ago (689/689 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t4_15 | tiles_chainSb_tiles_t4_15 | drt | 0.2 | last meaningful line 0.0 h ago (628/628 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t8_19 | tiles_chainSb_tiles_t8_19 | drt | 0.2 | last meaningful line 0.0 h ago (616/616 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1802625-32462 | 1802625 | session | 0.7 | last meaningful line 0.5 h ago (831/831 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-599735-24014 | 599735 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-403847 | s2eco-dp_ot_s81sl_leaf__t11 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1674333 | s2eco-dp_slw_fe_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | so_574802_ff_83906 | so_574802_ff_83906 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_574802_tt_83906 | so_574802_tt_83906 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7e-3878568 | kv3_pv_v7e | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3738465 | kv3_pv_v8e | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_3_fillcell | 13.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3714788 | ot_s81sl_leaf__t34 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 16.5 | drt_violations best 60156 last 60156 rows 1 | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 6_report | 20.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-104893-0-digest | ot-rb-104893-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-2401529 | s2eco-dp_hd_spn_end | s2close.queue | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-766971 | s2eco-dp_ot_s81sl_leaf__t57 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3906685 | ot_s81sl_leaf__t8 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_2_route | 6.0 | drt_violations best 80416 last 80416 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-2960232 | s2eco-dp_cbf_q00_s2 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_1187401_pg_88757 | so_1187401_pg_88757 | pg_check | 1.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | so_2597644_pg_75184 | so_2597644_pg_75184 | pg_check | 0.8 | last meaningful line 0.5 h ago (35/35 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3922172_short_a02bbbae83 | so_3922172_short_a02bbbae83 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_594022_ff_19255 | so_594022_ff_19255 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_594022_tt_19255 | so_594022_tt_19255 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3414858-25702 | 3414858 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3435248-31398 | 3435248 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4126645-13962 | 4126645 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 15.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-223916-12518 | 223916 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-353751-6057 | 353751 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_324374_ff_58932 | so_324374_ff_58932 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_324374_tt_58932 | so_324374_tt_58932 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_349981_short_1cfaaeaefc | so_349981_short_1cfaaeaefc | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1485546-8096 | 1485546 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1544715-4630 | 1544715 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2697306-30175 | 2697306 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-402644-28258 | 402644 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-638846-28742 | 638846 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3305502-1090 | 3305502 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3365151-8866 | 3365151 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3671515-3469 | 3671515 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3515802_pg_57868 | so_3515802_pg_57868 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3643006_short_b162a9693e | so_3643006_short_b162a9693e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3801369_short_cbdcf3cf03 | so_3801369_short_cbdcf3cf03 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 18.6 | drt_violations best 86 last 138 rows 57 | before-window best 101, window best 86 | PROGRESS: drt_violations improved 14.9 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 13.0 | drt_violations best 126078 last 126078 rows 1 | before-window best 126078, window best 126078 | PROGRESS: drt_violations: active iteration at 24869 < best completed total 126078 (in-iter |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 17.8 | last meaningful line 5.3 h ago (1418/2423 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 12.4 | drt_violations best 66741 last 66741 rows 1 | before-window best 66741, window best 66741 | PROGRESS: drt_violations: active iteration at 63074 < best completed total 66741 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 7.3 | drt_violations best 192 last 192 rows 4 | before-window best 102499, window best 192 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | s2close.queue | 15.9 | last meaningful line 0.2 h ago (6/6 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 5_2_route | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 5_2_route | 10.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 5_1_grt | 10.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v12-988263 | kv3_pv_v12 | 3_5_place_dp | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 12.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | ot-rb-3688042-0-digest | ot-rb-3688042-0-digest | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-3698386-20397 | 3698386 | abstract_exact | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3821671-32212 | 3821671 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-3827557-15961 | 3827557 | s2close.queue | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4138943-12040 | 4138943 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-4191204-6748 | 4191204 | abstract_exact | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-2417544 | s2eco-dp_ot_s81sl_leaf__t17 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 57.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 56.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 10.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | otrun | 10.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 10.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_hroot-2899983 | s2eco-dp_kv3_hroot | - | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t17-2330875 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 8.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-hc_qkd_hr_core_tx__164_16x164_16-1798165 | s2eco-hc_qkd_hr_core_tx__164_16x164_16 | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-3534507 | kv3_hub_Wi | 3_3_place_gp | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 14.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 3_5_place_dp | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wo-3552449 | kv3_hub_Wo | 3_5_place_dp | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pv-426032 | kv3_pv | 5_1_grt | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pv_v1-473902 | kv3_pv_v1 | 4_1_cts | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pv_v2-531830 | kv3_pv_v2 | 4_1_cts | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pv_v4ne-979038 | kv3_pv_v4ne | 3_5_place_dp | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1355726-3280 | 1355726 | s2close.queue | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-3955567 | s2eco-dp_kv3_hgi_v6 | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-1357017 | s2eco-dp_kv3_hgi_v7 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-1459518 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3347380 | s2eco-dp_ot_s81sl_leaf__t58 | - | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-194613 | acl | s2close.queue | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-3710871 | acl | s2close.queue | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-3741904 | acl | s2close.queue | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-3807426 | acl | s2close.queue | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-3844518 | acl | s2close.queue | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_5_place_dp | 12.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 18.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_5_place_dp | 18.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2813298 | ot_s81sl_leaf__t16 | 5_1_grt | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_5_place_dp | 18.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-3755286 | ot_s81sl_leaf__t28 | 4_1_cts | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3317131 | ot_s81sl_leaf__t31 | 5_1_grt | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-4127577 | ot_s81sl_leaf__t32 | 5_1_grt | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3719668 | ot_s81sl_leaf__t35 | 4_1_cts | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 18.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_5_place_dp | 18.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-1784570 | ot_s81sl_leaf__t47 | 5_1_grt | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-2827400 | ot_s81sl_leaf__t75 | 4_1_cts | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ot-rb-2226628-0-digest | ot-rb-2226628-0-digest | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1087750-22682 | 1087750 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 8.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3844660-11364 | 3844660 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3952619-26613 | 3952619 | - | 3.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-662923-26214 | 662923 | s2close.queue | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 13.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1319649 | s2eco-dp_hd_ctl | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_eshim_rx-3057054 | s2eco-dp_hd_spn_eshim_rx | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_st_m-3052719 | s2eco-dp_hd_st_m | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-1305302 | s2eco-dp_hd_st_n3_turn | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_turn_a-3066750 | s2eco-dp_hd_turn_a | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_turn_b-3063027 | s2eco-dp_hd_turn_b | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 33.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 29.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 28, 'NO-DATA': 17, 'KEEP': 11, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 49.2 | last meaningful line 20.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 44.7 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 16.4 | last meaningful line 14.8 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 48.6 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 15.0 | last meaningful line 12.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:87804 -> 10:47379 | GRT-LABEL: DESIGN-FAIL: overflow 47379 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 68.6 | grt rounds 3 overflow 5:75981 -> 10:54532 -> 15:46166 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1544535 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 3.3 | last meaningful line 2.3 h ago (1518/2531 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.2 | last meaningful line 4.5 h ago (1399/2414 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-300849-14081 | 300849 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3536083 | s2eco-dp_kv3_pv_v6n | - | 3.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t29-3855680 | s2eco-dp_ot_s81sl_leaf__t29 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1916641_tt_30749 | so_1916641_tt_30749 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3542423-8417 | 3542423 | landing | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3555653-31847 | 3555653 | macros_only_5 | 0.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3585425-20654 | 3585425 | deck_pin | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_2_route | 11.4 | drt_violations best 149642 last 149642 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | 5_2_route | 6.4 | drt_violations best 133072 last 133072 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 6.1 | last meaningful line 0.2 h ago (375/376 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1686079 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 5.5 | last meaningful line 4.3 h ago (1519/2534 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 16.9 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-4056960-0-digest | ot-rb-4056960-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc14 | so_626937_ff_84976 | so_626937_ff_84976 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_626937_tt_84976 | so_626937_tt_84976 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 3_4_place_resized | 10.0 | last meaningful line 2.0 h ago (654/654 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | abstract_exact | 14.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | abstract_exact | 16.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1375836-32724 | 1375836 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1773931-25534 | 1773931 | abstract_exact | 0.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-183613 | s2eco-dp_kv3_pv_v6n | - | 6.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2773499_ff_89162 | so_2773499_ff_89162 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2773499_tt_89162 | so_2773499_tt_89162 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3399218_pg_75043 | so_3399218_pg_75043 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3427262_ff_68227 | so_3427262_ff_68227 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3427262_tt_68227 | so_3427262_tt_68227 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 19.2 | drt_violations best 72100 last 72100 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 6_report | 14.8 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (193/193 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v2e-4017689 | s2eco-dp_kv3_pv_v2e | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-3133097 | s2eco-dp_kv3_pv_v3ne | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.8 | last meaningful line 0.0 h ago (9200/9200 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.7 | last meaningful line 0.1 h ago (9208/9208 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_2_route | 9.7 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 6_report | 9.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 10.8 | last meaningful line 4.5 h ago (446/1463 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 3.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4123853-19645 | 4123853 | run | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_4082086_ff_70016 | so_4082086_ff_70016 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_4082086_tt_70016 | so_4082086_tt_70016 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 52.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 73.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 11.8 | overflow best 0.2978 last 0.5908 rows 176 | before-window best 0.6396, window best 0.2978 | PROGRESS: overflow improved 53.4 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.2 | last meaningful line 9.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 9.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.2 | last meaningful line 11.5 h ago (90/90 lines) | PROGRESS: computing (1 cores), quiet 11.5 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.1 | last meaningful line 9.5 h ago (95/95 lines) | PROGRESS: computing (1 cores), quiet 9.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 13.1 | last meaningful line 11.5 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 11.51 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 9.2 | last meaningful line 0.3 h ago (15542/15542 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | abstract_exact_cuts | 8.7 | last meaningful line 2.2 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 19.5 | drt_violations best 149143 last 149143 rows 1 | before-window best 149143, window best 149143 | PROGRESS: drt_violations: active iteration at 49209 < best completed total 149143 (in-iter |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 8.3 | drt_violations best 4009 last 4009 rows 10 | before-window best 216016, window best 4009 | PROGRESS: drt_violations improved 98.1 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

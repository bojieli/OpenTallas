# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 3, 'YOUNG': 21, 'NO-DATA': 13, 'KEEP': 10, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 50.4 | last meaningful line 20.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.4 | last meaningful line 12.8 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 14.4 | last meaningful line 12.8 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 17.6 | last meaningful line 16.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 49.9 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.2 | last meaningful line 13.3 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | 5_1_grt | 9.2 | grt rounds 3 overflow 5:87804 -> 10:47379 -> 15:28645 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 69.8 | grt rounds 3 overflow 5:75981 -> 10:54532 -> 15:46166 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v2e-217576 | kv3_pv_v2e | 5_1_grt | 0.2 | grt rounds 2 overflow 5:33718 -> 10:2277 | GRT-LABEL: DESIGN-FAIL: overflow 2277 at round 10 > 1000 |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1544535 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 4.5 | last meaningful line 3.5 h ago (1518/2533 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 45.9 | last meaningful line 0.2 h ago (1273/1273 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v3e-300447 | s2eco-dp_kv3_pv_v3e | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3536083 | s2eco-dp_kv3_pv_v6n | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1916641_short_2415c70a2a | so_1916641_short_2415c70a2a | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_4167676_ff_28889 | so_4167676_ff_28889 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_4167676_tt_28889 | so_4167676_tt_28889 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1065065-1958 | 1065065 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1068779-10206 | 1068779 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1072468-8355 | 1072468 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1182144-32494 | 1182144 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | acl-1242718 | acl | s2close.queue | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 5_1_grt | 10.4 | last meaningful line 0.3 h ago (411/415 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | 5_2_route | 7.7 | drt_violations best 68 last 68 rows 9 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 7.4 | drt_violations best 293243 last 293243 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1686079 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 6.8 | last meaningful line 5.5 h ago (1519/2536 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc7 | acl-2952463 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 3_5_place_dp | 11.2 | last meaningful line 0.5 h ago (108/108 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-4175290-0-digest | ot-rb-4175290-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | abstract_exact | 16.1 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (193/193 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-4099922-4435 | 4099922 | abstract_exact | 0.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-3133097 | s2eco-dp_kv3_pv_v3ne | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 5_1_grt | 9.0 | last meaningful line 0.2 h ago (241/241 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 5_1_grt | 9.0 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | generate_abstract | 10.3 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 4.4 |  | NO-DATA: no log found |  |
| intel2 | so_4046092_short_3c1202c8b6 | so_4046092_short_3c1202c8b6 | generate_abstract | 0.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1287844-12937 | 1287844 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-368291 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 54.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 75.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 13.0 | overflow best 0.2964 last 0.309 rows 212 | before-window best 0.6396, window best 0.2964 | PROGRESS: overflow improved 53.7 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.5 | last meaningful line 11.0 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 11.01 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.4 | last meaningful line 10.8 h ago (95/95 lines) | PROGRESS: computing (1 cores), quiet 10.78 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 7.5 | last meaningful line 5.8 h ago (1399/2416 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_2_route | 12.7 | drt_violations best 149642 last 149642 rows 1 | before-window best 149642, window best 149642 | PROGRESS: drt_violations: active iteration at 50957 < best completed total 149642 (in-iter |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 20.8 | drt_violations best 14778 last 14778 rows 2 | before-window best 149143, window best 14778 | PROGRESS: drt_violations improved 90.1 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 9.6 | drt_violations best 1878 last 1878 rows 14 | before-window best 216016, window best 1878 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 20.4 | drt_violations best 477 last 684 rows 18 | before-window best 393415, window best 477 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_2_route | 11.0 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 12.1 | last meaningful line 5.8 h ago (446/1465 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

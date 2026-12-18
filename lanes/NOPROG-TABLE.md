# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 2, 'NO-DATA': 56, 'YOUNG': 36, 'KEEP': 30, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 32.4 | last meaningful line 20.1 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 27.9 | last meaningful line 15.8 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 26.2 | overflow best 0.2228 last 0.5016 rows 4383 | before-window best 0.2228, window best 0.3889 | NO-PROGRESS: overflow best 0.3889 vs 0.2228 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 61.6 | last meaningful line 28.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 28.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 39.2 | last meaningful line 23.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 31.9 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 31.8 | overflow best 0.3003 last 0.4451 rows 4289 | before-window best 0.3003, window best 0.3877 | NO-PROGRESS: overflow best 0.3877 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 51.8 | grt rounds 4 overflow 5:68761 -> 10:54344 -> 15:46446 -> 20:45464 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:5599 -> 10:2336 | GRT-LABEL: DESIGN-FAIL: overflow 2336 at round 10 > 1000 |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-605710 | s2eco-dp_kv3_pv_v6n | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_705112_ff_15870 | so_705112_ff_15870 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_705112_tt_15870 | so_705112_tt_15870 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2110085_ff_96153 | so_2110085_ff_96153 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2110085_tt_96153 | so_2110085_tt_96153 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | condescending_euler | condescending_euler | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | determined_mayer | determined_mayer | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dplhang2-neg_nochan | dplhang2-neg_nochan | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dplhang2-neg_wide | dplhang2-neg_wide | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | eloquent_lamport | eloquent_lamport | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | eloquent_taussig | eloquent_taussig | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | friendly_vaughan | friendly_vaughan | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | gifted_lovelace | gifted_lovelace | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | jovial_keller | jovial_keller | truth | 0.5 |  | NO-DATA: empty log |  |
| epyc14 | lucid_swirles | lucid_swirles | truth | 0.5 |  | NO-DATA: empty log |  |
| epyc14 | otc-3831454-17842 | 3831454 | route | 0.4 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3850769-6361 | 3850769 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | peaceful_archimedes | peaceful_archimedes | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | pedantic_nightingale | pedantic_nightingale | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | priceless_moore | priceless_moore | truth | 0.5 |  | NO-DATA: empty log |  |
| epyc14 | recursing_jemison | recursing_jemison | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | relaxed_hofstadter | relaxed_hofstadter | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_110190_short_40ef808068 | so_110190_short_40ef808068 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_169527_short_ae1455c4bf | so_169527_short_ae1455c4bf | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_171857_short_846df5ca9b | so_171857_short_846df5ca9b | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_444520_short_1eb7d79a16 | so_444520_short_1eb7d79a16 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_55470_short_bd8f632c26 | so_55470_short_bd8f632c26 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_570116_short_362766d5e3 | so_570116_short_362766d5e3 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_619771_short_3f96c1f9aa | so_619771_short_3f96c1f9aa | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_621227_short_b9f534315a | so_621227_short_b9f534315a | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | vibrant_tharp | vibrant_tharp | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | ap-ageom-kw-kv3-pv-v2e-dump-631707 | kv3-pv-v2e-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | cool_ishizaka | cool_ishizaka | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 4_1_cts | 2.5 | last meaningful line 1.0 h ago (19953/19953 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 4_1_cts | 2.8 | last meaningful line 0.9 h ago (19887/19887 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1326399 | kv3_hub_Wi | 3_3_place_gp | 2.6 | overflow best 0.0988 last 0.0988 rows 46 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-3549774 | kv3_pv_v2ne | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-3047211 | kv3_pv_v3 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-3543787 | kv3_pv_v4n | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 19.3 | last meaningful line 3.2 h ago (1394/2403 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | gifted_murdock | gifted_murdock | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | hungry_hertz | hungry_hertz | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | otc-1117114-23168 | 1117114 | drc_before | 0.9 | last meaningful line 0.7 h ago (207/207 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1119032-30677 | 1119032 | drc_before | 0.9 | last meaningful line 0.7 h ago (207/207 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | sad_keldysh | sad_keldysh | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | vigorous_margulis | vigorous_margulis | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | zealous_shockley | zealous_shockley | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-1371896 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | blissful_lamport | blissful_lamport | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | bold_noether | bold_noether | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | condescending_shannon | condescending_shannon | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 1.0 h ago (138/138 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 1_2_yosys | 1.8 | last meaningful line -0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.7 h ago (133/133 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 2.4 | last meaningful line 0.8 h ago (324/329 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-506925 | dsdv_slice_c1x_C__t9 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (1252/1252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | selrange | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.4 | overflow best 0.6966 last 0.9508 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-849450 | kv3_pv_v2e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-891833 | kv3_pv_v3n | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-1119887 | kv3_pv_v3ne | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1278160 | kv3_pv_v4e | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t72-641130 | ot_s81sl_leaf__t72 | 5_1_grt | 2.5 | last meaningful line 2.0 h ago (347/1366 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.7 | last meaningful line 2.3 h ago (331/1342 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | happy_pike | happy_pike | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | heuristic_lamport | heuristic_lamport | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | inspiring_jennings | inspiring_jennings | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | laughing_beaver | laughing_beaver | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | nifty_ganguly | nifty_ganguly | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1323191-26864 | 1323191 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-250723-28292 | 250723 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (13/13 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-4114212-30578 | 4114212 | base.drc | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | pensive_jennings | pensive_jennings | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 2.6 | last meaningful line 2.3 h ago (10/10 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | stoic_keldysh | stoic_keldysh | truth | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | upbeat_jemison | upbeat_jemison | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2679347-12029 | 2679347 | shorts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2792742-14972 | 2792742 | deck_pin | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2936258-12431 | 2936258 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-426169-800 | 426169 | witness | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 57.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 56.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2604993-24696 | 2604993 | merged_19 | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2697446-25696 | 2697446 | parent_only_21 | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2716664-24882 | 2716664 | merged_36 | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2736918-3282 | 2736918 | merged_38 | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2996877-7697 | 2996877 | merged_8 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3025493-30552 | 3025493 | merged_36 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3052504 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3099012 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2000898-31322 | 2000898 | macros_only_34 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2045578-22743 | 2045578 | merged_0 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2057164-8443 | 2057164 | merged_17 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2119167-27682 | 2119167 | macros_only_36 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2120016-12364 | 2120016 | macros_only_36 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2131839-24959 | 2131839 | deck_pin | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2150747-30064 | 2150747 | macros_only_34 | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2330726-27876 | 2330726 | macros_only_26 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 13.0 | drt_violations best 1499 last 1975 rows 23 | before-window best 2105, window best 1499 | PROGRESS: drt_violations improved 28.8 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 12.4 | last meaningful line 0.4 h ago (1321/1321 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 35.1 | last meaningful line 20.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 5_2_route | 15.5 | drt_violations best 8903 last 8903 rows 4 | before-window best 401117, window best 8903 | PROGRESS: drt_violations improved 97.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

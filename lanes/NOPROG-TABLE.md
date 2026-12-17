# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 3, 'YOUNG': 99, 'NO-DATA': 18, 'KEEP': 16, 'PROGRESS': 26}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 36.6 | last meaningful line 23.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 14.2 | last meaningful line 14.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:89002 -> 10:36952 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:40000 -> 10:12188 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 26.8 | grt rounds 4 overflow 5:62363 -> 10:54938 -> 15:46278 -> 20:45697 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-2371390 | acl | s2close.queue | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 4_1_cts | 7.7 | last meaningful line 0.0 h ago (6884/6884 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 7.0 | last meaningful line 0.0 h ago (7180/7181 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 7.3 | last meaningful line 3.5 h ago (51/51 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | 3_4_place_resized | 4.4 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (8466/8467 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3859742 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-1967745 | kv3_pv_v2ne | 5_1_grt | 3.5 | last meaningful line 0.8 h ago (362/1381 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-2210518 | kv3_pv_v3 | 5_1_grt | 3.4 | last meaningful line 0.8 h ago (366/1379 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3426977 | kv3_pv_v4ne | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (363/1378 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 6.8 | drt_violations best 100409 last 100409 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_2_route | 2.4 | last meaningful line 0.3 h ago (349/350 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3022703 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-2005004 | ot_s81sl_leaf__t72 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 6.4 | last meaningful line 4.5 h ago (83/83 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.4 | last meaningful line 4.8 h ago (86/86 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.9 | last meaningful line 1.0 h ago (145/145 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.2 | last meaningful line 0.0 h ago (1521/1521 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 4.6 | last meaningful line 3.0 h ago (2302/2302 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-444665-25714 | 444665 | place | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-451543-3856 | 451543 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 4.1 | last meaningful line 0.1 h ago (459/459 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 3.5 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.7 | last meaningful line 0.8 h ago (258/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 4_1_cts | 7.0 | last meaningful line 0.0 h ago (6852/6852 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 9.5 | last meaningful line 0.1 h ago (333/335 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 6.7 | last meaningful line 5.0 h ago (359/1380 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (1338/2347 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2940828-288 | 2940828 | def | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3154450-9288 | 3154450 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3226991-30140 | 3226991 | drv | 0.2 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-bk_sel__t2-2150081 | s2eco-bk_sel__t2 | route | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 3.2 | last meaningful line 0.2 h ago (461/461 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | so_2125330_ff_46397 | so_2125330_ff_46397 | sta | 1.1 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_2125330_tt_46397 | so_2125330_tt_46397 | sta | 1.1 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 6_report | 10.7 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1901079-28065 | 1901079 | restart | 2.8 | last meaningful line 0.0 h ago (1565/1565 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-3146541-7670 | 3146541 | before | 0.7 | last meaningful line 0.5 h ago (216/216 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3427283-24037 | 3427283 | route | 0.2 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3551203-29261 | 3551203 | route | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3556105-22234 | 3556105 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3180543_short_0bd8c111c7 | so_3180543_short_0bd8c111c7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3556654_ff_60550 | so_3556654_ff_60550 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3556654_tt_60550 | so_3556654_tt_60550 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 7.0 | last meaningful line 1.8 h ago (6758/6758 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 7.3 | last meaningful line 0.1 h ago (7239/7239 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1317833 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.2 h ago (94/94 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 4.8 | last meaningful line 1.0 h ago (6097/6097 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.6 | last meaningful line 1.8 h ago (6113/6113 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1535346 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.3 | repair_Remaining best 316687 last 316687 rows 135 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 12.5 | last meaningful line 3.3 h ago (332/1341 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (341/342 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 8.5 | drt_violations best 170812 last 170812 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | generate_abstract | 12.3 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 23.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3484524-16009 | 3484524 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9835 last 0.9835 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | otc-3574396-25258 | 3574396 | do | 0.2 | last meaningful line 0.0 h ago (1338/1338 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3707021-30120 | 3707021 | do | 0.2 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 1.3 | last meaningful line 0.2 h ago (443/443 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 2.3 | last meaningful line 0.2 h ago (451/451 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2721073_short_32f18cae4d | so_2721073_short_32f18cae4d | generate_abstract | 0.6 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.7 | last meaningful line 0.5 h ago (376/377 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.4 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.8 | overflow best 0.3003 last 0.3201 rows 205 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 7.3 | overflow best 0.298 last 0.3117 rows 229 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.0 | overflow best 0.3033 last 0.5451 rows 107 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 6.5 | overflow best 0.2942 last 0.3052 rows 200 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 6.1 | last meaningful line 0.2 h ago (463/463 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 1.9 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-978660 | s2eco-ot_s81sl_leaf__t50 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3019221_short_371c1981f1 | so_3019221_short_371c1981f1 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2711628 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-2223994 | s2eco-dp_kv3_pc_v3 | route | 1.4 | last meaningful line 0.1 h ago (551/551 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2161919 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.1 | last meaningful line 5.3 h ago (290/311 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 2.8 | repair_Remaining best 69239 last 69239 rows 328 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1043721 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.0 | overflow best 0.6651 last 0.6651 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-814360 | dsdv_slice_iq_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-1647041 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 0.8 | repair_Remaining best 281052 last 281052 rows 107 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | rtl_lint | 1.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-4013169 | dsdv_slice_lepw_mus_C__t1 | selrange | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_hgi_v8-303676 | kv3_hgi_v8 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (1329/1329 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3470735 | kv3_hgi_v8 | 3_3_place_gp | 0.4 | overflow best 0.1405 last 0.1405 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-sle_su_c-539408 | sle_su_c | 3_3_place_gp | 1.3 | overflow best 0.1936 last 0.1936 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-103592 | slw_su_c | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-1674926 | slw_su_c | 3_3_place_gp | 0.8 | overflow best 0.4236 last 0.4242 rows 10 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 2.2 | last meaningful line 0.2 h ago (360/361 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2659051 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1184285-475 | 1184285 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1248796-28089 | 1248796 | do | 1.0 | repair_Remaining best 144928 last 144928 rows 188 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 0.8 | last meaningful line 0.8 h ago (51/51 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-218694-22223 | 218694 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-2432198-15286 | 2432198 | do | 0.6 | last meaningful line 0.2 h ago (645/645 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3262923-11252 | 3262923 | do | 0.5 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-366378-5373 | 366378 | 3_3_place_gp | 1.3 | overflow best 0.1988 last 0.1988 rows 79 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 5.1 | last meaningful line 0.0 h ago (146/147 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | so_1097123_ff_59141 | so_1097123_ff_59141 | resume_fp | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1097123_tt_59141 | so_1097123_tt_59141 | resume_fp | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3692931 | col_h9_r0_p1__t1 | 5_2_route | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1124704-6260 | 1124704 | merged_1 | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-237816-5703 | 237816 | merged_38 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-239441-12034 | 239441 | merged_34 | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4093192-3167 | 4093192 | shorts | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 32.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 31.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 23.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 36.8 | last meaningful line 1.8 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 7.5 | last meaningful line 0.1 h ago (495/495 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 5_2_route | 8.9 | drt_violations best 0 last 0 rows 10 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.9 | last meaningful line 0.3 h ago (1282/1282 lines) | PROGRESS: log still growing |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 6.7 | last meaningful line 0.0 h ago (1601/1601 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 9.9 | last meaningful line 0.0 h ago (7850/7850 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.9 | last meaningful line 6.3 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.2 | last meaningful line 10.5 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 10.53 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.6 | repair_Violations best 436346 last 436346 rows 56 | before-window best 4.60625e+06, window best 436346 | PROGRESS: repair_Violations improved 90.5 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 7.5 | repair_Violations best 549667 last 549667 rows 59 | before-window best 947437, window best 549667 | PROGRESS: repair_Violations improved 42.0 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 6.9 | last meaningful line 0.2 h ago (484/484 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 7.4 | last meaningful line 0.4 h ago (490/490 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 7.4 | last meaningful line 0.2 h ago (488/488 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 7.4 | last meaningful line 0.4 h ago (490/490 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-281975-2397 | 281975 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (6439/6439 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 6.5 | last meaningful line 0.2 h ago (481/481 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 7.1 | last meaningful line 0.4 h ago (482/482 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 72, 'NO-DATA': 33, 'KEEP': 9, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 33.9 | last meaningful line 20.9 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3405756-725 | 3405756 | run | 26.9 | repair_TNS best 216870 last 216870 rows 4 | before-window best 219184, window best 216870 | NO-PROGRESS: repair_TNS best 216870 vs 219184 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 16.1 | last meaningful line 16.0 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 15.4 | last meaningful line 15.3 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 94.9 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | acl-3887503 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_hub_Eo-2430034 | kv3_hub_Eo | 3_3_place_gp | 1.8 | overflow best 0.5109 last 0.7909 rows 57 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_3_place_gp | 4.0 | overflow best 0.0989 last 0.0989 rows 46 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-905219 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.5475 last 0.5475 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-2930835 | kv3_pv_v1e | 2_4_floorplan_pdn | 1.5 | last meaningful line 1.3 h ago (398/398 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-2096609 | kv3_pv_v7e | stage1 | 2.3 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-359215 | ot_s81sl_leaf__t3 | 3_3_place_gp | 3.8 | overflow best 0.298 last 0.5881 rows 626 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-1004327-16875 | 1004327 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (27/27 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1045088-11613 | 1045088 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (12/12 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1098583-4928 | 1098583 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1609877-12900 | 1609877 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-1744378-31879 | 1744378 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1799504-13495 | 1799504 | stage1 | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-1492028 | s2eco-dp_hd_lep0N | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2938524 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3438369 | s2eco-dp_kv3_pc_v1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1124868_ff_34918 | so_1124868_ff_34918 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (26/26 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_1124868_tt_34918 | so_1124868_tt_34918 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (26/26 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_2006650_ff_86321 | so_2006650_ff_86321 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2006650_tt_86321 | so_2006650_tt_86321 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-401064 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-914702 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-977156-19005 | 977156 | apply | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4056994_pg_14444 | so_4056994_pg_14444 | pg_check | 0.7 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ap-render-dpkit-kv3_hg_v1__r8dffc461a-3274923-127050 | ap-render-dpkit-kv3_hg_v1__r8dffc461a-3274923 | dump | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | stage1 | 14.3 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 16.2 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 5.2 | last meaningful line 0.3 h ago (440/441 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 5.1 | drt_violations best 64454 last 64454 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 4.6 | last meaningful line 2.0 h ago (352/1371 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2952511-2418 | 2952511 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3970016-8356 | 3970016 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-3998402-3628 | 3998402 | stage1 | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | s81lane-bksel-fin | s81lane-bksel-fin | bkfin | 0.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_4044713_ff_92331 | so_4044713_ff_92331 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_4044713_tt_92331 | so_4044713_tt_92331 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | acl-2293395 | acl | s2close.queue | 1.5 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2595171 | cbf_q00_s2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3211747 | dsdv_slice_c1x_C__t9 | 5_1_grt | 3.9 | last meaningful line 1.3 h ago (1377/2387 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 5_1_grt | 4.6 | last meaningful line 1.0 h ago (422/1435 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | stage1 | 5.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 5.2 | drt_violations best 9472 last 9472 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2408416 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3168575-31624 | 3168575 | stats_before | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 9.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3199675 | s2eco-dp_kv3_pve | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 4.1 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 4.1 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 5.4 | last meaningful line 5.3 h ago (71/71 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 6_report | 15.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | s2close.queue | 20.6 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 21.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 21.2 | last meaningful line 0.9 h ago (7/7 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 14.1 | last meaningful line 1.8 h ago (336/336 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | ot-rb-3735132-0-digest | ot-rb-3735132-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-49902-0-digest | ot-rb-49902-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-502173-23653 | 502173 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-782784-30748 | 782784 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 6.0 | last meaningful line 5.8 h ago (8/8 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | otc-817706-29987 | 817706 | winroute | 0.1 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-856776-24756 | 856776 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-100263 | s2eco-dp_kv3_pv | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_370060_short_327eaf6651 | so_370060_short_327eaf6651 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_658171_ff_95313 | so_658171_ff_95313 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_658171_tt_95313 | so_658171_tt_95313 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_755842_short_e678189733 | so_755842_short_e678189733 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3840345 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 1.3 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | generate_abstract | 18.6 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 6_report | 5.3 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6414 last 0.6414 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 4.3 | last meaningful line 1.3 h ago (409/1416 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1164874 | kv3_pv_v3e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7455/7455 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.6 | last meaningful line 4.5 h ago (71/71 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1500743-9480 | 1500743 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2091788-24013 | 2091788 | drc_before | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 5.5 | last meaningful line 5.5 h ago (203/203 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 5.2 | last meaningful line 5.0 h ago (10/10 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | otc-778429-20269 | 778429 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 11.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-190551 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-2418558 | s2eco-eng__t1 | route | 3.3 | last meaningful line 0.1 h ago (467/467 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | so_1479687_short_eae410242e | so_1479687_short_eae410242e | generate_abstract | 0.3 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_783981_short_acde975c90 | so_783981_short_acde975c90 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 4.0 | last meaningful line 3.2 h ago (1289/2302 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-857915-31608 | 857915 | stage1x.ot | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 16.2 | grt_hold_TNS best 1.2285e+06 last 1.2285e+06 rows 46 | before-window best 1.88288e+06, window best 1.2285e+06 | PROGRESS: grt_hold_TNS improved 34.8 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 12.2 | last meaningful line 0.1 h ago (591/591 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 11.1 | last meaningful line 11.0 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 11.01 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 9.1 | last meaningful line 9.0 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 26.9 | grt_hold_TNS best 625104 last 625104 rows 52 | before-window best 767867, window best 625104 | PROGRESS: grt_hold_TNS improved 18.6 % in window |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | abstract_exact | 11.8 | last meaningful line 0.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 9.8 | last meaningful line 7.5 h ago (303/1320 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 24.4 | grt_hold_TNS best 786655 last 786655 rows 33 | before-window best 920980, window best 786655 | PROGRESS: grt_hold_TNS improved 14.6 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 5.5 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 44.2 | last meaningful line 9.4 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 9.38 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 9.1 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1.08 cores), quiet 7.45 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 159, 'NO-DATA': 16, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:4989 -> 10:1420 | GRT-LABEL: DESIGN-FAIL: overflow 1420 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 1.7 | grt rounds 3 overflow 5:10641 -> 10:5707 -> 15:3363 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 2.2 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3555883 | cbn_q01 | 3_3_place_gp | 0.3 | overflow best 0.1661 last 0.1671 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-eng__t1-3798270 | eng__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3535/3536 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Ei-3123145 | kv3_hub_Ei | 3_3_place_gp | 0.6 | overflow best 0.3253 last 0.3486 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | drd_head_24ed_cong_drt | drd_head_24ed_cong_drt | drt | 1.4 | last meaningful line 0.0 h ago (729/729 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2886099-1487 | 2886099 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2224106 | col_h10_r1__t1 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_2_tapbal_grt | 1.5 | last meaningful line 0.1 h ago (58/60 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (300/301 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Ei-673074 | kv3_hub_Ei | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.2024 last 0.2024 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.2022 last 0.2022 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.1921 last 0.1921 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4932/4932 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dproto-s81-c085_r3-otclk | dproto-s81-c085_r3-otclk | tt_proof2 | 0.4 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dr-s81-kit | dr-s81-kit | kit | 0.3 | last meaningful line 0.0 h ago (9983/9983 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6980/6980 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-2816278 | coll_ft | generate_abstract | 2.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-eng__t1-1149253 | eng__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | postcts_gate_TT | 2.4 | last meaningful line -0.0 h ago (3223/3223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (268/1292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 5_2_route | 2.4 | drt_violations best 12679 last 12679 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r889141819-392436 | kv3_hg_v1__r889141819 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6654/6655 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | 3_3_place_gp | 0.1 | overflow best 0.8465 last 0.8536 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-serdes__t14-18069 | serdes__t14 | 3_3_place_gp | 1.0 | overflow best 0.1954 last 0.1997 rows 118 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (8744/8744 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (8367/8367 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3038/3038 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3024/3025 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (1443/1443 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2550/2550 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (12420/12420 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8600/8600 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | drd_head_24ed_c_face_drt | drd_head_24ed_c_face_drt | drt | 0.1 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drdfull_full3_head_24ed_drt | drdfull_full3_head_24ed_drt | drt | 0.2 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7329/7329 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7323/7323 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 2.8 | drt_violations best 101204 last 101204 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1101559 | cbn_q01 | 3_3_place_gp | 0.8 | overflow best 0.4238 last 0.4238 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5898/5898 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | postcts_gate_FF | 1.4 | last meaningful line 0.0 h ago (16656/16656 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 2.4 | repair_TNS best 13609.1 last 13609.1 rows 6 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6758/6758 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (299/1303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-1328831 | kv3_hgi_v1 | 3_4_place_resized | 0.6 | repair_Remaining best 22556 last 22556 rows 108 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v4-1337514 | kv3_hgi_v4 | 3_3_place_gp | 0.6 | overflow best 0.5489 last 0.5489 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v8-1381541 | kv3_hgi_v8 | 3_3_place_gp | 0.6 | overflow best 0.2649 last 0.2649 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 2_1_floorplan | 0.7 | repair_Viol best 3382 last 3382 rows 117 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3757978 | kv3_hub_Wo | 3_4_place_resized | 1.5 | last meaningful line 0.2 h ago (362/362 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1685529 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.6852 last 0.6852 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | 3_3_place_gp | 0.5 | overflow best 0.6547 last 0.6547 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.2215 last 0.2215 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.2017 last 0.2017 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3835031 | kv3_pv_v12e | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (338/338 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-185417 | kv3_pv_v3n | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4150/4150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4380/4380 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7141/7141 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5539/5539 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | eco2-base-1334518 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | fdqrr002j_7b32-kit | fdqrr002j_7b32-kit | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-2278986-20698 | 2278986 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2397536-29245 | 2397536 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2470168-8933 | 2470168 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | tt_setup_repair_grt | 2.2 | repair_Viol best 276 last 276 rows 123 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-eng__t1-655732 | eng__t1 | 3_3_place_gp | 0.5 | overflow best 0.2136 last 0.2136 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-1385709 | iqf__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9977 last 0.9977 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cl2862d491-445604 | kv3_hgi_v2 | 3_3_place_gp | 0.6 | overflow best 0.1947 last 0.1995 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-3996975 | seqhost__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-2595131 | sle_fw_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (7719/7719 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3863/3863 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3999131 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9641 last 0.9641 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.7 | last meaningful line 2.0 h ago (45/45 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (50/50 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 0.9 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-386402 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | eco2-fin-1709020 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1340777-26213 | 1340777 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ap-ageom-kw-kv3-pv-v7-dump-185379 | kv3-pv-v7-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 1_2_yosys | 1.4 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 2.3 | repair_TNS best 13259.8 last 13259.8 rows 929 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3526655 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 0.6 | overflow best 0.6266 last 0.6266 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-3319463 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 0.7 | overflow best 0.3587 last 0.3587 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r81da466fe-3326681 | kv3_hg_v1p3__r81da466fe | 3_3_place_gp | 0.7 | overflow best 0.4789 last 0.4789 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (7534/7534 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-3305763 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 0.7 | overflow best 0.4901 last 0.4901 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-3449334 | kv3_hg_v1p4 | 3_3_place_gp | 0.6 | overflow best 0.5413 last 0.5413 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p5-3120355 | kv3_hg_v1p5 | 3_3_place_gp | 0.8 | overflow best 0.0989 last 0.0989 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p6-2957769 | kv3_hg_v1p6 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v3-3104413 | kv3_hg_v3 | 3_3_place_gp | 0.8 | overflow best 0.2077 last 0.3036 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6216/6216 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 1.4 | last meaningful line 1.0 h ago (1426/1426 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3794444 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.219 last 0.219 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2226352 | kv3_pv_v3 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5-2000689 | kv3_pv_v5 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6865/6865 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-native59-1953656 | native59 | 3_4_place_resized | 1.3 | last meaningful line 0.2 h ago (340/340 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-13181 | sle_hc0 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8560/8560 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6075/6075 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5076/5076 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | hat_gate_before_TT | 1.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (7131/7131 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | tt_setup_measure | 2.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (10014/10014 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (9492/9492 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (1708/1746 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3851710-5813 | 3851710 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3900229-20939 | 3900229 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6724/6724 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-2939859 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1829362 | serdes__t15 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.4357 last 0.4357 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-serdes__t16-1839212 | serdes__t16 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.2909 last 0.2909 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-serdes__t1__clb45db5be-1844496 | serdes__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-2250090 | sle_fw_v1 | 3_3_place_gp | 0.8 | overflow best 0.2056 last 0.2056 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (7911/7911 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (7431/7431 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (8048/8048 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (2140/2188 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7325/7325 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (3921/3921 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (289/496 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (8805/8805 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | drdfull_full4_kv_c0d7_drt | drdfull_full4_kv_c0d7_drt | drt | 0.2 | last meaningful line 0.1 h ago (1417/1417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | headc-mgd-lepw | headc-mgd-lepw | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| intel1 | otc-2872369-12472 | 2872369 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-gunit__t1-3126796 | gunit__t1 | 3_3_place_gp | 0.4 | overflow best 0.3401 last 0.3401 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_3_place_gp | 0.8 | overflow best 0.2066 last 0.2066 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_3_place_gp | 0.8 | overflow best 0.0984 last 0.0984 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_3_place_gp | 0.8 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-1879879 | kv3_pv_v2n | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-984715 | kv3_pv_v5e | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5ne-1152760 | kv3_pv_v5ne | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1173792 | sle_st_b_v1 | 3_3_place_gp | 0.7 | overflow best 0.7021 last 0.7021 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t27-1991870 | slice_station__t27 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-4176268 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.5 | overflow best 0.3077 last 0.5125 rows 234 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2563 last 0.2563 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-172824 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.5 | overflow best 0.1926 last 0.1926 rows 49 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.7 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.1 | overflow best 0.7698 last 0.7698 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | otc-3051653-21434 | 3051653 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3304518-7939 | 3304518 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-serdes__t12-78968 | serdes__t12 | 3_5_place_dp | 1.0 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | pregrt_ff_hold | 1.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair | 1.7 | repair_TNS best 0 last 0 rows 347 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 2.1 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |

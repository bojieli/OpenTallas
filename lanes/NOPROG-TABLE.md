# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 160, 'NO-DATA': 12, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:4989 -> 10:1420 | GRT-LABEL: DESIGN-FAIL: overflow 1420 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 1.2 | grt rounds 3 overflow 5:10641 -> 10:5707 -> 15:3363 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 1.7 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hub_Ei-3123145 | kv3_hub_Ei | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-1872116 | serdes__t13 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-3024687 | slice_station__t26 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drd_head_24ed_b_clk_drt | drd_head_24ed_b_clk_drt | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drd_head_24ed_clk_drt | drd_head_24ed_clk_drt | drt | 0.9 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | drd_head_24ed_cong_drt | drd_head_24ed_cong_drt | drt | 0.9 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | drdfull_full2_head_24ed_drt | drdfull_full2_head_24ed_drt | drt | 0.7 | last meaningful line 0.5 h ago (248/248 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2886099-1487 | 2886099 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (10568/10568 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3842/3843 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Ei-673074 | kv3_hub_Ei | 3_3_place_gp | 1.0 | overflow best 0.0997 last 0.0997 rows 48 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.0 | overflow best 0.9967 last 0.9967 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.0 | overflow best 0.9603 last 0.9603 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.0 | overflow best 0.9325 last 0.9325 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3630/3630 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3472/3473 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-1935296 | tt_ctlm | 3_3_place_gp | 0.1 | overflow best 0.6567 last 0.6567 rows 24 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-2816278 | coll_ft | 5_2_route | 1.7 | drt_violations best 18459 last 18459 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl_n-2486181 | hd_ctl_n | abstract_exact | 1.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (2060/2066 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 5_2_route | 1.9 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r889141819-392436 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_SD-2855568 | kv3_sys_SD | 6_report | 1.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-145499 | ot_s81sl_leaf__t24 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-78968 | serdes__t12 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-18069 | serdes__t14 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9604 last 0.9604 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (8659/8659 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8285/8285 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t51-4191903 | slice_station__t51 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t52-18529 | slice_station__t52 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (12298/12298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (4867/4867 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 2.3 | drt_violations best 101204 last 101204 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1101559 | cbn_q01 | 2_1_floorplan | 0.3 | repair_Viol best 6148 last 6148 rows 478 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | hat_gate_before_TT | 0.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1330/1795 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-1328831 | kv3_hgi_v1 | 2_1_floorplan | 0.1 | repair_Viol best 1094 last 1094 rows 699 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v4-1337514 | kv3_hgi_v4 | 1_synth | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v8-1381541 | kv3_hgi_v8 | 1_synth | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3757978 | kv3_hub_Wo | 3_3_place_gp | 1.0 | overflow best 0.0966 last 0.0966 rows 157 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.829 last 0.9016 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8305 last 0.8937 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12e-3835031 | kv3_pv_v12e | 3_3_place_gp | 0.9 | overflow best 0.1938 last 0.1938 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3n-185417 | kv3_pv_v3n | 3_3_place_gp | 0.7 | overflow best 0.5036 last 0.5036 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-3629390 | kv3_pv_v6n | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair | 1.2 | repair_TNS best 609.787 last 609.787 rows 104 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-1308510 | slw_st_a_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1440/1440 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-974259 | tt_ctlm | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | eco2-base-1334518 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | fdqrr002j_7b32-kit | fdqrr002j_7b32-kit | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1072700-12333 | 1072700 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1576847-3352 | 1576847 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-eng__t1-143293 | eng__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8084 last 0.8084 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-eng__t1-655732 | eng__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cl2862d491-445604 | kv3_hgi_v2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (1312/1312 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-3517810 | kv3_pc | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-3996975 | seqhost__t1 | 2_1_floorplan | 0.3 | repair_Viol best 2319 last 2319 rows 882 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-2595131 | sle_fw_v1 | 3_3_place_gp | 0.7 | overflow best 0.429 last 0.429 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (286/1293 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.6 | repair_Remaining best 327945 last 327945 rows 52 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1509464 | svc_hi_dsdv_svc_rs__t1_rs | 3_5_place_dp | 1.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3561055 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3999131 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.3 | repair_Viol best 4327 last 4327 rows 88 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.2 | last meaningful line 1.5 h ago (45/45 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.0 | overflow best 0.4464 last 0.4464 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.4 | overflow best 0.7237 last 0.7237 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | eco2-base-3700584 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | eco2-base-386402 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3769739-6739 | 3769739 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-661507-15089 | 661507 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | tt_setup_repair | 0.9 | repair_Violations best 266 last 384 rows 16 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 1.8 | repair_TNS best 85207.9 last 85207.9 rows 518 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3526655 | kv3_hg_v1__r88f4bfb40 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (463/463 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r8dffc461a-3319463 | kv3_hg_v1__r8dffc461a | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r81da466fe-3326681 | kv3_hg_v1p3__r81da466fe | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.3 | repair_Viol best 263 last 263 rows 187 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-3305763 | kv3_hg_v1p3__r8c662a835 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-3449334 | kv3_hg_v1p4 | 2_1_floorplan | 0.1 | repair_Viol best 430 last 430 rows 148 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p5-3120355 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p6-2957769 | kv3_hg_v1p6 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7282 last 0.7654 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v3-3104413 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (536/536 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 0.9 | last meaningful line 0.5 h ago (1426/1426 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.2053 last 0.2053 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2226352 | kv3_pv_v3 | 3_3_place_gp | 0.7 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4n-1360648 | kv3_pv_v4n | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5-2000689 | kv3_pv_v5 | 3_3_place_gp | 0.8 | overflow best 0.0966 last 0.0966 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v7-2095238 | kv3_pv_v7 | 3_3_place_gp | 0.8 | overflow best 0.0985 last 0.0985 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-native59-1953656 | native59 | 3_3_place_gp | 0.8 | overflow best 0.2681 last 0.2681 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-1926372 | sle_fw_v2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-13181 | sle_hc0 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8461/8461 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1940805 | sle_hc2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3506489 | sle_st_a_v2 | 2_1_floorplan | 0.1 | repair_Viol best 2348 last 2348 rows 943 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3994/3994 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-760725 | slw_fw_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6975/6976 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7205/7205 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-3591444 | slw_st_a_v2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (9680/9680 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (201/214 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2904447-14860 | 2904447 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2981530-26149 | 2981530 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | records_hd_2222600 | records_hd_2222600 | sta | 0.1 | last meaningful line 0.0 h ago (1718/1718 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.6449 last 0.6449 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv-1380548 | kv3_pv | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6259/6259 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_kv_leaf__t5-1848183 | ot_s81sl_kv_leaf__t5 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3910524 | serdes__t15 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1829362 | serdes__t15 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t16-1839212 | serdes__t16 | 2_2_floorplan_macro | 0.5 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-serdes__t1__clb45db5be-1844496 | serdes__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-2250090 | sle_fw_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5550/5550 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (7130/7130 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (7656/7656 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (1321/2045 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7211/7211 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3391/3391 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-2709049 | slice_station__t24 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t28-2701914 | slice_station__t28 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2312/2312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3019/3019 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v2__cle312294d-701465 | slw_fe_v2 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-2536460 | slw_st_a_v1 | 2_1_floorplan | 0.1 | repair_Viol best 2328 last 2328 rows 1120 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | drdfull_full2_kv_c0d7_drt | drdfull_full2_kv_c0d7_drt | drt | 0.4 | last meaningful line 0.3 h ago (1426/1426 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | headc-mgd-lepw | headc-mgd-lepw | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| intel1 | otc-2637425-5088 | 2637425 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2637427-26630 | 2637427 | extract | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2637429-1090 | 2637429 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2637431-13107 | 2637431 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2705100-291 | 2705100 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2707911-7475 | 2707911 | core | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2868 last 0.2868 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-1879879 | kv3_pv_v2n | 3_3_place_gp | 0.7 | overflow best 0.335 last 0.335 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t6-1679025 | ot_s81sl_leaf__t6 | 3_4_place_resized | 0.7 | repair_Remaining best 164017 last 164017 rows 62 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1173792 | sle_st_b_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t27-1991870 | slice_station__t27 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-4176268 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.0 | overflow best 0.3077 last 0.5427 rows 82 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-172824 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.0 | overflow best 0.6183 last 0.6183 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3091134 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3058151 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.2 | last meaningful line 0.3 h ago (45/45 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | happy_ramanujan | happy_ramanujan | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | tt_setup_repair | 1.2 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | tt_setup_repair | 0.5 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

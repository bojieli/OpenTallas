# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 19, 'NO-DATA': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 5.5 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_ctl_n-823728 | hd_ctl_n | 3_3_place_gp | 0.1 | overflow best 0.2027 last 0.2446 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-hd_host_e-766540 | hd_host_e | 3_4_place_resized | 0.1 | repair_Remaining best 13241 last 13241 rows 57 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | tt_setup_repair | 3.0 | repair_Violations best 16780 last 16821 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1041161 | slw_hc3 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1055090 | slw_su_l1 | 2_1_floorplan | 0.0 | repair_Viol best 1522 last 1522 rows 151 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | otc-656403-30617 | 656403 | merged_3 | 0.6 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-886421-15650 | 886421 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-902045-24652 | 902045 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-912243-15113 | 912243 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-hd_ctl-338080 | hd_ctl | 2_1_floorplan | 0.1 | repair_Viol best 947 last 947 rows 304 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-hd_lep0N_w-270328 | hd_lep0N_w | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-280381 | hd_serdes | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3518108 | sle_fw_v2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3612958 | sle_hc0 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3633680 | sle_stm_v1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-3451598 | slw_hc3 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3320177 | slw_fe_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-1142997 | hd_mesh | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-1325518 | slw_su_l1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-coll_core-1858490 | coll_core | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-1316405 | hd_spn_end | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1325787 | sle_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |

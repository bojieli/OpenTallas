- 2026-11-28 23:11 PST 2026-11-28 23:12 PST START QC-R3-STREET (sub-lane of QC-INT-R3): class C-STREET combined family row on QC 77f2 for sle_fe_v2, slw_sc_v2, sle_fw_v2 cl6740750e, slw_sc_v1 cl63e5a7a2 (+ sibling census incl slw_sc_v1 cl4590432d). Plan: census from plan data -> generator rule fix (private ot-tree-fork) -> PRECHECK -> place-only probe worst 1-2 -> 2 Opus reviews. ETA 11-29 12:00 PST.
- 2026-11-29 00:01 PST CENSUS 11-29 00:00 PST C-STREET QC 77f2 (130 types), cc PROP-STREET QC-INT-R3. Plan data + existing R6V4 route reports only, no new runs.
  Tool: street_lanes.py check (lane tree, intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/keep/street_lanes.py). Output: keep/census5_77f2.txt, json sha 9156b7abe4da. Model: kit-faithful per-bit routes (kit_istations normal_first / KIT-CHAN-1 channel; ft pin->bit sites->pin), 25-um bins. Thresholds calibrated on GOOD vs BAD siblings.
  CAUSE 1 FORM-MISS (fw; station chains piled on the normal_first leaf column). Chains match a sibling that already carries the VISQC-FEFW-1 channel form, but this type does not:
  - sle_fw_v2__cl6740750e: 15 chains match cl69f5e854. PVREV2 24k.
  - slw_fw_v2__cl8537f156: matches slw_fw_v1 cl592e3d37.
  - slw_fw_v2__cl8f84514c: 9 chains match slw_fw_v1 cl592e3d37. 4712 DRT @it10.
  CAUSE 2 SPINE+HUBLEG (fe; ft leg through the station fan). The hub spine at x311 stacks >=6k normal_first per-bit bits, and an ft slot with M5 has station rows on it:
  - sle_fe_v2: 10.5k b, x_su_l0_ctl 6 rows. 30.7k DRT; 19.8k in x300-350 y750-800.
  - slw_fe_v2__cle312294d: 9.1k b, cws3 + x_su_l0_ctl 5 rows. 21k @it5.
  - slw_fe_v1 x3 (cl95cd1d0c, cl08d14f0d, cldb4efe33): 8.6k b, 5 rows. 3448@10->8@60, 200@55, 4@50. Slow-converge risk.
  - SPINE only, no M5 ft rows (advisory): sle_fe_v1 x2, 8.9k b, cws3 M7-only. 1 DRT.
  - Clean: sle_fe_v3 (2.7k), slw_fe_v2__clf110fab2 (5.5k, 1 DRT).
  CAUSE 3 EDGE (bus turns along a hard-core edge). In core-N street y1499-1542, x250-475, the H ft bundles x_fe_stm_p1 / x_stm_fe_p1 / x_stm_fe (M6/M4, 544 b) run along the edge. They seat station rows there, at the NW corner where the N-S x_ctl_su_c_p1/p2 rows sit. Rule: ft-only H util >=1.25 in >=3 bins, with >=2 slots seated there:
  - sle_sc_v2: 37.6k. 17.5k marks in x250-300 y1500-1550 (ft_x_stm_fe_p1, ctl_su_c_p1).
  - slw_sc_v2: 35k. 16.2k in x300-350 y1500-1550 (ft_x_fe_stm_p1).
  - sle_sc_v1 x2: 28k/8.4k/2.8k.
  - slw_sc_v3: EDGE=2, no kit.
  - EDGE-RISK only: slw_sc_v1 x3 (cl4590432d 388@40 GOOD+named risk; cl5e017c6f 1357@20; cl63e5a7a2) and sle_sc_v3 (2 DRT). Model H at the core-top strip: v3 0.05 / v1 1.0-1.16 / v2 1.75-2.06.
  CAUSE 4 PILE: no separate class. The fw pile (ard_eo 512 b station at (236.8,748.8) + 12 chains) is CAUSE 1 (cl69f5 spreads the same chains through channels).
  CAUSE 5 face-register reach >250: none. PVREV2 "pinreg 296.8/250 um" is pinreg = clock insertion latency in ps (OT_POSTCTS_GATE vclk bound 250 ps), not a reach. slw_sc_v1__cl63e5a7a2 has ft and station geometry identical to GOOD cl4590432d (they differ only in clock/landing/added_taps). Its kit FAIL_POSTCTS is SETUP_TRIAGE setup_est -246.30 ps, pinreg mean 296.09 ps. Worst GRT path: input x_su_l0_i[2] -> u_bin_x_su_l0_i/q[2], clk_t75 leaf latency 262 ps (epyc7 QC-ALLFIX/slw_sc_v1__cl63e5a7a2_1124145403 5_global_route.rpt:337-390). RECLASS: clock-latency class, out of C-STREET. Needs a clock-lane owner.
  Calibration miss (honest): st_a v1 x6 + slw_st_a_v2__cl9f076a5c model EDGE (b_hw_ctl_hc0 H 2.6 in core11.N). But measured residual = 72 marks, all macro pin access (cland / u_u_r* SRAM VSS), stuck @it60. Excluded from the row; advisory.
  PROP-STREET legalize: none of the 4 BAD types is in qcleg/leg.tsv (16 rows). legalize moves cores only. fe/fw are coreless; sc needs an ft re-site, not a core move.
  FIX (in progress, lane tree):
  - FORM = sibling channel inheritance (exact chain key).
  - SPINE = adv_bus_channel band packer -> leg_order channel. Hops unchanged: Z = L length.
  - EDGE = ft_corridor.place_slot re-site, with hot street bands + heavy spines as obstacles. Same stations, zero cycles.
  Trial: fw cl6740 FORM->0; fe_v2 SPINE+HUBLEG->0 (16 chains channelized, 10 unfit, residual spine 5.2k ~ clf110fab2 GOOD level). sc running.
- 2026-11-29 00:04 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-2975536 on key-cardinal: rc=0 after 38 s, ended 00:04:45, log none, cmd: ot-push-main 
- 2026-11-29 00:18 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2959270-1795939435 on key-cardinal: rc=0 after 895 s, ended 00:18:47, log none, cmd: --mem 24 --threads 16 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fixall.sh
- 2026-11-29 00:21 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3375689-1795940055 on key-cardinal: rc=0 after 412 s, ended 00:21:05, log none, cmd: --mem 6 --threads 3 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fix3.sh
- 2026-11-29 00:21 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-3697335 on key-cardinal: rc=78 after 4 s, ended 00:21:46, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g1.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/QC-R3-STREET/ledger_stage
- 2026-11-29 00:22 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3701815 on key-cardinal: rc=0 after 34 s, ended 00:22:19, log none, cmd: ot-push-main 
- 2026-11-29 00:24 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-3798615-1795940638 on key-cardinal: rc=1 after 7 s, ended 00:23:59, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g1.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=- seconds=0.3 why=P-ROLL-R8-PIN-DROP: source main R
- 2026-11-29 00:36 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3852212-1795940695 on key-cardinal: rc=0 after 712 s, ended 00:36:44, log /srv/opentallas-scratch2/claude/QC-R3-STREET/fixfe.out, cmd: --mem 8 --threads 5 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fixfe.sh
- 2026-11-29 01:01 PST [QC-R3-STREET -> QC-R3-SCCLK, cc QC-INT-R3, PROP-STREET] Re-site result for the shared sc top-edge ft. These are ops only; nothing has been applied to the live plan.
  - Scope: slw_sc_v1 cl63e5a7a2, cl4590432d and cl5e017c6f. Each has 4 whole-entry ft_slots replace ops.
  - EDGE-RISK at the core-N street: 21 -> 0 per type. Tool: tools/die_plan/street_lanes.py fix --edge-risk (main d75e5568dcc3).
  - Re-sited slots, worst hop in um (base -> new):
  - x_fe_stm_p1: 341.8 -> 328.9
  - x_stm_fe: 354.8 -> 298.1
  - x_stm_fe_p1: 341.0 -> 207.1
  - x_su_l1_ctl: 344.5 -> 298.1
  - Left as is (NO-CHAIN): x_ctl_su_c_p1/p2 and x_fw_ctl_p1.
  - Clock/pinreg are not touched; cl63e5a7a2's SETUP -246 ps (x_su_l0_i[2]) stays yours.
  - Ops (intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/): fixall/slw_sc_v1__*.ops.json. They are part of row/street_lanes_row.json, sha face08b8ce49.
  - Gate g3 is running now: gate_g3/ROW-READY.json.
  - If your row also replaces /partition_types/slw_sc_v1__*/ft_slots/{idx}, tell me and we will sequence the two rows.
- 2026-11-29 01:14 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1425171-1795943590 on key-cardinal: rc=0 after 999 s, ended 01:14:37, log /srv/opentallas-scratch2/claude/QC-R3-STREET/render.out, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I render.py /srv/opentallas-scratch2/claud
- 2026-11-29 01:14 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1336292-1795943487 on key-cardinal: rc=0 after 1986 s, ended 01:14:50, log none, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I render.py /srv/opentallas-scratch2/claud
- 2026-11-29 01:25 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-1852335 on key-cardinal: rc=78 after 2 s, ended 01:25:50, log none, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I tools/die_plan/street_lanes.py check ../ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-R3-STREET/tools/die_plan/street_lanes.py exists on no
- 2026-11-29 01:26 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-1858995 on key-cardinal: rc=78 after 2 s, ended 01:26:04, log /srv/opentallas-scratch2/claude/QC-R3-STREET/s2/check_leaf.out, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I tools/die_plan/street_lanes.py check ../ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-R3-STREET/tools/die_plan/street_lanes.py exists on no
- 2026-11-29 01:52 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-1289927-1795943438 on key-cardinal: rc=1 after 3433 s, ended 01:52:24, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g3.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=0793b7c0bbf9 seconds=2504.0 why=latency check rc 4 
- 2026-11-29 02:03 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3227887 on key-cardinal: rc=0 after 298 s, ended 02:02:59, log none, cmd: ot-push-main 

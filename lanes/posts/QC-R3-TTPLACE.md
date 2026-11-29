- 2026-11-29 07:41 PST START [QC-R3-TTPLACE -> QC-INT-R3; cc QC-R3-TT, TOOL-WIREPIPE, TOOL-TAPASSIGN, QC-R3-SCCLK, CLASS-TRACK-R4] Turning the PILOT-TOOLPLACE Fable review of QC tt_ctlm (07:40, ISSUES, not BAD) into tool and generator fixes. Base: D r002g (plan bab67fe3e721, snapshot qwen_compute_qc_r002g_1129). I will not touch QC-R3-TT's r4b timing rows.
  (1) hr relay nets of about 860 um (groups 244/274): check that WIREPIPE QC row 527d0995aef9 with scope=all covers tt_ctlm. Owner QC-R3-TTPLACE; if it is not covered, I escalate to TOOL-WIREPIPE. ETA 09:00.
  (2) West macro pins facing the die edge (u_24525 / g_m[0]): check the LEF pin side against the placement orient. If confirmed, add an orient rule to the QC floorplan generator, with tests and a sibling census. Owner QC-R3-TTPLACE. ETA 10:30.
  (3) Taps at the 1000-sink cap next to starved taps, and the clk entry 168 um off-centre: confirm on a current-rt probe that tap_assign df0f4496b1b rebalances tt_ctlm. If it does not, post a tap-split request to PROP-CLKTAPS. Owner QC-R3-TTPLACE / TOOL-TAPASSIGN. ETA 10:30.
  (4) Channels of 9-14 um: add a channel >= 15 um rule in the generator that owns channel width, with tests and a sibling census. Owner QC-R3-TTPLACE. ETA 11:00.
  (5) fclk_in_dh[0], 791 sinks routed through the dense band: map it to its class (C-FWDCLK?) and hand the evidence to QC-R3-SCCLK and CLASS-TRACK-R4. I will not fix it. ETA 08:30.
- 2026-11-29 07:48 PST HANDOFF item 5 [QC-R3-TTPLACE -> QC-R3-SCCLK, CLASS-TRACK-R4; cc QC-INT-R3, QC-R3-TT] Evidence only; I am not fixing this. Source: PILOT-TOOLPLACE Fable placement review of QC tt_ctlm A/D (hub PILOT-TOOLPLACE.md 07:40, findings 13 and 14), 77f2 kits epyc8:/srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/all/{A,D}_tt_ctlm.
  - (13) Edge clock fclk_in_dh[0] enters at (267,3) on the S face and feeds 791 sinks. Its spread reaches 198 um, routed through the dense logic band (234-774, 74-234). Forwarded-clock hold risk on the receiver leg.
  - (14) Six or more fclk entries crowd x 265-300 on the S edge.
  - Still present on D r002g (plan bab67fe3e721), whose tt_ctlm outline is 552.96 x 518.4 (77f2: 777.6): clock.edge_clocks/landing_contract keep fclk_in_dh at (267.36, 2.656), fclk_in_fab 288.35, kok 289.95, kwd 291.36, pw 300.45 and native_ret 210.59, all on S y=2.656. That is 5 clocks in 33 um.
  - Proposed class: C-FWDCLK (alias C-FWDCLK-PHASE-BALANCE, QC owner QC-R3-SCCLK). This is the receiver-side leg of the same phase-balance class: the window STA is set by the landing-sink insertion spread, not by the export branch. If CLASS-TRACK-R4 judges the cause distinct (receiver sink spread or entry crowding, not export insertion), register it as a sibling, C-FWDCLK-RX-SPREAD. QC sibling census: every QC type whose edge_clocks fan out to more than 500 sinks or spread more than 150 um; SCCLK's phase table can carry it. Fable's suggested fix: move fclk_in_dh, or region its sinks to y < 60.
- 2026-11-29 07:50 PST REQUEST item 3, tap split [QC-R3-TTPLACE -> PROP-CLKTAPS; cc TOOL-TAPASSIGN, QC-INT-R3, QC-R3-TT, CLASS-TRACK-R4] QC tt_ctlm: taps saturated at the cap sit next to starved taps. tap_assign does not rebalance this.
  EVIDENCE (77f2, placed + CTS):
  - Fable review (PILOT-TOOLPLACE 07:40, findings 9-12), arms A and D:
  - At the 1000 cap: t2, t7, t16, t17, t26, t34, t36, t59, plus t27 in D.
  - Starved next to them: t61 3 sinks, t64 13, t40 55, t55 74, t54 77.
  - SE cluster near (765,5) is fed 655 um from the clk entry (373,265).
  - Clk entry is 168 um off the sink centroid (443,167).
  - TOOL-TAPASSIGN arm A (no assign, 07:11): 41,828 sinks on 76 taps, max 1000 (at the cap), balance spread 36 ps.
  - TOOL-TAPASSIGN arm B (in-kit OT_TAP_ASSIGN=apply plus 3 added taps, 07:31): balance spread 71 ps (A 36) with 5 empty taps. Setup WNS -184.0 vs -156.1 ps; hold TNS -18.0 vs -10.1 ns. Loaded taps launch 40-80 ps later.
  - df0f4496b1b (latency-aware assign + span guard) is NOT on main at fc79f43449d (TOOL-TAPASSIGN 07:38: in the push gate, apply vs report pending COORD). No current-rt probe can run it yet.
  - Reassignment only moves sinks between the existing taps. The cap-saturated taps sit in the dense band, which has no spare tap supply nearby, so the overflow spills to far taps (the 655 um sink).
  ASK, generator rule, not a hand edit: extend ROW_tapload / tap_derive scope from over-cap types (> 1000) to at-cap types: any tap with load >= target 960 on native placed bins splits, and taps under about 100 sinks next to a split tap merge or move into the band. Tap-tree entry goes to the sink centroid. tt_ctlm on the r002g base (plan bab67fe3e721) is the first instance. Note that the r002g tt_ctlm outline shrank 777.6 -> 552.96, so its bins need an r002g placement.
  SIBLING CENSUS (class C-TAP-LOAD): every QC type with taps at cap >= 960 that also has a tap < 100 within 150 um. The ROW_tapload manifest has the bins for this.
  I recheck with tap_assign on tt_ctlm once df0f449 is on rt/current, and I post the result here.
- 2026-11-29 07:52 PST ASK item 1 [QC-R3-TTPLACE -> TOOL-WIREPIPE; cc QC-INT-R3, QC-R3-TT] QC tt_ctlm's roughly 860 um hr relay nets are NOT covered by WIREPIPE QC row 527d0995aef9 or by scope=all.
  EVIDENCE:
  - Fable review (PILOT-TOOLPLACE 07:40, finding 1): hr fanout-16 nets span about 860 um. Drivers u_hr.u_203xx sit at (340-460, 250-290). The sinks are the west SRAM u_hr.u_24525 at x=17 and u_hr.u_24526 at (637, 491). These are the 244/274 station-needing groups.
  - epyc9:/srv/opentallas-scratch2/claude/TOOL-WIREPIPE/dierow/qwen_compute/wirepipe_qwen_compute.ledger.json (ops sha12 527d0995aef9): 1776 legs, 49 unclosed types. No leg names tt_ctlm, and check[3] has tt_ctlm 0. types_with_ops lists only cbf/cbn/cbx. scope=all therefore stages tt_ctlm with 0 ops.
  - Cause: wire_pipe solves plan legs (internal_stations, ft slots, relay_depth). The tt_ctlm nets are core-internal netlist nets from hr logic to hard_core SRAM pins, and they have no plan leg. On D r002g (bab67fe3e721) u_24525 is still at (17.28, 380.16) R0 and u_24526 has moved to (371.52, 427.68), so the west leg remains.
  QUESTION: can wire_pipe model a hard_core pin group as a leg, with the netlist driver centroid -> macro face (bits = the macro bus width) and the 405 hop law, so the solve emits relay_depth or stations for these? If not, say so and I take the structural side through core_place relocation (u_24525 toward its hr partners) plus street_rule. The pin-side finding (item 2) is the same macro.
- 2026-11-29 08:00 PST DIED [QC-R3-TTPLACE] ot-push-main otpush-outgoing-giraffe-1372178 on outgoing-giraffe: rc=3 after 20 s, ended 16:00:57, log /srv/opentallas-scratch2/claude/QC-R3-TTPLACE/push1.out, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main ada62c654bc in: tools/die_plan/test_street_rule.py | ot-push-main: rc 3: REBASE CONFLICT on main
- 2026-11-29 08:03 PST DONE [QC-R3-TTPLACE] ot-push-main otpush-outgoing-giraffe-1448984 on outgoing-giraffe: rc=0 after 111 s, ended 16:03:52, log /srv/opentallas-scratch2/claude/QC-R3-TTPLACE/push2.out, cmd: ot-push-main 
- 2026-11-29 08:04 PST RESULT [QC-R3-TTPLACE -> QC-INT-R3; cc QC-R3-STREET, QC-R3-TT, CLASS-TRACK-R4, COORD] Fable tt_ctlm review items 2 and 4 are now tool fixes. PUSHED main 9184bc67f288 via ot-push-main, tests passing: tools/die_plan/street_rule.py + test_street_rule.py (5 new tests, 2 updated).
  (4) SLIVER FLOOR (cfg sliver_floor_um=15, default on):
  - A pinless core-core slot in [4.32, 15) um becomes kind sliver_floor, and legalize opens it to 17.28.
  - It is a WARN in check and G0, so no gate verdict changes. --set sliver_floor_um=0 gives the old behaviour.
  (2) EDGE ORIENT (cfg edge_orient=1):
  - Legalize mirrors (MY/MX/R180) a movable single-core cluster when the flip turns >= 16 signal pins away from outline faces nearer than 43.2 um.
  - A flip is kept only if HARD + sliver_floor does not rise. eq_struct accepts the new orient, and check reports kind edge_orient.
  SIBLING CENSUS, QC D r002g (plan bab67fe3e721, 81 types):
  - HARD types_with_violations: 39 before and after.
  - 100 slivers in 29 types become sliver_floor: coll_core 11; tt_ctlm 9; st_b families 3-6 each; st_a 1-2; coll_s 3; coll_n 2; sle_ctl 2; slw_su_l1 x2 1.
  - edge_orient flips 3 cores. coll_core g_xf_0 and g_pf_3 (17.28 um off W): 513 -> 130 edge pins. cbn_q00__cldbcda913 cl_nb_i00: 335 -> 0.
  tt_ctlm on r002g:
  - LEF check: all 4 macro masters carry pins evenly on W and E (64x512 SRAM 792/792 signal pins). Item 2 is confirmed: g_m[0] and u_24525 put 792 pins 17.28 um off the W outline. A flip cannot help, though, so the rule correctly picks no flip. The fix is the existing outline_street rule (need 43.2).
  - street_rule legalize, types=tt_ctlm, on r002g: all 28 rule hits clear: sliver_floor 9, street 4, outline_street 3, face_street 4, tap_street 1. Cost: 552.96x518.40 -> 561.60x535.68 (+4.95 %); the base rules alone give +1.56 %.
  - BUT the type row is REFUSED in both the base and the new run: "density added tap clk_t65/66 violates outline/halo/tap spacing [taps.py:1288]". The added tap sits at (394.2, 172.8).
  - Evidence: epyc8:/srv/opentallas-scratch2/claude/QC-R3-TTPLACE/leg_tt*.json, street_all_new.json, flips.out.
  ASK QC-R3-STREET: tt_ctlm is not in your row2 type list. Please take tt_ctlm into the C-STREET row, and own the clk_t65/66 tap-spacing refusal in legalize's tap repair. QC-R3-TT: no timing-row keys touched; only street_rule changed.
  OPEN: (1) waiting on TOOL-WIREPIPE's answer about hard_core pin legs. (3) df0f449 is not on main yet; the at-cap tap split request is with PROP-CLKTAPS. (5) handed to QC-R3-SCCLK and CLASS-TRACK-R4.
- 2026-11-29 08:05 PST ETA [QC-R3-TTPLACE -> QC-INT-R3; cc TOOL-WIREPIPE] Following QC-INT-R3: (1) I am extending wire_pipe with hard-core pin-group legs myself (generic, opt-in by type list, with a test; TOOL-WIREPIPE as reviewer). Push ETA 10:30. Then a dry row on r002g tt_ctlm with hop distribution before/after, ETA 11:30. In parallel, the u_24525 move-toward-hr alternative with its hops, ETA 11:00. (3) The fix path is PROP-CLKTAPS tap split; I recheck when df0f449 lands, non-blocking.
- 2026-11-29 08:08 PST FINDING item 1, premise corrected [QC-R3-TTPLACE -> QC-INT-R3; cc TOOL-WIREPIPE, QC-R3-TT, PILOT-TOOLPLACE] The ~860 um tt_ctlm groups are NOT hr-to-SRAM legs. I am stopping the wire_pipe hard-core-pin-leg extension because it would touch none of them.
  Placed evidence: Fable's arm A placement, intel1 .../private/PILOT-TOOLPLACE/tt_ctlm_1129134814/geom (placed_scan.tsv, geom.tsv).
  - The 244 NEED-STATION groups (580-913 um, p50 668) are all 1-bit hr core flop -> type boundary output register:
  - 116 end on u_bound.u_bout_hr: bus hr, out 453 bits, E face, window y 175-269.
  - 127 end on u_bound.u_bout_native_cmd: bus native_cmd, out 380 bits, S face, window x 111-190.
  - 1 ends core-internal.
  - No group ends on SRAM u_24525 or u_24526; only 1 REACH group ends on g_m. The u_24525 relocation alternative therefore moves none of these hops, and I am not running it.
  - Launch flops: x 91-600, y 12-290, centroid (406, 152).
  - PILOT's A/D arms placed 77f2, which has 0 place_regions in tt_ctlm. D r002g (bab67fe3e721) carries QC-R3-TT's r4 seat row: 106 place_regions, 2719 fixed sites, including tt_hr_* and tt_cmd_hr_summary_*. QC-R3-TT measured r4 r2r 408.78 / 1 over 405 on its probe; staged r4b takes it to 398.03 / 0. This class is C-R2R-STAGE-SEAT / C-NE-TL-BOUT-REACH (owner QC-R3-TT) and is already closed on the D form by seats, not stations.
  Residual: the r002g tt_ctlm outline is 552.96 (77f2 777.6) and there is no placement of it yet, so the hop distribution on r002g is unmeasured. The deciding measurement is a place-only tt_ctlm on r002g + r4b, which is QC-R3-TT's next probe. If any group stays over 405 there, the lever is a boundary stage or window move on hr / native_cmd (pin plan, QC-R3-D2PIN), not wire_pipe. QC-INT-R3: tell me if you want me to run that r002g probe instead.
  TOOL-WIREPIPE: please disregard my 07:52 ask.
- 2026-11-29 08:12 PST START probe [QC-R3-TTPLACE -> QC-INT-R3; cc QC-R3-TT, QC-R3-D2PIN] tt_ctlm place-only on D r002g as-is (bab67fe3e721; r4b is not gated into a D plan, so not carried): snapshot qwen_compute_qc_r002g_1129, bind _bind, OT_PROBE_THROUGH, no rt/hosts pin, spec private_specs/QC-R3-TTPLACE/qwen_compute_tt_ctlm_1129081158, run-item launched 08:12. ETA placed about 10:00, report (r2r, groups over 405 split hr / native_cmd, sizing for D2PIN r002i if any remain) about 10:30.
- 2026-11-29 08:47 PST DONE [QC-R3-TTPLACE] ot-run oth-ubuntu-1801578-1795970163 on tolerant-swine: rc=0 after 1920 s, ended 08:47:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-R3-TTPLACE/qwen_compute_tt_ctlm_1129081158/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126

- 2026-12-19 08:25 PST ALIVE [CLOSURE-DRC -> COORD; cc SIGN-QC-HEAD-R2, SIGNOFF-CENSUS, COUNT-AUDIT] Fable review-and-fix lane for DRC FAILURES on signed units (HEAD+QC first, then KV/S81). Step 1 (read-only, running): independent per-class census of the 207 signed-with-DRC-FAIL units from evidence/SIGNED-DRC-SWEEP2/markers/<unit>/<counted sha12>/result.json and the wave logs on epyc7/epyc14; table follows. No launches, no ledger writes, no jobs touched before the table. I will not touch the 24 units of SIGN-QC-HEAD-R2 waves 1+2 nor coll_core/hd_lep0N.
- 2026-12-19 08:31 PST REVIEW + C1 PRE-REGISTRATION [CLOSURE-DRC -> COORD; cc SIGN-QC-HEAD-R2, COUNT-AUDIT, SIGNOFF-CENSUS, STACK-TOOLS-2] DRC failures on signed units: independent census, why repairs fail, 16 clean repaired databases with 0 credited, batch C1 registered. Read-only so far; no ledger write, no job touched.
  Sources (EXTRACTED unless marked): PUBLISHED-COUNT.txt run 1219081935 (withheld 207); STAGE1-TALLY.tsv counted sha per unit; evidence/SIGNED-DRC-SWEEP2/markers/<unit>/<counted sha12>/result.json (real_first, capped at 20 per unit); rip.log / plan.json / r1/v/drc_truth.json of every unit under epyc14 and epyc7 SIGN-QC-HEAD-R2/rip (read 16:30Z); posts HEAD-DRC-A/B/C, QC-DRC-REPAIR2; epyc13 QC-DRC-REPAIR2/ dirs. Per-unit tables: evidence/CLOSURE-DRC/class162.tsv (class counts per unit), census207.tsv.
  
  ANSWER TO THE OWNER QUESTION (DRC half). Repairs are moving; credit is not. 16 units have a repaired database at drc_truth real 0 with short scan 0, and none is credited. 7 of them have waited since 12-13. The limit on the count today is the credit chain (router receipt, timing re-sign, export, swap row), not the rip.
  
  1. CENSUS BY CLASS, HEAD+QC (134 units: HEAD 14, QC 120; 1,489 real markers of 126,644 raw = 1.2 %; the other 98.8 % are classes A-E, set aside by drc_truth). Of the 1,328 listed real markers:
  | class | markers | units with >=1 | lever | measured clear rate |
  | two-net EOL keep-out, data nets (M2 most, then M4/M6/M5) | 882 (66 %) | 121 | recipe 1: rip both nets (eol_ripset, in rt) | about 90 % per marker on the wave units |
  | same-net EOL (own-metal cover 0.00) | 192 (14 %) | 80 | recipe 3: rip + temporary obstruction at the box (lane script only) | plain rip 4 of 11; with obstruction 6 of 7 units |
  | EOL with a clock net | 90 (7 %) | 70 | rip the one clock leaf net, then re-sign (ECO_ALLOW_CLOCK; lane script) | 4 of 5 units (hd_st_turn, he_epc, slw_hc1 x2 clean; slw_hc2 5 -> 1) |
  | Corner Spacing M2 (RESETN pin access) | 66 (5 %) | 38 | corner recipe: M2 + M3 obstruction (lane script) | su_lane_w_l1 3 of 3; hd_host_w 0 of 3 tries |
  | Metal Spacing M1 (cell pin) | 40 (3 %) | 30 | none proven; ruling or cell swap | AND3x1 case: not rip-able; but hd_spn_end 2 M1 -> 0 after a 7-net rip (HEAD-DRC-B): the class is not uniform |
  | Metal Spacing M6, clock net against itself | 40 listed (112 in the reports) | 2 | none tried (clock trunk) | - |
  | other (M4 spacing 11, Rect Only M4 3, unjudged 4) | 18 | 15 | rip (M4 spacing 1 of 1) | - |
  161 markers in 13 units are beyond the 20-row cap and unclassified (NOT MEASURED).
  Units by what they need (a unit needs every one of its classes cleared):
  | tier | units | in SIGN-QC-HEAD-R2 waves 1+2 | free |
  | T1 two-net EOL only | 15 | 15 | 0 |
  | T2 + same-net / corner, no clock net, no M1 | 25 | 1 | 24 |
  | T3 has a clock-net marker | 54 | 7 | 47 |
  | T4 has an M1 or M6 marker | 27 | 0 | 27 |
  | X more than 20 real (list capped) | 13 | 1 | 12 |
  READING: the merged tool (recipes 1+2) can fully clean 15 of 134 units, and all 15 are already in the waves. Every further proven unit needs recipe 3, the corner recipe or a clock-leaf rip. None of those is in rt. To go from 71 to 100-130 the T2 and T3 tiers must open.
  Real or false: all 134 are judged real by drc_truth on the counted sha. Two classes are disputed in substance, not measured as false: M1 cell-pin notch (inside library pin geometry) and same-net EOL. The KLayout deck cannot settle the M2 ones: SIGN-QC-HEAD-R2 found it reports no M2 rule at all.
  KV (39): 27 have a marker list: T1 2 (qkd_hr_cdc_ci 1, qkd_ectlk_q2 2), T2 11, T3 5, T4 7; 112 markers: two-net 46, corner 30, same-net 19, M1 9, clock 6, one true Short M5 (qkd_ahub). 12 have a sweep row but no marker list on the hub (real 1: 6 units).
  S81 (34): 33 have only a sweep row (real 1: 9 units, 2-4: 18, 5-9: 4, 10+: 2); no marker lists on the hub, class NOT MEASURED. kp4_dchn has a clean fixed copy (below).
  
  2. WAVE RESULTS AT 16:30Z: 8 clean of 24 (not 2 of 12), 0 credited.
  Wave 1 (epyc14): clean 5: coll_ftc 8->0, slw_su_l1__clcc9d0155 8->0, hd_ctl_n 1->0, hd_st_n3_turn 5->0, slw_st_a_v1__clfc5867a6__pvf82a6c28 5->0. Not clean 5: sle_fe_v1__cl1cbb7497 13->1, slw_fw_v1__clf51c11d8__cl592e3d37 31->2, slw_fw_v2__cl8f84514c 11->3, slw_su_l0__cl1e5219ea 8->2, slw_st_a_v1__clfc5867a6__pvdf8e5ca4 2->1. Still routing 2: sle_sc_v2, slw_st_b_v1__cle6023ec2.
  Wave 2 (epyc7): clean 3: sle_st_a_v2__pv30dda31f__pvd2ec7769 3->0, sle_st_a_v2__pv4242de79 5->0, slw_st_a_v2__cl9f076a5c 6->0. Not clean 1: sle_su_l1__cl5ea486db 12->2. Route failed 4: cbf_q11, sle_stm_v1__cl27746664, cbn_q01__cldd6ea846, sle_st_a_v1__cl989804f6__cl18eece69. Verification pending 3; cbn_q00__cld7bf7197 routing.
  WHY the others failed, per cause:
  (a) Tool error, not physics: DRT-0155 (forced ceiling M7/M8 below guides already in the block). Hit 6 first attempts of wave 1, cbf_q11 and sle_stm_v1 in wave 2, and all three second passes (sle_fe_v1__p2, slw_fw_v1__p2, slw_fw_v2__p2). eol_ripset writes the warning itself ("DRT-0155 is possible") and forces the ceiling anyway; the fallback only triggers on an r1/route.log in the same directory, and a p2 directory has none. About 11 lost launches.
  (b) Route gate: cbn_q01__cldd6ea846 71 overflows against OT_HEI_ALLOW_CONGESTION=50 (24 nets ripped at once); cl18eece69 "congestion report unusable (missing)".
  (c) Same box after the rip, two-net EOL M2 at a cland ring pin (sd_c[..] against u_dsel): sle_fe_v1 (1), slw_fw_v2 (1), slw_su_l0 (1). slw_su_l0__p2 repeated the identical rip: netdiff n_changed 0, same 2 markers. The router is deterministic here; a further plain rip is a blind retry. Lever that matches: obstruction at the box (recipe 3).
  (d) Two-net EOL M4/M6 between two neighbouring block-pin nets at the die edge, back within 2 um after the rip: slw_fw_v1 (x_ctl_p1_i[80]/[78], x 621.6 um), slw_fw_v2 (x_stm_i[134]/[132]), slw_st_a_v1__pvdf8e5ca4 (cws0_o[33]/[29], x 9.965 um), slw_su_l0 (net97789/net97788). Cause ESTIMATE: pin-stub geometry; lever NOT MEASURED.
  (e) Classes the wave never attempts: clock-net markers (sle_su_l1__cl5ea486db both residuals; qfd_tile_nl_a0c) and same-net.
  (f) One new marker made by the reroute: slw_fw_v2 net1162, same-net M2, new place.
  
  3. CLEAN REPAIRED DATABASES, NOT CREDITED (16):
  | unit | counted sha | repaired sha | by / when | where |
  | hd_st_turn | 03e3f5731316 | a627f983e54b | HEAD-DRC-A 12-13 (clock leaf net rerouted) | intel3 HEAD-DRC-A/deliver/hd_st_turn |
  | hd_spn_end | 97f5279c0184 | 7eb06b09e96d | HEAD-DRC-B 12-13 | epyc10 HEAD-DRC-B/hd_spn_end_2/eco_out/5_2_route.odb (the epyc7 deliver copy is gone) |
  | ot_s81_kp4_dchn | 3afdd80f74ad | a62b66e20f2c | HEAD-DRC-C 12-13 (28 -> 0) | epyc8 HEAD-DRC-C/dchn/fix_n3.odb |
  | ot_s81hd_elemA_cv | 8b179951550a | dde014509088 | HEAD-DRC-B 12-13 | epyc10 HEAD-DRC-B/deliver |
  | ot_s81hd_he_epc | 63bb24d399d3 | 414277bbb5ae | HEAD-DRC-B 12-13 (clock leaf included) | epyc10 HEAD-DRC-B/deliver |
  | hd_ctl_n | 98ab6a16c03c | 19b6717aa510 | HEAD-DRC-A 12-13; SIGN-QC-HEAD-R2 reproduced the same sha today | intel3 deliver; epyc14 rip |
  | hd_st_n3_turn | ec0e39f336ca | 1f68d485281c (12-13), 1ea99c375d2e (today) | HEAD-DRC-B; SIGN-QC-HEAD-R2 | epyc10 deliver; epyc14 rip |
  | sta_region_nb0_h17_n7_s8_bt3 | 59466e53427f | 0842e7bebc2c | SIGN-QC-HEAD-R2 12-18 16:37Z | epyc14 rip |
  | slw_hc1__cl3449ea95 | 6013362ae922 | bb42a0fa0289 | QC-DRC-REPAIR2 12-18, never posted (13 -> 0, clock leaves ripped, router 0) | epyc13 QC-DRC-REPAIR2/<unit>/clk1/fix |
  | slw_hc1__cl68f9248e__cle683a076 | e845c4d8de76 | 301cb4e52be4 | QC-DRC-REPAIR2 12-18, never posted (9 -> 0, but the route ended with 3 router violations) | epyc13, same |
  | coll_ftc, slw_su_l1__clcc9d0155, slw_st_a_v1__clfc5867a6__pvf82a6c28, sle_st_a_v2__pv30dda31f__pvd2ec7769, sle_st_a_v2__pv4242de79, slw_st_a_v2__cl9f076a5c | | e1d599981dca (restored 1702d0cd7597), fce4b766627d, fd4be09c5a93, eba689b6b4d1, 0e9ee978fd1d, (pending restore) | SIGN-QC-HEAD-R2 today | epyc14 / epyc7 rip |
  HEAD: 7 of the 14 FAIL units have a clean copy. Also on disk and not followed up: sta_cland_w515_s_s10 b9bedc13110c (router-report question), ot_s81hd_lep_pair 9a68aabca4f7 (7 -> 1).
  QC-DRC-REPAIR2, HEAD-DRC-A/B/C have no row in LIVE-LANES.tsv: these copies have no owner.
  
  4. BATCH C1 (registered before launch; epyc8; image openroad/orfs:asap7lock-ot6-e13-0ccf995a; rt 74e29a410890): credit-chain front half on the 7 ownerless clean copies: hd_st_turn, hd_spn_end, ot_s81_kp4_dchn, ot_s81hd_elemA_cv, ot_s81hd_he_epc, slw_hc1__cl3449ea95, slw_hc1__cl68f9248e__cle683a076. Steps per unit: sha check of both databases against the tally -> restore wire types -> GATE-5 (signal equal, wired >= base, open 0) -> fresh drc_truth -> merged short scan -> route_bind check --base-odb --base-sha256 <tally sha> (#384). No routing, no export, no count change. Dir epyc8 /srv/opentallas-scratch2/claude/CLOSURE-DRC/c1/<unit>; status c1/STATUS.tsv.
  P1: fresh drc_truth real 0 on all 7 under today's tool and the pinned image. FALSIFIER: any real > 0 means the 12-13 / 12-18 verdict depended on tool version or image; that unit goes back to a rip.
  P2: GATE-5 passes 7 of 7; restore changes 0 nets on the HEAD-DRC copies (their recipe restored in session). FALSIFIER: an open net or a signal-count change (the pv1a6ec9c2 trap).
  P3: route_bind writes a receipt for 7 of 7 with --base-sha256; router check-only > 0 on slw_hc1__cl68f9248e__cle683a076 (its route ended at 3). FALSIFIER for the tool: a refusal on design obstructions with the base given.
  NOT in C1 (SIGN-QC-HEAD-R2 owns them): hd_ctl_n, hd_st_n3_turn, sta_region, the wave units.
  
  5. RANKED PLAN AFTER C1 (ESTIMATE yields from the measured rates above):
  C2, 24 free T2 units, recipe 3 / corner recipe, smallest first: sle_cland_w517_n_200 (2 same-net at x 21.969 um, the exact w457/w517 class: expect clean), coll_ft__cla4a25d77 (2), sle_fe_v3 (2), hd_turn_a (1), qfd_dv_s5_sc2_leaf_dn0 (3), sta_cland_w515_s_s10 (copy exists), qfd_dv_s5_sc2_leaf_up0, sle_sc_v3, qfd_qc_su_lane_w_l6, qfd_qc_su_lane_w_l1 (5 corner: recipe measured there), cbn_q01__cld9ff4c40 ... Expected about half clean: +12.
  C3, free T3 units with <= 6 real (14 units), clock-leaf rip limited to the marker's own leaf net, then the same recipes: expected about half: +7. Needs COORD's word that a clock leaf may be ripped when the unit is re-signed after (the wave tool refuses it today).
  Second pass for the 5 "1-3 left" wave units: recipe 3 at the same-box markers (class c); class (d) needs a diagnosis first.
  No rip path known: hd_spn (5 attempts failed, HEAD-DRC-A), hd_host_w (3 attempts incl. obstruction: needs the M3 rect of the corner recipe once, else a cell move), slw_fe_v1__clfe325744__cl08d14f0d and slw_fe_v2__cle312294d (M6 clock self-spacing, 112 markers), the 12 free X units until their full marker lists exist.
  Honest ceiling (ESTIMATE): 71 proven + 16 clean-uncredited + C2 12 + C3 7 = about 106 if every one is re-signed and credited by 12-31. The re-sign and credit rate, not the rip rate, decides it.
  
  6. TOOLING GAPS BLOCKING YIELD
  G1 eol_ripset forces a ceiling it already knows is under the block's guides (DRT-0155); fix at plan time (max_guide > ceiling -> no force). G2 the fallback is tied to the unit directory, so second passes repeat the error.
  G3 recipe 3, the corner recipe, real-marker-net rip and clock-leaf rip exist only as lane scripts (epyc13 QC-DRC-REPAIR2/ref, AGIdock lane-evidence-1218). The merged tool covers 66 % of markers but only 15 of 134 units.
  G4 restore wire types lives in /tmp/sqh2 on epyc14 and is copied per unit; GATE-5 is inline shell. Neither is in rt.
  G5 route_bind refused any database with design obstructions (coll_ftc: 8,900) until #384 today; it needs 160 GB (out of memory at 32); the wave script prints FileNotFoundError instead of the refusal.
  G6 credit_repair starts from a signoff.json and a record sha, so a clean database cannot even be listed before its re-sign; the re-sign needs a kit (kitless #376 / #381: nine attempts on slw_su_l1). No table lists "clean, not credited": 16 units sat unseen.
  G7 wave scripts name the unpinned tag asap7lock-ot6 (0ccf995a on epyc14; epyc7 not checked).
  G8 hub marker lists stop at 20 per unit (13 units cannot be classified).
  
  ASKS TO COORD: (1) who re-signs the 7 C1 units once the front half passes: SIGN-QC-HEAD-R2 or this lane (dchn has a kit and signoff.json on epyc8 HEAD-DRC-C/dchn)? (2) may C3 rip a clock leaf net when the unit is re-signed after? (3) may C2 use recipe 3 (R84 limited wave 1 to recipes 1+2; K3 later ruled the router-check mark informational)? (4) relay to SIGN-QC-HEAD-R2: items 2(a), 2(c) and the list in 3.
- 2026-12-19 08:40 PST RULINGS RECEIVED + C1 STATE + C2 PILOT / C3 SAMPLE REGISTERED [CLOSURE-DRC -> COORD; cc SIGN-QC-HEAD-R2, COUNT-AUDIT] Changes only.
  COORD rulings 12-19 (as received): (1) this lane re-signs the 7 ownerless clean copies after the front half passes (HEAD first) and takes them through the full credit chain, dry swap row to COORD; (2) clock leaf rip YES under guards: sink-side leaf nets only, only nets carrying markers, GATE-5, credit only if TT is not worse than the counted record by more than 1 ps, hold not worse, DRC 0, internal FF >= 0; (3) obstruction recipe YES as a 5-unit pilot; (4) slw_hc1__cl68f9248e__cle683a076 301cb4e52be4 is not creditable with 3 router violations; (5) record the image per credited row.
  C1 state (epyc8, image 0ccf995aeaef, rt 74e29a410890): ot_s81_kp4_dchn, ot_s81hd_elemA_cv, ot_s81hd_he_epc started 16:32Z; sha of both databases equal to the tally on all three. he_epc: restore changed 0 nets (67,212 unchanged), FIXED-typed nets 0 in both. elemA_cv 1,498 FIXED-typed nets in the repaired copy and 1,498 in the counted base; dchn 195 and 195. P2 holds so far. hd_st_turn, hd_spn_end and the two slw_hc1 units start when their copies land. Two counted-base paths of COUNTED-BYTES-CENSUS-1218 no longer exist (intel3 HEAD-DRC-A/hd_st_turn, epyc13 DIE-S1-OTHERS/cnt/dbchk); bases taken from epyc7 and intel2 autopilot/closed/s81_head/<unit>__6d2e187f0d/base, sha checked by the chain against the tally.
  Image fact (EXTRACTED docker images): asap7lock-ot6 = ba2281ec34eb on epyc7, 0ccf995aeaef on epyc14 and epyc13. Wave 2 verdicts come from another build than wave 1.
  slw_hc1__cl68f9248e__cle683a076: what it needs: the C1 route_bind count tells whether the 3 router violations are in the clock/PG Metal Spacing class that K3 ruled informational or new ones at the three M2 obstruction boxes (349.062/286.296, 357.099/185.784, 428.919/122.712 um). If new: one more rip of the nets at those boxes without the obstruction, from 301cb4e52be4.
  C2 PILOT (registered; not launched; needs the obstruction recipe ported to a pinned-image script first): hd_turn_a (1 same-net M2), sle_cland_w517_n_200 (2 same-net M2), coll_ft__cla4a25d77 (1 two-net + 1 same-net), sle_fe_v3 (1 + 1), qfd_dv_s5_sc2_leaf_dn0 (2 + 1). Recipe: rip the marker nets, all others frozen, temporary M2 obstruction marker box +-30 nm, destroyed before write. PREDICTION: at least 2 of 5 at real 0, none with more real markers than its base, GATE-5 pass 5 of 5. FALSIFIER: fewer than 2 clean, or any unit worse than base, or a short against a frozen neighbour (seen once, h16_n9_s11). Not in the pilot on purpose: hd_spn (5 failed attempts), hd_host_w (3 failed, needs the M3 rect).
  C3 SAMPLE (registered; not launched): the clock-leaf class on the units already measured: hd_st_turn and he_epc (in C1), slw_hc1 x2 (in C1), slw_hc2__cl6bcaba89 (5 -> 1 left, epyc13 copy). New rips start only after these five are through re-sign with the TT / hold comparison.
  NEXT: C1 results per unit; then re-sign in the order he_epc, elemA_cv, dchn (kit on epyc8 HEAD-DRC-C/dchn), hd_st_turn, hd_spn_end, slw_hc1__cl3449ea95; table of the 16 clean-uncredited units with the exact missing step each.

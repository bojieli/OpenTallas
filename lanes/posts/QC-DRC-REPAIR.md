# QC-DRC-REPAIR (lane started 12-14 01:1x PST)

## CENSUS (EXTRACTED: STAGE1-TALLY.tsv 01:12 rows with "DRC FAIL" + SIGNED-DRC-SWEEP2 results_markers.tsv by db sha; full table evidence/QC-DRC-REPAIR/census.tsv)
104 QC units, all stage1 yes, 103 signed. Columns of the table: unit, db sha12, real markers, rules, rule+layer, db bytes, class. Rules among real markers: Lef58EolKeepOut in 99 units (M2 most, then M3-M6, M7 once), Corner Spacing M2 in 25, Metal Spacing M1/M4 in 22, Short M5 in 2, Rect Only 1. 8 units are not mapped (db sha not in SWEEP2): cbf_q00_s2, sle_sc_v1__cl115da35f, sle_su_l1 x2, slw_hc1 cle683a076, slw_su_l0, slw_su_l1 x2 (fresh drc_truth first).

| class | units | db size | markers/unit |
|---|---|---|---|
| A  EOL-keepout only, <=3 markers, db <=200 MB (cland tiles, station tails) | 10 | 0.6 GB total | 1-3 |
| A2 EOL-keepout only, <=3 markers, big db (coll_ft x2, sle_fe_v3, 3 others) | 6 | 5.8 GB | 1-3 |
| B  EOL-keepout only, >3 markers (ring/pv/hc/st tiles) | 28 | 36 GB | 4-23 |
| C1 single other rule (Corner / Metal / Rect) | 3 | 0.3 GB | 1-3 |
| D  EOL + Corner/Metal Spacing mix (hc, st_b, su_lane_w, coll_n/s ...) | 47 | 52 GB | 2-28 |
| E  includes Short M5 | 2 | 2 GB | 8-9 |
| Z  unmapped | 8 | 1.8 GB | 5-32 |

Cheapest class with most units: A (10 units, 24-110 MB dbs, about 1 min per ECO). Largest by count are D (47) and B (28), but those dbs are 1-1.9 GB (64-130 GB RAM jobs) with 4-28 markers each: second wave.
Class A members: qfd_dv_s8_station_tail1_h16_n9_s11_bt3, _h17_n7_s8_bt3, _h17_n9_s10_bt3, sle_cland_w2104_s_s34 (cland waiver already accepted: do not repair), sle_cland_w517_n_200 (EXAMPLE, done), sle_cland_w517_n_s10_2, sle_cland_w537_s_s10, sle_cland_w537_w_s10, sta_cland_w1574_e_s26, sta_cland_w515_s_s10.

## EXAMPLE RESULT sle_cland_w517_n_200
Counted sha cec1348818e9aa999f7fa9f71d3d8de6b1b468409bf9e4424c5b61fd4688be8b, fetched from AGIdock /archive/opentallas-signed-1114/qwen_compute/sle_cland_w517_n_200/6_final.odb, sha re-verified, source untouched.
- Fresh drc_truth (tool rt/current, 32 GB, epyc13): 16 markers, class A 9, real 2 (M2 Lef58EolKeepOut "own-metal cover 0.00": net220 at [69849,10422,69858,10440] and u_w/_01724_ at [69849,29358,69858,29376]).
- Step 1 (copy of HEAD-DRC-B eco_reroute.tcl, M2-M7, rip those 2 nets, others frozen then restored): router DRT 0, open 0, kept_changed 0 -> real 1: net220 cleared, u_w/_01724_ reproduced the identical box (deterministic; pin-access same-track pattern).
- Step 2 on the step-1 db: rip u_w/_01724_ only with ECO_MINL=M3 and ECO_CLEAR_KEPT_GUIDES=1 (the M3-minimum trick; without clearing kept guides DRT-0155 aborts): DRT 0, open 0, kept_lost 0, kept_changed 0.
- After (RE-MEASURED): drc_truth 14 markers, class A 9, REAL 0; short scan 0 shorts (1,038,966 shapes); PG connectivity PASS, blocking false.
- signoff.py stage1 (OT_AUTO_EXPORT=0: nothing spooled or exported): STAGE1 ROUTED, router DRC 0, short scan PASS 0, pg PASS, odb sha256 ee80414b943db3e6da3bb7b708e1c0ac652515b43e0ae56b52ce1c5b4d6a0970. Caveat: 5_2_route.json was written by me from the ECO DRT result (hdb_drc.rpt 0 bytes): an ECO router report, not a route checkpoint.
- Fixed copy epyc13:/srv/opentallas-scratch2/claude/QC-DRC-REPAIR/u2/fixb/6_final.odb; record epyc13:/srv/opentallas-scratch2/claude/QC-DRC-REPAIR/u2/s1rec/signoff.json; scripts epyc13:.../QC-DRC-REPAIR/ref/ (HEAD-DRC-B eco_run.sh copy with my paths, verify.sh, mk_truth.sh).
- Not done: timing re-run (routing edit of 2 signal nets; HEAD-DRC-B's same method left STA identical), connectivity digest vs counted, LEC (PENDING, not a problem per owner). Codex private fix of this unit is not used. The new db is a different sha, so the timing sign-off must be re-run on it before it replaces the counted record.

## NEXT
Class A siblings (waited for the example): sle_cland_w517_n_s10_2, sle_cland_w537_s_s10, sta_cland_w515_s_s10, sta_cland_w1574_e_s26, sle_cland_w537_w_s10, qfd_dv_s8_station_tail1 x3. Each needs its signed odb fetched by sha from AGIdock first (the SWEEP2 driver deleted them). Per unit: fetch, drc_truth, rip real nets (step 1 M2-M7, step 2 M3 + clear guides for repeats), verify, stage1. epyc13, 10-min stagger.

## DECISIONS NEEDED FROM COORD
1. May the DRC-0 fixed dbs be spooled for export and stage-2 timing re-run (I ran stage 1 with OT_AUTO_EXPORT=0)? Who owns the record replacement?
2. Classes B/D (75 units, 1-1.9 GB dbs, 64-130 GB each): OK on epyc13, one per host, 10-min stagger, MemAvailable > 150 GB?
3. drc_truth keeps only 20 real_first; B/D need the patched all-markers copy HEAD-DRC-B has on epyc8: permission to copy it.

## UPDATE (COORD decisions 1-5 received) QC-DRC-REPAIR
1. sle_cland_w517_n_200 record flow. Old counted sha cec1348818e9aa999f7fa9f71d3d8de6b1b468409bf9e4424c5b61fd4688be8b -> new sha ee80414b943db3e6da3bb7b708e1c0ac652515b43e0ae56b52ce1c5b4d6a0970.
   - Stage-1 record spooled (auto-export on): epyc13 ~/.local/state/ot-auto-export/spool/ae69176fd8bda0d6.json, record epyc13:/srv/opentallas-scratch2/claude/QC-DRC-REPAIR/u2/s1rec_export/signoff.json. Label: 5_2_route.json written from the ECO router result (eco_reroute.tcl DRT violations 0, hdb_drc.rpt 0 bytes), NOT a route checkpoint.
   - Timing re-run (DIAGNOSTIC, archived 6_final.sdc, RVT libs, OpenRCX extract of BOTH, no parent overlay; epyc13 u2/sta/): old db and new db IDENTICAL to the printed digits: TT setup +184.31 ps, TT hold +30.65 ps, FF setup +254.04 ps, FF all-path hold -55.81 ps (external ports, no vclk overlay; the archived record had FF sdc_min -26.4 with the overlay), INTERNAL reg-to-reg hold FF +18.36 ps and TT +38.79 ps (old = new). TT >= -42 ps and internal FF hold >= 0 hold on the new db; not worse than the signed db.
   - NOT done: the full signoff.py run with overlay (needs the archived kit; OPS-LANE path) and merged DRC on the new sha (strict drc_truth real 0, short scan 0, PG PASS are measured; merged-GDS DRC is not run: this is a std-cell block with no macros, please say whether merged DRC is required).
   - OPS-LANE: replace record for unit sle_cland_w517_n_200 only if your gates agree; evidence above and lanes/evidence/QC-DRC-REPAIR/.
2. Class A siblings (fetched by sha from AGIdock, sha verified; script QC-DRC-REPAIR/ref/repair_unit.py = fresh truth, step 1 rip real nets M2-M7, step 2 M3 + clear guides, verify, stage1):
   - sle_cland_w537_w_s10: CLEARED at step 1 (real 1 -> 0, 47 markers), shorts 0, PG pass, stage1 ROUTED (auto-export off), new db sha ce8245d4bec293b5b76aa78d1fe65eae3e5821ea1479d4ff127cf2ab87c285a9, epyc13 QC-DRC-REPAIR/sle_cland_w537_w_s10/s1/.../6_final.odb. Timing not yet run.
   - sle_cland_w517_n_s10_2: NOT cleared. real 2 (net44, net65, M2 EOL at x=21969, west tile edge); step 1 changes nothing (deterministic), step 2 (M3-min) aborts DRT-0255 "maze cannot find path net65". Needs neighbour rip or pin-access edit.
   - sle_cland_w537_s_s10: NOT cleared. real 2 -> 1 after step 1; step 2 left real 1 and introduced 1 short (rejected, not a record).
   - sta_cland_w1574_e_s26, 3 station_tail1 units: running in sequence (epyc13 QC-DRC-REPAIR/classA.log).
   - sta_cland_w515_s_s10: the counted sha b12800051d24 is NOT in AGIdock 1114 (sta_cland_w515_s_s10 and ..._ax_ce672dce72 have other shas 5a3a9d44.. / ce672dce..); cannot fetch the counted db; owner of the record must say which db is counted.
   - w2104_s_s34 skipped (waiver).
3. B/D: not started (class A first). Example plan: one B and one D after class A, on epyc13/epyc7, df check first (epyc13 scratch2 92%).
4. Patched all-markers drc_truth copied from epyc8 HEAD-DRC-B/lep0n/tool to epyc13+localhost QC-DRC-REPAIR/drc_truth_all/: drc_truth.py sha256 133082c59240e46af92d42f66697707f2337f277e1f5c0dc0ab38b20d73f85c4 (one-line diff vs rt/current: drops the [:20] on real_first), drc_truth_def.py cd7c5542996d5bad58b4a7ebaf5e9e30e687309fb1ed3ee2119197acef1eeead, drc_truth_geo.py f7ccadbf9a2968b1bd687721ad956c863f64bb352d7c82e35f2893d6509d1c46.
5. 7 unmapped units (cbf_q00_s2 already has a QC-HEAD-LANE truth: 9 real): fresh drc_truth running one at a time (fetch from AGIdock, patched tool, 48 GB) log localhost QC-DRC-REPAIR/unmapped.log.

## UPDATE 3 QC-DRC-REPAIR (COORD msg: merged DRC N/A, full signoff, rejected list)
- Merged DRC: no macros: merged DRC not applicable (std-cell block). DRC evidence = drc_truth real 0 + short scan 0 + PG pass.
- w517_n_200 full signoff.py run with overlay (kit = copy of QC-SWEEP-FIX kit_ov, post-route SDC, hold in 0 / out -25), orig control and new run side by side (epyc13 QC-DRC-REPAIR/u2/ov_orig, ov_new): both give TT setup 174.2, FF hold 19.52 (sdc -19.79) and both end NOT SIGNED for the same reasons (drc NOT RUN in the minimal profile, sdc_provenance post-route not golden, sdc_lint FAIL, face_guard NOT RUN, no route binding). So the new db is timing-identical to the signed db but a SIGNED record is not producible with this kit. Sent to OPS-LANE: unit, old/new sha, evidence paths, labels (5_2_route.json written from the ECO router result, not a route checkpoint; paired STA diagnostic; full run above). Counted record NOT replaced.
- w537_w_s10: stage-1 ROUTED db ce8245d4bec2 (counted feae27d245b4); timing not run yet (needs a kit with the same overlay).
- DRC-OPEN, rejected repairs (no more attempts until class A finishes; for a later class-specific approach):
  * sle_cland_w517_n_s10_2: real 2 (net44, net65 M2 EOL at x=21969, west tile edge); step 1 no change, step 2 DRT-0255 maze cannot find path net65. Ideas: neighbour rip, pin-access edit at the tile edge.
  * sle_cland_w537_s_s10: real 2 -> 1 after step 1; step 2 left real 1 and added 1 short (rejected).
- sta_cland_w515_s_s10 skipped: OPS-LANE says counted sha b12800051d24 (indexed as sle_st_a_v1__cl67389ecd, RTX-FULL-AGI-META, odb not under /archive/1114); waiting for its path.
- Still running: class A sta_cland_w1574_e_s26 and 3 station_tail1 (epyc13 classA.log); 7 unmapped fresh truths (fetch from AGIdock is slow; localhost unmapped.log).

## UPDATE 4 QC-DRC-REPAIR (old-basis re-run for w517_n_200 / w537_w_s10)
- The old-basis kit /srv/opentallas-scratch3/claude/codex-qc-sul1-qualified-1106/qual/sle_cland_w517_n_200/kit does NOT exist on any host I can reach (epyc7/8/9/10/13/14, intel2, intel3, localhost: ls only, nothing copied, nothing run on scratch3). Per COORD: stop; I did NOT substitute the post-route-SDC kit_ov. Replacement of the counted db cec1348818e9 by ee80414b943d (and feae27d245b4 by ce8245d4bec2) therefore needs an explicit owner acceptance of the basis change (post-route SDC, sdc_lint FAIL/face_guard not run) or a golden constraint.sdc + boundary_guard_context + core.json from somewhere else. Evidence stays as posted (new db and orig control identical on the same basis: TT setup 174.2, FF hold 19.52).
- w537_w_s10: same blocker (its original kit is also a scratch3 qualified kit, not looked for), so no timing/full signoff run; stays "stage-1 ROUTED repaired db, not replaceable".
- sta_cland_w515_s_s10: counted, no retrievable db (skipped).

## UPDATE 5 QC-DRC-REPAIR (record e41f1d4f for w517_n_200; face_guard / antenna / latch_swap; w537_w_s10)
All paths on epyc13 under /srv/opentallas-scratch2/claude/QC-DRC-REPAIR/.
- w517_n_200, new db ee80414b943d (old counted cec1348818e9, old record 049a7aa7 kept as evidence):
  * ANTENNA: MEASURED PASS. OpenROAD check_antennas on the new db: 0 net violations, 0 pin violations (u2/ant/new.log); control on the old db identical (u2/ant/orig.log); old record had antenna count 0 from 5_2_route.json.
  * FACE_GUARD and LATCH_SWAP: NOT RUN, and cannot be run faithfully. They need the synthesized netlist 1_synth.v, boundary_guard_context.json, core.json, pins.json of the swept scratch3 kit (old record: face_guard netlist .../kit/run/results/.../1_synth.v, 1036/1036 ok); AGIdock keeps only 6_final.v. Searching other hosts for copies: see below. I did NOT substitute anything.
  * Supporting evidence (not a pass): connectivity digest of old and new db is IDENTICAL: sha256 of the sorted instance list (name, master, orient, location) + per-net terminal sets, 48034 lines each, 80d4e3e505a90bf8... for both (u2/ant/d_new, u2/ant/d_orig netlist.txt). The ECO changed routing only, so the netlist both checks read is unchanged; this is why the old PASS is expected to hold, but it is an argument, not a run.
  * Record e41f1d4f04b1... stays: SIGNED (minimal, waiver), sdc_lint FAIL (post-route SDC), face_guard/latch_swap NOT RUN, antenna NOT RUN in the record itself (measured separately above). COORD decides whether the structural-identity argument is enough or the swap stays marked as OPS-LANE wrote.
- w537_w_s10 (old basis kit also gone): kit_t built by kitless.py --allow-postroute-sdc (sdc_lint carries the archived overlay -40/0), paired runs ov/new_base and ov/orig_base on the same SDC: both TT setup 144.51, FF hold 17.2 (sdc -17.17): control delta 0.00. new = SIGNED only under a PRIVATE proposed waiver row (ov/WAIVER-PROPOSED.tsv; COORD must write the real row; no row exists), orig = NOT SIGNED (drc NOT RUN, post-route SDC). Antenna: 0/0 on both; netlist digest identical (2e51f444...). Same NOT RUN gaps (face_guard, latch_swap, sdc_lint FAIL), so per COORD no SIGNED record is sent to OPS-LANE for this unit; evidence only (new db ce8245d4bec293b..., old feae27d245b4...).

## UPDATE 6 QC-DRC-REPAIR
- w537_w_s10: real waiver row written by OPS-LANE (COORD authorised); full signoff on ce8245d4bec2 SIGNED (minimal, waiver matched, BOUND-RECEIPT), record epyc13 QC-DRC-REPAIR/sle_cland_w537_w_s10/ov/new_base/so0/signoff.json sha 830c97b2a7ef95ed...; face_guard/latch_swap NOT RUN carried by identical netlist digest 2e51f444..., antenna measured 0/0, sdc_lint FAIL (post-route SDC). OPS-LANE enqueued it; old record be2dac2c / db feae27d245b4 kept.
- sta_cland_w1574_e_s26: CLEARED at step 1 (real 2 -> 0, 142 markers), shorts 0, PG pass, stage1 ROUTED, new sha bdfecbb5b0ded0576837a0127d42ec169d8fe4de0f07dc5f71fd750ff7d05f60 (counted 7c4de145e6a4). Not yet: waiver row, paired control, digest, antenna, full signoff.
- station_tail1 h16 running (1 real marker, net u_r.g_l7[1].u_lo.g_exact.u_d.n_1052); h17_n7 and h17_n9 queued behind it. Unmapped 7 units: AGIdock fetch still slow, no truth yet. Classes B/D not started.

## UPDATE 7 QC-DRC-REPAIR: evidence set for sta_cland_w1574_e_s26 (awaiting COORD row; full signoff NOT run)
Counted db 7c4de145e6a44adc5e590cb7c5e3b49485ff4b94f4ae4a5426aef88616ba378a (record from AGIdock archive), new db bdfecbb5b0ded0576837a0127d42ec169d8fe4de0f07dc5f71fd750ff7d05f60 (one local reroute M2-M7 of the 2 real-marker nets, others frozen, DRT 0). Paths: epyc13 /srv/opentallas-scratch2/claude/QC-DRC-REPAIR/sta_cland_w1574_e_s26/.
- drc_truth real 0 (142 markers), short scan 0 shorts (3,270,385 shapes), PG PASS: s1/ver/. No macros, merged DRC not applicable.
- Antenna: 0 net / 0 pin violations on both dbs (ov/chk).
- Netlist digest identical old vs new: sha256 70524429970173c584751b22920e7c24ae75682f3574b652be95afaaee9a1bed, 144975 lines each (ov/chk/new and ov/chk/orig, netlist.txt).
- Paired control on the same post-route SDC kit (ov/kit_t, kitless --allow-postroute-sdc, archived overlay -40/0): old and new both TT setup 200.85 ps, FF hold 12.91 ps (sdc -18.44), delta 0.00 (ov/new_base.run.log, ov/orig_base.run.log; both NOT SIGNED without a waiver, as expected).
- ECO router report, not a route checkpoint: ov/new_base/route_binding.json.
- Proposed row: ov/WAIVER-PROPOSED.tsv (sha256 3e73d64c71dc0f4d4ae58c3e41ea382a987a314c4a61072b3bd0425d9381f09d; control delta 0.00, sdc sha 9624e1fb...). COORD writes the real row; then I run the full signoff with it.
- Fetch change: the 6 unmapped units stream AGIdock -> epyc13 scratch2 in parallel (localhost QC-DRC-REPAIR/par_fetch.sh, log par.log), drc_truth staggered 10 min apart. Class B and D examples next after class A.

## UPDATE 8 QC-DRC-REPAIR (class A finished; unmapped truths)
Class A final status (epyc13 /srv/opentallas-scratch2/claude/QC-DRC-REPAIR/):
- CLEARED + stage-1 ROUTED: sle_cland_w517_n_200 (SIGNED record on waiver, in export), sle_cland_w537_w_s10 (same), sta_cland_w1574_e_s26 (same), qfd_dv_s8_station_tail1_h17_n9_s10_bt3 (step 1, real 1 -> 0, shorts 0, PG pass, new sha c6f80412a2d88805665372887d4cc6cac359fa3c2e5969fa2ff928c5ba96c69f vs counted 79cc5d69d4cb). The tail1 db is a std-cell block with no macros? (qfd_dv: check before claiming merged DRC N/A); evidence set (paired control, digest, antenna) NOT yet done; per COORD each further cland-type unit goes per unit to COORD, so none run until asked.
- DRC-OPEN (rejected, no further attempt now, for a class-specific approach): sle_cland_w517_n_s10_2 (net44/net65 M2 EOL at tile edge, step 2 DRT-0255), sle_cland_w537_s_s10 (real 2 -> 1, step 2 added a short), qfd_dv_s8_station_tail1_h16_n9_s11_bt3 (real 1 on u_r.g_l7[1].u_lo.g_exact.u_d.n_1052: step 1 no change, step 2 ECO failed), qfd_dv_s8_station_tail1_h17_n7_s8_bt3 (real 1 on ...u_local/rq: step 1 no change, step 2 ECO failed). Pattern: the "own-metal cover 0.00" EOL marker on a single net is reproduced deterministically by step 1; step 2 (M3-min + cleared guides) fails or adds shorts in 4 of 8 units.
- sta_cland_w515_s_s10: counted, no retrievable db (skipped). sle_cland_w2104_s_s34: waived, skipped.
Unmapped units, fresh drc_truth (patched all-markers tool, streamed AGIdock -> epyc13): sle_sc_v1__cl115da35f 1325 markers, class A 1025, real 24; sle_su_l1__cl5ea486db 753 / 540 / real 9; sle_su_l1__clc6d66f5b 1617 / 1291 / real 32. Four more (slw_hc1 cle683a076, slw_su_l0, slw_su_l1 cla2a78701, clcc9d0155) are fetched and run staggered 10 min apart; results next update. These are class B/D-type units (9-32 real).
Pin-aware short scan: pinsweep/<sha>.json written for the three signed dbs (OPS-LANE copied them to the hub results folder); signoff.py keeps block_pin_shapes only in the top-level short_scan, not in checks.short_scan (tool gap). w517 re-run so1 (new record id 60354bed...) done for the die-correction test, not enqueued by me.
Next: one class B and one class D example (candidates: B sle_su_l1__cl5ea486db 9 real; D sle_sc_v1__cl115da35f 24 real incl. Corner/Metal spacing) after the remaining truths; epyc13 df first (>=300 GB free), 10-min stagger.

## UPDATE 9 (QC-DRC-REPAIR, 12-14) - B/D examples started, tail1_h17_n9_s10 evidence, DRT-0255 diagnosis

1. Class B example sle_su_l1__cl5ea486db started on epyc13 (64 GB, M2 step then M3 step, log classB.log); class D example sle_sc_v1__cl115da35f scheduled 10 min later (classD.log). MemAvailable was 689 GB. Siblings wait. Both use the patched all-marker truth already in result_fresh.json (B: 9 real, 14 nets; D: 24 real, 41 nets).
2. station_tail1_h17_n9_s10_bt3 (new c6f80412..., counted 79cc5d69...): ECO changed wiring only. Netlist digest old == new (e6d0e789ace9331891753ad0a2f372f610957447c419862bb3c031100f226661, 232857 lines). Antenna: 0 net / 0 pin violations on both. Macro check: block has 5 sram instances (ot_sram_1r1w_32x64_m1), so merged DRC applies; not yet run. Paired control NOT run: the archived 6_final.sdc is a zero-byte file and the kit dir QC-RC97V1/.../_synth0 exists on no host, so a kitless post-route-SDC kit cannot be built from the archive; this needs a COORD decision (waive on digest + antenna evidence, or supply kit). Full signoff waits for the waiver row; I do not write it.
3. DRT-0255 diagnosis (read-only copies). All four step-2 failures abort in DRT at the same point: step 2 (ECO_MINL=M3) fails on one net in one routeBox. w517_n_s10_2: net65, box (19950,27930)-(23940,31920); path search ends at the input65 BUFx2 / AO21 pins (x 23265, y 30555 area). tail1_h16_n9_s11 and tail1_h17_n7_s8: the failing net is a u_ring/g_ring cell net, same pattern. Step 1 (M2 allowed) finishes with 0 DRT violations, 0 kept_changed, but the Lef58EolKeepOut M2 marker (box 21969,29862-21978,29880, net65, own-metal cover 0.00) is reproduced: the router re-picks the same M2 pin-access stub at the AO21 pin. Step 2 forbids M2 for the net, but the AO21 input pins are M1 and need an M2 landing, so the maze has no way in. Cause: pin-access M2 stub forced by the cell pin, with neighbouring frozen M2 wires leaving no alternative stub.
   Proposed class method (not yet tried, one unit first): keep M2 allowed (ECO_MINL M2) but also rip the frozen nets whose M2 wires lie within about 200 nm of the marker, so the pin-access stub can move; ECO_CLEAR_KEPT_GUIDES 1. Try on w517_n_s10_2 only, then the other three. I could not enumerate the neighbour nets yet (odb::dbWireShapeItr is not exposed in this OpenROAD build); I will use the 6_final.def dump instead.
4. Wrong-die state of the three cleared units (w517_n_200, w537_w_s10, w1574_e_s26): SIGNED records exist and are exported under die key QC. The tally reads the die key qwen_compute and still counts the old dbs (DIE-BOUND.tsv pins w517 to cec13488). Nothing is claimed counted until the tally shows the new sha. OPS-LANE holds the supersede-die tool change (b8f5559f2af, d5886fe74ad) awaiting COORD approval.

## UPDATE 10 (QC-DRC-REPAIR, 12-14) - NET LIST before the run: sle_cland_w517_n_s10_2 neighbour-rip method (COORD-approved, read-only copy s3/)
Marker nets: net65 (M2 Lef58EolKeepOut at 21969,29862) and net44 (21969,15822). Frozen neighbours with M2/M3 wire within 200 nm of a marker box (from a DEF dump of the counted db), ripped together with the marker nets, M2 allowed, kept guides cleared:
net65 side: u_ring/_03888_, u_ring/_05965_, u_ring/net1351, u_ring/net1437.
net44 side: rst_xn[2], u_ring/_03907_, u_ring/_05988_, u_ring/net1352, u_ring/u_ring.dch[2].sd_c[11], u_ring/u_ring.dch[2].u_dsel/g_srep.dr[24].
12 nets in all. Reject rule: any added short or marker elsewhere (fresh drc_truth, short scan, PG vs the counted db before-values). Table follows after the run.

## UPDATE 11 (QC-DRC-REPAIR, 12-14) - w517_n_s10_2 neighbour-rip pass 1 result + pass 2 net list (posted before the run)
Pass 1 (12 nets, M2 allowed, guides cleared, from counted db): DRT violations 0, open 0, kept_changed 0, kept_lost 0.
| | before (counted) | after pass 1 (f4629e7f0148) |
| drc_truth markers | 23 | 22 |
| real candidates | 2 (net44, net65) | 1 (net44) |
| short scan | 0 | 0 (14588 of 14595 nets wired) |
| PG | PASS | PASS |
net65 Lef58EolKeepOut cleared; net44 marker (21969,15822) unchanged; nothing added elsewhere. Not yet rejected, not yet clean: stage1 not run.
Pass 2 (same method, wider radius 400 nm around the net44 marker, from the pass-1 db; clock net clknet_leaf_9_fclk excluded): net44, rst_xn[2], u_ring/_01909_, _03907_, _05367_, _05988_, net1321, net1352, u_ring.dch[2].sd_c[11], sd_c[75], u_dsel/_075_, u_dsel/g_srep.dr[24], dr[25], u_dsel/y_c[17] (14 nets). Result and table follow; the other three units wait for this.

## UPDATE 12 (QC-DRC-REPAIR, 12-14) - tail1_h17_n9_s10_bt3 paired control + merged DRC; w517_n_s10_2 pass 2 result
**tail1_h17_n9_s10_bt3 (new c6f80412..., counted 79cc5d69...).** The SDC was found: the zero-byte copy was only on AGIdock; the rtx-pro export dir (localhost /home/ubuntu/signed-export-1114/qwen_compute/..._79cc5d69d4/6_final.sdc, 171987 bytes, sha256 af90ae3f... = the MANIFEST sha) holds it. The SRAM lib/lef came from the kw45 snapshot (ot_sram_1r1w_32x64_m1). Kitless post-route-SDC kit built; paired runs on the same SDC, evidence in epyc13 QC-DRC-REPAIR/qfd_dv_s8_station_tail1_h17_n9_s10_bt3/ov (new_base, orig_base):
- Timing control: new and old identical: TT setup 19.9, FF hold -61.76 (sdc -24.38); control delta 0.00. Both NOT SIGNED (post-route SDC, sdc_lint FAIL, face_guard NOT RUN); new DRC 0, old DRC None. Note the FF hold is negative under this SDC for BOTH dbs, so it is the SDC basis and not caused by the ECO; no sign-off claim from this.
- Merged DRC (merged_drc_record.py, --landing-check, same tool as MERGED-DRC-2, no deck edit): NA on both the new and the old db: "only generated memory / hard-IP abstract macros (no layout exists)" (the 5 SRAM instances are one abstract master). Per the owner SRAM-empty rule this means merged DRC adds nothing beyond the block DRC (0 real, fresh drc_truth). Records: epyc13 .../qfd_dv_s8_station_tail1_h17_n9_s10_bt3/mdrc/{new,old}/out/record.json.
- State to report: ROUTED, block DRC 0, merged DRC NA (abstract macros), timing control delta 0.00 but both NOT SIGNED on the post-route SDC. I do not ask for a waiver.
**w517_n_s10_2 pass 2 (14 nets, radius 400 nm): REJECTED.** DRT 0, but open nets 4 (pass 1 had 0), markers 22, real 1 (net44 EOL marker unc
(UPDATE 12 above was cut by the full hub disk after "unc"; the full UPDATE 12 follows, then UPDATE 13, then the w537_s_s10 result.)

## UPDATE 12 (QC-DRC-REPAIR, 12-14) - tail1_h17_n9_s10_bt3 paired control + merged DRC; w517_n_s10_2 pass 2 result
**tail1_h17_n9_s10_bt3 (new c6f80412..., counted 79cc5d69...).** The SDC was found: the zero-byte copy was only on AGIdock; the rtx-pro export dir (localhost /home/ubuntu/signed-export-1114/qwen_compute/..._79cc5d69d4/6_final.sdc, 171987 bytes, sha256 af90ae3f... = the MANIFEST sha) holds it. The SRAM lib/lef came from the kw45 snapshot (ot_sram_1r1w_32x64_m1). Kitless post-route-SDC kit built; paired runs on the same SDC, evidence in epyc13 QC-DRC-REPAIR/qfd_dv_s8_station_tail1_h17_n9_s10_bt3/ov (new_base, orig_base):
- Timing control: new and old identical: TT setup 19.9, FF hold -61.76 (sdc -24.38); control delta 0.00. Both NOT SIGNED (post-route SDC, sdc_lint FAIL, face_guard NOT RUN); new DRC 0, old DRC None. Note the FF hold is negative under this SDC for BOTH dbs, so it is the SDC basis and not caused by the ECO; no sign-off claim from this.
- Merged DRC (merged_drc_record.py, --landing-check, same tool as MERGED-DRC-2, no deck edit): NA on both the new and the old db: "only generated memory / hard-IP abstract macros (no layout exists)" (the 5 SRAM instances are one abstract master). Per the owner SRAM-empty rule this means merged DRC adds nothing beyond the block DRC (0 real, fresh drc_truth). Records: epyc13 .../qfd_dv_s8_station_tail1_h17_n9_s10_bt3/mdrc/{new,old}/out/record.json.
- State to report: ROUTED, block DRC 0, merged DRC NA (abstract macros), timing control delta 0.00 but both NOT SIGNED on the post-route SDC. I do not ask for a waiver.
**w517_n_s10_2 pass 2 (14 nets, radius 400 nm): REJECTED.** DRT 0, but open nets 4 (pass 1 had 0), markers 22, real 1 (net44 EOL marker unchanged), shorts 0, PG pass. Pass-1 db f4629e7f0148 remains the best result: real 2 -> 1, markers 23 -> 22, no added shorts/opens. Method fixes the net65 stub but not the net44 stub; I am NOT launching the other three units on this method until COORD says; the net44 marker needs a different lever (pin-access stub of the AO21 pin is fixed by the cell, M1 pin shape).
**B/D examples:** both repair_unit2 runs are in progress on epyc13 (classB.log, classD.log).

## UPDATE 13 (QC-DRC-REPAIR, 12-14) - net44-type marker diagnosis (read-only, posted before any attempt) + 200 nm method on the other three units
**Diagnosis, w517_n_s10_2 net44, Lef58EolKeepOut M2 box (21969,15822)-(21978,15840), 18 nm gap.** Counted-db DEF: net44 pin A1 of u_ring/_13023_ (AO21x1, placed 21924,15660 N). The pin is reached by VIA12 at M1 (21969,15849), a VIA23 above it and a short M2 pad (rect -23..0 x -9..9, so an 18 nm high, 23 nm long stub ending at x=21969) at y=15849. The net's M2 trunk runs horizontally at y=15813 from x=20925 and ENDS at x=21969 (VIA23 up to the same M3 vertical, x=21969, which runs 15615..15849). So two M2 shapes of the same net, trunk end at y=15813 and pin pad at y=15849, face each other across the 18 nm gap at the same x: the marker is that gap (EOL keepout of the trunk end against the pad). It is a self-inflicted end-to-end gap on the pin-access stack, not a neighbour conflict, which is why ripping neighbours (pass 1/2) cannot clear it: the router re-picks the same V12 (the only landing point it uses on this M1 pin) and the same M3 jog.
Candidate clears, in order of cheapness: (1) an ECO that fills the gap: add an M2 vertical piece (21969,15813)-(21969,15849) so trunk end and pad become one shape (no gap; M3 jog then redundant); needs a check for the M2 wrong-way width/length rule; (2) move the M2 trunk end one track down (y=15777) so the gap is 54 nm; (3) pin access via a different M1 point (a via swap) if the pin shape allows a second V12; (4) cell move is not needed. Not attempted. Proposed attempt (1) on a copy, same checks, only after COORD agrees.
**200 nm method, other three units:** started 02:5x on epyc13, one at a time, 10 min apart (w537_s_s10, tail1_h16_n9_s11, tail1_h17_n7_s8); each in <unit>/s5 with nets.txt (marker nets + frozen M2/M3 neighbours within 200 nm of every real marker box, clock nets excluded), same checks (fresh drc_truth, short scan, PG), same reject rule. Net lists are on disk at epyc13 QC-DRC-REPAIR/<unit>/s5/nets.txt because the hub was full; tables follow.

## UPDATE 14 (QC-DRC-REPAIR, 12-14) - 200 nm neighbour-rip, w537_s_s10 (19 nets, nets.txt on epyc13 s5/)
| | before (counted) | after (d0f000854eda) |
| DRT violations / open nets / kept_changed | - | 0 / 0 / 0 |
| drc_truth markers | 21 | 18 |
| real candidates | 2 | 1 |
| short scan | 0 | 0 |
| PG | PASS | PASS |
Cleared: the M4 Lef58EolKeepOut (65837,41976) on y_c[8] / sr[6].u_sel/_11_. Remaining real: M2 Lef58EolKeepOut (69849,29358) net u_ring/_00708_ (same unchanged-by-reroute kind as net44). Accepted by the reject rule (no short, no marker added). Not clean, stage1 not run. tail1_h16_n9_s11 and tail1_h17_n7_s8 still running (10 min apart).

## UPDATE 15 (QC-DRC-REPAIR, 12-14) - 200 nm neighbour-rip results for the last two units; class D step-1 failure
| unit | nets ripped | DRT/open/kept_changed | markers before -> after | real before -> after | shorts | PG |
| tail1_h16_n9_s11 (1b8bd76bd172) | 8 | 0/0/0 | 103 -> 103 | 1 -> 1 | 0 | PASS |
| tail1_h17_n7_s8 (c69d4268f0d7...) | 5 | 0/0/0 | (86 after) | 1 -> 0 | 0 | PASS |
h16: no change; the single real marker (M2 Lef58EolKeepOut 13932,146430, net u_r.g_l7[1].u_lo.g_exact.u_d.n_1052) is the same unchanged-by-reroute kind as net44. Reject rule not triggered, no benefit.
h17_n7: CLEARED, real 0, fresh drc_truth + short scan 0 + PG PASS. Stage-1 record (OT_AUTO_EXPORT=0, not spooled, name ..__drcfix, 5_2_route.json from the ECO router result, not a route checkpoint): epyc13 QC-DRC-REPAIR/qfd_dv_s8_station_tail1_h17_n7_s8_bt3/s5rec/signoff.json sha256 821999e634e7b30f3df5a606867175425c9c4b340e128f6d7e50986157bd4836, odb sha256 c69d4268f0d7c06d62f6b03c1ec344b631f5c904866b56727aae1c3a62aeceec. Same ROUTED-only status as the h17_n9_s10 record (no sign-off); OPS-LANE enqueues, I do not.
Class D example sle_sc_v1__cl115da35f: step 1 ECO FAILED, DRT-0155 "Guide in net clk_t101 uses layer M8 outside the allowed range M2-M7" (kept clock net with M8 guides; same cure as w517 step 2: clear kept guides). Re-running the 41 marker nets with ECO_CLEAR_KEPT_GUIDES=1, M2-M7 (s6/). Class B example still in step 1.

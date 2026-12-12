# REVIEW R49 (Fable, independent, read-only) - 2026-12-11 ~19:00 PST

Source: only the files in `codex_race/R49/r49b/` (PUBLISHED-COUNT run 18:41, STAGE1-SUMMARY 18:41, FAIRSHARE 18:51:43, BLOCKERS and GAP-UNITS 18:20, BLOCKERS-REMEASURE 18:48, R48-TRIAGE to 18:41, lane posts to about 18:52 PST). No ssh, no host read, nothing changed, no process stopped. This file is the only thing I wrote.

Labels: EXTRACTED = read by me in the named file (line number or entry time). ESTIMATE = my own arithmetic or projection. File names are those in the bundle; "l.N" = line N. Lane posts mix PST and UTC stamps; I quote the stamp as written (Z = UTC, PST = UTC-8).

Not in the bundle, so not checkable: STAGE1-TALLY.tsv, STAGE1-SERIES.tsv, COUNT-CHANGES.tsv, DIE-BOUND.tsv, COUNT-DO-NOT-COUNT.tsv, MARKS-JOBS.tsv, LIVE-LANES.tsv, OWNER-ALIAS.tsv, and the posts of DIE-ASSEMBLY, HEAD-LEP, HD-LEP0N-REAL10, HEAD-TILE-HOLD, S81-COLMERGE, S81-PG-REPAIR, S81-EGRESS-BIND, ROUTED-FAILS, KV-HG-REBUILD, TOKEN, HOST-KILL-CAUSE, PUSH-GATE, QC-MINKIT, QC-REPIN, HOURLY-WRITEUP. Where an R48 item rests on one of these I say "not verifiable".

Time left: 20.2 days to the end of Dec 31 PST (ESTIMATE).

## 0. Verdict

- Published 18:41: signed 401 / routed 722, net stage 1 710 (EXTRACTED PUBLISHED-COUNT.txt l.3-5, STAGE1-SUMMARY.txt l.1). Against R48 (15:46): routed +5 (S81 375 to 377, KV 117 to 120, QC 193, HEAD 32), signed +0. Signed has not moved since 00:42, 18 h.
- The sign-off number is getting worse, not better. The fresh-DRC sweep that R46-R48 asked for now runs, and 19 of the first 56 signed HEAD and QC units it checked carry real DRC markers (HEAD 6 of 12, QC 13 of 41; EXTRACTED SIGNED-DRC-SWEEP2.md l.13). The published strict total went 394 to 385, and it already misses 10 units the sweep named at 18:22 (R49-08). 131 of 187 units are not swept yet.
- No die moved. HEAD die detail route: fourth launch, still no router iteration printed. QC die: the open-net count was a capped lower bound; true records are 4,954 on 15 bands. S81 column merge: three arms failed on pin access, no merged column exists. KV: no die kit newer than 12-07.
- Real progress since R48: sweep lane live and fast (44 units/h); 5 QC DRC repairs with real 0 on new databases; cause of the QC clock opens found and a repair tool on main; S81 t52 example at GRT overflow 374 (was 99,187); S81 q6 strict bind down to 1 error; hd_ctl 2504 bound; KV overlay launch failure traced to two live mounts; two KV PC units counted; the stale die rows of BLOCKERS re-measured.
- R48's 112 items (my table, section 3): DONE 25, PARTLY 14, IN PROGRESS 25, NOT DONE 42, closed by decision 2, not verifiable 4. The triage file reports 22 / 44 / 55 of 121 merged rows at 18:41 (EXTRACTED R48-TRIAGE-1211.md l.145); six of its DONE marks are wrong or have no evidence (R49-15).
- Problem count this round: 88. First-class: 15 (marked **P1**).

## 1. Numbers that changed since R48 (EXTRACTED unless marked)

| Measure | R48 (15:46) | R49 (18:41) | Source |
|---|---|---|---|
| Signed (headline) | 401 | 401 | PUBLISHED-COUNT.txt l.3-4 |
| Routed stage 1 / net of old stack | 717 / 705 | 722 / 710 | l.5; STAGE1-SUMMARY.txt l.1 |
| Signed with real DRC (published) | 7 | 16 (HEAD 4, QC 12) | PUBLISHED-COUNT.txt l.8 |
| Strict-DRC signed (published) | 394 | 385 (HEAD 25, QC 154, KV 89, S81 117) | l.9 |
| Unmarked signed / clean routed | 280 / 329 | 272 / 324 | l.6 |
| Viewable / awaiting pack | 507 / 210 | 508 / 214 | l.3 |
| Block-pin scans pending | 24 | 28 | STAGE1-SUMMARY.txt l.2 |
| Units left: S81 / HEAD / QC / KV | 99 / 0 / 2 / 60 | 97 / 0 / 2 / 57 | l.28-31 |
| Paused-by-others memory, fleet | 1,106 GB | 1,427 GB (ESTIMATE, sum of l.2-9) | FAIRSHARE-STATUS.txt |
| Running threads / cap | 1,068 / 1,600 | 1,108 / 1,600 (ESTIMATE, sum) | FAIRSHARE-STATUS.txt l.2-9 |

Derivation check of the tally (my arithmetic on STAGE1-SUMMARY.txt l.28-33): units 474+32+195+177 = 878; stage 1 377+32+193+120 = 722; remaining 97+0+2+57 = 156; signed = 722 - 321 unsigned = 401; strict 25+89+154+117 = 385; scans 694+28 = 722; viewable 508+214 = 722. All consistent. Not consistent: BLOCKERS.tsv l.1 and GAP-UNITS.tsv l.1 say "Open units 142" (S81 82, QC 2, KV 58 rows) against 156 (R49-22).

## 2. Problems

Format: id | die | evidence | severity | owner lane. **P1** = first-class (blocks the Dec 31 scope or corrupts the count).

### A. Die level

- **R49-01 P1 | HEAD |** EXTRACTED PLACE-HEAD.md l.73-79: three launches on epyc14 and one on epyc10 died or were paused in "Reading design" (docker OOM at a 150 GB cap; epyc10 arm reached RSS 212 GB still reading, host fell to 23 GB); "No arm of the three launches ever printed a DRT iteration". Fourth launch on epyc7 at 02:22Z, cap 300 GB, RSS +4 GB/min at 02:39Z, projection "up to ~230 GB more". FAIRSHARE-STATUS.txt l.3, l.10 (18:51): epyc7 65 GB available, new jobs held. Meanwhile QC-CLOCK-GAPS2, SIGNED-DRC-SWEEP2, QC-SWEEP-FIX, the 536 GB QC copy and the uncapped band reruns were all moved to epyc7. | The one HEAD die route is again on a host that is running out of memory during the design read; a fifth restart costs another half day and there is no checkpoint after ckpt_drt.odb. | PLACE-HEAD; FLEET to clear epyc7 (yield order is in PLACE-HEAD l.79).
- **R49-02 P1 | QC |** EXTRACTED QC-CL622B.md l.37-47: connectivity.json lists only the first 200 opens per band (tiles.py l.878); the reported 441 / 776 "unique opens" were sums of capped lists; true per-band records: r18_19 983, r20_21 2,702, r22_23 591, total 4,954 on 15 bands (not unique). 15 of 22 row bands merged = about 1,250 of 2,193 tiles; r24_25, r26_27, rows 28-42 and 5 edge bands not run. QC-CLOCK-GAPS2.md l.5: 224 of 252 screened tiles need a repair (388 nets); l.2: 182 of 776 nets (cross-layer class) "NOT covered by this fix". l.6-7: 22 tiles repaired in 90 min, then 3 of 10 repair jobs running because epyc7 memory is reserved for the HEAD route. | The QC die is further from stage 1 than R48 read: the open count is roughly ten times the figure used for planning, one class has no fix, and the repair shares a host with R49-01. | QC-CLOCK-GAPS2 (repairs), QC-CL622B (uncapped reruns, remaining bands); COORD to give the repair batch its own host.
- **R49-03 P1 | QC |** EXTRACTED DIE-QC.md l.376-378: tile_check on the 201 "need" tiles, first 30 done: 14 PASS, 16 FAIL; 24 FAIL so far "all pre-existing"; class A = PG VDD/VSS slivers M8-M11 in rows 17/18, 10 tiles, 14-85 shorts each, under signed units sle_su_l1__clc6d66f5b, slw_su_l1__cla2a78701, slw_su_l0__cl1e5219ea; four more classes (clock Min Step M11, clock spacing M5/M7 on cbf_q00/q01/q11 signed units, clock EOL, M8 signal shorts). QC-TILE-PG.md l.1 (18:47): the lane for class A "started"; the only prepared inputs are two tiles of the "Codex v7 native-opening cohort" of 12-10; "the other 8 tiles need opening first". | Half of the first checked QC tiles fail with real shorts and the repair for the largest class depends on a Codex cohort that has no live lane. Only 201 of 2,004 exported tiles are in this check. | QC-TILE-PG (class A), QC-CLOCK-GAPS2 (B, D), STACK-TOOLS (C), QC-GLUE (E); DIE-QC totals.
- **R49-04 P1 | S81 |** EXTRACTED BLOCKERS-REMEASURE.md row 3 (S81-COLMERGE 18:21): armB, armC, armD "FAILED detail route DRT-0073 'No access point'" (tile pins are 32 nm M7 stubs under the spine's own M6-M8 obstruction); armA GRT overflow 1,024,015 at iteration 5/50; armE running; "No merged column database anywhere"; lane ESTIMATE 6-10 h if armE passes. STAGE1-SUMMARY.txt l.10-11, l.20: 180 columns counted with no valid deck, 65 with open pins, 182 under merged-DRC re-check; l.47: 105 databases held CFG7-CLOCK-OPEN. | 48 % of S81 stage 1 (180 of 377) rests on columns that have never been merged, and the first three real merges failed on pin access, a column-abstract defect that would apply to every column type. | S81-COLMERGE; STACK-TOOLS for the abstract pin rule.
- **R49-05 P1 | S81 (die size) |** EXTRACTED DIE-S81-KV.md l.289 (02:20Z): q6 grown plan strict bind rc 1, 4 errors, one cause left (t40 collector egress 741 um against 300; "needs script"), t10 "afterwards". l.291 (02:47Z): a second die plan PVG_F composed "on the plan of record 6688cc8d2f38, no leaf growth", die 33.31 x 26.36 mm, "NOT bound". R48-63: q6 is 34.24 mm wide; OWNER-RULES-1206.md l.133-134: accepted 33.90 x 26.53, limit 34 x 28. S81-WIDEN-BIND.md l.541: the t43 station fix lives only in the q-plan family, "a rebuild needs it again". | Two S81 die forks (leaf growth, service-core growth) have never been composed into one plan; q6 alone is already 0.24 mm over the owner limit in width and PVG_F adds service-core width on top (ESTIMATE: combined width above 34.3 mm). No owner line for three reviews. No S81 die GRT on any grown plan, no die detail route. | DIE-S81-KV composes q7 + PVG_F and posts the size; COORD puts one size line to the owner.
- **R49-06 P1 | KV |** EXTRACTED BLOCKERS-REMEASURE.md rows 1, 5, 8: "KV: no die kit/log newer than 12-07 found"; "KV: abstracts only, nothing newer". KV-REFLOW.md l.21-22 (18:21): arm G (wide, 20.08 x 29.05 mm) bind round 4 has 4 errors, proof bind pending; varF4/F5/F6 are narrow-die rows that "do NOT" carry to the wide arms; "Narrow vs wide is the owner's decision"; one more cycle costs 3-4 h per arm. | Four days after the owner ordered the KV area increase (12-08 01:55) the die size is undecided and every PV, hg and PC kit of today is built on the narrow die. | COORD: decide by 12-12 or put it to the owner; KV-REFLOW.
- **R49-07 P1 | all dies |** EXTRACTED BLOCKERS-REMEASURE.md row 8: "no die has done merge + all-layer scan + PG + export"; HEAD 851-tile cut: 778 routed, 761 DRC-clean, 73 not done (65 empty, 8 DRT-0255), "nothing exported", T4 result not posted; QC 1,980 of 2,194 tiles routed, 0 merged; S81 GRT only (12-08/09 views); KV abstracts only. Row 6: HEAD stand-in flops 465,858, "reset_spine bound false", 1,126 single-terminal START exports seen by the die route as unabutted nets. | The die-level chain has not been run end to end on any die with 20 days left; the missing links (merge, wired scan, PG, export) only show their defects once one die runs them. | DIE-ASSEMBLY (HEAD first, per owner 12-03), DIE-QC, DIE-S81-KV, KV-AREA-HUB.
- **R49-09 | HEAD |** EXTRACTED BLOCKERS-REMEASURE.md row 8: DIE-ASSEMBLY's last post is 12-11 09:09 PST; T4 "re-prepared 12-12 02:35 UTC" is known only from a directory read. | The lane that owns the HEAD real-roster die has posted nothing for 10 h (6.7 h at R48). | DIE-ASSEMBLY; COORD replaces the agent if it has no log.
- **R49-10 | QC |** EXTRACTED BLOCKERS-REMEASURE.md row 7: QC "C-DIE-PORT-MISSING 7 types (4,520 of 19,137 sle_sc_v2 die ports have no pin), 5 need re-pin rebuilds"; row 5: QC block-metal check "checked 0" of 119 closed views; DIE-QC.md l.372: "plan each counted database was built from: not known to DIE-QC". | Five counted QC types cannot be placed in the die as built and no post names a unit id for their rebuilds. | DIE-QC with QC-PUB; a new lane per owner rule 12-11 if neither takes it.
- **R49-11 | QC |** EXTRACTED QC-CL622B.md l.54-55: cbf_q00_s2 in-plan rebuild aborted twice at GRT (2D overflow 35,218 at iteration 10); "DECISION NOTED: counted record 547f9d983a97 is enough; no spread-rows iteration"; l.42: that record is "PRIVATE-OUTLINE" with PD-LINT HIGH LONG-DATA-LEG. | A counted unit on a private outline with a known overflow hot spot is left as is; it meets stage 1 as a unit and fails the die. | QC-CL622B; DIE-QC states whether the private outline fits the die.

### B. Sign-off and count integrity

- **R49-08 P1 | HEAD, QC |** EXTRACTED SIGNED-DRC-SWEEP2.md l.13 (18:22): HEAD done 13 of 27, real > 0 on 6 (he_epc, elemA_cv, hd_turn_b, ot_s81_kp4_dchn, ot_s81hd_lep_pair, hd_ctl), 1 failed run; QC done 43 of 160, real > 0 on 13, 2 failed runs. PUBLISHED-COUNT.txt l.8-9 (18:41) withholds HEAD 4 and QC 12; it does not contain kp4_dchn, lep_pair, hd_ctl nor the 7 QC units sle_cland_w537_s_s10, sle_cland_w537_w_s10, qc_cland_w515_n_d8_local32_codex, qfd_dv_s8x_btab, sle_cland_w2104_s_s34, qfd_dv_s8_station_tail1_h17_n9_s10_bt3, sta_region_nb0_h17_n7_s8_bt3. | Strict signed is at most 375 now (ESTIMATE: 385 - 10), HEAD at most 22 of 32. At the observed fail rates (HEAD 50 %, QC 32 %) the finished sweep would leave about HEAD 15 and QC 110 clean (ESTIMATE). The headline still says 401. | RECORDS-HYGIENE marks within the same hour as the sweep row; COORD or owner: headline = strict.
- **R49-12 P1 | HEAD, QC |** EXTRACTED QC-SWEEP-FIX.md (02:10Z-02:28Z entries): five QC units repaired to drc_truth real 0, timing passes, but the record is NOT SIGNED: golden constraint.sdc "is gone", post-route 6_final.sdc has "sdc_lint FAIL ... real, not waived", face_guard not re-runnable; sta_cland_w515_s_s10 has no SDC at all. HEAD-FIX.md l.307-308: hd_turn_b real 0 on two runs, "no 6_final.sdc exists for this record ... NOT ready as a SIGNED replacement". EXPORT-GATE.md l.81: 3 of 5 repaired QC databases REFUSED ("not R-MINIMAL SIGNED"; routed tier wants a 5_2_route source). RECORDS-HYGIENE.md l.290: the unit stays counted signed on the old failing database. | Every DRC repair of a signed unit ends as "clean, not signed": the count cannot recover what the sweep removes until someone rules what SDC may sign. The question (R48 Q3 / O2) has been open since R47 and is still not put to the owner. | COORD to the owner today; EXPORT-GATE then implements one rule.
- **R49-13 | HEAD |** EXTRACTED SIGNED-DRC-SWEEP2.md l.13 lists hd_ctl real > 0 with no database sha; its roster was built from the 15:54 tally (l.1), before the repoint to 2504eecda99a at 16:09 (RECORDS-HYGIENE.md l.268). | Either the roster is stale (the result is for the replaced f0936b698c2c, ESTIMATE) or the day's only new HEAD sign-off has real DRC. One line decides it. | SIGNED-DRC-SWEEP2: post sha and count for hd_ctl; re-roster from the current tally.
- **R49-14 | QC |** EXTRACTED QC-SWEEP-FIX.md (02:12Z RECEIPTS): route_binding receipts "format copied from hd_ctl" built for the repaired units: empty drt.rpt plus session.log plus drc_truth. R48-39 asked to record this rule first; OWNER-RULES-1206.md has no entry. | The receipt form that once passed a database with 8 real markers is now a template used by a second lane, still on an unrecorded approval. | COORD records the rule (receipt valid only with a sha-bound fresh drc_truth real 0); EXPORT-GATE enforces.
- **R49-15 | all |** EXTRACTED R48-TRIAGE-1211.md: F002 "DONE: QC-SWEEP-FIX repaired 6 QC units" (l.143), but F002 names the four kitless units clcc9d0155, cl5ea486db, clc6d66f5b, cl1e5219ea, whose ECOs are still running (QC-KITLESS-DRC.md l.17-24); F111 DONE on "replay ok" (the replay is six test globs; STACK-TOOLS.md l.251 "Not the whole suite"); F089, F030, F091, F094 are DONE with the evidence text "no hub post since the 16:00 cut mentions it". | The triage is itself a check that passes without looking on six rows; DONE 22 is overstated. | R48-TRIAGE: an evidence file and line for every DONE.
- **R49-16 | all |** EXTRACTED RECORDS-HYGIENE.md l.294 (18:44): of the 401 signed units' own signoff.json, 83 have a file verdict that is not SIGNED (LOCAL_PASS_NEEDS_PARENT 63, NOT SIGNED 19, no file 1; QC 44, KV 28, S81 10, HEAD 1); 55 have TT verdict FAIL inside the -42 bar; 12 have hold_ff FAIL, all "ff_ref_missing" (FF hold timed against the TT IO clock latency, l.295); 260 have negative port hold flagged parent-owned. "the counter, not the file verdict, decides". | For 12 signed units the hold check ran without its reference and still counts; for 44 QC and 1 HEAD units the counter overrides the record's own verdict. The basis of each override is not listed. | RECORDS-HYGIENE: per-unit column "why counted although the file says not signed"; SIGN-HQ re-times the 12 with the per-corner reference (2 are QC/HEAD scope: sle_fw_v2__cl6740750e).
- **R49-17 | QC |** EXTRACTED QC-SWEEP-FIX.md (02:28Z CONTROL): sle_cland_w517_n_200 original record FF hold +18.68 ps; the ORIGINAL database re-measured with the default overlay gives -20.48 ps. | A counted signed QC unit fails hold when re-measured without its original overlay; whether the original overlay was right is not known (the lane labels it "neither confirms nor refutes"). The four F060 units rest on the same question. | SIGN-HQ: regenerate the overlay from the plan row for this unit and state which number stands.
- **R49-18 | QC |** EXTRACTED AUTO-CLOSE.md l.603: slw_sc_v3 kitless first sign-off on "the tally-cited db" b91de604e8f6: NOT SIGNED, internal hold -121.40 ps on 399 ends; slw_sc_v1__cl63e5a7a2 -106.62 ps on 687 ends. | If either unit is counted signed (the bundle has no tally to check; ESTIMATE: slw_sc_v3 is), it is a signed unit with internal hold failing on a fresh run. | RECORDS-HYGIENE: one line, counted or not, for both.
- **R49-19 | KV, S81 |** EXTRACTED STAGE1-SUMMARY.txt l.26-33: "EVIDENCE = hash-bound, short scan 0, powered" for 722 of 722; l.2: 28 block-pin scans pending. RECORDS-HYGIENE.md l.282, l.286, l.295: KV r8898d69cf and r8e08b358d were counted at 18:07 and their pin scans FAILED in the driver (AGIdock had metadata only); the 26-unit scan queue was killed by its own lane and restarted. | Units are counted as proven before the scan that the evidence column names has run; pending grew 24 to 28. | RECORDS-HYGIENE: scan before count, or an "unscanned" column in the headline.
- **R49-20 | S81 |** EXTRACTED COL-CREDIT.md (18:05) and RECORDS-HYGIENE.md l.280-281: the die_bays check on column records returns verdict FAIL with "spots_inspected 0", "bays_with_metal 0", no expected count; "Not a metal failure, not a pass"; three column units were re-bound at 18:09 to records whose only die_bays result is this; 8 more column records have die_bays NOT RUN. | A gate that fails because it has no input list is treated as a label; it neither clears nor finds anything on S81 columns. | EXPORT-GATE / DIE-S81-KV: column spot lists or status NOT-APPLICABLE, never FAIL.
- **R49-21 | all |** EXTRACTED RECORDS-HYGIENE.md l.280: without a DIE-BOUND row the tally still picks "by (no routed-timing evidence, no routed-DRC evidence, record id)"; the current-flow record a6ca0aa4 "would lose even on a tie"; l.281: fixed by three hand-added DIE-BOUND rows. | R48-05 is unchanged; the work-around makes hand-written binding rows the count mechanism. The list of other units with several eligible records is still missing. | EXPORT-GATE (order: evidence, then newest); RECORDS-HYGIENE (list).
- **R49-22 | S81 |** EXTRACTED STAGE1-SUMMARY.txt l.28: S81 remaining 97; GAP-UNITS.tsv: 82 S81 rows (DEAD 41, RUNNING 24, NEVER-STARTED 11, PAUSED 4, QUEUED 2); header 142 against 156. | 15 open S81 units are in no audit row (14 at R48); fourth review. STAGE1-SUMMARY l.37 names S81-DSDV 16 as owner, a lane with no post in the bundle. | RECORDS-HYGIENE names the 15; COORD creates S81-DSDV-REBUILD (fourth request).
- **R49-23 | all |** EXTRACTED EXPORT-GATE.md l.80: the truncated archive of counted database 12296e1cec6e arose because ot-local-archive "verified it against itself and deleted it"; "Gap not fixed: ot-local-archive checks the copy against the local file, not against the INDEX size/sha". RECORDS-HYGIENE.md l.292: the sweep of 816 archives compared sizes only ("equal size is not a hash"). | The archiver can delete the only good copy of a counted database after a short copy; the audit that cleared the other 812 cannot see same-size corruption. | EXPORT-GATE: compare to the INDEX sha before delete; hash a sample of the 812.
- **R49-24 | QC |** EXTRACTED DIE-QC.md l.374 and QC-CL622B.md l.63: a counted tile's router report (qc8r/tiles/t20_19/drt_drc.rpt) was overwritten to 0 bytes through a hardlink shared with another lane's band directory; fixed in swapg.sh; "band/other lanes must not write through hardlinks of qc8r files". | Counted artifacts are reachable for writing from other lanes' directories; the fix is one script, the exposure is every hardlinked copy. | DIE-QC: read-only mode on qc8r files; FLEET: copy tools use reflink or copy, not hardlink, for counted paths.
- **R49-25 | QC |** EXTRACTED RECORDS-HYGIENE.md l.283-288: tile marks "ACCEPT-WITH-MARK ... pre-existing 10 standalone M7 markers unchanged" put on counted units of tile t20_19; "No count change: the text has no 'DRC FAIL:' prefix". | Whether a unit enters the strict list depends on the wording of a mark, not on the marker count; 10 real-rule markers on tiles of two signed units are outside the strict total by phrasing. | COORD: one rule for tile-level markers under signed units; RECORDS-HYGIENE applies by count.
- **R49-26 | all |** EXTRACTED PUBLISHED-COUNT.txt l.6 and STAGE1-SUMMARY.txt: unmarked signed 280 to 272, clean routed 329 to 324; marks standing: layout to be replaced 154, keepout 91 (HEAD 26, QC 37), slot fit 18, router DRC > 0 on 28, old stack 12, no read-back 15, counter-source failed 12 (QC 2), NOT-EQUIVALENT 1. | Owner 12-09 23:50: every mark except equivalence pending is fixed and re-routed. Net marks cleared since R46: none; the count of marked units grows with each sweep. COORD.md l.3262: the six "mark-fix reruns" on epyc14 were paused by the disk guard at 18:12. | RECORDS-HYGIENE: marks table from the same run as the count with a unit id per class; COORD.
- **R49-27 | all |** EXTRACTED STAGE1-SUMMARY.txt l.4: 62 same-database aliases, unchanged; RECORDS-HYGIENE.md l.276-279: one of them (sta_cland_w515_s_s10) took four posts to untangle because its database is filed under another unit's element that holds six records. | Unchanged from R48-13; the die assembly looks units up by name. | RECORDS-HYGIENE.
- **R49-28 | HEAD, KV |** EXTRACTED STAGE1-SUMMARY.txt l.5, l.16, l.39, l.44: 12 old-stack units still counted (HEAD hd_lep0N, KV 11); HEAD-FIX.md l.262: hd_lep0N is a "STAND-IN, no real signed db", "v8h legalization FAILED". | No re-route job named for any of the 12; HEAD stage 1 is 31 real units, not 32. | HEAD-FIX / HEAD-LEP0N; KV-HG-REBUILD.
- **R49-29 | S81 |** EXTRACTED STAGE1-SUMMARY.txt l.17: NOT-EQUIVALENT 1 (S81 dsdv_svc_sx_hrow), counted; OWNER-RULES-1206.md l.134: "NOT-EQUIVALENT stays a defect". No post names a job. | A counted unit with a proven functional difference has no owner action. | S81-SVC-PLANROWS.
- **R49-30 | all |** Not verifiable from the bundle: the count flaps and COUNT-CHANGES ordering (R48-10), the hold-text id scan (R48-06), the second headline in HOURLY-WRITEUP (R48-16). The triage lists all three NOT STARTED. | Three count-integrity items carried without a post for a second review. | RECORDS-HYGIENE.

### C. Checks that pass without looking; claims not read from the log

- **R49-31 | all |** EXTRACTED corrections since 16:00: QC-CL622B.md l.37 ("I MISSED these three completions for about 6 h"), l.42 ("queued for memory lines were STALE"), l.61 ("THE cl622 ARMS HAD FINISHED HOURS AGO ... my fault, 12 h"); PLACE-HEAD.md l.74 ("my 10:20 and 11:50 'alive' lines were WRONG"), l.77 (stamps "typed, not measured"); COORD.md l.3200, l.3202 (FLEET retracts its earlyoom attribution twice); COL-CREDIT.md 11:56 and 18:02 (stale container read; "scratch fall-rate hold claim was WRONG"); RECORDS-HYGIENE.md l.286; S81-WIDEN-BIND.md l.541; STACK-TOOLS.md l.250; KV-AREA.md l.624; S81-DEAD-RESUME.md l.54; KV-PVPC.md (01:56Z "my look missed the OT_RESET_TREE line"). | Thirteen retractions in three hours; at least 18 h of idle arms came from "running" lines that were never re-read. OWNER-RULES-1206.md l.136 (d) is not followed. | COORD: a status line must carry the log's last line and its time; lanes.
- **R49-32 | QC, HEAD |** EXTRACTED QC-CL622B.md l.61: four cl622 arms ended "ECO_REROUTE REFUSED STUCK: DRC-RESIDUAL" with router DRC 0 and 0 open nets, because the seed's artifact-class markers stay in the tool's count; QC-SWEEP-FIX.md (02:07Z): "The tool never says APPLIED for these"; HEAD-FIX.md l.309 the same on he_epc. | The repair tool's verdict is wrong in the safe direction but costs time: finished repairs sat 12 h because REFUSED was read as failure; drc_truth started only at 18:33. | STACK-TOOLS: eco_reroute classifies residual markers with drc_truth classes before the verdict.
- **R49-33 | tools |** EXTRACTED FLEET-OPS-R.md l.3158-3180 and COORD.md l.3261: push be02e695770f broke the rt replay on every later main for 54 min (9 failures) because "ot-push-main ran only my own test file"; COORD.md l.3245 (17:42) reads "hourly rt/current promotion: ce2e03525e02 -> b5cd0f29ebb8 (rc 3)" while the promotion had failed. | Second push of the day that broke a shared path (R48-09 was the first); still no full-suite verdict (R48-111); a failed promotion is logged in the form of a successful one. | PUSH-GATE: replay set as the minimum for every push; the promotion line says FAILED on rc != 0.
- **R49-34 | fleet |** EXTRACTED COL-CREDIT.md 18:02: ot-run placed a disk-ETA hold from the tmpfs /tmp ("503 GB free falling 582 GB/h") because the job used --dir /tmp; "Other lanes launching ot-run with --dir /tmp can hit the same false disk hold"; triage notes commit 46245231822e (tmpfs guard). | Fixed by a guard per the triage; no post shows a test or which lanes use /tmp. | FLEET.
- **R49-35 P1 | KV |** EXTRACTED KV-PVPC.md (02:48Z census, 02:49Z split): all 10 placed PV types have 2-7 tiles of 100 um with more than 1,000 placed sinks and zero planned sinks; 7-23 OT_CLOCK_TAPS warnings per kit, largest tap 5-12 thousand sinks against a 1,200 cap; "NO type is clean ... WAIT FOR varF7". KV-AREA.md l.646: reset raw-branch hops over 300 um in 31 of 31 PV types (1,432 hops) and 11 of 11 hg types (412, longest 2,517 um). KV-PVPC.md (01:56Z): kv3_pv, v1, v3e placed max hop 303.5 / 305.1 / 311.0 um, labelled "NOT candidates for counting". | The PV family (30 of 57 open KV units) and hg have no kit that can be counted until two more plan rounds (varF6 margin, varF7 sink bins) bind, each about 2 h, on a die whose size is undecided (R49-06). The plan bins were taken from a different placed kit. | KV-AREA-HUB (varF6, varF7), KV-PVPC.
- **R49-36 | KV |** EXTRACTED KV-PVPC.md (01:56Z "COORD DECISION"): kv3_pv, kv3_pv_v1, kv3_pv_v3e "keep running for CTS/route/PG-dump evidence" although not candidates; BLOCKERS.tsv l.47-48: they run on intel3; FAIRSHARE-STATUS.txt l.9, l.11: intel3 242/224 threads, 113 GB available, new jobs held. | Three routes that cannot count hold the most overloaded host while the hg example and re-signs wait there. | KV-PVPC: stop after CTS evidence, by unit id.
- **R49-37 | S81 |** EXTRACTED S81-WIDEN-BIND.md l.543 (02:53Z): t46 m46d launched with "re-site check 5 banks off station worst 52 um ... waived by me under the example-chain waiver COORD gave 12-11 for t65/t33"; PLACE-S81-LEAF.md l.398: t61 w61b "bank_stale 8 banks worst 58 um", launched as a probe; S81-GRT-OVERFLOW.md: m22e 2 banks 56 um. | Stranded register banks are an owner-named defect (12-08 01:55); a waiver given for two types is extended by a lane to a third, and the count of stale banks per arm is rising (2, 2, 5, 8). | COORD: written scope of the waiver; S81-WALLGAP moves the banks in the row.
- **R49-38 | KV |** EXTRACTED KV-AREA.md l.631: varF6 first launch failed in 2 min on the lane's own assertion (5 types already carried a margin); l.624: "My earlier test ... was insufficient". KV-AREA.md l.625: TYPE_SPLIT probe printed nothing for the lane detail ("my filter ... found none"). | Small, but each is a 30-120 min bind chain started on an unchecked assumption; preflight_chain.py (l.632) is the right fix and should be the rule. | KV-AREA-HUB.
- **R49-39 | S81 |** EXTRACTED S81-SLIVER-SHORTS.md l.5 (18:33): the first sliver apply "ran 5.5 h without finishing" on a quadratic scan; restarted 02:32Z. | The class C repair example lost most of a day to a tool written and run without a size test. | S81-SLIVER-SHORTS.
- **R49-40 | fleet |** EXTRACTED NOPROG-FIX-1115.md l.2977-2982 (18:52): the header says the watchdog "DOES ot-heavy-stop NO-PROGRESS jobs"; five jobs are listed NO-PROGRESS for 6.3 to 37.9 h. | Either the watchdog does not act or these are exempt; the table cannot tell which. | NOPROG-FIX: column "action taken / exempt because".

### D. HEAD

- **R49-41 | HEAD |** EXTRACTED HEAD-FIX.md l.263, l.300, l.325 and AUTO-CLOSE.md l.602: hd_serdes Track B (808 nets) "Killed, exit 137" at 160 GB; AUTO-CLOSE2's flip run died rc 137 at an 80 GB cap; relaunch 02:32Z at 130 GB on epyc9, first try failed on a missing file. | hd_serdes is counted signed with 4 real markers and 808 spot hits; three memory kills, no edited database yet. | HEAD-FIX.
- **R49-42 P1 | HEAD |** EXTRACTED HEAD-FIX.md l.275-281, l.286-298, l.306: after the data-net repairs the remaining strict die-spot hits are the blocks' own clock-tree wires over reserved die-clock spots: hd_host_n 5 spots, hd_turn_b 6, hd_st_k5 10; "fixable only by moving the die clock cell (spot re-site) or re-routing the block clock leaf". l.323: the first clock-leaf arm is held by ot-run on epyc14 ("scratch 389 GB free minus 573 GB die reservations"). | The HEAD spot defect is a clock-tree class on at least three types (R48 knew of 12 types with strict hits) and its first repair cannot start because of the epyc14 disk floor. HEAD die sign-off needs these clear. | HEAD-FIX: run the arm on another host from a staged copy; COORD: spot re-site or clock re-route as the rule.
- **R49-43 | HEAD |** EXTRACTED HEAD-FIX.md l.262: hd_host_e "strict spot hits NOT RECORDED anywhere, fresh drc_real not documented"; its one automatic close "FAILED incremental route, TT -680.87 ps, 11,208 hold ends". | A roster database that is also the signed database has no spot census and a close attempt 640 ps from the bar. | HEAD-FIX; SIGNED-DRC-SWEEP2 puts hd_host_e first.
- **R49-44 | HEAD |** EXTRACTED BLOCKERS.tsv l.4: HEAD-LEP0N-ARMS row first seen 12-06, still "v8g routing", names a Codex arm "20 % after 14.9 h, log silent"; HEAD-FIX.md l.262: v8h failed. | The blocker row for the last unrouted HEAD block is five days stale. | HEAD-FIX rewrites the row.
- **R49-45 | HEAD |** No post in the bundle names a lane or unit for die-level port hold (hd_ctl 7,516 port starts at -113.7 ps, R48-50); RECORDS-HYGIENE.md l.294: 260 signed units carry negative port hold "needs parent". | HEAD and QC die sign-off need it; third review without a lane. | COORD creates DIE-PORT-HOLD.
- **R49-46 | HEAD |** EXTRACTED HEAD-FIX.md l.264: hd_tile "asked SIGN-HQ to stage it ... arm starts after hd_turn_b / he_epc s3 report"; SIGN-HQ.md l.234: hd_tile "waiting" on the AGIdock lock. | hd_tile (most of the HEAD area, 4 real markers, 2,855 hold ends at R48) still has no repair running. | HEAD-FIX.
- **R49-47 | HEAD |** EXTRACTED NOPROG-FIX-1115.md l.2979 and HEAD-FIX.md l.261: hd_ctl s2close unit oth-ubuntu-724840-1796965955 on epyc14, 19.9-21 h, one busy thread, no meaningful log line; "NOT stopped". | hd_ctl is now bound to 2504; this close works on the replaced database. | COORD: cancel by unit id.

### E. QC

- **R49-48 | QC |** EXTRACTED QC-KITLESS-DRC.md l.17-24 (02:33Z): of six kitless repairs, two have real 0 and re-signs running "with missing/default overlay"; four ECOs still run on epyc13 since 01:21 PST (about 17.5 h), clc6d66f5b at 1,586 markers. | Six of the original seven strict-withheld units are still not re-signed a day later; the re-sign label will be "RE-MEASURED", which no rule accepts yet (R49-12). | QC-KITLESS-DRC.
- **R49-49 | QC, HEAD |** EXTRACTED STAGE1-SUMMARY.txt l.19: keepout violated QC 37, HEAD 26; QC-KEEPOUT.md tail: "I STOP building kits"; batch 1 ECOs run on kits "code forces NOT SIGNED"; COORD.md l.3278: the lane was silent 6.7 h. | 63 keepout marks have no path to a signed record; the lane is close to idle. | COORD (same owner question as R49-12).
- **R49-50 | QC |** EXTRACTED QC-CL622B.md l.56-59 and QC-SWEEP-FIX.md (02:24Z): sle_ctl__cla4f6f12f has no counted record and is in global placement (iteration 4,290 at 02:23Z); slw_su_c__cl19bb38ef: old database held LEC-PROVEN-DIFF, MIF=1 replacement record being made; its seat defect (-450 ps, 727 um to the first station) "was NOT published and the type was never rebuilt". | The last two QC stage-1 units now have an owner, but the second will count on a layout with a known 450 ps seat defect that then blocks its sign-off. | QC-CL622B.
- **R49-51 | QC |** EXTRACTED AUTO-CLOSE.md l.598 (16:37): dp_sle_st_a_v2__pv4242de79 PASS on tolerant-swine; NOPROG-FIX-1115.md l.2978: intel3 sle_st_a_v2__pv4242de79 5_2_route "stage 37.9 h ... stagnant 17.7 h". | A unit whose close passed still has a second route running 38 h on the overloaded host (ESTIMATE: same unit, by name). | AUTO-CLOSE2: stop the intel3 job by unit id.
- **R49-52 | QC |** EXTRACTED AUTO-CLOSE.md l.596, l.598, l.602-604: two timing PASS results (pv88773f93, pv4242de79) with 1,036 parent port-hold ends each and no DRC line; "Signed this stretch: hd_st_m 3a540500bed0, hd_spn_end 6771b4afd026"; HEAD signed stays 29. | Timing passes are not followed by a fresh drc_truth and a booking line in the same post (R48-41 unchanged); new sign-offs do not show in the count. | AUTO-CLOSE2 with SIGNED-DRC-SWEEP2.
- **R49-53 | QC |** EXTRACTED QC-CL622B.md l.61: stage-2 close oth-ubuntu-156736-1796879730 on epyc9, "about 42 h silent, verdict -101.37 ps setup_tt / -264.86 ps hold_ff, no evidence of convergence". | Owner rule: cancel jobs measured unable to sign after 3 h. | AUTO-CLOSE2.
- **R49-54 | QC |** EXTRACTED QC-CLOCK-GAPS2.md l.4: repaired tiles t13_1 and t19_19 sit under signed units (cbf_q11; slw_fe_v1, slw_fw_v2, slw_su_l0__cl1e5219ea, slw_su_l1__cla2a78701); DIE-QC.md l.376: 8 tiles swapped. | The die tile under a signed unit changes while the unit's signed record stays on the old database; nothing states which database the die now holds for that unit. | DIE-QC: swap ledger joined to the tally.

### F. S81

- **R49-55 | S81 |** EXTRACTED S81-GRT-OVERFLOW.md l.69: t52 m52d GRT 374 "GRT measurement only, not routed"; SMELL-WATCH.md l.6149: m52d placement STA WNS -545.6 ps, 47 ends below -150; t22 arms 6,669 and 4,847 (gate 1,000); PLACE-S81-LEAF.md l.393: t61 3,053; DIE-S81-KV.md l.287: t36 egress 1,591.7 um "not clean". | One of five leaf examples is under the gate and none is routed; BLOCKERS.tsv l.20, l.37, l.68, l.72 still show 14 leaf units stopped on overflow. | S81-GRT-OVERFLOW, S81-WIDEN-BIND (route t52 now), PLACE-S81-LEAF.
- **R49-56 | S81 |** EXTRACTED PLACE-S81-SVC.md tail (02:47Z): bk_sel__t2 has 3,047 pins in two windows, about 5 pins per um; arm BK1 "is DEAD" (no abutment partner north); a diagnostic route takes 3-6 h; DIE-S81-KV.md l.290: widening needs partner types t48 and t21 to move pin windows. BLOCKERS.tsv l.62, l.75: bk_sel route 61 cpu-h, t2_att "S81-DRT-DIVERGING", both still listed. | The service-core family (23 units) has no arm that can route; the fix is a die-plan pin-window change that nobody has taken. | PLACE-S81-SVC; DIE-S81-KV for the window row.
- **R49-57 | S81 |** EXTRACTED S81-DEAD-RESUME.md l.54: svc_lo rs t3, t5, t6, rs_w t1 are "open units, kit dirs gone, no replacing row, no arm, no failure read of their own ... I do not rebuild them". | Four open units with no owner action. | COORD assigns; PLACE-S81-SVC.
- **R49-58 | S81 |** EXTRACTED BLOCKERS.tsv l.19, l.26, l.30, l.36, l.39, l.64, l.74, l.77: S81-RESUME aed513059776dc769 still owns 16 units; l.61: ATTEND owns the QC unit; triage l.145: no live id for either. | R48-67 unchanged: a sixth of the open S81 units belong to a lane that does not answer. | COORD reassigns by name.
- **R49-59 P1 | S81, KV (capacity) |** EXTRACTED AUTO-CLOSE.md l.597, l.599-601: stage-2 closes ran since 16:00 on S81 leaf t57, t10, t60 and KV kv3_pv_v12e; all FAILED; t60 "rc 137 SIGKILL ... host MemAvailable 21 GB". COORD.md l.3276: on epyc10 five paused S81 ECO containers hold 215 GB "all S81 stage-2 = Dec 31 out of scope"; l.3270: fleet-wide 21 paused containers / 760 GB are out of scope. NOPROG-FIX-1115.md l.2980-2982: S81 t17, t59, t53 closes silent 6-18 h. | S81 and KV sign-off are outside the Dec 31 scope, yet their closes take the memory that kills in-scope jobs (R49-60) and the HEAD route host. R48-104 asked for a queue order; nothing changed. | COORD: stage-2 queue order HEAD, QC first, and stop the out-of-scope paused set; AUTO-CLOSE2.
- **R49-61 | S81 |** EXTRACTED COL-CREDIT.md 17:51: of 19 routed-no-record column units, 9 are dead on known blockers (class C PG and shorts, DRT-0255, stale pad, PG class); S81-DEAD-RESUME.md l.52: leaf t3 and t57 routed databases have outlines that do not match the plan. | The "routed database, no record" class (30 units, BLOCKERS.tsv l.19) is not 30 cheap records; about half need a rebuild or a plan row. | COL-CREDIT; RECORDS-HYGIENE splits the class.
- **R49-62 | S81 |** EXTRACTED DIE-S81-KV.md l.287: t38 bound clean but "I do NOT know whether t38 is an example or a counted sibling of its family (I have no family table)". | The example-first rule is applied without a table of families; lanes hold launches on guesses. | RECORDS-HYGIENE publishes the family table.

### G. KV

- **R49-63 | KV |** EXTRACTED GAP-UNITS.tsv: KV 58 open: DEAD 23, NEVER-STARTED 11, PAUSED 11, QUEUED 1, RUNNING 12; STAGE1-SUMMARY.txt l.43-45. | 12 of 58 run and several of those are labelled non-candidates (R49-36); required 2.8 a day (3.4 with re-routes). | KV-PVPC, KV-HG-REBUILD.
- **R49-64 | KV |** EXTRACTED KV-PVPC.md (02:21Z F079): regenerated PC kits "wait on KV-AREA's M9 reservation fix"; (01:55Z) two PC routes at 60 % with 40,249 and 40,728 violations; SMELL-WATCH.md l.6136: PC placement WNS -263.2 ps. | PC produced the day's two KV units, but its rebuilt kits are blocked on a tool fix with no post and its live routes are far from clean. | KV-PVPC; STACK-TOOLS (M9 reservation).
- **R49-65 | KV |** EXTRACTED KV-AREA.md l.630: varF6 runs on epyc10 with rt 4b7c77b174e9; COORD.md l.3284 (18:38): epyc10 MemAvailable 2.5 %; R48-85: the KV views exist on epyc10 only. | The only current KV plan chain and views sit on the host closest to an OOM. | KV-AREA-HUB: copy plan, sidecar and bind dir to a second host.
- **R49-66 | KV |** EXTRACTED KV-AREA.md l.625 and KV-REFLOW.md l.21: TYPE_SPLIT kv3_pc_v3__i1 differs in one field (3 against 2 stages) between two instances; "mechanism not found". | The gate that parks G2a/G2b has a symptom and no cause after a second review. | KV-REFLOW.
- **R49-67 | KV, QC |** No TOKEN post in the bundle; triage l.145 lists TOKEN F083 as not reachable then dispatched. STAGE1-SUMMARY.txt l.15: 2 units on default parameters pending the pair image. | The pair contract of the bound dies is still open (R48-83). | TOKEN.

### H. Fleet, memory, disk, safety

- **R49-60 P1 | fleet |** EXTRACTED COORD.md l.3274-3276, l.3284: epyc10 MemAvailable 6 %, 5.3 %, then 2.5 % at 18:38 "level 2" with four die-class units running; "earlyoom fires at 3 %"; nine paused containers hold about 290 GB; "pausing frees nothing: a stop with owner OK is the only real relief"; FLEET: "No action by me". Earlier on the same host an earlyoom kill of a 56 GB PG job (l.3200) and the HEAD arm at 212 GB. | A repeat of the epyc7 collapse of 12-11 is minutes away on the host that carries the KV plan chain, S81 arms and sweep workers; nobody is authorised to stop the paused out-of-scope set. | COORD: stop order for the paused S81 stage-2 containers on epyc10 by id now; FLEET executes.
- **R49-68 | fleet |** EXTRACTED FAIRSHARE-STATUS.txt l.9, l.11 and COORD.md l.3291: intel3 242/224 threads, load 203 on 112 hardware threads, 8.7 % memory, new jobs held; it runs the KV PV and hg examples and the kitless re-signs. | R48-95 unchanged and worse. | FLEET.
- **R49-69 | fleet |** EXTRACTED COORD.md l.3266, l.3270: 63-70 paused containers hold 1,150-1,190 GB; "(a) paused > 24 h 27 / 706 GB; (b) out of Dec 31 scope 21 / 760 GB; (c) both 17 / 649 GB"; "the pauser is not recorded". | The table R48-92 asked for exists; the decision does not. 649 GB is held by jobs that are both stale and out of scope. | COORD decides on (c) today.
- **R49-70 | fleet |** EXTRACTED COORD.md l.3224, l.3262, l.3269, l.3285: epyc14 scratch 328 GB at 18:25 (floor 400, pause line 340), 394 GB after deletions; new job dirs refused; six mark-fix reruns paused by the guard; the repeating alarm text still says "T3 + the 851-tile cut live there". | The host with the HEAD tile cut and the QC tiles has been under its floor for two hours; in-scope repairs are the ones paused. | FLEET: move the 1,726 GB pinned kw43 roots (l.3282) or archive them; unpause order.
- **R49-71 | fleet |** EXTRACTED FLEET-OPS-R.md l.3181 (18:24): epyc7 scratch falling 628 GB/h, "floor 50 GB in 2.6 h", writers QC-CL622B 326 GB/h and QC-CLOCK-GAPS2 254 GB/h; l.3156-3157: lane quota alerts "alert only, nothing stopped". | The copy has ended (QC-CL622B.md l.63), so the rate should fall; but epyc7 is now the single host for the HEAD route, QC repairs and QC bands, on both memory and disk. | FLEET; COORD spreads QC work to epyc9.
- **R49-72 | fleet |** EXTRACTED QC-CLOCK-GAPS2.md l.5: "ot-run --status: epyc7 declared threads 266 against 96 cores (cap 192), epyc8 444, epyc9 788, epyc10 524, epyc13 484, epyc14 660 ... Real CPU load epyc7 was 73/96"; FAIRSHARE-STATUS.txt l.3-8: 112-162 running threads on the same hosts. OWNER-RULES-1206.md l.63: the cap "counts the threads each running build step actually uses, not what the job claims". | Two accountings of the same cap; the declared one blocks 8 GB tile repairs while cores idle, against the owner's wording. | FLEET: admission reads the fairshare number.
- **R49-73 | fleet |** EXTRACTED SIGN-HQ.md l.234 and RECORDS-HYGIENE.md l.295: one shared AGIdock lock serialises HEAD-FIX stagings, the F060 unit, the sweep (187 databases) and the KV census; a stream measured 0.5 MB/s; the pin-scan driver was killed by its own lane because it queued behind the lock. | The sign-off sweep, the HEAD repairs and the scans share one slow pipe; it is now the limit on the rate at which signed units can be checked or repaired. | SIGN-HQ / FLEET: bulk pre-stage of all 195 signed databases to one host once.
- **R49-74 | fleet |** EXTRACTED COORD.md l.3271: the per-process memory sampler is on epyc7 only; triage l.142: earlyoom and OOM-score changes (owner question O7) not put. | The unexplained collapse class (R48-86 to 88) has one host instrumented and no ruling. | FLEET; COORD to the owner.
- **R49-75 | fleet |** EXTRACTED PLACE-HEAD.md l.77: epyc10 container a8d096d10669 "zombie, docker stop refused ... reported to FLEET, not force-removed"; its process held 212 GB. No later post says the memory was returned. | Possibly part of the epyc10 shortage (R49-60). | FLEET: one line on its state.
- **R49-76 | fleet |** EXTRACTED COORD.md l.3282: 79 pinned roots, 2,531 GB, kept by sleep-infinity units; guard WARN or REFUSE "stays the owner's". | Deletion safety of counted paths rests on 79 placeholder processes; a host reboot removes all of them at once. | COORD decides REFUSE; FLEET writes the list to a file the guard reads.
- **R49-77 | hub |** No post on hub clones or the hub git object store (R48-96, R48-97); triage: no message sent, no lane. | The store every push depends on is still protected by a rule line only. | COORD creates HUB-GIT-STORE and FLEET-HYGIENE or assigns both to FLEET.
- **R49-78 | fleet |** EXTRACTED COORD.md l.3232, l.3236: KV overlay failures proven for the "rtl missing" form (two live overlay mounts on one upper/work); the plan-read errno 13 "is not reproduced and stays open". | Good work; half the failure class is still unexplained and will cost further first launches. | FLEET.

### I. Coordination, lanes, agent usage, Codex

- **R49-79 P1 | all |** EXTRACTED COORD.md: all 119 entries stamped 16:00-18:50 are FLEET lines; none is written by COORD. Decisions exist only as relays in lane posts: "COORD conditional go" (RECORDS-HYGIENE.md l.267), "COORD decision" on three column rebinds (l.281), "DECISION NOTED" (QC-CL622B.md l.55), "COORD DECISION recorded" (KV-PVPC.md 01:56Z), the example-chain waiver (S81-WIDEN-BIND.md l.543), ACCEPT-WITH-MARK (RECORDS-HYGIENE.md l.283), "F060 decided", "F030 decided" (triage l.141-142). OWNER-RULES-1206.md l.135-136 has no new entry; MILESTONES.md ends on 12-06. | Decisions that change what counts or what binds cannot be audited, and there is still no dated plan for four die routes and two die sign-offs. Fifth review on the milestone file. | COORD: a decisions file, one line per decision with its time; die dates in MILESTONES.md.
- **R49-80 P1 | all |** EXTRACTED R48-TRIAGE-1211.md l.142: ten owner-only questions listed, none answered and none shown as put: SDC for re-signing (O2), KV narrow or wide (O3), delete guard (O4), headline 401 or strict (O5), withdraw signed credit (O6), root memory changes (O7), S81 size and relaxations (O8), die-bay mark by rebuild (O10), cancel stage-2 jobs (O1). | O2, O3, O5 and O8 each block one of the P1 items above; several are a week old. | COORD: one plain-text message to the owner with a recommendation per question (owner rule 12).
- **R49-81 | all |** EXTRACTED R48-TRIAGE-1211.md l.145: 55 of 121 rows NOT STARTED three hours after the review; l.140: 46 rows with no message sent; "NOT REACHABLE ... no live lane with that name" for EXPORT-GATE, QC-KITLESS-DRC, S81-EGRESS-BIND, S81-GRT-OVERFLOW, KV-HG-REBUILD, HOLD-ECO-GRT, QC-REPIN, S81-PG-REPAIR, TOKEN, COUNTED-DB-SAFETY (some resent by id later); "I created no lane". | Review items reach lanes slowly and a tenth of the named owner lanes have no live agent. | COORD.
- **R49-82 | all |** Lanes asked for three or more times and still absent (EXTRACTED triage l.141): S81-DSDV-REBUILD, S81-NOSTACK-CENSUS, DIE-PORT-HOLD, HUB-GIT-STORE, FLEET-HYGIENE. Now covered by an existing lane: HD-SERDES-808 and HEAD-SPOT-REBUILD and HD-TILE-DRC4 (HEAD-FIX), QC-TILE-CHECK (DIE-QC F059, QC-TILE-PG), KV-PV-GENFIX (KV-PVPC), QC-RESIDUAL (QC-CL622B), KV-OVERLAY-RACE (FLEET). | HEAD-FIX now carries seven repairs (he_epc, turn_b, host_n, st_k5, serdes, tile, lep0N) in one lane, against the owner rule of 12-11. | COORD splits HEAD-FIX; creates the five.
- **R49-83 | all |** EXTRACTED stamps: COORD.md l.3180-3189 are stamped 16:11-16:20 PST and describe events at "12-12 00:15 PST" to "01:05 PST" (UTC times labelled PST, and later than the stamp); RECORDS-HYGIENE.md l.295 (stamp 18:46) "I stopped it ... at about 19:00 PST"; R48-TRIAGE-1211.md l.1 stamp 18:21, title "~18:50 PST"; QC-SWEEP-FIX.md and KV-PVPC.md write UTC; HEAD-FIX.md sections carry UTC headings with no entry stamp; PLACE-HEAD.md l.77 admits typed stamps. | R48-105 unchanged; the order of events at the 16:00-17:00 epyc14 actions cannot be rebuilt. | COORD: `date` output at the start of each entry, zone stated.
- **R49-84 | all (agent usage) |** EXTRACTED: PLACE-S81-LEAF.md l.390-402: 12 identical watch lines of about 5 KB each since 16:00 about arms of 12-09 (258 such lines in the file); COORD.md: 68 periodic alarm lines in three hours (242 in the file), the epyc14 alarm repeating every 10 min; SIGNED-DRC-SWEEP2.md l.2-7: "HOURLY" posts at 16:01, 16:59, 17:01, 17:02 with zero results; SMELL-WATCH.md 31 entries and 3.2 MB; NOPROG hourly. | Agent turns and reader attention go to lines that carry no change; real results are buried (the S81-GRT-OVERFLOW result sits in "unstamped lines above"). | COORD: post on change only; FLEET alarms go to one status file that is overwritten.
- **R49-85 | all |** EXTRACTED duplicates and overlaps live now: R49-51 (closed unit still routing); kv3_pc twins on epyc14 stopped only today (KV-PVPC.md 02:21Z, five stopped); class C cl8b686b3e repair and rebuild in parallel by agreement (COL-CREDIT.md 18:36, with a winner rule: resolved); sle_su_l1__clc6d66f5b second ECO stopped (COORD.md l.3283: resolved); three hd_tile bases and HEAD-FIX against HD-LEP0N-REAL10 on hd_lep0N_w (not verifiable); hd_ctl close on the replaced database (R49-47). | Two of R48's seven overlaps are resolved, two are new. | COORD.
- **R49-86 | Codex |** EXTRACTED DIE-S1-OTHERS.md: the newest entry of this Codex-style lane is 12-10 08:00 PST (35 h); BLOCKERS.tsv l.5: ORPHAN-JOBS-NO-LANE row unchanged since 12-06 (CODEX3-QCNODE, CODEX-X column route "39 h in detail route, violations 40, no live lane"); l.4 names a Codex HEAD arm silent; QC-TILE-PG.md l.1 depends on "Codex v7 native-opening cohort" outputs; the sweep fail list contains qc_cland_w515_n_d8_local32_codex. A Codex R48 review exists (REVIEW-R48-codex-1211.md), so Codex ran as reviewer only. | No Codex build lane shows output for 35 h; its orphan jobs hold hosts for a sixth day; one QC repair class depends on Codex artifacts that nobody maintains. | COORD: keep or stop each orphan by unit id; hand the PG cohort scripts to QC-TILE-PG in writing.
- **R49-87 | all |** EXTRACTED BLOCKERS-REMEASURE.md: eight stale die rows re-measured at 18:48 with verdicts (1 FALSE, 3 TRUE, 4 PARTLY); BLOCKERS.tsv (18:20) still carries the "[STALE ...]" texts and "die GRT on epyc7: inputs copying". | The re-measure is done; the table is not rewritten, and rows 9 and 13 are "taken, not started" by STACK-TOOLS since 06:20. | RECORDS-HYGIENE applies the verdicts; STACK-TOOLS starts or hands back.
- **R49-88 | all |** EXTRACTED COORD.md l.3288 (18:43): of the "awaiting pack" list, 151 are already queued; real backlog 62, of which 52 are not queued (KV 45 landing cells, QC 2, S81 6); the list in PUBLISHED-COUNT is from "a 12-10 19:25 snapshot, stale"; FLEET's two questions to EXPLORER-PACKS are unanswered and that lane has no live id. | The viewable number in the headline (508) is computed from a snapshot 23 h old; the owner counting rule asks for viewable. | FLEET packs the 52; RECORDS-HYGIENE refreshes the snapshot each run.

Problem count: 88. P1: R49-01, 02, 03, 04, 05, 06, 07, 08, 12, 35, 42, 59, 60, 79, 80 (15 ids; R49-79 and R49-80 are the coordination pair, counted as P1 because four P1 items wait on them).

## 3. R48 items: done or not (112)

Status words: DONE, PARTLY, IN PROGRESS, NOT DONE, DECIDED (closed by a COORD decision, risk stays), NV (not verifiable from this bundle). Evidence is the newest file and line I read.

| R48 | Status | Evidence / remark |
|---|---|---|
| 01 headline 401 vs strict | NOT DONE | headline 401; strict 385 published, at most 375 by the sweep (R49-08) |
| 02 lifts without fresh DRC, four kitless units | IN PROGRESS | QC-KITLESS-DRC.md l.17-24: 1 of the 4 at real 0, 3 ECOs running; no rule recorded; triage DONE is wrong |
| 03 hd_ctl 2504 scan and binding | DONE | RECORDS-HYGIENE.md l.266, l.268, l.293 |
| 04 one paragraph on record pick | PARTLY | RECORDS-HYGIENE.md l.280 states the rule; test pushed 51ea1512b723 (triage); no file under lanes/ |
| 05 lowest record id | NOT DONE | R49-21 |
| 06 ids held by hold text | NOT DONE | one careful new hold (l.269); no scan |
| 07 minimal-profile signed with failing hold | IN PROGRESS | timing scan of 401 done (l.294); gate not extended |
| 08 drop logging | PARTLY | rule replaced; drain logging of ids not shown |
| 09 pull alarm | PARTLY | pull repaired; no alarm shown |
| 10 count flaps | NOT DONE | no post (NV for the data) |
| 11 S81 units in no audit row | NOT DONE | 15 now (R49-22) |
| 12 packs and scans | IN PROGRESS | COORD.md l.3288; scans pending 28 |
| 13 62 aliases | NOT DONE | STAGE1-SUMMARY.txt l.4 |
| 14 first merged column | IN PROGRESS | three arms failed, armE running (R49-04) |
| 15 real markers beside router DRC | NOT DONE | one baseline started (S81-SLIVER-SHORTS.md l.5) |
| 16 second headline | NV | writer posts not in bundle |
| 17 marks jobs table | NOT DONE | marks grew (R49-26) |
| 18 cl7a55c676 counted or not | DONE | QC-KITLESS-DRC.md l.26: "uncounted with 15 real" |
| 19 t15 pad hits, no-stack census | NOT DONE | BLOCKERS.tsv l.12 fix "no" |
| 20 87 single-copy counted paths | IN PROGRESS | size sweep (l.292), 79 pins; guard undecided |
| 21 12 counter-source-failed | NOT DONE | PUBLISHED-COUNT.txt l.10 unchanged |
| 22 12 old-stack re-routes | NOT DONE | R49-28 |
| 23 disk-free guard in drivers | PARTLY | PG run closed (SIGN-HQ.md l.228); DRC driver guard not shown |
| 24 PG rows datable | DONE | SIGN-HQ.md l.223-228: 195 of 195, two groups stated; older rows still undated |
| 25 2.7 um count, pv0c1de895 scan | DONE | COL-CREDIT.md 13:55 (0 against 2,373); RECORDS-HYGIENE.md l.295 0 shorts |
| 26 PV bands by analogy | DONE | v3e ran; new defects found (R49-35) |
| 27 ectl latency edit | DONE | KV-AREA.md l.624 reverted |
| 28 overlay launch race | IN PROGRESS | COORD.md l.3232, l.3236 |
| 29 five hold-file copies | IN PROGRESS | triage l.141: single hub file approved, being built |
| 30 old inout_kit drivers | DECIDED | triage l.142 "left alone by COORD" |
| 31 gate writes NOT-RUN | DONE | main a11ddeda99fc (S81-GRT-OVERFLOW.md) |
| 32 collector_reattach no-change rc | DONE | STACK-TOOLS.md l.251, main 5700fcec7faa |
| 33 stale sidecar | NV | S81-EGRESS-BIND not in bundle |
| 34 relaxations recorded | NOT DONE | OWNER-RULES-1206.md unchanged |
| 35 kitless confirmations | IN PROGRESS | R49-48 |
| 36 keepout ECOs, SDC question | NOT DONE | R49-12, R49-49 |
| 37 PG-repair baseline | IN PROGRESS | baseline started 02:32Z |
| 38 2504 PG pins and legalizer | PARTLY | VDD/VSS present by BTerm dump (l.266); legalizer rerun not shown |
| 39 receipt rule recorded | NOT DONE | replicated instead (R49-14) |
| 40 rescan 5 of the 34 | NOT DONE | no post |
| 41 fresh DRC on cl9f076a5c | NOT DONE | no post; two more timing-only PASS lines (R49-52) |
| 42 dead unit cited in blockers | PARTLY | hg row now live (BLOCKERS.tsv l.42); HEAD-LEP0N row stale |
| 43 bank_stale advisory | NOT DONE | R49-37 |
| 44 HEAD die route | IN PROGRESS | R49-01, no iteration |
| 45 DIE-ASSEMBLY silent | NOT DONE | R49-09 |
| 46 hd_serdes 808 | IN PROGRESS | R49-41 |
| 47 hd_tile | IN PROGRESS | staging asked only (R49-46) |
| 48 hd_lep0N | NOT DONE | R49-28, R49-44 |
| 49 hd_mesh, 12 spot types | IN PROGRESS | HEAD-FIX census and clock arms (R49-42) |
| 50 port-hold lane | NOT DONE | R49-45 |
| 51 "insert failed" in closes | NOT DONE | three more (AUTO-CLOSE.md l.597, l.600, l.601); no mover (triage l.144) |
| 52 HEAD-FIX table, s2close unit | PARTLY | dated sections now; unit not stopped (R49-47) |
| 53 QC band state | DONE | QC-CL622B.md l.37-47 |
| 54 QC clock gaps | IN PROGRESS | cause and tool; 22 tiles repaired (R49-02) |
| 55 keepout owner question | NOT DONE | R49-80 |
| 56 last two QC units | IN PROGRESS | R49-50 |
| 57 cbf_q00_s2 register loop | DECIDED | QC-CL622B.md l.55 (R49-11) |
| 58 QC-REPIN closers | DONE | AUTO-CLOSE.md l.602 |
| 59 QC tile checks | IN PROGRESS | 201 tiles, 30 done, 16 FAIL (R49-03) |
| 60 M10 clock, overlay | PARTLY | overlay rule decided (triage l.141); M10 clock ruling not shown |
| 61 two ECOs on one database | DONE | COORD.md l.3283 |
| 62 q6 bind verdict | DONE | DIE-S81-KV.md l.289 |
| 63 S81 size owner line | NOT DONE | R49-05 |
| 64 t39, t40, t10 | IN PROGRESS | t39 fixed; t40 and t10 open |
| 65 three t33 rows | DONE | S81-WALLGAP.md l.2, DIE-S81-KV.md l.287 |
| 66 overflow example | DONE for t52 | 374; siblings open (R49-55) |
| 67 S81-RESUME units | NOT DONE | R49-58 |
| 68 repair or rebuild winner rule | DONE | COL-CREDIT.md 18:36 |
| 69 class A batches | NV | ROUTED-FAILS not in bundle |
| 70 pvcb813ee7 cheap record | DONE (as relayed) | COL-CREDIT.md 17:51 "fallback done"; no count line |
| 71 COLMERGE result | DONE as a post | result is a failure (R49-04) |
| 72 two dead service routes | IN PROGRESS | not cancelled; diagnostic running (R49-56) |
| 73 S81 s2close jobs | NOT DONE | NOPROG l.2980-2982 |
| 74 kit_fit, t43 | PARTLY | t43 fixed in q plans; serdes t12/t4 not shown |
| 75 service and dsdv rows | IN PROGRESS | t7 v2 bound; four types without action (R49-57) |
| 76 KV narrow or wide | NOT DONE | R49-06 |
| 77 KV paused units by id | DONE | KV-PVPC.md 02:21Z |
| 78 PV example | IN PROGRESS | FAIL on hop; R49-35 |
| 79 PC rebuilt kits, KV closes | IN PROGRESS | +2 PC counted; kits blocked; closes not stopped |
| 80 hg example from the view | DONE (as relayed) | triage l.143; lane post not in bundle |
| 81 kit rt against bind rt | PARTLY | manual compare by KV-PVPC; tool check not written |
| 82 TYPE_SPLIT | IN PROGRESS | R49-66 |
| 83 TOKEN | NOT DONE | R49-67 |
| 84 KV channels | IN PROGRESS | table KV-AREA.md l.633; the 43.2 um "need" is not a rule (triage l.129) |
| 85 KV views on one host | NOT DONE | R49-65 |
| 86 collapse A, memory history | IN PROGRESS | sampler on epyc7 only |
| 87 same-class check on other hosts | NOT DONE | no table |
| 88 root memory changes to owner | NOT DONE | R49-80 |
| 89 recorder on all hosts | NV | triage DONE without evidence |
| 90 epyc14 | IN PROGRESS | drain and guard applied; disk worse (R49-70) |
| 91 idle epyc7 | DONE | epyc7 now 129/192; overshoot (R49-01) |
| 92 paused list by lane | DONE | COORD.md l.3266, l.3270; decision open (R49-69) |
| 93 epyc9, epyc10 | NOT DONE | R49-60 |
| 94 thread count 96 vs 192 | DONE | FLEET-OPS-R.md l.3131: 96 hardware, cap 192 |
| 95 intel3 | NOT DONE | R49-68 |
| 96 hub clones | NOT DONE | R49-77 |
| 97 hub git store | NOT DONE | R49-77 |
| 98 FLEET post file | DONE | FLEET-OPS-R.md, FLEET-F098-1212.md |
| 99 pinned roots table | DONE | COORD.md l.3282 |
| 100 lane table parser | PARTLY | rule promoted; lane stamps still unread (triage l.145) |
| 101 SIGNED-DRC-SWEEP | DONE | SIGNED-DRC-SWEEP2.md, 56 of 187 |
| 102 owner alias table | NOT DONE | BLOCKERS.tsv still routes to S81-RESUME, ATTEND |
| 103 decisions file, milestones | NOT DONE | R49-79 |
| 104 out-of-scope stage 2 | NOT DONE | R49-59 |
| 105 stamps | NOT DONE | R49-83 |
| 106 unverified relays | NOT DONE | R49-31 |
| 107 Codex lanes and orphans | NOT DONE | R49-86 |
| 108 seven overlaps | PARTLY | two resolved, two new (R49-85) |
| 109 repeating lines | NOT DONE | R49-84 |
| 110 stale die rows | PARTLY | re-measured; table not rewritten (R49-87) |
| 111 full-suite verdict | NOT DONE | R49-33; triage DONE is wrong |
| 112 lanes not created | PARTLY | 7 covered by existing lanes, 5 absent (R49-82) |

Totals (counted from the table by script): DONE 25 (4 of them qualified: "as relayed", "as a post", "for t52"), PARTLY 14, IN PROGRESS 25, NOT DONE 42, DECIDED 2, NV 4. Sum 112.

## 4. Required against observed rates

Left: EXTRACTED STAGE1-SUMMARY.txt l.28-31. Required = left / 20.2 days (ESTIMATE). Observed 3 h = change against R48's 15:46 numbers. No series file is in the bundle, so 24 h figures are not restated.

| Measure | Left | Required per day | Observed since R48 (3 h) | Note |
|---|---|---|---|---|
| S81 unit stage 1 | 97 | 4.8 | +2 | 41 dead, 15 in no audit row; columns carry the count |
| HEAD unit stage 1 | 0 (+1 stand-in) | 0.05 | 0 | hd_lep0N |
| QC unit stage 1 | 2 | 0.1 | 0 | both now owned |
| KV unit stage 1 | 57 (+11 re-routes) | 2.8 (3.4) | +3 | PC only; PV and hg have no candidate kit |
| HEAD signed, as counted | 3 | 0.15 | 0 | flat 18 h |
| HEAD signed, strict after sweep | at least 10, ESTIMATE 17 | 0.5 to 0.85 | 0 new; -3 found | 6 of 12 swept fail |
| QC signed, as counted | 29 | 1.4 | 0 | |
| QC signed, strict after sweep | at least 48, ESTIMATE 85 | 2.4 to 4.2 | 0 new; 5 repaired, none signed | 13 of 41 swept fail |
| Die stage 1 (exported die route) | 4 of 4 | 4 in 20.2 d | 0 | no iteration on any die |
| Die sign-off HEAD, QC | 2 of 2 | 2 in 20.2 d | 0 | no die STA, DRC or port-hold lane |

Reading: unit stage 1 on S81 and KV is near its plain requirement only through columns and PC units; both families that remain (S81 leaves and service cores, KV PV and hg) have no routed example. Sign-off on HEAD and QC is negative: the sweep removes units faster than repairs can be signed, and repairs cannot be signed at all until the SDC rule exists. The die rows are at zero for the fourth review.

## 5. Replication outlook per die (ESTIMATE)

- HEAD: 32 of 32 units at stage 1 (31 real). Signed 29 counted, at most 22 strict now, about 15 after the sweep. Repairs clear two-net markers in under an hour each; clock-over-spot hits and the missing SDC are the open classes. Die route has never iterated. Die stage 1 by Dec 31: about 20 %. Die sign-off: under 5 %.
- QC: 193 of 195 units. Signed 166 counted, at most 147 strict now, about 110 after the sweep. Tile repair for clock opens replicates (17 of 17 patched tiles matched the screen) at roughly 15 tiles per hour when it has memory; about 224 tiles are known and the uncapped band lists will add more; PG sliver tiles and the cross-layer class have no working fix. Die stage 1: about 15 %. Die sign-off: under 5 %.
- S81: 377 of 474 units. Columns replicate as units but no column has merged. One leaf example is under the overflow gate and none is routed; the service cores have no arm. The die plan is one error from binding at a width the owner has not accepted. Unit stage 1 for all 474 by Dec 31: about 35 %. Die stage 1: under 10 %.
- KV: 120 of 177 units (109 net of old stack). PC replicates slowly; PV and hg need two more plan rounds and a die-size decision before any kit can count. Unit stage 1 for all 177: about 25 %. Die stage 1: under 10 %.

## 6. What would make Dec 31 fail (short)

1. The HEAD die route keeps dying in the design read (R49-01); no die reaches a routed export.
2. Signed HEAD and QC keep falling under the sweep while no rule lets a repaired database be signed (R49-08, R49-12).
3. The QC die has thousands of open clock nets and half its checked tiles fail (R49-02, R49-03).
4. S81 columns cannot be merged (R49-04) and the S81 die has two unmerged growth forks over the owner limit (R49-05).
5. KV die size stays undecided and PV/hg have no candidate (R49-06, R49-35).
6. A second host collapse (epyc10 now, epyc7 next) kills the long jobs again (R49-60, R49-01).
7. Out-of-scope stage-2 work keeps the memory (R49-59).
8. Owner questions stay unasked and decisions stay unrecorded (R49-79, R49-80).

## 7. Open owner questions (EXTRACTED R48-TRIAGE-1211.md l.142; none shown as put or answered)

O1 cancel out-of-scope and stale stage-2 jobs. O2 may a post-route or regenerated-overlay SDC sign a repaired unit. O3 KV narrow or wide, with a date. O4 delete guard WARN or REFUSE. O5 headline 401 or strict. O6 withdraw signed credit for units failing fresh DRC. O7 root-level memory settings. O8 S81 die 34.24 mm, reach relaxations, t40 extra cycle, PVG_F outline. O10 die-bay mark by rebuild before Dec 31; the hourly channel-audit loop. New from this round: O11 may tile-level markers under a signed unit be "accepted with mark" outside the strict total (R49-25); O12 scope of the bank_stale waiver (R49-37).

## Summary (5 lines)

- 88 problems; 15 first-class. Signed 401 and routed 722 published; strict signed is at most 375 and falling as the DRC sweep proceeds (19 of 56 swept units fail).
- No die has a routed database: HEAD route never iterated in four launches, QC has 4,954 open-net records and failing tiles, S81 columns failed their first merges, KV die undecided.
- Repairs work mechanically (5 QC and 2 HEAD units to real 0 today) but none can be signed: no rule on which SDC may sign. This and nine other owner questions are not put.
- Memory is the binding resource: epyc10 at 2.5 %, epyc7 at 65 GB under the HEAD route, 649 GB held by paused out-of-scope jobs, stage-2 closes on S81 and KV still running.
- Of R48's 112 items: 25 done, 39 partly or in progress, 42 not done, 2 closed by decision, 4 not verifiable; COORD wrote no entry of its own in three hours and decisions exist only as relays in lane posts.

# REVIEW-R22-1208 (periodic review, READ-ONLY; evidence read 00:53-01:05 PST 12-08; window 22:05 12-07 -> 01:05 12-08)
Nothing launched, stopped, paused, deleted or pushed; no message sent to any agent; no sudo. Hub write: this file only. Host probes were scripts piped over ssh (docker ps / inspect, cgroup memory.stat, one find for S2CLOSE.json under lane folders, route-log greps); no file left on any host.
Labels: EXTRACTED = I read the file / code line / process / container. SAYS = lane post only. ESTIMATE = my arithmetic. INFERRED = consequence of code I read, not run. JUDGEMENT = my reading.
Code was read in rt/current d918ab17ac5 by three parallel read-only readers of this review; I re-read the load-bearing lines myself (marked CHECKED). Nothing in section 1 was executed: every "does not see" is from code, every negative test is a proposal.
Memory per container = anon + shmem from its cgroup, census 00:57-00:59 PST, 368 containers on 7 hosts.

## 0. Headline
- Signed off: 509 at 00:05 (512 at 23:05). The fall is correct (pin shorts), and it is not finished: glue and coll_ftc are still counted on databases that have a PIN-SHORT hold; the next tally should read 507 (section 3).
- Stage 1: 545 of 878 at 00:05 (531 at 21:05). Open 333: S81 258, KV 66, QC 8, HEAD 1.
- The two blind checks found since R21 are not isolated. I list 30 more places where a check passes without looking (section 1). The six that matter most:
  1. No database outside the QC die has been scanned with the fixed short scanner. All 1,290 "short scan 0" results behind today's counts were made by the scanner that could not see pins. The 9 real shorts were found only because the QC die was assembled with 119 real views.
  2. The stage-1 record scan still runs with --no-macro and never loads standard-cell pins: a wire on a macro pin of another net, through a macro obstruction, or over a cell pin reads 0.
  3. The S81 die power proof printed "checked: true / all shapes connected" with a blocked-metal list for 54 of 809 block instances. Nothing in it can fail.
  4. The check that compares the die against real block metal (die_real_block_check) has not been run on S81 or KV, and it exits 0 on FAIL.
  5. The clock-bay fix now being built on three dies proves a bay free on M1-M8 only, while the die clock sits on M13/M14 and blocks now route on M9-M12. Same class as the defect it repairs.
  6. Merged DRC runs rules on M3-M7 and shorts on M1-M9 only; M10-M14 are not in either list. A parent pad on a core pin of another net is accepted as a legal landing (no LVS anywhere).
- Why signed off is flat: 75 of the 130 routed-not-signed units are columns that cannot sign off until a re-route recipe is proven; the rest wait in stage-2 ECO routes that run at one eighth CPU weight on hosts loaded 2x. One measured case: the same ECO step took 55 min at 13 cores yesterday and 4 h 38 min at 3.1 cores tonight (section 2).
- Two unowned blocker classes in BLOCKERS.tsv named blind check (a) a day before it was "found": DIE-VIEWS-ARE-ABSTRACTS-NEVER-COMPARED-TO-REAL-DB (first seen 12-06 23:28) and DIE-SHORT-SCAN-ON-UNROUTED-OR-ABSTRACT-DB (12-07 00:17). 20 of 74 classes have owner NONE.

## 1. What other checks may be blind (priority question)
Pattern of both known cases: the check compared against a simplified stand-in (abstract, name, count) and reported "0" for what it never loaded. I looked for four shapes of that: (A) objects never loaded, (B) NOT RUN / crash / missing input read as pass, (C) a result reused or credited without its scope, (D) exit status 0 whatever happened.

### 1.1 Block level: stage-1 record, short scan, PG check
| # | check | what it does not see | evidence | quick negative test (inject -> expected) |
|---|---|---|---|---|
| B1 | Fixed scanner never re-run on the fleet | lanes/SHORT-SCAN.tsv: 1,431 rows, 21 non-zero; only the 9 hand-entered pin-short rows are pin-aware. Record-embedded PASS is accepted with no scanner version although tool_sha256 is stored; stage 2 reuses any earlier PASS of the same database hash. The backfill queue takes only basis UNVERIFIED, so an old PASS is never re-queued. | signoff.py:2743-2765; routed_tier.py:177-203; short_scan_backfill.py:35,70 | Run odb_short_scan --pins-only on every counted database (low memory by design). Then: record with a pre-d918ab17 PASS on database 01a9f9a7f5c3 -> tier must say UNVERIFIED (old scanner), not ROUTED. |
| B2 | Record scan runs --no-macro | No hard-macro pin or obstruction is loaded. macro_overlaps is never read by short_scan_result, so it would not gate even without the flag. Stage 1 runs no check_drc and no merged DRC, so nothing else covers it at stage 1. CHECKED signoff.py:2787, 2720-2741 | same | Small routed block with one macro (a kv3_sys_c copy): add an M5 stub of net A across a macro pin of net B -> record must say short_scan FAIL; today PASS. |
| B3 | Standard-cell pins | Only isBlock() masters are ever loaded. A wire of net A over a flop pin of net B (the 12-05 ECO-SHORT class) is unseen. CHECKED odb_short_scan.py:347 | same | M2 patch of net A over a flop D pin of net B -> 1 short; today 0. |
| B4 | Supply vs macro, macro vs macro | A PG special wire against any macro shape is suppressed; two macros are never compared with each other. | odb_short_scan.py:216-223 | VDD M6 special wire across a macro VSS M6 pin -> 1 macro site; today none. |
| B5 | Fill, child-internal metal | Fill is not loaded; a child block is its abstract only. | odb_short_scan.py:293-365 | M3 fill rectangle over a signal wire -> non-zero. |
| B6 | "Routed" test | One wired net is enough; --min-wired-frac defaults to 0.0 and the record does not pass it. A half-routed or clock-only database reads PASS 0. | odb_short_scan.py:653-662; signoff.py:2731 | Strip the wire from half the nets -> NOT RUN; today PASS. |
| B7 | DEF mode (most sidecar rows) | No macro shapes; an undefined via is counted in stats but exit stays 0; pin POLYGON / VIA not parsed. | odb_short_scan.py:467-472, 516-517 | DEF whose only overlap is the enclosure of an undefined via -> non-zero exit; today 0 shorts, exit 0. |
| B8 | --pins-only result | Checks pins only; short_scan_result does not read "mode", so a pins-only report placed in a record reads as a full PASS. Not used by the record path today. | signoff.py:2720-2741 | Feed a pins-only JSON to short_scan_result -> NOT RUN. |
| B9 | Second scanner copy | tools/physloop/actions/short_scan.py (used by eco_reroute and die_pg_cell_stacks) is still net-vs-net only: no pins, no obstructions; exit 0 with shorts above 0. | physloop/actions/short_scan.py:150-219 | Run it on 01a9f9a7f5c3 -> prints 0 where the fixed scanner prints 1. |
| B10 | macro_short_waiver | Judges only markers of type Short; an empty or truncated check_drc report is 0 markers and PASS; spacing markers pass. | macro_short_waiver.py:42-43, 107-109 | Empty report file -> NOT RUN; report with one Metal Spacing marker -> not PASS. |
| B11 | PG fast pass | A supply pin is "on the grid" when one of its boxes touches (kv3_sys_c VDD has 340 boxes). Only nets typed POWER/GROUND are checked. A pin with no geometry is skipped. A net proven here skips PSM. | pg_fast.py:39, 66, 106, 114; pg_connectivity.tcl:446 | Delete all via stacks to one macro VDD pin except one -> must list 339 unreached boxes; today PASS. Set VDDPHY type to SIGNAL -> must not be PASS. |
| B12 | PG at sign-off | Only a measured unpowered macro pin blocks. A crash, rc 137, no verdict line, unpowered standard cells, or a macro touched by no PG shape at all are REPORT and the record can be SIGNED. 129 signed current-plan records have no power evidence; HEAD hd_serdes record 9bac859cb4bd is UNPOWERED and counted clean by the counter (the unit is credited through another record). | pg_connectivity.py:202-249; signoff_profile.py:15-17 CHECKED; routed_tier.py:350 | Remove every PG shape over one macro and run the full profile -> NOT SIGNED; by the code it is REPORT. |
| B13 | "Powered" from the old census | A record with no pg_connectivity but checks.pg PASS (ITerm on a supply net, no geometry) reads POWERED. One hash is powered by a constant in the tool (kv3_sys_c). | record_meta.py:47, 83-96 | Record with only checks.pg PASS -> NO-EVIDENCE. |
| B14 | Layer guards | Verdict NA when config.mk is unreadable or the scan has no wire_layers; NA is not a reason. | signoff.py:2656-2678 | Record with the kit folder removed and an M12 wire -> must not be silent. |
| B15 | def_track_short | Layer regexp is one digit: M10-M14 never match. Diagnostic only. | def_track_short.py:10 | Two nets on one M12 track -> prints nothing today. |
What the tally line "EVIDENCE = hash-bound, short scan 0, powered" really means today (EXTRACTED): net-vs-net wire overlap by the pin-blind scanner, never macro or cell pins; every supply net one component with one box per pin, on abstracts. The tally has no column for the basis of either.
None of the short-scan or PG tests runs OpenROAD on a database (synthetic rectangles, DEF text, saved logs, fake docker). load_odb, where the pin bug lived, has no test.

### 1.2 Die level
| # | check | what it does not see | evidence | quick negative test |
|---|---|---|---|---|
| D1 | die_pg_stack14 (die power build) | For a master without a blocked-metal list it uses an empty list and still places M8-M12 pad stacks. checked = true when any list file is given. s81_v3: masters_without_list 351, instances_with_blocked_list 54 of 809, pin_rects_without_contact 3,982, no_free_y 493, other_net_m13 1,664. Every one is a statistic; nothing exits non-zero. Only M7 supply pins are read. CHECKED die_pg_stack14.py:272-276, 313 | same | Remove one master from pg_blocked.json on the kv_v3 kit -> FAIL, checked false. Delete all M7 VDD pins from one view -> instances_without_contact >= 1 and fail. |
| D2 | PSM line "All shapes on net VDD are connected" | Judges the die's own special wires. VDDPHY not checked (14 S81 PHY domains have no die metal). diepg.sh ends with echo, exit 0 whatever failed (ot-run already warns P-FALSE-GREEN). | DIE-S81-KV 23:11 post; scripts/diepg.sh | Delete every stack of one block instance from die_pg.odb and rerun -> if it still prints connected, the proof is blind to unpowered blocks. |
| D3 | die_real_block_check (the one real-metal check) | Not run on S81 or KV (SAYS DIE-S81-KV 00:33 "NOT DONE"); QC running it on the old-tree die; HEAD planned. A single run returns 0 whatever the verdict (only merge returns 1). Block signal special wires, fill, spacing not read. RULE=m1only lets cells over block M2/M3 pass. CHECKED die_real_block_check.py:757-758 | same | HEAD tile die: move one die clock inverter onto a block flop -> DIE_REAL_BLOCK_CHECK FAIL and non-zero exit. Die M10 wire over a block M10 special wire -> die_shape_on_other_block_net. |
| D4 | Die kit default | die14.sh still passes --cut-abstracts-under-clock (defect (a) itself) and no --block-metal / --bay-maps. Without --block-metal the gate prints UNVERIFIED and continues; the gate covers M4-M9 only. CHECKED die14.sh:15 | die_trial.py:6766-6790, 7036-7044; block_metal.py:31 | Kit with --block-metal-require on S81 -> must FAIL listing the types without a map. Make the cut flag an error when real views are bound. |
| D5 | Stand-in abstracts (S81: 270 of 403 types) | Obstruction only up to partition_signal_max; the 14-layer wrapper then removes die M8/M9 obstructions and routes die signals on M4-M12. "Die global route overflow 0" assumed those 270 blocks are empty above that layer, while leaf, dsdv C and KV pc blocks are being built with M9-M12. Numbers are from guides, not routed wire. INFERRED | die_trial.py:463; die_stack14_grt.py:23-49 | Rerun kv_v3 GRT with full-outline M8-M12 obstructions on every stand-in (worst case): overflow stays 0 -> claim holds. |
| D6 | clock_free_bays (the fix for (a), in build now on QC, HEAD, S81, KV) | A bay's via column is proven clear on M1-M8 only; M8/M9 obstructions are "not column blockers". The clock is on M13/M14, so the stack crosses M9-M12 unchecked. Cell body fixed at 1.62 x 0.27 um. | clock_free_bays.py:17-22, 312, 473 | Fixture: block M10 wire over a mapped bay column -> bay must be dropped; today it stays (INFERRED). |
| D7 | pin_wire_scan (die pin check) | Skips every generated via; never loads special wires (PG stacks, reset pads, strap ties); reads block pins from the abstract, so cut windows hide real metal. No verdict, exit 0. CHECKED pin_wire_scan.py:61-63 | same | Routed tile: one generated via of net A on a pin of net B -> pin count 1; today 0 (INFERRED). |
| D8 | View binding into the die | Binds the newest store record by mtime with a matching outline, not the hash in STAGE1-TALLY. FIT although pins moved more than 0.1 um or changed layer; only the first rectangle per pin is read. A refused view is a print; a size mismatch falls back to the plan abstract silently. | DIE-S81-KV refresh.py, views_fit.py; die_trial.py:6728-6747 | Bind a view whose hash differs from the tally odb_sha256 -> refuse. Move one view pin 5 um -> state PINS, not FIT. |
| D9 | Abutment netlist | Reads kit abstract pins. A reset/start parent mismatch is advisory by a pin-name regexp, so a real mis-wire between two pins named rst_o_* passes (changed 12-07 19:01). | abut_netlist.py:501-518 | Swap two rst_o_N connections between unrelated instances -> hard error; today advisory. |
| D10 | strap_tie | "Block has no metal here" is read from view obstructions (blanket in 87 of 115 types); ties are not re-scanned against real block metal; 23 failed pins are a statistic. | strap_tie.py doc; DIE-QC 23:07 | After applying ties on native59 run D3 -> a tie through real block M5 must be reported. |
| D11 | die_pg_cell_stacks | Uses abstract obstructions on M1-M7 (open exactly where the cells sit); failed cells stay unpowered and are only listed; exit 0. | die_pg_cell_stacks.py:213-225 | Run D3 afterwards -> cell_rail_bad. |
| D12 | die_pin_audit, die_constant_pg_check | Audit of published view files only, exit 0 by design; tie cells only, zero tie cells passes. Treat as reports. | docstrings | none worth writing |
Not checked by any tool I found (INFERRED from absence): the die clock tree reaching every block clock pin after detail route; trimmed-pin masters (<master>__pf) against the signed block; reset pads "clipped to the block" against block M8-M12 metal; die antenna; M13/M14 clock and reset against PG stripes (only a 0.2 capacity adjustment in GRT).

### 1.3 Credit, merged DRC, timing
| # | item | what it does not see / credits without evidence | evidence | quick negative test |
|---|---|---|---|---|
| C1 | Stage 1 by signed flag | A unit signed in the plan gets stage1 = yes with no record, hash, scan or PG: 59 units (QC 28, KV 26, HEAD 3, S81 2), nearly all landing-macro cores. None can be joined to any short scan, old or new. Listed as an unowned class since 12-06 22:19. CHECKED stage1_tally.py:144-147 | same | Signed core with no INDEX record -> listed apart from the 545. |
| C2 | Sidecar last row wins | SHORT-SCAN.tsv keeps the last row per hash; 7 of the 9 pin-short hashes have a 0 row then a 1 row. A later backfill appending 0 would re-credit them. CHECKED routed_tier.py:58-67 | same | Append "<sha> 0" after a 1 row -> non-zero must stick. |
| C3 | Hold file unreadable | An OSError reading COUNT-DO-NOT-COUNT.tsv gives an empty hold set: everything counts. | count_hourly.py:99-100; merged_drc_gate.py:133-134 | Make the file unreadable for one tick -> count refuses to write. |
| C4 | Hold keys | "db:<sha>/" matches no folder; the hold works only because the text starts with a geometry class and contains "ODB <hex>". A row with another prefix or no hash holds nothing, silently. | merged_drc_gate.py:97-107 | HOLD row with no hash -> "hold matches nothing" error. |
| C5 | Credit by name | Any record whose element name matches credits the unit; the best is chosen by flags, not by the database bound in the plan. glue shows it: three databases, the tally moved to the next one, which also has the short. | stage1_tally.py:133-151 | Two records for one name, newer one held -> unit drops unless the older database is the bound one. |
| C6 | Signed conflict | Only the first failing reason is compared; a signed record failing tier evidence changes the tier report only, not the headline. | routed_tier.py:159-211, 339-350 | Signed record with a sidecar short and no HOLD row -> headline falls too. |
| C7 | Legacy signed records | 427 of 1,225 signed current-plan records carry no profile stamp and count without replaying their numbers. | count_signoff.py:72-76 | Legacy record with verdict SIGNED and TT -200 -> not counted. |
| C8 | Which records need merged DRC | "Hard macro" = a macro whose Liberty the STA loaded. 795 signed records load none and are never asked; 4 units signed before 11-30 with hard macros count with no PASS row (S81 dsdv_bksel_q; QC sle_su_l0__cl086d85ba, sle_su_l0__cl7a55c676, slw_su_l0__cl76fb247e). | merged_drc_gate.py:19-53 | Record with a macro instance in the DEF and empty macro_libs -> needed = true. |
| C9 | Merged-DRC layers | Rule deck cut to M3-M7 / V3-V6; overlap check lists M1-M9 / V1-V9. M10-M14 are in neither. The deck comment assumes the view blankets M1-M3; die cells in cut-open views break that. CHECKED merged_gds_drc.py:50-53; merged_gds_drc_pya.py:273 | same | Parent M11 box over core M11 metal (an M12 leaf or dsdv C block) -> SHORT.M11; today nothing. Parent M8 wire one track from core M8 -> marker; today none. |
| C10 | Wrong-net landing | An overlap inside a core pin shape is subtracted as a legal landing; nets are not compared ("a question for LVS"). No LVS step exists. This is the die-level twin of the pin-short miss. | merged_gds_drc.py:67-69 | Parent pad of net A inside core pin of net B -> FAIL; today PASS. |
| C11 | Gating zone and baseline | Only markers within 1 um of a hard core gate; windows are core box + 5 um; "new" = not present in parent-only or cores-only, and the parent alone never meets the deck. | merged_gds_drc.py:59-71, 153-170 | Parent-only M4 spacing violation near a core -> say which check owns it. |
| C12 | Empty cores by name | ROM, SRAM, PHY, PMA, UCIe stay empty by name pattern; a logic wrapper matching the pattern is skipped too. | merged_drc_gate.py:14 | Block named ot_s81_pma_x with real metal -> filled or UNVERIFIABLE. |
| C13 | Core build pick | On any exception the older ranking is used, noted only in text (a wrong pick gave 46 false shorts on 12-07). Lane resume.py re-runs killed windows outside the tool. | merged_drc_record.py:370-403; SIGN-QC-HEAD 00:43 | Kill one window, alter one parent shape, resume -> binding error. |
| C14 | Timing gates | Only: router DRC 0, TT setup >= -42 ps, internal FF hold >= 0. Setup uncertainty is 0 in 878 of 883 records read, so 42 ps of real negative slack signs with no jitter margin, no derate, no slow corner (174 signed records are below 0). Stage-2 receipts use 60/25 ps in the SDC: two frames in one count. CHECKED signoff_profile.py:5-17 | same | Label a -42 at 0 ps record and a -42 at 60 ps record differently. |
| C15 | Advisory inside signed records | Slew/cap FAIL in 241 of 883 (27 %); clock check NOT RUN in 133; antenna NOT RUN in 18; no declared period -> "no problem". The 1,562 ps slew case was caught by hand. | signoff_profile.py:258-262, 357-365 | Record with periods removed -> setup NOT RUN. A 1,500 ps slew -> held above a stated ceiling. |
| C16 | Port hold and equivalence | Port-start hold is the parent's (791 signed records below 0 at the boundary); no ledger of discharged parent obligations in the count path. None of the 883 records read carries checks.lec; no PENDING list exists. | signoff_profile.py:131-144; record_meta.py:42 | Not tests: write both tables (per unit: open port-hold obligation; equivalence PENDING). |
| C17 | 14-layer extraction | Kit-local rules; added-layer R/C are assumptions; a kit without the STACK14 block extracts with rules only, silently. | signoff.py:1537-1549 | Stack14 kit with the block removed -> error. |

### 1.4 One mechanism instead of 30 patches (recommendation)
1. Known-bad corpus: one small real database per defect class above (about 12), run through the real container path at the release gate; the gate fails unless each check prints FAIL on its defect. Today no check has this.
2. Coverage line: every check prints what it loaded per object class and layer (wires, vias, special wires, block pins, macro pins, macro obstructions, cell pins, fill; M1..M14) and the record stores it. A zero in any class the design contains = NOT RUN.
3. NOT RUN, UNVERIFIED, missing file and killed are never PASS and never credit; a non-zero exit on FAIL for every tool (D1, D2, D3, D7, D11 return 0 today).
4. Scanner / deck version in every result; credit only at or above a stated version; old results are re-queued automatically.

## 2. Why signed off is flat, and what would raise it to about 19 per day
Need now: (878 - 415 active signed) / 23 days = 20.1 per day. Achieved: 485 (11-28) -> 509 (12-08), net +24 in 10 days. 12-07 by events: +3 counted, +2 from SIGN-KV, -3 pin shorts.

### 2.1 Where the 130 routed-not-signed units are (EXTRACTED STAGE1-TALLY 00:05 + census)
| group | units | state | what blocks |
|---|---|---|---|
| S81 columns (h9_r2 59, h10_r2 10, h10_r1 2, h9_r0 2, h9_r1 2) | 75 | 21 parked on the hub alone ("HELD until the merged-DRC PRL reroute"); 2 examples in stage 2 | Routed recipe fails merged DRC at the hard cores (146-210 spacing pairs per column). Fix = router PRL rule = full detail re-route of every routed column. The rule is not yet proven: first test died at 70 % of iteration 0 (exit 137); the second is at 80 % of iteration 0 (epyc13 MDRC-CORES/prl2, 26 GB). No deck has run on a PRL-routed column. |
| S81 leaves, serdes, dsdv, eng | 20 | 13 in stage-2 ECO routes | CPU weight (2.2); 6 carry router violations |
| QC cb parents, coll_core, sle_fe | 18 | 6 merged-DRC decks running, 4 stage-2 closes | decks took 7.5 h for the first 2 of 9; closes as below |
| KV hgi 11, pc 3, hg, hub_Eo, sys_c | 17 | 6 hgi closes + sys_c in ECO route | 7 carry router violations; ECO routes killed and retried (try2, try3) |
13 of the 130 have router violations and cannot sign off from that database; still no class owner (R21 item 11).

### 2.2 Measured: stage 2 runs at one eighth CPU weight on hosts loaded 2x
- tools/fleet/ot_stage_shares.py lowers every stage-2/3 container to cpu-shares 128 (default 1024; live detail routes of stage 1 are raised to 4096). Its header cites the owner rule "nothing from stage 2/3 delays stage 1". EXTRACTED on epyc8, 9, 13: 15 of 21 running stage-2 containers at 128.
- Hosts at 00:57: load 184-253 on 96-112 threads; 289 stage-1 build containers hold 4,629 GB (79 %); 36 stage-2 containers 980 GB (17 %); 22 merged-DRC containers 132 GB (2 %).
- Same column, same step (intel2 AUTO-CLOSE/snap col_h9_r2 pvdc7d4221, route.log): pads pass 1, iteration 0: 55 min elapsed, 12 h 17 min CPU (13.4 cores). Pads pass 2, iteration 0: 4 h 38 min elapsed, 14 h 29 min CPU (3.1 cores). Five times slower in wall time for the same work. This close started 12-07 10:00 and is in its third pads pass 15 h later.
- Each stage-2 pass is in effect a new detail route: it starts at iteration 0 with thousands of violations (5,747 -> 1,101 -> 858 in pass 1; 2,306 after iteration 0 of pass 2) and holds 38 GB. A close is 2-4 such passes (clock, pads, pads).
- 8 of the 29 running closes are on a second or third try after a kill (hgi cl2862 try3, kv3_hgi try2, sys_c try2, lep0N_w try3, pv047ea3b3 try3, cbx cl94 try3, lepw_mu try2, hd_spn try2).
- Closes that ended in the last 40 h under the lane folders I searched: 1 PASS (slw_st_a_fix), 2 NOT CLOSED, 2 tool failures ("first sign-off has no tt/ep_tt.tsv": hgi cl2862d491, leaf t42). One NOT CLOSED is a near miss left for 12 h: cbn_q00__cld7bf7197, setup +24 ps, one hold end at -0.46 ps (epyc8 QC-OWNER/cld7bf7197-stage1-nonport-1206/.../s2close_killed1).
- ESTIMATE of capacity as configured: about 30 closes in flight x 10-20 h each = 3-6 closes per day. That is the observed rate.

### 2.3 Changes, in order of effect (JUDGEMENT on the evidence above)
| # | change | effect | who |
|---|---|---|---|
| S1 | Give stage 2/3 normal CPU weight (OT_STAGE_LOW_SHARES 1024), or set aside hosts for stage 2/3 only. This touches the owner's stage rule, so it is an owner decision; my recommendation is yes: a unit one ECO pass from signed off is worth more than one more first build. | 3-5x shorter closes at the same memory | OWNER decides; FLEET applies |
| S2 | Columns: prove ONE chain end to end before anything else of that family: PRL re-route -> filled merged deck PASS -> stage 2 -> signed. Run it never-paused at full weight. Until it passes, 75 routed columns plus the about 84 in route are inventory that cannot sign off (159 units = one third of what is left). | unlocks 75 now, about 160 by the end of the week | MDRC-CORES + S81-COLUMNS |
| S3 | One re-route does both jobs: the PRL re-route of a routed column should carry the pre-GRT hold pads (SIGN-S81 measured cross-tap hold violators 4,684 -> 66 at global-route overflow 0), so the column leaves that route near hold-clean instead of needing 2-3 more ECO routes. | removes 2-3 routes per column | SIGN-S81 + COL-CREDIT |
| S4 | PRL was hooked into every column kit not yet in detail route (kit_hooks prl.py, 62-109 kits per host) on the evidence of a lower violation count at 40-50 % of iteration 0. About 63 kit folders were already in detail route without it and will need the re-route. State this number in a post and do not start further non-PRL column routes. | avoids routing columns twice | COL-CREDIT |
| S5 | Near-miss queue with one owner, sorted by distance: cbn_q00__cld7bf7197 (-0.46 ps, 1 end), h10_r2 pv9ae398c2 (-6.12 ps, 21 ends), the 6 pin-short QC units (trimmed databases, re-sign running for 2), hd_lep0N (router DRC 2). | +8 to +10 within a day | SIGN-QC-HEAD, SIGN-S81, HEAD-BLOCK |
| S6 | Fix the two stage-2 tool failures (no ep_tt.tsv after first sign-off; "incremental route failed" / "clock pair dump failed" on pv9ae398c2) and make a close do clock + pads in one pass where the lists do not overlap. | fewer wasted passes | AUTO-CLOSE2 |
| S7 | A repair-route class owner for the 13 stage-1 units with router violations. | 13 units become candidates | SIGN-KV, SIGN-S81 |
With S1 + S5 + S6 the non-column units can reach about 8-12 per day (ESTIMATE); 19 per day needs the columns (S2-S4).

## 3. Count integrity
- 509 = S81 72+49, HEAD 5+26, QC 69+100, KV 84+10, HBM 90+4; active four 415 (EXTRACTED; tally signed rows sum to 415).
- OVERCOUNT NOW, 2: QC glue (database 66611c2915a7) and coll_ftc (ba38d72b2093) are stage1 = yes, signed = yes in the 00:05 tally; both databases have a PIN-SHORT hold row written at 00:22. Expect QC 98 signed / 185 stage 1, total 507 at the next tally. If it does not fall, the hold key is not matching (C4).
- The four sle/slw fw units are off both counts (EXTRACTED). The summary says "6 databases"; the hold file has 9 (glue x3, coll_ftc x2).
- Exposure not yet measured: every other counted database (S81, HEAD, KV, the rest of QC) was scanned only by the pin-blind scanner (B1). HEAD-BLOCK re-scanned 2 (hd_lep0N_w, hd_spn: PASS). I found no fleet re-scan in any post or table.
- 59 units count on the signed flag alone (C1); unchanged since R16.
- 4 units with hard macros count with no merged-DRC PASS (C8). MERGED-DRC.tsv: PASS 143, FAIL 50, UNVERIFIABLE 52-53.
- 13 stage-1 units carry router violations (S81 6: 16, 16, 9, 4, 3, 1; KV 7: 56, 21, 19, 18, 11, 7, 6). Allowed at stage 1.
- 12 routed databases have no stage-1 record (9 at R21): hd_lep0N, sle_fw_v3, slw_su_c__cl19bb38ef, col_h10_r1 pve28d14fa, col_h9_r0_p3 pvcd8810ba, dsdv lepw_mus_LP__t2, kv_leaf t4, leaf t10, t11, t34, t35, t54__cl501e5681.
- Provisional tile-composed: summary says 2, SIGN-RATE says 12. Third review with two numbers.
- Hash twins: 9 database hashes are shared by more than one stage-1 unit (ot_s81_kp4_dchn in S81, HEAD and HBM; QC sle_sc_v2 / v3 one database). Consistent with the unit definition; say so in the summary.
- kv3_sys_c: resolved by ruling; the ruling is a hash constant inside the tool (record_meta.py:47). Keep rulings in a table with the evidence path.
- Two frames of timing in one count (C14); equivalence PENDING and parent port-hold obligations have no list (C16).

## 4. Jobs holding capacity without a count soon (census 00:57; before any stop: by exact unit, replacement queued first)
| # | host | job | GB | state | why |
|---|---|---|---|---|---|
| 1 | fleet | about 63 column detail routes started without the PRL rule | large (33-53 each) | R/P | give stage 1, then need a full re-route to sign off (S4). Not a stop recommendation under the stage rule; a count of how much is routed twice. |
| 2 | epyc8 | ATTEND cbn_q00__cldbcda913 private build | 67.1 | R | unit already has stage 1; say whether this is the sign-off fix route |
| 3 | epyc8 | KV-DISPATCH/eco kv3_hgi_v8 ECO route | 52.0 | P | paused at 10 % of iteration 0 since 23:07; R21 N7 |
| 4 | epyc8 | S81-DISPATCH/eco_t11hc | 37.9 | P | S81-LEAF-ERR runs its own t11 repair chain (22:12); two repairs of one unit |
| 5 | intel2 | KV-DISPATCH/s14r kv3_io_cor, kv3_hub_Ei (+ review) | 27.9 + 9.8 + 4.2 | P | rebuilds of signed units (R21 row 27 still there) |
| 6 | intel2 | ot-jobs col_h9_r2 pvfef7c177 route | 24.9 | P | unit has stage 1; rebuild (R21 section 4) |
| 7 | epyc8 | COL-CREDIT/eco_cd8810ba | 22.5 | P | pvcd8810ba: routed database still without a record, third build path |
| 8 | epyc13 | LAYERS2 ladder lep0N kitM11 | 18.3 | P | finished test (R21 row 12) |
| 9 | epyc7, epyc8 | DIE-S1-OTHERS cktest2 t14_12, s81_site_14 | 16.7 + 17.4 | P/R | die trial on the clock tree that is being replaced |
| 10 | epyc9 | DIE-QC qc2 tile route t2_16 (started 00:41) | 9.8 | R | probe on the old tree after "full tile route stopped"; confirm it is a wanted probe |
| 11 | fleet | 15 paused review / scan containers | 37 | P | reviews do not gate stage 1 (R21 row 39) |
| 12 | fleet | open units with two builds: kv3_hub_Wo, kv3_pv_v12e, two kv3_pc, leaf t17 / t55 / t53, svc x3, hd_lep0N | about 90 extra | mixed | 13 units; keep the leader |
Sum of rows 2-12: about 430 GB (ESTIMATE). The R21 list (530 + 500 GB) is mostly cleared: paused memory fell from 1,537 GB to 910 GB.
Not capacity but attention: 70 open units are DEAD with nothing running (S81 32, KV 35, QC 3: 18 dead after CTS with no error line, 13 kit folder gone, 11 preflight fail); 42 queued and not admitted; 13 template members never started (fifth review).

## 5. R21 items
| R21 # | item | state at 01:00 |
|---|---|---|
| 1, 2 | Memory guard, launch holds | DONE in form (main 6233bfe4131 on 7 hosts: hold 80/100 GB, pause below 36 GB one per tick). Holds on epyc8 and epyc13 only. Paused 147 containers / 910 GB. |
| 3, 16, 21 | Hub drain unposted; stops without a name; FLEET posts | DONE (FLEET.md 22:35; --who mandatory) |
| 4 | Die trials OOM-immune, outside the cap | PARTLY: epyc7 reserve 96 -> 24 threads; score -1000 unchanged; HEAD tile route stopped for the clock defect |
| 5 | 530 GB clear duplicates | MOSTLY DONE; left: section 4 rows 5, 6, 8 |
| 6 | Column stage 2 before the merged-DRC fix | DONE: parked, two examples kept |
| 7 | Signed-off rate | NOT improved (section 2) |
| 8 | Merged-DRC class on columns | OPEN: rule applied to kits before a deck proved it |
| 9 | Routed databases without a record | WORSE: 12 (was 9) |
| 10 | Clock-only "overflow 0" restated | S81-LEAF-ERR done; COL-CREDIT, SIGN-S81, STACK-TOOLS restatements not found |
| 11 | Stage-1 units with router violations, no owner | NOT done (13) |
| 12 | kv3_sys_c | DONE by ruling |
| 13 | 13 template members | NOT done, fifth review |
| 14 | kv3_hgi_v8 | sign-off cancelled; its ECO route sits paused (52 GB) |
| 15 | PV: 31 units wait on one example | NOT done: KV-PV last post 12-07 19:21; example now routes under LAYERS-M10M11/kit_pv_m13 (40 GB) with a second paused build under KV-PV/vfix |
| 17, 18 | Gap audit on host timeout; host health | not re-checked; swap full on epyc10 and epyc13 |
| 19 | Tally owners; unowned classes | owners updated (SAYS FLEET); unowned classes 20 of 74 (was 10) |
| 20 | Codex leftovers | NOT done: CODEX3-SPINE, CODEX3-LEAFREP, CODEX2-LEAF74, CODEX2-SERDES, CODEX-X, CODEX-W posts written 00:25-00:49; a CODEX3-HICHAIN openroad process 21.8 h old on epyc10; a QC-DRT-TAIL process 305 h old on epyc8 |
| 22 | Second route per block for stage 2 not in a capacity plan | NOT done; it is now the measured bottleneck |
| 23 | S81-DISPATCH after closure | still 13 containers, 219 GB, post at 00:15: name the owner |
| 26 | Provisional 7 vs 12 | now 2 vs 12 |

## 6. 24 h projection (to about 01:00 12-09)
- Stage 1 (ESTIMATE): 545 -> 600-630, central 615. Basis: +97 in 15 h on 12-07 (448 at 09:05 -> 545 at 00:05, about 24 of them backfilled records), +14 in the last 3 h; 61 units running in detail route and 23 paused there; KV pc 14 of 14 failing-cluster units at signal overflow 0 and entering detail route; hd_lep0N at router DRC 2. Against: hosts at 2x load, 70 dead units unattended, pin re-scan may remove some (unknown size).
- Signed off (ESTIMATE): 509 -> 507 at the next tally, then 512-527, central 518. Basis: 2 QC decks published tonight (cbf_q00__cl1b5a6458, cbn_q01__cld9ff4c40) + 6 decks in compare 4-6; pin-short units restored 3-6; hgi closes 0-3; leaves 0-3; hd_lep0N 0-1; columns 0. With S1 and S5 applied this morning: central 525.
- Signed off stays the schedule risk for the fifth review: 20 per day needed, 1-3 per day achieved.

## 7. Are two more servers still justified?
Yes (JUDGEMENT), and more clearly than at R21, with one condition.
- Both limits are now hit: memory (53-203 GB free of 1,007 per host, two launch holds, 42 units queued not admitted, 910 GB paused) and CPU (load 2x threads everywhere; section 2.2 shows the cost).
- Demand ahead that is not in any plan: a full re-route of 75 routed columns plus about 84 more (35-53 GB each), 2-4 ECO routes per unit for about 460 units, merged DRC decks (9 decks took 460 GB and 7.5 h for the first two), and a pin re-scan of about 1,300 databases.
- Condition: the new hosts go to stage 2/3 and the column re-routes, at normal CPU weight, not into the stage-1 queue. Two more hosts given to first builds would not move signed off at all.
- The free steps come first and cost nothing: S1 (CPU weight) and section 4.

## 8. Problems (all) and owners
| # | problem | severity | owner |
|---|---|---|---|
| 1 | No pin-aware re-scan of counted databases; old PASS grandfathered (B1, C2) | HIGH (count) | STACK-TOOLS runs it; FLEET makes the counter require the scanner version |
| 2 | Record scan --no-macro; cell pins, fill, PG-vs-macro never loaded (B2-B5) | HIGH | STACK-TOOLS |
| 3 | Die power proof cannot fail; PSM line is not evidence (D1, D2) | HIGH | DIE-S81-KV, STACK-TOOLS |
| 4 | die_real_block_check not run on S81 / KV; exit 0 on FAIL (D3) | HIGH | DIE-S81-KV, DIE-ASSEMBLY, DIE-QC |
| 5 | Die kits still cut abstracts open by default; real-metal gate UNVERIFIED passes; M4-M9 only (D4) | HIGH | STACK-TOOLS, die lanes |
| 6 | Clock-bay fix proves M1-M8 only (D6) | HIGH (fix in build now) | DIE-QC |
| 7 | Stand-in abstracts open above M7; die "overflow 0" optimistic (D5) | MEDIUM-HIGH | DIE-S81-KV |
| 8 | Merged DRC: no M10-M14, rules M3-M7 only, wrong-net landing accepted, no LVS (C9-C11) | HIGH | MDRC-CORES |
| 9 | PG: one box per pin; NOT RUN signs; 129 signed with no power evidence (B11-B13) | MEDIUM-HIGH | STACK-TOOLS, FLEET (counter) |
| 10 | Stage 2/3 at one eighth CPU weight on 2x loaded hosts (2.2) | HIGH (schedule) | OWNER decision; FLEET |
| 11 | Columns: 75 routed cannot sign off; PRL unproven; about 63 routing without it (2.1, S2-S4) | HIGH (schedule) | MDRC-CORES, S81-COLUMNS, COL-CREDIT |
| 12 | glue and coll_ftc still counted on shorted databases (3) | MEDIUM (self-corrects if the key matches) | FLEET |
| 13 | 59 units counted on the signed flag; 4 units without merged-DRC PASS (C1, C8) | MEDIUM | FLEET, SIGN lanes |
| 14 | Timing: -42 ps at 0 uncertainty, two frames; drv FAIL 27 %; no PENDING / port-hold lists (C14-C16) | MEDIUM (state it in the write-up) | AUTO-CLOSE2, COORD |
| 15 | Hold file read errors and hold keys fail open (C3, C4) | MEDIUM | FLEET |
| 16 | pin_wire_scan, view binding, abutment advisory, strap ties unchecked (D7-D11) | MEDIUM | STACK-TOOLS, die lanes |
| 17 | No check has a real-database negative test (1.4) | HIGH (root cause) | STACK-TOOLS owns the corpus; every tool owner adds one case |
| 18 | 20 of 74 blocker classes unowned, among them the two that named blind check (a) a day early, END-TO-END-NEVER-EXERCISED, 59 counted without evidence | HIGH (process) | COORD |
| 19 | 70 dead open units unattended; 13 template members (fifth review); 12 routed databases without a record | MEDIUM-HIGH | KV, S81-COLUMNS, S81-BLOCKS, S81-LEAF-ERR |
| 20 | Near misses left: cbn_q00__cld7bf7197 at -0.46 ps for 12 h; pv9ae398c2 at -6.12 ps | MEDIUM | SIGN-QC-HEAD, SIGN-S81 |
| 21 | Stage-2 tool failures and 8 closes on a 2nd / 3rd try | MEDIUM | AUTO-CLOSE2 |
| 22 | 13 stage-1 units with router violations, no owner | MEDIUM | SIGN-KV, SIGN-S81 |
| 23 | Section 4 rows 2-12, about 430 GB | MEDIUM | lanes named there |
| 24 | PV family: no post since 19:21, two builds of the example | MEDIUM | KV / KV-PV |
| 25 | Codex watcher posts and old processes; S81-DISPATCH ownership | LOW-MEDIUM | FLEET, COORD |
| 26 | Provisional 2 vs 12; "6 databases" vs 9 hold rows | LOW | FLEET |

## 9. Not checked
Nothing in section 1 was run: no defect was injected and no scanner was executed by this review. Not read: region_drt.py tile merge and ck_move, abut_g0.py, abut_audit.py, abstract_pin_windows.py, abstract_pg_top.py, die_pg_build.py, the pinfix lane script, QC and HEAD die scripts, pg_macro_reach.tcl, bodies of pg_union.py / pg_precheck.py / def_track_short.py, auto_export.py counting section, signoff_chain.py, stage2_close.py beyond its pass rule, most test bodies (names only). 342 of 1,225 signed records had no readable body in the classifier run, so the per-check percentages cover 883. The diepg.sh read is the evidence copy of 12-07 18:34. Whether HEAD ever ran die_real_block_check. Census is one sample per host; job class is from the work-folder path; CPU shares were read on 4 of 7 hosts. The S2CLOSE search covered lane folders to depth 7, not the wave tree. Whether the 63 non-PRL column routes are all first builds. earlyoom and kernel journals (need sudo). AGIdock, HBM, agent transcripts, localhost.

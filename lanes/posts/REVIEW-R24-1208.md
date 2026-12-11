# REVIEW-R24-1208 (periodic review, READ-ONLY; evidence read 06:54-07:10 PST 12-08; window 04:00 -> 07:00 12-08)
Nothing launched, stopped, paused, deleted or pushed; no message to any agent; no sudo. Hub write: this file only. Host probes were read-only commands and one script piped over ssh (docker ps / inspect, config.mk greps, JSON reads); no file left on any host.
Labels: EXTRACTED = I read the file / log / container / code line myself. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.
Not a top-N list: section 10 has every problem with one existing lane as owner; section 11 names those with no mover.

## 0. Headline
- Stage 1 (active four) 496 gross / 483 net of 13 old-stack at 06:53 (EXTRACTED STAGE1-SUMMARY: S81 162, HEAD 32 gross / 31 net, QC 190, KV 112 gross / 100 net). It was 573 at 03:05. One of the 162 is still an open-clock column (col_h9_r2 pvdc7d4221, database 6ddc63ac: OPEN in cfg7clk/VERIFIED.tsv, in BAD.tsv, HOLD row in COUNT-DO-NOT-COUNT, yet "stage1 yes EVIDENCE" in the 06:53 tally; EXTRACTED). True figures: 495 / 482. Columns at stage 1: 0 of 216.
- Signed off 515, active four 421 (EXTRACTED SIGN-RATE 06:35: S81 121, HEAD 31, QC 176, KV 93). Unchanged since 04:05. Net new sign-offs in the last 24 h: 0 (the +5 at 02:05 were re-signs of units that fell at 00:05).
- Open-clock columns: 87 databases OPEN and still rising (82 at 06:33, 85, 86, 87 at 06:53; EXTRACTED guard.log). Records with the defect are still being produced because the record step uses each kit's own sign-off copy: on epyc8 0 of 155 wave kits (0 of 111 column kits) carry the macro-pin landing check; epyc9 123 of 181 (columns 60 of 118); epyc7 99 of 147 (columns 31 of 79) (EXTRACTED grep of kit signoff.py for macro_pin_landing).
- The repair is unproven. The one proof (epyc9 COL-CREDIT/cfg7/proof_fef2) is called "clock-only re-route" but its script ends in a plain detailed_route of the whole column (EXTRACTED cfg7_reroute.tcl); its log stood at "80 % with 935 violations", last written 06:32, at my 06:55 read. No column on any host has yet been shown with a connected cfg7 clock, with the old view or the repaired one.
- Every new stack13 M9 build cannot export: sign-off m9_reservation_check fails them (SAYS ATTEND 05:26 and 06:37). This sits in front of every rebuilt example on all four dies and has no dated fix.
- Capacity: two hosts are mostly frozen. epyc7 runs 84 of 192 capped threads with 59 jobs paused holding 680 GB; epyc9 58 of 192 with 98 paused holding 665 GB (EXTRACTED FAIRSHARE-STATUS 06:52; my container count 07:0x: epyc7 12 running / 50 paused, epyc9 23 / 65). intel3 has 732 GB available and load 32 on 112 threads, with 11 freshly started column containers paused, and is absent from FAIRSHARE-STATUS (EXTRACTED).
- Dec 31 scope (owner 05:25): HEAD + QC signed off needs 20 more (HEAD 1, QC 19) = 0.9 per day; all four dies routed needs 396 block records = 17 per day plus four die routes, none started (ESTIMATE, section 6).

## 1. Claims and checks that can pass without looking
| # | check / claim | why it can pass without looking | evidence | test | owner |
|---|---|---|---|---|---|
| A1 | stage-1 record "short scan PASS" on a column | kit-local signoff.py without macro_pin_landing writes ROUTED with checks drc, pg_connectivity, route_layer, short_scan only | EXTRACTED epyc8 col_h9_r1 pvadbd1880 record of 04:18 PST; kit signoff.py dated 12-08 01:56; counts in section 0 | record step must call rt/current (or refuse a kit copy older than the check); list every record since 12-07 by sign-off sha | STACK-TOOLS (check), FLEET-OPS-R (kit copies) |
| A2 | macro_pin_landing in rt/current | fails only on "open_on_suspect": a master must first be SUSPECT in the LEF screen (pin rectangle over supply metal, or a block more than twice a narrower rectangle). A false pin rectangle that is neither is never tested | EXTRACTED rt/current signoff.py line 2826; pinscreen.py | make the MDRC-CORES rule the gate: a routed net must touch real core pin metal taken from the core database (on main 6c83d754539, run on one database only) | STACK-TOOLS, MDRC-CORES |
| A3 | pinland sweep "bad 0" | 134 result files, all with suspect_masters empty: no connection was examined in any of them (HBM 34, QC 61, S81 17, KV 15, HEAD 7); 151 left | EXTRACTED evidence/LAYERS2/pinland/*.json | report "examined N connections" per record; a record with 0 examined is NOT CHECKED, not clean | STACK-TOOLS |
| A4 | LEF screen: 226 suspect rectangles in 94 masters of 6,338 (dsfd_qbank_N, ot_hgi_*, dsdv_idx_tx_n32, ot_engc_t_*, ot_hbm_*) | nobody has said which of the 94 are real; qbank_N is in every column, ot_hgi_* in the counted hgi family | EXTRACTED lef_screen.tsv | open-pin check on one counted database per suspect master | STACK-TOOLS, MDRC-CORES |
| A5 | cfg7 guard "unverified 0" | a check that returns nothing (CHECK_FAILED) is skipped and listed nowhere; only units named col* are looked at; only databases with a DEF in the archive | EXTRACTED cfg7guard.py | write CHECK_FAILED rows to UNVERIFIED.tsv | STACK-TOOLS |
| A6 | "new kits are repaired automatically" (cfg7.py: LEF before floorplan, M5 block after) | the M5 block already failed to prevent the open on pvfef7c177 (brief); no routed database from a repaired kit exists | SAYS COL-CREDIT / COL-FP | one repaired kit through route + open-pin check before the 75 submitted routes are trusted | COL-CREDIT |
| A7 | "clock-only re-route" proof | script runs a full detailed_route; a PASS proves a re-route of the column, not a cheap ECO, and its cost per database is a column route | EXTRACTED cfg7_reroute.tcl | time one run; state whether non-clock wires changed (wire length per net before / after) | COL-CREDIT |
| A8 | STAGE1-SUMMARY "HELD 116 databases" vs tally | the tally generated the same minute as the hold still counts the held unit | EXTRACTED (section 0) | tally reads COUNT-DO-NOT-COUNT last, or re-run after each hold write | FLEET-TRIAGE |
| A9 | "No job above M9" | EXTRACTED 07:0x: 363 containers; one at MAX_ROUTING_LAYER M11 on stack14 (80 nm): epyc10 KV-DISPATCH/s14c/kv3_hg_v1p6, container 2 minutes old, in global route. M10-M11-EXCEPTIONS.tsv is header only. KV-DISPATCH 06:09 said its M11 run was stopped | stop is the owner's; find what relaunched it | KV-DISPATCH |
| A10 | "M9" on stack14 tech | 27 containers still build at M9 on stack14 files (intel2 3, epyc7 2, epyc8 3, epyc9 10, epyc13 3, epyc14 6); 17 on stack13. S81-DSDV's two "M9 overflow 0 / 832" results were really M2-M12 (withdrawn 04:4x) | EXTRACTED probe; SAYS S81-DSDV | first stack14-M9 record must show 0 wire on M10+ from the database before the other 26 finish | COL-CREDIT, KV-DISPATCH |
| A11 | QC merged-DRC PASS rows | 19 counted rows judged on the wrong core build or with no record of the build (9 cb + 10 older); all being re-run; held 0. They stay in the signed count meanwhile | SAYS MDRC-CORES 04:10 / 04:40 | mark the 19 in SIGN-RATE as "re-check running" | MDRC-CORES, SIGN-QC-HEAD |
| A12 | pin-trim re-signs | fresh check_drc on the trimmed databases "still running" at 06:16; signed on the pre-trim DRC count | SAYS SIGN-QC-HEAD | post the count per database | SIGN-QC-HEAD |
| A13 | ac2watch "ended-no-json" | cannot tell a deliberate stop from a failure: cbf_q01_s2 and cl94 were stopped by SIGN-QC-HEAD at 06:06, reported as ended-no-json at 06:21 | EXTRACTED posts | record the stopping unit in the watch line | AUTO-CLOSE2 |
| A14 | die clock "ALL legal" at 600 um move / 600 um reach (QC kit6) | trees are calibrated for 405 um; "slew / skew at 600 um NOT analysed" by the lane's own text | SAYS DIE-QC 06:32 | one region tree timed at 600 um before kit6 is used | DIE-QC |
| A15 | HEAD "0 reset collector legs over 405 um" | no HEAD type declares a collector tree, so nothing was measured (lane says so) | SAYS DIE-ASSEMBLY 04:12 | measure real reset nets on the die database | DIE-ASSEMBLY |
| A16 | LIVE-LANES last_post | S81-SVC shows 01:56 while its file changed 06:50; its headings are stamped 07:05, 07:25, 07:30, 07:45 before 07:00 real time (stamps about 1 h fast); S81-DSDV admits the same | EXTRACTED | lanes run `date`; liveness from a heartbeat, not a parsed stamp | FLEET-TRIAGE, S81-SVC |
| A17 | PD-LINT HIGH rows | io_boxed counts every edge pin as along-channel demand: false positive on qfd_tile_nk_a0c (measured 68-69 % of tracks) | SAYS QC-TILECORE 06:32 | re-run the rule fix over all IO-PINS-BOXED rows | PD-LINT |
| A18 | S81 die size "within 34 x 28" | all figures static; w7 fits only with existing spacing consumed (width margin 36-123 um); rigid version exceeds height by 434 um; DSDV outlines assumed unchanged | SAYS DIE-S81-KV | G0 + bind on w7 | DIE-S81-KV |

## 2. R23 items: done / not done (R23 numbering)
| # | item | state at 07:00 |
|---|---|---|
| 1 | resume hook clock range | on main f8791a34f16; no routed database shown with 0 wire on M10+ (A10) |
| 2 | record layer field, OLD-STACK by hand | DONE for the list (generated by layers_measured.py, 13 rows; EXTRACTED); records now carry a route_layer check (EXTRACTED 04:18 record) |
| 3 | M11 runs without exception rows | NOT DONE (A9) |
| 4 | builds on stack14 at M9 | NOT DONE: 27 (A10) |
| 5, 6 | QC PASS rows on old deck; core selection | audit done, guard on main, 19 re-runs running, none finished (A11) |
| 7 | pin-trim re-signs | 2 re-signed on own kit; DRC pending (A12) |
| 8 | fail-open tool promotion | NOT STARTED |
| 9 | pins-only scan, macro sweep | strict scan on main; macro sweep unfinished; 3 obstruction crossings wait for a GDS judgement. The four columns with exactly 8 shorts are consistent with the cfg7 clock on the VDD strap (JUDGEMENT) |
| 10 | hd_lep0N overlap rule | on main (SAYS) |
| 11 | 60 counted without database | DONE: 59 fetched and verified, 0 unverified (EXTRACTED summary; SIGNED-VERIFIED.tsv not opened) |
| 12 | KV hub pin generator | fixed opt-in (main 14367b933fc), off by default; NEW: 24 QC types likely have the same clock-pin overlaps (static, SAYS KV-DISPATCH 06:09), no owner named |
| 13 | die_bays in real builds | fixed on main twice (12c9c37d78a, 7abca457332); PASS on one placed leaf database; not routed. Four private variants of the landing-band fix exist (KV-DISPATCH bayfilter, S81-DSDV hook, QC-PLACE bays_bands.py, S81-SVC advisory) |
| 14 | no die with power proof / real-block PASS | NOT DONE: HEAD FAIL (923 rects, waits for hd_lep0N); QC FAIL (45 instances); KV column gate FAIL (3,300 of 9,912 cells blocked, 11 masters unmapped); QC column gate FAIL (19,913 of 48,944, partial 8 of 119 types); S81 VDDPHY FAIL "for view reasons" |
| 15 | bay legalisation | QC kit5 FAILED (157 cells); kit6 at 600 / 600 um (A14) |
| 16 | liveness from mtime; empty posts | STACK-TOOLS has a post now; LAYERS2, kw43-wave-1109n, RECORDS-HYGIENE are 0 bytes (EXTRACTED); A16 |
| 17 | lint calibration / coverage | second pass: S81 382 of 473, HEAD 25 of 32, QC 157 of 195, KV 78 of 177 by database; A17 |
| 18 | old-stack 11 vs 13 | DONE |
| 19 | "layout to be replaced" line | DONE: 99 of 496 (S81 25, HEAD 1, QC 50, KV 23) |
| 20 | per-record diff of the count | NOT DONE: QC stage 1 went 191 -> 190 between 06:35 and 06:53 and no file says which unit (it is glue: EXTRACTED from the tally, blocker QC-GLUE-PERIOD) |
| 21 | KV plan on a moving base | WORSE: plan of record is still gP1c; C3 / C4 / C4e / C4f / C5 trials; landing re-map fails on 22 types; reset contract fails 43-48 of 53 types; 488-695 collector legs over 405 um (SAYS KV-AREA 06:50) |
| 22 | KV re-arrangement unplaced | hg 8x2 placed (global, unlegalised): early M9 GRT overflow 571,184 -> 359,748 -> 181,098, nets doubled to 485,261 (missing register stages confound it); PV side-by-side floorplan PASS, no GRT |
| 23 | KV long reset wires | staging row still held; hub_Wi settle gate in a rebuild at synthesis |
| 24 | leaf recipe conflict | DONE: LEAF-ERR hand probes withdrawn; LEAF-REFUSED owns the 12 refused types; tools on main bc464c7eaf8 |
| 25 | columns | 0 at stage 1; PD-AUDIT items now started (COL-FP); kit generation failing on ssh timeouts |
| 26 | svc 0 of 24 | still 0; rs__t1_rs 27,368 violations at 50 %, rs__t4 59,563 at 60 % of a pass |
| 27 | DSDV | no valid M9 global route for any C slice; 8 arms, all before CTS |
| 28 | HEAD die | bay kit built, openings applied, chain ETA 07:30, tile cut +2.5 h; power proof fails until hd_lep0N routes (ETA >= 12-09 06:00, may stop at the overflow gate) |
| 29 | QC growth / open units | cbn bind failed once on missing sidecars (hub unit qcplace-bind-cbn failed, EXTRACTED), rebound 06:45; open units now 5 (glue, sle_ctl, sle_su_c, cl19, cl92): three were cancelled and restarted on stack13 this window |
| 30 | spine recuts | CODEX3-SPINE still posts (28 lines since 04:00); FIX-LEDGER C27 NO OWNER |
| 31 | private fixes | many pushed; new private ones: DIE-QC "private rt3 copy" (OT_CLOCK_BAY_REACH_UM), DIE-S81-KV patched copy of die_real_block_check, S81-STAGES branch not pushed, the four die_bays variants |
| 32 | priority list as scheduler | NOT DONE: HEAD-BLOCK asked three times (00:40, 04:36, 05:31) for hd_lep0N, the last open HEAD block; FLEET-TRIAGE's post has no answer; the build ran as tier 4 and was paused from 03:14 |
| 33 | repeating failures | rows held (COL-CREDIT 05:56) |
| 34 | watchdog hand-offs on missing tools | NOT STARTED |
| 35 | failed services | gap-audit runs again; hub queue-view failed; epyc8 explorer-count-watch, explorer2-health, explorer2-refresh still failed (EXTRACTED UNIT-FAIL 06:25) |
| 36 | Codex timers | CODEX-X and CODEX2-SERDES stopped about 03:56; CODEX2-LEAF74 posted the same state 5 more times to 05:31 |
| 37 | watch loops | S81-WIDEN-BIND kit watch every 5 min (about 30 lines since 05:06); S81 die size recomputed again on static inputs (w6, w7, P4) |
| 38 | stage-2 tool failures | 3 more "ended-no-json" (A13); t10 register certification FAIL |
| 39 | EQUIVALENCE PENDING list | DONE: 320 of 496; 5 NOT-EQUIVALENT rows are counted (4 S81 ot_hdc_v41x_attn_tr_x, 1 KV qkd_hr_core_order; EXTRACTED) with no owner named |
| 40 | unowned units | GAP-UNITS now names a live owner for each of 301 open units; BLOCKERS still prints TABLE-OWNER-NOT-LIVE 130 (stale row) |
| 41 | paused memory | WORSE (section 5) |
| 42 | stop by piped --apply script | NOT STARTED |
| 43 | single-point examples | PRL example hit the cfg7 defect and was restarted; register-first forks t31 / t58 routing, t10 failed certification |

## 3. Count integrity
- Stage 1 (EXTRACTED 06:53): 496 = S81 162, HEAD 32, QC 190, KV 112. Minus 13 old-stack = 483. Minus the open-clock column still counted = 482. Evidence-bound 437-438, signed-flag-only 59 (database verified).
- Derivation of the fall 573 -> 496: columns left (S81 239 -> 162), QC -1 (glue). No stage-1 time series exists on the hub (only STAGE1-SUMMARY / TALLY, overwritten each run): the fall cannot be re-derived from records. SIGN-RATE has the signed series only.
- Inside the 496: 99 "layout to be replaced"; 320 equivalence pending, 5 NOT-EQUIVALENT; 21 pin scan pending; 19 signed QC / HEAD rows under deck re-check; 0 units carry a "landing checked" mark outside the columns (A3).
- REPLICATION.tsv 06:35 says QC remaining 4; the tally says 5 (glue).
- GAP-UNITS 06:20 lists 301 open units; the tally has 382 open. The 81 columns that fell at 06:35 are not in the gap table yet.
- Hourly count: count-hourly-hub ran at 06:05:30 (EXTRACTED timer) and wrote neither a SIGN-RATE row nor a write-up; the 06:35 row came from count-hub. Hub load was 228-232 on 112 threads.
- Any-plan 637; provisional tile-composed 12 (both tables agree now).
- Proven stage 1 for the Dec 31 statement "all four dies routed": 0 dies. Block level HEAD 31 of 32 clean, QC 190 of 195, KV 100 of 177 clean, S81 161 of 474.

## 4. Wrong tracks and conflicts
1. Column proof is one slow run on a throttled host (A7). 87 held databases, about 75 submitted routes and 42 builds depend on it. JUDGEMENT: run three proofs in parallel on intel3 now (true clock-only ECO; full re-route; repaired-kit route from global route) and put them on the priority list. Owner COL-CREDIT.
2. Column sign-off work continues on open-clock databases: SIGN-S81 bus-pad pass on h9_r2 pvdc7d4221 (the held database), h10_r2 pv9ae398c2. Every pad pass is thrown away by the clock re-route. Owner SIGN-S81 (pause, never kill).
3. m9_reservation_check blocks export of every stack13 M9 build; three QC units were cancelled as "unexportable" for the same reason (obsolete M8 grant stripes). Owner STACK-TOOLS.
4. KV: no bound plan (R23 #21), hg form undecided (8x2 measured worse so far, 4x4 + 345.6 um y measured 0 overflow), yet "C4 launches as assembled". 42 hg / pv units wait. Three hgi M9 reroutes stopped at global route (2,524 / 40,981 / 40,560) because they reuse placements made for M12. JUDGEMENT: take the measured 4x4 + y form for hg now, grow KV y (427 um left inside the reticle), and stop the 8x2 trial unless its legalised GRT is under 1,000. Owner KV-AREA.
5. KV rate cost is growing with no ledger: hub_Wi credit channels 0.57 -> 0.44 -> 0.36 words per cycle with stages; PC pc7 0.113 -> 0.080. Allowed by the owner (rate loss accepted) but nobody totals it. Owner KV-RTL.
6. Two pause mechanisms fight: the fleet controller resumes what lanes pause, so lanes now SIGSTOP inside containers (KV-PV arm A), freeze systemd units (S81-WIDEN-BIND 9, QC-PLACE 6) and leave "do not auto-thaw" notes. Paused memory is never returned. Owner FLEET-TRIAGE: one hold list the controller reads.
7. S81-WIDEN-BIND: three own repair loops collided; 16+ kit starts lost to a snapshot rule, then a "clean restart" of 17 example kits (rule 14 says resume). Its rows constrained short pairs only, so moves squeezed loaded pairs (t54 43.2 -> 4.32 um): PD-AUDIT2 FAIL on t54 and kv_leaf t5 (pin face 0.1 um from the core edge). Owner S81-WIDEN-BIND.
8. Placement-only fix does not help leaves (t44 1,947 vs 1,786): the leaf family needs the moved-macro form; S81-BLOCKS wave builds of the same types still run (t1 t4 t23 t25 t36 t66 beside LEAF-REFUSED's). Owner S81-BLOCKS to end the superseded wave copies after LEAF-REFUSED's route.
9. Example-first is not yet producing an example: no rebuilt example on any die has routed (furthest: QC coll_s in global route, slw_hc3 placed). 12 lanes now build examples; the unrouted units the owner put first (svc 24, dsdv 16, KV pv 31, hg 11) have no route either.
10. HEAD-FIX: 5 of 6 examples had not launched at 06:28; two stopped on a missing guide file that exists only in one host's tree; the one running is paused by the cap. HEAD sign-off needs only hd_lep0N; JUDGEMENT: HEAD-FIX examples must not take slots from hd_lep0N or the HEAD die chain.
11. QC: sign-off pipeline is 20 rows, 9 of them "rebuild, 12-10 or later" (SIGN-QC-HEAD table). QC-SIGNFIX, QC-PLACE, QC-STAGE, QC-FACE, QC-TILECORE, ATTEND, DIE-QC all touch QC blocks; QC-FACE asks three lanes to install its hook by hand. Owner ATTEND as QC integrator: one list of which hook is in which example.
12. Kit generation depends on single hosts and on the hub: "only hosts holding the HEAD plan tree", "host holding the source tree"; generation fails on ssh timeouts at hub load 230; inter-host copy measured about 1 MB/s (S81-SVC, KV-PC 0.7). Rule 15 root cause not found. Owner FLEET-TRIAGE.
13. epyc13: two files (293 MB plan row, .drop_list) written into the published read-only S81 source tree made every generation re-hash 336,609 files; tool fixed on main 9ab294a12a09 (rt/current is at it on epyc8, EXTRACTED); the files are still there. Owner S81-BLOCKS (S81-DISPATCH).
14. Die real-block gate: three rules in one night (strict, m1m2, column); every die fails the adopted one because the bay maps were built for another criterion. Owner DIE-QC (map), DIE-S81-KV, DIE-ASSEMBLY.
15. Codex takeover session is still open on localhost (pid 4053287, 1 day 19 h, full access, "while Claude is usage-limited"; EXTRACTED ps 07:00) while Claude lanes run. Owner COORD: confirm it is idle and close it, or name its units.

## 5. Stuck, duplicate, ownerless; wasted capacity and agent usage
- Fleet (EXTRACTED 06:52-07:05): 363 containers, 214 running, 149 paused. Controller-paused jobs hold 1,969 GB (epyc7 680, epyc9 665, epyc10 164, epyc8 160, epyc14 125, epyc13 94, hub 81). Four hosts hold new jobs on memory (hub, epyc7, epyc10, epyc13). epyc9's controller pauses new 1-thread jobs on arrival while 76 of 192 threads run. Idle: about 108 threads on epyc7, 116-134 on epyc9, about 80 on intel3 = roughly 300 of 1,488 capped threads, 20 % (ESTIMATE). All CPU shares are 1024 (0 containers at 128: owner rule 02:55 is applied).
- Open units by state (EXTRACTED GAP-UNITS 06:20, 301 units): S81 running 63, dead 58, paused 56, queued 53; KV dead 39, running 23, paused 4; QC running 2, dead 1, paused 1. Classes with no job: routed database with no stage-1 record 25; dead after CTS 20, after place 11, after GRT 5; kit dir gone 19; preflight fail 11; scheduler says running but no process 5 (col_h9_r0_p4 pv3544fb31, p6 pv7808008f, pv87853a7e, pv9da72aa7, pvbdbd69f2).
- Hung (NOPROG): svc_hi pvso_entry__t1 CTS no log line for 7.7 h (intel2); svc_hi t6 GRT cpu idle (epyc10); leaf t73 CTS cpu idle (epyc9). Owners S81-SVC, S81-WIDEN-BIND.
- Duplicates: serdes__t14 three containers (epyc13 route, two paused places on epyc7); svc_hi pvso_entry__t2_rs two; svc_hi t6 two. Owners S81-SERDES, S81-SVC.
- Export drain: ot-auto-export has been one run since 05:09 (EXTRACTED, in an ssh to epyc13); 5 export posts since 04:00. Not a count gate by rule, but routed-to-record lag is unmeasured (FIX-LEDGER C19).
- Agent usage: posts directory 1.5 GB; COORD-REVIEW-QUEUE.md 49 MB; VIS-REOWN 8 MB; SMELL-WATCH 2.5 MB; queue-view (which builds the 49 MB file) is failed. Watch lines dominate S81-WIDEN-BIND, COL-CREDIT, AUTO-CLOSE, TABLE-AUTO, QC-PUB (the same 39-view alert every 7 h since 12-06). FIX-LEDGER was not regenerated after 05:46 although about 20 rows changed owner. Owner FLEET-OPS-R (rotate), FIX-LEDGER (refresh on change, not on a timer).
- Silent lanes: SIGN-KV since 03:24; COORD post since 04:12; AUTO-CLOSE2 has no post of its own (only the watch).

## 6. Rates and 24 h projection
- Need to Dec 31 (ESTIMATE, 23 days): block stage 1 = 382 open + 13 old-stack + 1 = 396 records = 17.2 per day (S81 313, KV 77, QC 5, HEAD 1), plus one die detail route per die. Signed off HEAD + QC = 20 (HEAD 1, QC 19) = 0.9 per day.
- Achieved: non-column stage 1 +5 in 3.8 h since 03:05 (ESTIMATE from 490 -> 495); arrivals named in posts since 03:50: leaf t70, t51, serdes t2, t12, KV-PC r85c, r882, glue trim. Signed off +0 net in 24 h.
- Stage 1 at 07:00 12-09 (ESTIMATE): without columns 508-528 gross, central 516 (basis: KV-PC 16 in detail route, serdes t16 and t15 at DRC 0 awaiting records, 4 leaf routed databases without a record, cl19, hub_Ei; against: stack13 export check, memory holds, three QC units restarted). With a proven column repair replayed the same day: 540-600. Old-stack 13 -> 10-13.
- Signed off at 07:00 12-09 (ESTIMATE): active four 421 -> 422-426, central 423; HEAD + QC 207 -> 208-211 (cbx89, sle_fe_v2, cbf_q01, glue). Downside: up to 19 if the deck re-runs fail.
- Dec 31 outlook (JUDGEMENT): HEAD + QC signed off is reachable for the blocks (20 units, 9 need rebuilds by 12-10+, hd_lep0N is the single HEAD item) but not yet for the dies: no die has a power proof, a real-block PASS or a routed tile. All four dies routed is not reachable on the present path unless (a) the column repair replays to 216 units, (b) KV gets a bound plan and one routed hg and pv example this week, (c) svc and dsdv get a first M9 route. At 17 per day needed, the non-column pipeline holds only 166 units.

## 7. What would move the counts (JUDGEMENT, in order)
1. Column clock repair proven three ways on intel3 today; then replay to the 87 held databases: up to +87 stage 1 in a day.
2. m9_reservation_check fix for stack13 M9 kits before the first rebuilt example reaches export.
3. Record step on rt/current sign-off, not kit copies (epyc8 first), so new records stop arriving already held.
4. Unfreeze epyc7 / epyc9: move paused jobs to intel3 and epyc14 (1,100 GB free between them); put intel3 under the controller's status.
5. HEAD: hd_lep0N at the top of every priority list; HEAD die tiles started today.
6. QC: the five near-term sign-offs; publish the 19 re-run verdicts as they finish.
7. KV: decide the hg form on the measured arm and bind one plan.
8. Records for the 25 routed databases without one.

## 8. Die size and replication outlook
- S81: 33.88 x 27.49 mm (w7, static ESTIMATE by DIE-S81-KV), limit 34 x 28. Width margin 36-123 um; svc_lo at demand width was refused (would be 36.7-37.3 mm); DSDV has 121-164 um of width headroom per slice and no valid M9 route. Growth risk HIGH in width: one more family needing width goes to the owner. Replication: leaf 27 of 75, svc 0 of 24, dsdv 25 of 41, serdes 5 of 11, columns 0 of 216, other 74 of 76.
- KV: 19.08 x 27.04 mm is still an ESTIMATE; hg at 3,818.9 um wide is a probe; if hg takes the measured y growth the 427 um of y left is the limit (reticle is hard for KV). Replication: pv 1 of 32, pc 5 of 24, hg / hgi 12 of 23 (all 12 old-stack), hub / sys 30 of 34. Worst of the four.
- QC: 31.22 x 25.70 mm with the cbn row growth (not bound). 190 of 195; 50 counted layouts marked for replacement; die clock tree unresolved (A14).
- HEAD: 17.7 x 17.7 mm, changes with the taller hd_lep0N (1071.4 x 1667.5; PD-AUDIT2 floorplan PASS). 31 of 32 clean.

## 9. Disk, memory, safety, rule compliance
- Disk (EXTRACTED 06:57): hub root 82 G free (82 %), hub scratch 907 G (1.0 T at 04:02: about 35 GB per hour; the 150 GB floor in about 22 h at that rate, ESTIMATE). epyc7 2.3 T, epyc8 2.5 T, epyc9 3.3 T, epyc10 2.9 T, epyc13 3.9 T, epyc14 5.5 T, intel3 2.9 T.
- Memory (EXTRACTED): available hub 114 GB, epyc7 44, epyc13 67 (swap full), epyc8 97, epyc9 115, epyc10 177, epyc14 369, intel3 732. No kernel OOM line in 3 h on any host (may be blind without privileges). earlyoom kills not read (needs sudo). SAYS: gunit record PG check rc 137 twice on epyc13.
- Safety: no pattern stop seen this window. Lanes freeze and SIGSTOP own units (section 4.6). Lanes run sudo journalctl for earlyoom reads (allowed). The Codex full-access session (4.15).
- Rule 6 (no leases): holder units used as leases (kvpv-hold-kits, kvpv-hold-s13, leaferr-hold, qcface-hold "12 h", kvarea-hgtile-hold7); ot-delete still refuses sealed trees (QC-STAGE gate trees 62 GB each, S81-WIDEN .fork.json trees). Tool dirs with no process were swept three times this window (KV-PV S13, S81-SVC on epyc7, QC-STAGE on the hub) and restaged: tools belong in rt, not in private dirs.
- Rule 4 (radical): ladders seen: DIE-QC kit3 -> kit5 -> kit6; KV-AREA C3 -> C4 -> C4e -> C4f; SIGN-S81 pad passes 1-4; S81-WIDEN-BIND gaps set to "need" within 1 um (17.28 vs 18, 34.6 vs 36); svc_lo 65 um vs 82 target. The S81 34 x 28 limit now forces increments on S81 only.
- Rule 14 (resume): S81-WIDEN-BIND clean restart of 17 kits; S81-DSDV "delete 2_*..6_* before resuming"; HEAD-FIX st_n3_turn_a dead on a dropped file.
- Rule 10 (no unattended jobs): section 5 lists 58 + 39 dead units and 5 phantom scheduler rows.
- Rule 15 (root friction): 4.12, 4.13.
- Stage order: respected in the posts read; SIGN-S81 limits itself per the 05:25 scope.

## 10. Problems (all) and owners
| # | problem | severity | owner (existing lane) |
|---|---|---|---|
| 1 | Open-clock column still counted (pvdc7d4221); tally races the hold file (A8) | HIGH (count) | FLEET-TRIAGE |
| 2 | Kit-local sign-off copies without the landing check: epyc8 0 of 155, epyc9 123 of 181, epyc7 99 of 147 (A1) | HIGH | STACK-TOOLS, FLEET-OPS-R |
| 3 | Landing check gated on a LEF heuristic; sweep "bad 0" examined nothing; 94 suspect masters unjudged (A2-A4) | HIGH (count) | STACK-TOOLS, MDRC-CORES |
| 4 | cfg7 guard drops failed checks silently; columns only (A5) | MEDIUM | STACK-TOOLS |
| 5 | Column repair unproven; proof is one full re-route, stalled 23 min at my read (A6, A7, 4.1) | HIGH (schedule) | COL-CREDIT |
| 6 | Pad / sign-off passes running on open-clock column databases (4.2) | MEDIUM | SIGN-S81 |
| 7 | m9_reservation_check fails every stack13 M9 build at export (4.3) | HIGH | STACK-TOOLS |
| 8 | M11 stack14 build live (kv3_hg_v1p6, epyc10), exception list empty (A9) | MEDIUM | KV-DISPATCH |
| 9 | 27 builds on stack14 files at M9, none proven M9 in metal (A10) | MEDIUM | COL-CREDIT, KV-DISPATCH |
| 10 | 19 counted merged-DRC rows under re-check, unmarked in the count (A11) | HIGH (count) | MDRC-CORES, SIGN-QC-HEAD |
| 11 | Pin-trim re-signs without the fresh DRC result (A12) | MEDIUM | SIGN-QC-HEAD |
| 12 | Stage-2 watch cannot tell stop from failure; t10 certification FAIL (A13) | MEDIUM | AUTO-CLOSE2 |
| 13 | QC clock bays legal only at 600 um, untimed (A14) | HIGH | DIE-QC |
| 14 | No die passes power proof or the real-block gate; maps built for another rule (4.14) | HIGH | DIE-QC, DIE-S81-KV, DIE-ASSEMBLY |
| 15 | HEAD reset legs unmeasured (A15); HEAD die waits for hd_lep0N | HIGH | DIE-ASSEMBLY, HEAD-BLOCK |
| 16 | hd_lep0N priority requests unanswered three times (R23 #32) | HIGH | FLEET-TRIAGE |
| 17 | Lane stamps up to 1 h fast; liveness table wrong (A16) | LOW-MEDIUM | S81-SVC, S81-DSDV, FLEET-TRIAGE |
| 18 | PD-LINT false positives (A17); coverage KV 78 of 177 | MEDIUM | PD-LINT |
| 19 | S81 size static, 36-123 um width margin, DSDV unproven (A18) | HIGH (die size) | DIE-S81-KV, S81-DSDV |
| 20 | No stage-1 time series; no per-record diff; REPLICATION / GAP tables behind the tally (section 3) | MEDIUM (count) | FLEET-TRIAGE, TABLE-AUTO |
| 21 | Hourly count run at 06:05 wrote nothing; hub at load 230 starves count, generation and export services | MEDIUM | FLEET-OPS-R |
| 22 | 5 NOT-EQUIVALENT records counted, no owner named | MEDIUM | AUTO-CLOSE2 |
| 23 | KV: no bound plan, hg form undecided, 3 hgi M9 reroutes stopped, reset contract failing on 43-48 types (4.4) | HIGH | KV-AREA, KV-DISPATCH |
| 24 | KV rate loss from stages not totalled (4.5) | LOW-MEDIUM | KV-RTL |
| 25 | Two pause mechanisms; 1,969 GB held by paused jobs; epyc7 / epyc9 at 30-45 % of the cap (4.6, section 5) | HIGH (throughput) | FLEET-TRIAGE |
| 26 | intel3 mostly idle, 11 new column containers paused, not in FAIRSHARE-STATUS | HIGH (throughput) | FLEET-TRIAGE, COL-CREDIT |
| 27 | S81-WIDEN-BIND loop collisions, restart, squeezed gaps, 2 PD-AUDIT2 FAILs (4.7) | HIGH | S81-WIDEN-BIND |
| 28 | Superseded leaf wave builds beside the re-sited ones (4.8) | MEDIUM | S81-BLOCKS, LEAF-REFUSED |
| 29 | No rebuilt example has routed on any die; unrouted-first families (svc, dsdv, pv, hg) have no route (4.9) | HIGH (schedule) | S81-SVC, S81-DSDV, KV-PV, KV-AREA |
| 30 | HEAD-FIX examples compete with hd_lep0N; two stopped on a one-host input (4.10) | MEDIUM | HEAD-FIX |
| 31 | QC: seven lanes on QC blocks, hooks passed by hand; 9 sign-off rows need rebuilds (4.11) | MEDIUM | ATTEND, QC-SIGNFIX, QC-PLACE |
| 32 | 24 QC types with likely clock-pin overlaps (static) | MEDIUM | DIE-QC |
| 33 | Kit generation tied to single hosts and the hub; 1 MB/s inter-host copy (4.12) | HIGH (throughput) | FLEET-TRIAGE |
| 34 | Stray files in the published S81 source tree on epyc13 (4.13) | LOW | S81-BLOCKS |
| 35 | Codex full-access takeover session still open (4.15); CODEX2-LEAF74 / CODEX3-SPINE timers | MEDIUM | COORD, FLEET-TRIAGE |
| 36 | 25 routed databases without a stage-1 record; 5 phantom scheduler rows; 97 dead open units | HIGH (count) | COL-CREDIT 13+, S81-WIDEN-BIND 4, AUTO-CLOSE2 2, KV-PC, SIGN-KV, ATTEND, KV-PV |
| 37 | Hung jobs: pvso_entry__t1 (7.7 h), svc_hi t6, leaf t73; duplicate containers serdes t14, pvso_entry t2_rs | MEDIUM | S81-SVC, S81-WIDEN-BIND, S81-SERDES |
| 38 | Export drain one run since 05:09; routed-to-record lag unmeasured | LOW-MEDIUM | AUTO-EXPORT |
| 39 | Post volume (1.5 GB, 49 MB queue view, failed queue-view); FIX-LEDGER stale since 05:46 | LOW-MEDIUM (usage) | FLEET-OPS-R, FIX-LEDGER |
| 40 | Hub scratch falling about 35 GB per hour; hub root 82 % | MEDIUM | FLEET-OPS-R |
| 41 | Holders and sealed-tree guards act as leases; tool dirs swept and restaged three times | LOW-MEDIUM | FLEET-OPS-R |
| 42 | Private fixes not on main (R23 #31 list in section 2) | MEDIUM | DIE-QC, DIE-S81-KV, S81-STAGES, KV-DISPATCH, QC-PLACE, S81-DSDV, S81-SVC |
| 43 | R23 items not started: fail-open promotion (#8), watchdog missing tools (#34), piped --apply stop (#42), epyc8 explorer services (#35) | MEDIUM | FLEET-OPS-R, FLEET-TRIAGE |
| 44 | svc routes not converging (27,368 at 50 %, 59,563 at 60 %); gunit record fails on memory twice | HIGH | S81-SVC |
| 45 | SIGN-KV silent since 03:24; hub_Ei routed with no record | MEDIUM | SIGN-KV |

## 11. Problems with no mover now
- Refresh of kit-local sign-off copies (problem 2): named owners above, nobody has said they do it.
- The 94 suspect masters (problem 3): no lane has taken the judgement.
- m9_reservation_check for stack13 (problem 7): reported by ATTEND as a tool issue; STACK-TOOLS lists "M9 check for stack13/14 kits" as a next push with no time.
- 1 MB/s inter-host copy and hub service starvation (problems 21, 33).
- intel3 under the controller (problem 26).
- 5 NOT-EQUIVALENT counted records (problem 22); 24 QC clock-pin overlaps (problem 32).
- FIX-LEDGER rows still NO OWNER after this window's hand-overs: F17 / C14 (lint and gate controls), C27 (spine exports), PA-NI (types never audited), C19 / C25 (wait and hand-off instrumentation, COORD).
- R23 #8, #34, #42.

## 12. FIX-LEDGER state now
- As generated 05:46 (EXTRACTED): 262 rows = FIXED-PROVEN 9, BUILDING 88, PLAN-ONLY 59, NOT STARTED 61, NO OWNER 20, WITHDRAWN / ADVISORY 25. By die NO OWNER: HEAD 9, QC 4, ALL 4, KV 2, S81 1.
- Since then (SAYS, not in the ledger): HEAD-FIX took the 9 HEAD rows (1 build paused, 2 stopped on input, 3 generating); QC-STAGE took st_b (QC-36, QC-37); QC-SIGNFIX took QC-53; QC-TILECORE closed the tile-core lint row as a false positive; COL-FP took S81-15 / 17 / 18; S81-14 bound; F12 fixed opt-in; F14b (VDDPHY) taken by DIE-S81-KV; F36 partly; LEAF-REFUSED took S81-27's refused types.
- Still true: no layout item is FIXED-PROVEN on a routed database on any die.

## 13. Decisions only the owner can make
1. Columns: 216 units and the S81 schedule rest on one macro view repair. If the clock-only ECO does not pass today, the choice is a full re-route of 87 routed columns (days of fleet time) or rebuilds from the repaired view.
2. KV hg form: measured 4x4 with y growth (inside the reticle by 427 um less the growth) against the unproven 8x2.
3. S81 width: 36-123 um of margin under 34 mm with DSDV and svc_lo unproven.
4. The Codex full-access session: keep or close.

## 14. Not checked
SIGNED-VERIFIED.tsv contents; earlyoom journals; AGIdock; HBM; token / latency lanes; the deck contents; whether the 9 paused S81-WIDEN-BIND siblings are truly frozen; who paused the 11 intel3 column containers; the cause of the 06:05 count miss; the epyc7 free-space figure against R23's (different mount possible); anything inside COORD-REVIEW-QUEUE.

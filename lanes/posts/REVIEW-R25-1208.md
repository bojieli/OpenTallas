# REVIEW-R25-1208 (periodic independent review, READ-ONLY; evidence read 09:53-10:03 PST 12-08; window 07:00 -> 10:00 12-08)
Nothing launched, stopped, paused, signalled, deleted or pushed; no message to any lane; no sudo. Hub write: this file only. Host probes were read-only (docker ps / inspect / stats, file reads, one script piped over ssh to the 8 live hosts; nothing left on any host). The Codex review output was not read.
Labels: EXTRACTED = I (or a reader I briefed, from the bundle files) read it in a file, log, container or generated table. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.
All problems are listed (section 10), each with one existing lane. No new lane is needed.

## 0. Headline
- Counts moved after the figures given to the owner. Live tally 09:58 (EXTRACTED): stage 1 490 (not 491), net 466 (not 467): kv3_pc_v1__cl23f6a148 left between 09:39 and 09:58 (now "cts, WAITS-FAMILY-ROUTE"). S81 161, HEAD 32, QC 188, KV 109.
- Signed off 421 is the signed FLAG count (S81 120, HEAD 31, QC 178, KV 92; EXTRACTED tally column and SIGN-RATE 09:05). 11 of these have no database anyone has checked and are already taken out of net stage 1: 4 ot_hdc_v41x_attn_tr_x, 6 S81 SU/merge cores (the ones with kit-inserted pin registers), QC glue. Signed off with a checked database: 410. Signed off with none of the open marks (re-check, slot fit, keepout, layout to replace, unverified): 253 (ESTIMATE from the tally columns).
- Net signed-off change: +6 in 24 h (415 -> 421: QC +7, S81 -1), 0 in the last 8 h. Stage 1: 496 at 06:53 -> 490 now; real new records since 05:05: 2-3.
- Columns: 0 of 216 at stage 1; 88 column databases have an OPEN clock and 0 is proven connected (EXTRACTED guard.log 09:56: OPEN 88, unverified 34). The one proof run (epyc9 COL-CREDIT/cfg7/proof_fef2) last wrote at 09:01 and has no process. Meanwhile 99 of 352 fleet containers are column builds (59 running, 40 paused), 88 of them in kits whose own sign-off copy has no landing check (EXTRACTED probe).
- No family that the owner put first has a routed rebuilt example: S81 svc 0 of 24, dsdv slice C 0 of 16, columns 0, KV pv 0, hg 0. Routed rebuilt examples so far: QC coll_s (M9, 13-layer, 4 router violations), KV qkd_ectlk_q1, two HEAD-FIX blocks at router violations 0 with no record, one S81 leaf (t40 sid5S, base geometry, no record).
- HEAD (Dec 31 sign-off die): hd_lep0N is in clock-tree build on epyc13 (13-layer, M9, placed 09:14; EXTRACTED). The HEAD die clock tree was replaced a third time (strict tree 09:04); the die tile route that is running is on the superseded tree: 370 tile dirs, 8 started, 2 finished with 12 violations in total (EXTRACTED epyc7 DIE-S1-OTHERS/head13o).
- KV has no bound plan. The hub re-pack row added 0 link stations on all five hubs whenever it was not the first row; every "G0 0" line for C4, C4P and C5 was true and empty. The fix is private; main still has the bad row; the C4Pb gate still runs with it.
- Fleet: 352 containers, 277 running, 75 paused (EXTRACTED 09:55). epyc10 is frozen: 76 of 192 capped threads running, 13 paused jobs holding 416 GB, 46 GB available, swap full, new jobs locked out by a FAIRSHARE-MEM line that nothing clears. epyc14 got the same lock at 09:53.

## 1. Claims and checks that can pass without looking
| # | check / claim | why it can pass without looking | evidence | test | owner |
|---|---|---|---|---|---|
| B1 | KV plan chain "G0 0" with the hub row (C4 07:31, C4P 08:23, C5 09:07) | rows_kv_hubrepack.py finds no connectivity sidecars when its input is a gate work dir, adds 0 stations, can revert reset contracts, and exits 0; G0 judges only plan legality | SAYS KV-AREA 09:51-09:52 (new_link_stations 0 on 5 hubs; standalone reference Wi 453, Wo 38, Eo 24, C 62) | every row report carries an effect counter compared with a standalone run; chain fails on 0. Audit the other rows (hgtile8, pvside, lanefix, station, c4fix, dropmesh, state, HGRR2, hgstages, pvjoinlink) for the same lookup: not done | KV-AREA |
| B2 | tally "NOT-EQUIVALENT 0" | the 5 rows R24 read as NOT-EQUIVALENT are now PENDING (4 ot_hdc_v41x_attn_tr_x, basis changed EVIDENCE -> SIGNOFF) and UNPROVEN (qkd_hr_core_order); CORE-DEFINES today reports ot_s81_cfg7_seq cut from a NOT EQUIVALENT database (61 points) and sx_hrow not equivalent to its parents (12 points): both show PENDING | EXTRACTED tally 09:58 and 06:08 copies; SAYS CORE-DEFINES | tally takes the verdict from the proof log, never downgrades a FAIL to PENDING; list who changed the 5 | TABLE-AUTO (FLEET-TRIAGE tally), AUTO-CLOSE2 |
| B3 | "signed off 421" | includes 11 flag-only units with no checked database, 19 under merged-DRC re-check, slw_fw_v1 with a known untied strap (105 straps "not yet applied") | EXTRACTED tally; SAYS SIGN-QC-HEAD 08:51-09:06 | report 421 with "410 database-checked"; hold slw_fw_v1 until the tie exists | SIGN-QC-HEAD, RECORDS-HYGIENE |
| B4 | "59 signed-flag units verified" | verified = hash + pin-short sweep 0 + power connectivity on archive databases; no timing, DRC or merged-DRC re-read | EXTRACTED SIGNED-VERIFIED.tsv | timing + fresh DRC on a sample of 10 of the 59 | RECORDS-HYGIENE |
| B5 | router "DRC 0" on signed QC records | fresh standalone check_drc on six pin-trim re-signs: "added 0" but 625 / 1,478 / 757 / 1,663 / 632 markers in absolute terms; coll_s 430 markers against router 4 | SAYS SIGN-QC-HEAD 07:17-09:11, QC-PLACE 09:08 | classify the markers by rule and layer on one signed record; decide whether the deck or the record is wrong | SIGN-QC-HEAD, MDRC-CORES |
| B6 | m9_reservation_check PASS | passes on text rectangles; DSDV found the real keepout incomplete (no clock-tap or reset pads, bays removed) | SAYS S81-DSDV 07:3x | geometry check on the routed database; applies to every plain-tech M9 record (e.g. leaf t68) | STACK-TOOLS |
| B7 | die keepout table: 5 HEAD rows "clean" | clean only "once the tap net's own metal is excluded"; pg_site_hits is 0 on all 27 rows; no QC or KV row | EXTRACTED DIE-KEEPOUT-VIOLATED.tsv 09:53 | inject one known hit per column; print excluded-shape count per row; run QC and KV | STACK-TOOLS |
| B8 | landing check "face rects no longer suspect" (main e2c2389f147) | may only reclassify the 94 suspect masters of R24 A4; no before/after list; pinland sweep still open | SAYS STACK-TOOLS 09:52 | list the 94 with both verdicts; run on known-bad database e0c088dd | STACK-TOOLS, MDRC-CORES |
| B9 | PD-AUDIT re-review "gap found and closed" (intel3) | at 09:53 the table has 0 intel3 rows; 8 live rebuilds unrendered (cbf_q00, sle_su_l1, slw_fw_v2, sle_sc_v2, slw_hc1, kv3_pc_v1 reach, col_h9_r2 e2e, col_h10_r1); header says "every image is looked at", 15 rows say "not viewed" | EXTRACTED REREVIEW.md | rows per host must match the live build list per host | PD-AUDIT |
| B10 | HEAD-FIX / leaf "family example routed" | hd_tile_b dropped the shift (W pin faces back at 4.3 um), hd_mesh_b channel 11.8 um under the 15 um floor, "register density NOT yet measured"; leaf t40 sid5S is base geometry | SAYS HEAD-FIX 09:01-09:34, PD-AUDIT2 09:13, S81-BLOCKS 09:32 | PD-LINT on each 6_final before any sibling copies it | HEAD-FIX, S81-BLOCKS, PD-LINT |
| B11 | KV hg form "8x2 stays" | chosen on a layout that has a floorplan only; probes: 8x2 1,175-3,481 overflow (unfinished), 4x4 + 345.6 um y: 0 | SAYS KV-AREA 08:57, 09:19 | one legal global route of the v2 hg before any sibling kit | KV-AREA |
| B12 | KV PV side-by-side "overflow 0" | standalone global route on a failed-placement database (6,845 fixed flops not legal), die bays removed; missing-stage legs 1,639 -> 16,521 | SAYS KV-AREA / KV-PV | legal placement with bays, then route | KV-PV |
| B13 | S81 die "within 34 x 28" | static; W7/W8 withdrawn 07:21 as not realizable on an abutted die; option A 33.88 x 27.72 (margin 0.12 / 0.28 mm), rigid form 33.96 x 28.41 over the limit | SAYS DIE-S81-KV | G0 + strict bind of the elastic plan (first G0 about 14:00, bind about 22:00 SAYS) | DIE-S81-KV |
| B14 | HEAD reset "0 legs over 405 um" | still nothing measured (no collector tree declared); R24 A15 open | SAYS DIE-ASSEMBLY | measure reset nets on the die database | DIE-ASSEMBLY |
| B15 | NOPROG "cpu idle (hung)" | cannot tell a controller-paused or lane-stopped job from a hung one, and a separate watchdog stops NO-PROGRESS jobs; it stopped the column proof arms at 09:13 | SAYS NOPROG, COL-FP 09:29 | join the list with paused containers before any stop | FLEET-TRIAGE |
| B16 | "HEAD remaining 0" | hd_lep0N is counted stage 1 on the old 14-layer record (router DRC 2) while the real block is unrouted in CTS; REPLICATION has no HEAD rows | EXTRACTED tally | show old-stack units as remaining in REPLICATION | TABLE-AUTO |
| B17 | OLD-STACK 13 | no tally column marks it; the net figure rests on a list outside the table | EXTRACTED tally header | add the column | TABLE-AUTO |
| B18 | BLOCKERS.tsv | generated 08:21, service failed 09:20; probes 6 hosts, not epyc14 or intel3 (about 70 running jobs); hand rows stale | EXTRACTED UNIT-FAIL, journal | add hosts; fail loudly in the table header | FLEET-OPS-R |
| B19 | KV-PC pin-access "5 of 6 false" | judged on boxes only, fixed abstract in no build; three counted PC records carry router DRC 6-7 | SAYS KV-PC 07:08; EXTRACTED tally | full DRC on one counted PC record with the fixed abstract | KV-PC |
| B20 | TOKEN frame check 72/72 PASS | checker patched privately; figures now derive from the declared rows and "no longer test the declared depth independently" | SAYS TOKEN 07:12 | keep one independent depth test; merge or withdraw | TOKEN |

## 2. R24 items (R24 section 10 numbering): state at 10:00
| # | item | state |
|---|---|---|
| 1 | open-clock column counted | DONE (all columns out of stage 1) |
| 2 | kit-local sign-off copies without the landing check | NOT DONE in kits: 88 of 99 live column kits have none (EXTRACTED: intel2 12 of 12, intel3 11 of 13, epyc7 6 of 6, epyc8 10 of 18, epyc9 14 of 14, epyc10 12 of 12, epyc13 2 of 2, epyc14 21 of 22). Mitigated at ingest (SAYS STACK-TOOLS: records without the check refused) |
| 3 | landing check heuristic; 94 suspect masters | PARTLY (B8) |
| 4 | cfg7 guard drops failed checks | DONE (guard now prints "unverified 34") |
| 5 | column repair unproven | WORSE: proof arms stopped by the watchdog 09:13, no result, COL-CREDIT has posted only watch lines since 05:56 |
| 6 | sign-off passes on open-clock columns | paused, not resolved |
| 7 | m9_reservation_check blocks 13-layer M9 export | "judged by content" on main 88ed8999cea (SAYS); no export landed yet: coll_s is the first test |
| 8 | M11 build live | DONE: 0 containers above M9 (EXTRACTED: M8 156, M9 111, M5 2, 83 tool containers); exception list empty and consistent |
| 9 | builds on 14-layer files at M9 | NOT DONE: 27 again (EXTRACTED), 7 of them started in the last 25 minutes by KV-DISPATCH (kv3_hgi_v5 two probes, hub_Wi reseat, hub_Ei, hub_Wo, io_cor); one metal proof (kv3_hgi_v2__cl2862d491, 0 wire on M10+) |
| 10 | 19 merged-DRC rows under re-check | marked in the summary now; 0 verdicts after 5 h (MDRC-CORES last post 08:20) |
| 11 | pin-trim re-sign DRC | DONE, opened B5 |
| 12 | stage-2 watch cannot tell stop from failure | NOT DONE: 17 "ended-no-json" lines were the 20 units FLEET stopped |
| 13 | QC clock bays at 600 um untimed | NOT DONE: kit6 cancelled 07:53, 119 pin maps building, no QC tree |
| 14 | no die passes power proof / real-block gate | NOT DONE on any die |
| 15 | HEAD reset legs unmeasured | NOT DONE (B14) |
| 16 | hd_lep0N priority | DONE in effect (memory reserved on epyc13 07:59); FLEET-TRIAGE never answered in its post (5 requests) |
| 17 | lane stamps fast | NOT DONE: DIE-ASSEMBLY "10:05" in a file of 09:47; KV-AREA "10:21"; S81-SVC 11 entries without a time |
| 18 | PD-LINT false positives, coverage | coverage unchanged (KV 78 of 177); lane reversed itself on the pin-face fix |
| 19 | S81 size static | WORSE (B13) |
| 20 | no stage-1 time series / per-record diff | NOT DONE: I had to diff two tally files to find the unit that left at 09:58 |
| 21 | hourly count missed | DONE (rows for 07:05-09:05); HOURLY-WRITEUP has no 09:09 entry |
| 22 | 5 NOT-EQUIVALENT counted | relabelled, not resolved (B2) |
| 23 | KV no bound plan | NOT DONE: kits come from five plans (gP1c, gj8e, js10e, REFLOOR, E6 + hand leaves); gate C4 NOT-READY after 5,385 s on an argument error; reset control failing 33 of 53 (was 48), target <= 10 |
| 24 | KV rate loss not totalled | NOT DONE; more stages added (hg qi 6 / so 5 / ri 3 / xa 8, PV join D=3, hub_C +6, i_slg 3 -> 8) |
| 25 | two pause mechanisms, paused memory | PARTLY: 1,969 -> about 1,500 GB; epyc7 / epyc9 full again; epyc10 WORSE; "paused by others" still on 4 hosts; KV-PV arm A is stopped inside a running container (kv3_pv_v12e, 0.3 % CPU, 235 min; EXTRACTED) |
| 26 | intel3 idle, not under the controller | DONE (46 running, 0 paused). HOST-WATCH still logs intel3 HOST-DOWN (09:25, 09:31) |
| 27 | S81-WIDEN-BIND loops | WORSE: third kit generation (bind D / E1 / E2 / F / H), 22 kits restarting, 14 counted held |
| 28 | superseded leaf wave builds | PARTLY: t32, t33 still paused wave jobs; t25, t66, t38 wave jobs in detailed placement 4.5-7 h |
| 29 | no rebuilt example routed | PARTLY (section 0) |
| 30 | HEAD-FIX vs hd_lep0N | resolved by the epyc13 reservation; HEAD-FIX watcher exited 09:34 with 4 builds live |
| 31 | QC: many lanes, hooks by hand | NOT DONE; new duplicate: QC-SIGNFIX and QC-PLACE each bind a private plan for the same five cbn growth types |
| 32 | 24 QC types with likely clock-pin overlaps | no owner action found; DIE-QC 09:26: of 51 clock-tap types 17 differ from counted records, awaits a COORD ruling |
| 33 | kit generation tied to hosts / hub | WORSE: PROGRESS-WATCH no-advance S81 items 3 -> 24; KV 0 wave launches for 599 min; COL-FP lost bind outputs to a failed copy + sweep |
| 34 | stray files in the S81 source tree | DONE |
| 35 | Codex full-access session | NOT DONE: pid 4053287 still open on localhost (1 d 22 h, 19 min CPU); CODEX3-HICHAIN silent since 12-07 22:49 |
| 36 | routed databases without record, phantoms, dead units | WORSE: no-record S81 91 + QC 2 (was 25), phantom rows 7 (was 5), dead open units 122 (was 97) (EXTRACTED BLOCKERS 08:21); of 113 units FLEET handed to owners at 07:22, 91 have no disposition (KV-PV 30) |
| 37 | hung / duplicate containers | changed set, section 5 |
| 38 | export lag unmeasured | NOT DONE: 3 exports in 4.7 h |
| 39 | post volume; FIX-LEDGER stale | NOT DONE: ledger still 05:46; posts dir 1.5 GB |
| 40 | hub disk | hub scratch 907 -> 857 GB in 3 h (17 GB per hour; 150 GB floor in about 40 h, ESTIMATE); hub root 81 GB free |
| 41 | holders as leases | WORSE: 20 new ft-requeue-s2 holder units + .no_stage2 files; DSDV, S81-SVC, KV-PV holders |
| 42 | private fixes | more: KV hub row fix d27ebcb5abd2, hgiland c61260803036, TOKEN checker, WIDEN-BIND tool copies, four die_bays workarounds in kits |
| 43 | R23 leftovers | NOT STARTED (fail-open promotion, watchdog tools, piped --apply); epyc8 explorer-count-watch failed again 09:25 |
| 44 | svc not converging | no svc arm past CTS on the new form; six epyc7 svc builds killed by earlyoom 07:50-08:29 and resumed; old wave svc_hi rs__t1 / t6 in global route 14 h |
| 45 | SIGN-KV silent, hub_Ei | one post 08:13; hub_Ei still "cts" in the tally; sys_c not closed and not relaunched |

## 3. Count integrity
- Stage 1 (EXTRACTED tally 09:58): 490 = S81 161 + HEAD 32 + QC 188 + KV 109. Evidence-bound 420, signed-flag-only 70 (59 database-checked, 11 not). Net 466 = 490 - 13 old-stack - 11.
- Every summary figure of 09:39 reproduces from the tally columns (491 / 421 / 70 / 59 / 11 / 93 / 324 / 142 / 18 / 19) except old-stack 13 (B17).
- Derivation 496 (06:53) -> 490: S81 -1 (open-clock column), HEAD +1, QC -2, KV -3 (kv3_hroot, kv3_pc r882954158, kv3_pc_v1 cl23f6a148). No file states the reason per unit; kv3_pc r882954158 was exported 06:08, counted 07:0x and is now "place" (reason not found).
- Marks inside the 490: layout to be replaced 92; equivalence pending 324 (and B2); slot fit 142 (27 "not checked"); die keepout 21 at 09:58 (18 at 09:39; S81 20, HEAD 1 hd_host_e which is signed); merged-DRC re-check 19 (all signed); router DRC > 0 on 16 counted units (kv3_hgi_v8 21, kv3_hg_v1p2 19, kv3_hgi_v5 18, two dsdv LP 16, kv3_hub_Eo 11, three KV PC 6-7).
- Signed off (section 0): 421 flag; 410 with a checked database; glue is signed, unverified, and its export is listed as wrong by RECORDS-HYGIENE.
- Counted cores with a known functional deviation: su_smc, su_smd_fold2, su_sml_fold2, su_smr, svc_merge_h4, svc_idx_hslice_fp (outputs 2 cycles late; measured on 2, inferred on 4; SAYS CORE-DEFINES); cfg7_seq (864 instances) and sx_hrow (B2); stale views gunit_l5 and hcpost_lane_pr (31 counted leaf records built with the stale view; SAYS DIE-S81-KV 09:19). Under owner rule 2 the 2-cycle delay is acceptable only once the parent bench passes with it: not run.
- Column record figures disagree across files: 0 (tally), 74 "record pending" (COL-CREDIT watch), 91 (DIE-S81-KV, BLOCKERS), 94 rows in CFG7-REBUILD.tsv (summary says 93), 73 (MISSING-STAGES).
- Any-plan 635; provisional tile-composed 12 (not counted, consistent).
- Proven for the Dec 31 statement "all four dies routed": 0 dies; no die has a power proof, a real-block PASS or a completed tile.

## 4. Wrong tracks and conflicts
1. Columns: 99 containers (28 % of the fleet) keep routing or sit paused while no column clock is proven and the proof is dead. 12 col_h9_r1 units run twice (epyc14 copy mostly paused, intel3 copy running; EXTRACTED). JUDGEMENT: restart the proof today as three parallel arms (clock-only ECO on a held database; route of a kit with the corrected view from global route; COL-FP flat example), and until one passes leave paused column siblings paused rather than feeding them threads. Owner COL-CREDIT; the 34 x 28 slot question rides on it.
2. KV plan ladder: C4 -> C4P -> C4b -> C4Pb -> C5 c7b / c8 / c9 / c10; H0ctl -> H1 -> H1 -> H2; each failed on setup (argument scope, wrong base, sandbox, import path, disk), not design; "with --cow the gate keeps no resumable fork" so each is a restart (rules 4, 14). C4Pb still runs a full bind with an invalid hub part. Owner KV-AREA.
3. KV PV arm B builds the old outline while KV-AREA builds side-by-side PV: its record is "layout to be replaced" at birth. Owner KV-PV.
4. HEAD die: three clock trees in 6 h; tiles of the superseded tree still route at CPU shares 17600 on epyc7 (all builds are at default; the 12-08 02:55 rule says same shares). The tile script routes signals on M2-M13 (EXTRACTED drt.tcl): the rule keeps M12-M13 for die power, clock and reset. At 6 tiles at a time and 2 finished in 30+ minutes, 370 tiles need about 30-45 h on one host (ESTIMATE). JUDGEMENT: stop spending on the old-tree cohort after a short violation census; spread the real tile route over intel3 / epyc8 / epyc13. Owner DIE-ASSEMBLY.
5. S81 leaf: three lanes run moved-macro rows with separate tool copies (S81-WIDEN-BIND, LEAF-REFUSED, S81-LEAF-ERR); t68 is "recorded routed" by LEAF-ERR and rebuilt as unrouted by WIDEN-BIND; t40 routed by S81-BLOCKS while WIDEN-BIND builds it; live duplicates t41 x3, t61 x3, t66, t25, t40, t39, t9, t5 (EXTRACTED). 11 leaf types wait for growth that is held with the owner. Owner S81-WIDEN-BIND as the one leaf integrator.
6. S81 svc_lo example (lo3_shelf 1632.96 x 3749.76) exists only in die option A whose growth is held. Owner S81-SVC with DIE-S81-KV (request of 07:45 unanswered).
7. S81 die: option A needs 226 of 403 types to change outline and 57 of 156 counted records rebuilt, for 0.12 mm of width margin. This is an owner decision (section 13).
8. QC: coll_core's counted database is 1,200.96 x 2,946.24 against a slot of 786.24 x 1,589.76 (2.83x); plan-outline tries overflow 2,410; the lane wants die growth if the new example exceeds 1,000. The QC candidate size 31.22 x 25.70 was declared INVALID 09:32 (10 port mismatches). Owner QC-SIGNFIX with DIE-QC.
9. FLEET stopped 20 stage-2 jobs (616 GB) at 08:11 with requeue holders that fire at >= 300 GB free: stop, not pause (owner 12-07: pause never kill; 12-08 02:55: same priority for stage 2). Only epyc8 and epyc13 are near 300 GB; none has resumed. Owner FLEET-TRIAGE.
10. Kit-inserted pin registers in six signed S81 cores: CORE-DEFINES asked S81-SVC to run the parent bench; no answer; nobody owns it. Owner S81-SVC (bench), AUTO-CLOSE2 (equivalence record).
11. FAIL-ROUTE turned TOKEN's PASS post into a failure class on the keyword CONTROL_FAIL and escalated it. Owner FLEET-OPS-R (retire or fix the watcher).
12. KV-DISPATCH regrt.sh relaunched the M11 build once (stopped by its own hook); the same lane started 7 new 14-layer M9 builds in the last 25 minutes. Owner KV-DISPATCH: move to the 13-layer files now that the export check is on main.

## 5. Stuck, duplicate, ownerless; capacity and agent usage
- Fleet (EXTRACTED 09:55): 352 containers; by family running / paused: column 59 / 40, leaf 42 / 12, svc 22 / 1, KV pc 19 / 3, sign-off checks 20 / 0, QC 12 / 4, dsdv 10 / 0, KV other 9, HEAD block 7, stage-2 ECO 6, HEAD die tiles 6, KV hg/hgi 6, serdes 4, KV pv 1 / 1, tool containers 47 / 7. Stage mix: detail route 83 running / 26 paused, global route 22 / 7, CTS 24 / 2, placement 36 / 12.
- Load vs cap: epyc8 211, epyc13 208, epyc7 170, epyc14 173, epyc9 167 on 96 threads; intel3 177 on 112; hub 104 on 112; epyc10 66. The cap (declared job threads <= 2x) is met everywhere; on epyc8 and epyc13 load exceeds declared threads, so some steps use more than they declare (owner 12-07 01:3x: count what a step actually uses).
- Memory: available epyc10 46 GB (swap 7 of 7), epyc7 104 (swap full), hub 209, epyc9 245, epyc14 250 (swap full), intel3 272, epyc8 304, epyc13 304. No kernel OOM line readable. Memory kills by earlyoom SAYS: six svc builds on epyc7; five KV-AREA study runs; QC yosys / placement jobs (glue, native59, sle_stm_v2, slw_hc3, sle_su_c); gunit check rc 137; hub_Ei check_drc rc 137 twice; SIGTERM on kv3_hgi_v6 twice and hub_Wi, sender unknown.
- epyc10: 11 of its 13 paused containers are column builds 5-15 h old (EXTRACTED). The FAIRSHARE-MEM line of 08:23 needs 150 GB available and paused <= 260 GB; paused is 416 GB; nothing releases it. 116 capped threads idle. JUDGEMENT: move the paused columns' memory off epyc10 (checkpoint-free option: let 2-3 of them run to the end first) or accept that the host is a parking lot until the column decision.
- Suspected hung (EXTRACTED, running, log age and CPU): col_h10_r1 pv0713a75a on the hub, detail route, 0.0 % CPU, 85 min; kv3_pv_v12e (lane-stopped, see R24 25); leaf t38 (epyc13), t25 and t66 (epyc8): one thread at 100 % in detailed placement for 419 / 336 / 271 min with no log line; kv3_hub_C (hub) global placement 234 min, one thread; col_h9_r0_p5 pvc6e5797f (epyc10) and pvc93af856 (hub) idle in "generate_abstract" 100 min.
- Duplicates beyond section 4.5: dsdv_slice_c1x_C__t9 x3, kv3_pv_v12e x3, sle_ctl x2, svc_lo rs__t3 x2, svc_hi rs__t6 x2, serdes__t14 x2 (still), kv3_hub_Wi / Wo x2, kv3_hgi_v5 x2 (two probes), hd_ctl x2, sx_hrow x2 (EXTRACTED). Some are deliberate arms; none is listed anywhere as such.
- Ownerless or unanswered: the 21 keepout-violated counted units (20 "not classified"; nobody fixes); SU/merge bench; DIE-QC's view-vs-record ruling; KV-HG-STAGES asks the "KV" owner (a dead lane) for a go on the HXK re-harden; PLATEAU-ACT hand-offs to KV-PC 09:02 and 09:16; restarts of stopped stage-2 runs of cl94a12200_h and cbf_q01_s2 by an unknown relauncher; 91 of 113 unattended units without disposition; QC-STAGE (sta build ended FAIL 09:38, no follow-up; hc1 on intel3 without status 2.5 h); FLEET-TRIAGE's own post silent since 12-07 03:25.
- Dead lanes still receiving mail or posting noise: SVC2 (12-06), DIE-S1-OTHERS post (12-07 01:07, yet its directory runs the HEAD tiles), FLEET-UTIL, both MILESTONES files (12-05 / 12-06), kw43-wave-1109n.md and token-ds-v6-retime-1126.md at 0 bytes, CBC-RULES hourly "none", PRECHECK hourly scan nobody acts on.
- Agent usage: COL-CREDIT six 400-character watch lines and no prose in 4 h; S81-WIDEN-BIND 21 kit-watch lines since 07:00; KV-AREA 20+ watch lines including Python tracebacks from a broken watcher and each event posted 2-4 times; NOPROG 40-70 lines an hour; PARK-STALE repeats the same 94; rework is the larger cost (three HEAD trees, five WIDEN-BIND binds, ten KV gate attempts, seven cbx bind tries, FREE3 G0 runs 1-6 on a non-multiple of the track pitch).
- Codex: no Codex build lane is active (last CODEX3-HICHAIN entry 12-07 22:49; its t11 has 2 shorts and is held by S81-DISPATCH). The takeover session is still open.

## 6. Rates and 24 h projection
- Need to Dec 31 (23 days, ESTIMATE): block stage 1 = 388 open + 13 old-stack = 401 records = 17.4 per day (S81 313, KV 68 + 12, QC 7, HEAD 1), plus one full die route per die. HEAD + QC signed off = 18 blocks (HEAD 1, QC 17) = 0.8 per day, plus the 19 re-checks holding and both dies assembled.
- Achieved: signed off +6 in 24 h, 0 in 8 h. Stage 1 net of re-classification: about +3 in 5 h (leaf t1, serdes t12, HEAD +1), against -6 since 06:53.
- Stage 1 at 10:00 12-09 (ESTIMATE): 492-508, central 498. Basis for: records pending for leaf t68, t3, t40 sid5S, serdes t16 and t15 (held by a kit staging bug since 06:23), QC cl19 (router DRC 18), hub_Ei, 19 KV PC routes running, about 4 leaf routes. Against: the KV PC false clock-pin class can take the three other counted PC records; 21 keepout marks are "mark only" today; memory kills. Columns stay 0 unless a proof passes; with a proven repair replayed, +50 to +90.
- Signed off at 10:00 12-09 (ESTIMATE): 421 -> 422-427, central 424 (cbx89, sle_fe_v2, cbf_q01, coll_ftc ba38, the two HEAD-FIX blocks are re-signs, not additions). Downside: 19 re-check rows, slw_fw_v1, the 11 unverified.
- Dec 31 outlook (JUDGEMENT): HEAD + QC block sign-off is reachable (18 units, 8 need rebuilds); HEAD + QC die sign-off is not yet on a dated path (no tree for QC, third tree for HEAD, no power proof). "All four dies routed" is not reachable at the present rate: the pipeline outside the columns produces 3-10 records a day against 17 needed, and S81 columns (216) and KV pv / hg / pc (62) have no proven recipe.

## 7. What would move the counts (JUDGEMENT, in order)
1. A column clock proof today, three arms in parallel; then replay to the 88 open databases (largest single gain: up to +88, and it frees about 100 containers' worth of doubt).
2. KV: push the hub row fix, add the per-row effect check, bind one plan; decide hg on a legal global route, not a floorplan.
3. HEAD: keep hd_lep0N's reservation through route; one tree; real tile route across three hosts.
4. Write the pending records (5 S81, hub_Ei, 2 HEAD-FIX, coll_s export) and fix the serdes kit staging bug: +6 to +8 within hours.
5. QC: verdicts for the 19 re-checks; one plan for the cbn growth; resolve B5 before more re-signs.
6. Free epyc10; resume the 20 stopped stage-2 jobs on hosts with room (intel3, epyc8, epyc13).
7. svc and dsdv slice C: first M9 global route result each; they are 40 units with nothing past CTS on the new form.
8. Give the 21 keepout units and the six SU/merge cores an acting owner before they turn into count holds.

## 8. Die size and replication outlook
- S81: plan of record 33.00 x 25.98 mm. Candidate 33.88 x 27.72 (static; margin 0.12 mm width, 0.28 mm height to 34 x 28); rigid form 33.96 x 28.41 exceeds the limit; growth "held with the owner". Risk HIGH: any further width need (svc_lo, dsdv, 11 leaf types wanting growth) goes past 34 mm. Replication: leaf 27 of 75, svc 0 of 24, dsdv 25 of 41, serdes 5 of 11, columns 0 of 216, other 74 of 76, slice-other 16 of 17.
- KV: 19.08 x 27.04 mm (ESTIMATE, x growth only, not bound; margin 6.9 / 6.0 mm to 26 x 33). If hg takes +345.6 um per row: 32.57 mm tall, 0.43 mm left. Risk MEDIUM in height, and the form decision ignores the one measured 0-overflow arm. Replication: pv 1 of 32, pc 3 of 24 (after today's drops), hg / hgi 12 of 23 (all old-stack; 1 of 12 rerouted at M9), hub / sys 30 of 34. Worst die.
- QC: no valid size figure now (31.22 x 25.70 candidate invalid); coll_core and the five cbn types want growth. Risk MEDIUM. 188 of 195; 45 counted layouts marked for replacement; first rebuilt example (coll_s) routed.
- HEAD: 17.7 x 17.7 mm, changes with hd_lep0N 1071.36 x 1667.52 (EXTRACTED config). 31 of 32 clean.

## 9. Disk, memory, safety, rule compliance
- Disk (EXTRACTED 09:55): hub root 81 GB free (82 %), hub scratch 857 GB (17 GB per hour); scratch elsewhere 2.1-5.4 TB free. Root disks fine.
- Safety: no pattern stop seen. The NOPROG watchdog stopping "hung" jobs it cannot tell from paused ones (B15) is the nearest thing to the 12-07 17:01 incident. Unknown SIGTERM senders (KV). Codex full-access session open.
- M10-M11: no build above M9 anywhere; exception list empty; 27 builds on 14-layer files (R24 9). Die tiles route signals up to M13 (4.4).
- Rule 6 (no leases): 20 ft-requeue holders, .no_stage2 marks, lane holders, a hand-edited FAIRSHARE-MEM lock that only deletion releases.
- Rule 4 (radical): ladders in 4.2, 4.4, S81-SVC off-row fixes x3, WIDEN-BIND binds, HEAD-FIX +8.64 um shifts then removal; S81 size limit forces sub-0.3 mm margins.
- Rule 14 (resume): KV gates restart from apply; WIDEN-BIND kits; DSDV t9 arms from placement; stage-2 stop-and-requeue.
- Rule 10 (no unattended jobs): 122 dead open units, 7 phantom rows, QC-STAGE, HEAD-FIX watcher exited, column proof.
- Rule 11 (one owner): leaf (3 lanes), QC cbn growth (2 plans), column record numbers (5 figures).
- Stage order: FLEET stopped stage 2 for memory on S81 / KV only, consistent with the 05:25 scope; HEAD / QC stage 2 untouched.
- Equal CPU shares: all builds default; 13 containers at 17600 (HEAD tiles 6, render / tool 7) and 1 at 2.

## 10. Problems (all) and owners, most blocking first
| # | problem | severity | owner (existing lane) |
|---|---|---|---|
| 1 | Column clock: 0 proven, proof dead since 09:01, 88 open databases, 99 containers building on (4.1) | HIGH (schedule, capacity) | COL-CREDIT |
| 2 | KV hub row silent no-op; fix private; other rows unaudited; C4Pb running invalid (B1) | HIGH | KV-AREA |
| 3 | KV no bound plan; gate ladder of 10 attempts; kits from five plans (R24 23, 4.2) | HIGH | KV-AREA |
| 4 | No routed rebuilt example for svc, dsdv C, columns, KV pv, KV hg | HIGH (schedule) | S81-SVC, S81-DSDV, COL-FP, KV-PV, KV-AREA |
| 5 | HEAD die: third tree, tiles on the superseded tree, no power proof, reset unmeasured (4.4, B14) | HIGH (Dec 31) | DIE-ASSEMBLY |
| 6 | hd_lep0N: in CTS only; fixes reverted (ring spread), 4 partial blockages, 931 missing-stage ends on the old data, no ETA | HIGH (Dec 31) | HEAD-BLOCK |
| 7 | QC die: no clock tree, no valid size, power proof FAIL, 17 view-vs-record differences awaiting a ruling | HIGH (Dec 31) | DIE-QC |
| 8 | Signed 421 includes 11 unchecked units, 19 under re-check, slw_fw_v1 with an open defect (B3) | HIGH (count) | SIGN-QC-HEAD, RECORDS-HYGIENE |
| 9 | 19 merged-DRC re-checks: 0 verdicts in 5 h | HIGH (count) | MDRC-CORES |
| 10 | Fresh DRC shows hundreds of markers on records carried as DRC 0 (B5) | HIGH (count) | SIGN-QC-HEAD, MDRC-CORES |
| 11 | "NOT-EQUIVALENT 0" by relabel; cfg7_seq and sx_hrow known non-equivalent (B2) | HIGH (count) | TABLE-AUTO, AUTO-CLOSE2 |
| 12 | Six signed S81 SU/merge cores with kit-inserted pin registers; parent bench not run; no owner acting | HIGH (count) | S81-SVC, AUTO-CLOSE2 |
| 13 | 21 counted units violate die keepouts; 20 unclassified; nobody fixes; check can pass empty (B7) | HIGH (count, die) | STACK-TOOLS (classify), S81-WIDEN-BIND, S81-SERDES, HEAD-FIX (fix) |
| 14 | epyc10 frozen; epyc14 locked 09:53; lock never self-releases | HIGH (throughput) | FLEET-TRIAGE |
| 15 | 20 stage-2 jobs stopped, not paused; requeue threshold unreachable on 3 of 5 hosts (4.9) | MEDIUM-HIGH | FLEET-TRIAGE |
| 16 | S81 die size: static, 0.12 mm margin, 57 counted rebuilds, growth held (B13, 4.7) | HIGH (die size) | DIE-S81-KV |
| 17 | S81 leaf: three lanes, duplicate builds, third WIDEN-BIND kit generation, 11 types waiting for growth (4.5) | HIGH | S81-WIDEN-BIND |
| 18 | Kit generation not advancing: 24 S81 items, KV 0 launches in 599 min (R24 33) | HIGH (throughput) | FLEET-TRIAGE |
| 19 | 93 routed databases without record, 122 dead units, 7 phantoms; 91 of 113 hand-offs unanswered (R24 36) | HIGH (count) | COL-CREDIT, KV-PV, S81-WIDEN-BIND, KV-DISPATCH, S81-SERDES |
| 20 | serdes t16 / t15 routed 06:23, no record (kit staging bug); S81-SERDES silent since 07:22 | MEDIUM | S81-SERDES |
| 21 | 88 of 99 live column kits sign off with a copy lacking the landing check (R24 2) | MEDIUM | STACK-TOOLS, COL-CREDIT |
| 22 | 27 builds on 14-layer files, 7 newly started (R24 9, 4.12) | MEDIUM | KV-DISPATCH, COL-CREDIT |
| 23 | KV hg form chosen without a route; PV overflow 0 on an illegal placement (B11, B12); PV arm B on the old outline (4.3) | MEDIUM-HIGH | KV-AREA, KV-PV |
| 24 | 12 KV old-stack units: 1 rerouted, 4 held at global route for a gate "hours away" | MEDIUM | KV-DISPATCH |
| 25 | KV PC: counted records dropping (r882954158, cl23f6a148), three more with DRC 6-7, abstract fix in no build; lane silent since 07:42 (B19) | MEDIUM-HIGH (count) | KV-PC |
| 26 | KV reset contract 33 of 53 failing; 3 record-unchanged types change reset tree; parent-pin fix not written | MEDIUM | KV-AREA |
| 27 | KV rate / cycle ledger absent; compiler obligations not done (R24 24) | LOW-MEDIUM | KV-HG-STAGES (asks a dead "KV" lane; route to KV-AREA) |
| 28 | SIGN-KV: sys_c not closed and not relaunched; hub_Ei record with a carried router count | MEDIUM | SIGN-KV |
| 29 | QC: two private plans for the cbn growth; coll_core 2.83x its slot; coll_ftc signed on an old-plan database (4.8) | MEDIUM-HIGH | QC-SIGNFIX (plan to DIE-QC) |
| 30 | QC open units: sle_su_c audit FAIL (15 relay rectangles under macros), cl92 duplicated across ATTEND / QC-PLACE, sle_ctl two arms; table owners stale | MEDIUM | QC-PLACE, ATTEND |
| 31 | QC-STAGE unattended (sta build FAIL 09:38) | MEDIUM | QC-STAGE |
| 32 | HEAD-FIX examples regress the audited defect; watcher exited (B10) | MEDIUM | HEAD-FIX |
| 33 | Layout reviewer: intel3 builds not rendered, "closed" claimed; 15 rows not viewed (B9) | MEDIUM | PD-AUDIT |
| 34 | m9 reservation check passes on text (B6); 13-layer export unproven end to end (R24 7) | MEDIUM | STACK-TOOLS |
| 35 | Landing check reclassification of the 94 masters undocumented (B8) | MEDIUM | STACK-TOOLS, MDRC-CORES |
| 36 | Tally: no time series or per-record diff; old-stack not a column; HEAD remaining 0; column figures disagree (B16, B17, R24 20) | MEDIUM (count) | TABLE-AUTO |
| 37 | Watchdog stops jobs it cannot tell from paused ones (B15) | MEDIUM (safety) | FLEET-TRIAGE |
| 38 | Suspected hung jobs and unlisted duplicates (section 5) | MEDIUM | S81-WIDEN-BIND, COL-CREDIT, KV-DISPATCH, S81-DSDV, S81-SVC |
| 39 | Die tiles route signals to M13; 13 containers at raised CPU shares | LOW-MEDIUM (rule) | DIE-ASSEMBLY, FLEET-TRIAGE |
| 40 | Load above declared threads on epyc8 / epyc13 (cap counts declared, owner wants actual) | LOW-MEDIUM | FLEET-TRIAGE |
| 41 | Memory kills across lanes; unknown SIGTERM senders | MEDIUM | FLEET-TRIAGE |
| 42 | BLOCKERS service failed, two hosts missing; HOST-WATCH false HOST-DOWN for intel3; explorer-count-watch failed again (B18) | MEDIUM | FLEET-OPS-R |
| 43 | FIX-LEDGER stale since 05:46 (section 12) | LOW-MEDIUM | FIX-LEDGER |
| 44 | Private fixes not on main (R24 42 list + KV row fixes, TOKEN checker, die_bays workarounds) | MEDIUM | KV-AREA, TOKEN, S81-WIDEN-BIND, DIE-QC, HEAD-BLOCK |
| 45 | Holders / locks as leases (rule 6) | LOW-MEDIUM | FLEET-TRIAGE, FLEET-OPS-R |
| 46 | Lane clocks fast, entries without time (R24 17) | LOW | DIE-ASSEMBLY, KV-AREA, S81-SVC |
| 47 | Watcher noise and dead posts; FAIL-ROUTE false escalation; PD-LINT coverage KV 78 of 177 | LOW | FLEET-OPS-R, PD-LINT |
| 48 | Codex full-access takeover session still open | MEDIUM | COORD |
| 49 | Hub scratch -17 GB per hour | LOW-MEDIUM | FLEET-OPS-R |
| 50 | R23 leftovers never started (fail-open promotion, watchdog tools, piped --apply) | LOW-MEDIUM | FLEET-OPS-R, FLEET-TRIAGE |
| 51 | TOKEN checker no longer independent (B20) | LOW-MEDIUM | TOKEN |

## 11. Problems with no mover now
Column proof (1); SU/merge bench (12); fixing the 21 keepout units (13); epyc10 lock (14); the 19 re-check verdicts (9); DIE-QC's ruling request and KV-HG-STAGES's go request (both addressed to COORD or a dead lane); audit of the other KV rows (2); the 91 undisposed unattended units (19); S81-SERDES records (20); QC-STAGE (31); R23 leftovers (50).

## 12. FIX-LEDGER state now
- File unchanged since 05:46 (EXTRACTED mtime): 262 rows = BUILDING 88, NOT STARTED 61, PLAN-ONLY 59, WITHDRAWN / ADVISORY 25, NO OWNER 20, FIXED-PROVEN 9. By die: QC 68, S81 64, KV 49, ALL 45, HEAD 22, multi-die 14. NO OWNER rows: F16b, F17, C14, C27, HEAD-8 / 9 / 11 / 13 / 14 / 15 / 16 / 18 / 19, KV-34, KV-35, QC-36, QC-37, QC-53, PA-NI, LINT-QC-QC-cores (most were taken by lanes after 05:46 and the ledger does not show it).
- F35a "gap-audit service failed" is FIXED-PROVEN in the ledger; the service is failed now.
- Not in the ledger at all: the KV row no-op, SU/merge pin registers, the keepout class, the KV PC false clock-pin class, B5, the stage-2 stop.
- Layout items proven on a routed database since R24: 1 (QC coll_s: legs over 405 um 980 -> 0 class, bays PASS; 4 router violations). KV qkd_ectlk_q1 routed on the widened outline (layers not stated).

## 13. Decisions only the owner can make
1. S81 growth: 33.88 x 27.72 mm with 226 outlines changed and 57 counted records rebuilt, against keeping 33.00 x 25.98 and fixing inside slots; the lanes are waiting on this.
2. Columns: if no clock proof passes today, rebuild all columns from the corrected view (days of fleet time) or keep routing the old kits.
3. KV hg form: measured 4x4 with height growth (0.43 mm left in the reticle) against 8x2 unproven.
4. The Codex full-access session: keep or close.

## 14. Not checked
Whether running column kits already carry the corrected clock view (my LEF probe was inconclusive); earlyoom journals (needs sudo); AGIdock; HBM; the deck contents behind B5; who relabelled the 5 equivalence rows; whether the 12 duplicated col_h9_r1 routes are a migration; per-layer wire of qkd_ectlk_q1; contents of COORD-REVIEW-QUEUE; S81 / KV die power proofs (no post found).

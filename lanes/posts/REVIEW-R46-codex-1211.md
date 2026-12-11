# R46 independent closure review — Dec 11, 2026, 09:55 PST

**Dec 31 is at risk on full-die integration and sign-off.** The published tally credits **708 of 878 current-plan units at stage 1 and 401 signed**. The fresh-DRC alternative is **395 signed**, including **28 HEAD and 161 QC**. The bundle shows no qualifying full-die detailed-route export on any of the four dies and no qualifying full-die sign-off on HEAD or QC. S81 has the largest unit backlog. KV’s recent route-credit rate falls short of its remaining need. HEAD and QC show no net signed growth in the latest nine hours of the series. **EXTRACTED** from `PUBLISHED-COUNT.txt:2–15`, `STAGE1-SUMMARY.txt`, `STAGE1-SERIES.tsv:196–224`, and the die posts cited below.

**Review basis.** EXTRACTED means a value or event recorded in `hub`, or arithmetic from those values. A lane’s measurement remains a reported measurement when its ODB, logfile, or JSON is absent from the bundle. ESTIMATE covers projections and interpretations. Post citations refer to `hub/lanes/posts/`; other filenames refer to `hub/lanes/` unless indicated. I included the S81 rescan stamped approximately 10:00 because it is in the bundle, and used the independent 09:45 tally for the count cutoff. Several new claims in the brief lack their underlying posts in `hub`, including the newest standalone COORD posts, the epyc8 disk incident, final grown-arm bind logs, and the hourly launch receipts. They are identified below as unverified brief claims. The bundle also lacks the named R42 TSV and standalone R45 Codex review. I used the 72 rows in `R42-TRIAGE.md` and the Codex source mappings in the 93-row R45 reconciliation. No files were modified.

## Problems and actions

### Count and evidence integrity

1. **R46-01 · HEAD/QC · Counted sign-offs fail fresh DRC.** **EXTRACTED:** the four original kitless QC failures are `slw_su_l1__clcc9d0155` **8**, `sle_su_l1__cl5ea486db` **9**, `sle_su_l1__clc6d66f5b` **32**, and `slw_su_l0__cl1e5219ea` **8**. `slw_su_l1__cla2a78701` adds **11** and HEAD `hd_serdes` adds **4**. A further QC repair target, `sle_su_l0__cl7a55c676`, has **15** and is absent from the published six-unit withholding list. Its presence in the repair queue alone does not establish that the 09:45 signed tally credits it. The deadline requires DRC 0. **Owner:** COORD for count policy, RECORDS-HYGIENE for the live tally. Publish the exact-ODB six-row join and the disposition of the seventh repair target, and use the strict basis for deadline tracking. `PUBLISHED-COUNT.txt:7–10`; `QC-KITLESS-DRC.md:4–13`; `SIGN-HQ.md:201,212`; `HEAD-FIX.md:135`.
2. **R46-02 · QC · An applied ECO is being treated as near closure before requalification.** **EXTRACTED:** `clcc9d0155` has an edited ODB `5d923301…` with ECO real count 0. Its independent DRC and re-sign jobs were launched as `oth-ubuntu-798465-1797007081` and `oth-ubuntu-809309-1797007096`. Five further arms list IDs and ETAs, all on the stalled epyc13 create path. The **32**-real row exposes only **20** markers in `real_first`, so its initial rip list may omit targets. **ESTIMATE:** the posted ETAs are stale under the host incident. **Owner:** QC-KITLESS-DRC. Verify process and artifacts per ID, obtain the uncapped marker list, and swap each row only after the same edited SHA passes TT, internal hold, fresh DRC, and export. `QC-KITLESS-DRC.md:2–14`; `AUTO-CLOSE2.md:3–5`.
3. **R46-03 · All · Two signed headlines have different populations.** **EXTRACTED:** `495 current` is `401 + 94 parked HBM`. `639 any-plan − 495 current = 144` historical or otherwise out-of-current-plan credits on the hourly basis. The hourly decomposition is S81 `71+46`, HEAD `5+24`, QC `67+99`, KV `83+6`, HBM `90+4`. The hourly VIS and PROBE figures are a separate view, and the posts still lead with 639/495 after the request to change them. Using them in the deadline chart would inflate progress. **New lane:** separate the hourly headline change from the live tally writer, using HOURLY-WRITEUP and OPS-WRITEUP as inputs. Generate both displays from one dated snapshot with explicit scope and freeze repeated output when nothing changes. `HOURLY-WRITEUP.md:407–414`; `OPS-WRITEUP.md:417–427`; `PUBLISHED-COUNT.txt:3–5`.
4. **R46-04 · All · Net signed growth obscures new closure throughput.** **EXTRACTED:** the signed split stays `117/29/166/89` from 00:42 to 09:45, about **9 h**, longer than the six-hour plateau in the brief. The overnight QC increase of **4** appears as current-plan intake with zero any-plan delta and zero same-window AUTOPILOT sign-offs. R45 records **0 new / 4 lifts** for Dec 11 at its cutoff. **Owner:** RECORDS-HYGIENE for the live series. Publish a per-die delta with distinct fresh route, fresh sign, lift, swap, loss and source-change events keyed by ODB SHA. `STAGE1-SERIES.tsv:194–224`; `HOURLY-WRITEUP.md:406–414`; `REVIEW-R45-1211.md`, host and signed-daily snapshot.
5. **R46-05 · All · Publication membership and recoverable layout are different tests.** **EXTRACTED:** `708 = 506 viewable + 202 awaiting pack`; explorer snapshot missing is displayed as zero. The summary lists **62 same-ODB donor aliases**, and the pack post identifies three KV rows with no source found in its search (`kv_cland_w65_ew_43b80`, `kv_cland_w83_ew_4b021`, `qkd_pv_fin_s8_pin`). The bundle lacks the exact selected-row join. These rows can cost assembly time even when the counter resolves their names. **Owner:** EXPLORER-PACKS for its active queue. Publish selected unit, evidence and sign-off IDs, ODB SHA, donor, readable source, pack and last check together. `PUBLISHED-COUNT.txt:3,12–15`; `STAGE1-SUMMARY.txt`, THREE NUMBERS and SAME-DATABASE ALIASES; `EXPLORER-PACKS.md:205–213`.
6. **R46-06 · All · The gap audit and the tally disagree on the work population.** **EXTRACTED:** `878 − 708 = 170` remaining, `106/0/3/61`. The 09:22 gap audit has **155** rows, `91/0/3/61`. The **15-row** difference is entirely S81. The retire brief separately reports **15** required DSDV rows. The identity of the two sets is unproved. A missing denominator makes recovery look faster than it is. **Owner:** S81-NO-RECORD for its live action table. Join both cuts by exact unit and carry a dated disposition for every absent row. `STAGE1-SUMMARY.txt`; `GAP-AUDIT/GAP-UNITS.tsv:1–2`, row count; `S81-NO-RECORD.md:1`; `R45-LANE-BRIEFS-1211.md`, B10.
7. **R46-07 · All · Stage-1 checks can pass with inadequate coverage.** **EXTRACTED:** **693/708** block-pin scans, **15** pending. This is pins-only coverage. Named-pin positive and negative controls exist for individual ODBs, and **20** real short holds and **105** CFG7-clock-open holds are maintained as database exclusions. A name match, a zero with absent expected pins, or an unpowered/unwired die cannot validate a physical route. **New lane:** independent verification using TOOL-CHECKS and RECORDS-HYGIENE inputs. Publish expected and inspected pins, wired/expected nets, all-layer shorts, PG and exact rejected SHA on each selected witness. `STAGE1-SUMMARY.txt`, BLOCK-PIN SHORT SCAN and HELD rows; `HEAD-FIX.md:134`; `BLOCKERS.tsv:9,13–18`.
8. **R46-08 · All · Marks do not have a complete job ledger.** **EXTRACTED:** **328** routed and **280** signed are unmarked. The summary records **153** layout replacements, **91** keepout violations, **18** slot mismatches, **15** absent bay readbacks, **12** old-stack routes, **4** unchecked slots, and **2** unverifiable signed hold gates. These classes overlap. `MARKS-JOBS.tsv` often gives only a lane or explicitly no job. Its “not-equivalent” row uses the same PENDING disposition as unproven equivalence, although the published count reports zero actual inequivalences. The owner exempts equivalence PENDING and permits counted layouts to stand pending replacement. **New lane:** independent mark reconciliation from RECORDS-HYGIENE’s live inputs. Attach a fix or disposition, exact SHA, ID and ETA to each row and distinguish true inequivalence from pending proof. `STAGE1-SUMMARY.txt`, mark rows; `MARKS-JOBS.tsv:1–20`; `OWNER-RULES-1206.md`, Dec 9 decisions.
9. **R46-09 · All · Number provenance is inconsistent outside the headline.** The headline has a label dictionary. Unlabelled or incompletely scoped examples are **417**/sampled hits in the earlier t15 narrative, the hourly **413/520** VIS figure and **12** probes, **2,194** QC tiles without an extra tile ID, and **14.88 µm** standing in for per-channel demand. **EXTRACTED** observations include the final **417**-hit exact-ODB scan and **2,193** materialized tile count. **ESTIMATE** applies to router or placement resource forecasts, lane ETAs, combiner memory projections, the court-growth forecast and dot-counted approximate test totals. The reported result from a proxy can be extracted while the physical conclusion remains estimated. **New lane:** independent evidence-label and timestamp check using RECORDS-HYGIENE conventions. Require stage, population, SHA, timestamp and provenance in decision-facing numbers. `PUBLISHED-COUNT.txt:12`; `HOURLY-WRITEUP.md:414`; `QC-CENSUS.md:3–10`; `KV-CHANNEL.md:16–18`; `S81-PAD-RESCAN.md`, final two entries; `STACK-TOOLS.md:175–184`.

### HEAD

10. **R46-10 · HEAD · The full-die detail attempt is on a provisional roster.** **EXTRACTED:** T3 prepared a DRT checkpoint with **52,696** globally routed nets. Two DRT attempts died in roughly two minutes with deprecated `-bottom_routing_layer` (`DRT-0509`) after admission had been reported as a launch. The corrected 07:10 attempt has no successful full-die export in the bundle. T4 roster `f0c313c526e1` includes an `hd_lep0N` stand-in; `HEAD-ROSTER.md` generalizes T4 provenance while PLACE-HEAD specifically identifies a T3 checkpoint. The **32/32** unit count does not retire either problem. **Owner:** PLACE-HEAD for the live run, DIE-ASSEMBLY for the roster. Tie every route to its actual checkpoint and roster hashes and publish the real-roster detailed route with connectivity, PG and sign-off. `PLACE-HEAD.md:70–72`; `DIE-ASSEMBLY.md:221–222`; `HEAD-ROSTER.md:1`.
11. **R46-11 · HEAD · `hd_ctl` arm A had a premature SIGNED verdict.** **EXTRACTED:** STACK-TOOLS records the withdrawal and distinguishes a pad-only improvement and bound DRC receipt from full setup closure. The brief reports a later HELD verdict with **8 fresh real markers**. The fresh classifier output and its ODB identity are absent here, so the eight markers remain a brief claim. Arm B has **5** real on `7cc76f13896f` and unresolved hold; evidence for arm C is incomplete. **Owner:** HEAD-FIX for its live repair, with AUTO-CLOSE2 supplying the exact closer artifacts. Issue one superseding verdict per arm from extracted TT/FF and fresh DRC on the actual selected SHA. `STACK-TOOLS.md:113,155`; `AUTO-CLOSE2-hdctl-state-1211.txt:1–4`; `AUTO-CLOSE.md:578`.
12. **R46-12 · HEAD · `hd_spn_end` has competing timing, spot and DRC candidates.** **EXTRACTED:** `22d9b123…` had **34** strict hits versus **20** on its original and **4** fresh real DRC. `6771b4afd026` reports TT **+102.53 ps**, hold **0**, and DRC 0 by receipt. The thaw arm reports TT **+102.43 ps**, hold **−93.04 ps** across **1,048** ends, with DRC unrun. The marker and spot results do not transfer across these hashes. **Owner:** HEAD-FIX for its live verdict and the clean selected route. Publish spot, pin and fresh DRC readback on `6771b4afd026` and reconcile against the thaw arm before roster use. `HEAD-FIX.md:134`; `AUTO-CLOSE.md:578`.
13. **R46-13 · HEAD · `hd_serdes` has a geometry repair and a separate DRC repair.** **EXTRACTED:** `7853e16df296` has **808** signal-wire hits, **360** strap-only, **153** clear across **1,321** spots; the legalizer reports zero unavailable vias. D9 permits the legalizer for provisional swap and keeps the signal-wire mark mandatory to fix. Fresh DRC finds **4** real, including one M6 macro-pin-view error which a signal-net rip cannot move. **Owner:** HEAD-FIX for the live DRC arm. Give the independent 808-spot work a separate lane with the HEAD-ROSTER list and exact SHA. Fix the macro-view marker, include electrical/readback checks on the chosen spot edits, and re-sign the merged result. `HEAD-ROSTER.md:1–2`; `HEAD-FIX.md:123–125,135`; `AUTO-CLOSE.md:578`.
14. **R46-14 · HEAD · `hd_mesh` and `hd_mesh_e` are distinct.** **EXTRACTED:** `hd_mesh_e` `19b42862ae4e` has **5** class-A and **0** real fresh markers. Its roster candidate has equal pins and a different netlist generation. `hd_mesh` closer runs on `ada281f28eab` failed with **15,929** hold ends still open, while a marker ECO is planned on `fc0e0d70a653`. The brief’s newer **12** real markers on `hd_mesh` lack the underlying final report in `hub`. **Owner:** HEAD-FIX. Publish both mesh SHAs and fresh verdicts, and repair the actual roster candidate using a correctly laid-out closer kit. `SIGN-HQ.md:198–199`; `HEAD-FIX.md:132–133`; `AUTO-CLOSE.md:577–578`.
15. **R46-15 · HEAD · `hd_lep0N_w` remains one measured hold end away on one arm.** **EXTRACTED:** `e9e0bb1d8cf1…` has TT **−38.37 ps**, hold **−5.70 ps** on **one** end. Other attempts are substantially worse and belong to other hashes. The northern `hd_lep0N` v8h was still routing, with **110** outstanding violations in the HEAD-LEP snapshot; v8g was paused and v10 lacks evidence in the bounded search. **Owner:** HEAD-LEP for v8h, HEAD-FIX for its live west candidate. Target the exact one-end west candidate, then run fresh DRC, pin and spot readback. Keep the two types’ timing and roster evidence keyed independently. `HEAD-LEP.md:4–13`; `AUTO-CLOSE.md:578`.
16. **R46-16 · HEAD · `hd_tile` dominates replication exposure.** **EXTRACTED:** the brief assigns **609/851** tiles to this type. HEAD-TILE-HOLD chose `d6badc81788f…`, TT **+8.10 ps**, hold **−178.59 ps** on **2,855** ends, router DRC 0 and **4** real physical DRC markers. A third base `21cf30a3…` and other arms coexist, while the roster uses `af7d64cb7bea`. **Owner:** HEAD-TILE-HOLD for its launched branch. Align the DRC, hold and spot repairs on one selected base, give independently sponsored arms a disposition, and require a signed exact-hash tile before wholesale substitution. `HEAD-TILE-HOLD.md:1`; `HEAD-FIX.md:127,134`; `R45-LANE-BRIEFS-1211.md`, B2.
17. **R46-17 · HEAD · Other roster spot fixes fall between owners.** **EXTRACTED:** **12** retained types have strict hits; examples include `hd_spn` **414/436**, `hd_host_w` **180/231**, `hd_host_e` **117/127** in the older census. HEAD-ROSTER subsequently flags a missing `hd_host_e` census and `hd_st_str` hits exceeding checked sites on its table basis. `hd_st_m` spot 76 is cleared on a re-sited list with its fresh classifier still pending in the cited screen. **New lane:** independent roster spot reconciliation, using HEAD-ROSTER as input. Resolve population/list differences and give each affected hash a repair or measured disposition. `HEAD-FIX.md:128,134`; `HEAD-ROSTER.md:2`.
18. **R46-18 · HEAD/QC · Parent-facing holds and missing PG results are unresolved integration work.** **EXTRACTED:** parent-start examples are about **−128/−52 ps** on HEAD and **−110.26/−80.74 ps** on QC. These belong to the parent; they can fail parent sign-off even when block internal hold passes. QC PG retry initially lost **27** results to bare `ot-run` not being on noninteractive SSH’s path; R45 records **95/128**, still partial. **New lane:** parent hold integration using SIGN-HQ and TOOL-CHECKS inputs. Validate the parent tool on real sender/receiver views, run the mechanical repair, and attach exact-PG results. `SIGN-HQ.md:83,198–200`; `R45-TRIAGE-1211.tsv`, T45-32 and T45-38.
19. **R46-19 · HEAD/fleet · ECO activity lacks a current batch manifest.** The brief reports HEAD-FIX ECOs on epyc9 and epyc13 and a local memory reading of roughly **60 GB**. **EXTRACTED** fleet availability at 09:51 was **126 GB** on epyc9 and **701 GB** on epyc13; the latter had an I/O incident. These are different times or measurements. The roster post names unassigned repairs and the live table shows a HEAD-FIX timestamp, while the actual newest HEAD-FIX batch post is absent. **Owner:** HEAD-FIX for its live jobs. Post PID/unit, base SHA, exact phase, charged memory and ETA; distinguish admission, container creation and work. `FAIRSHARE-STATUS.txt:5–7`; `LIVE-LANES.tsv:35`; `HEAD-ROSTER.md:2`; `AUTO-CLOSE.md:578`.

### QC

20. **R46-20 · QC · The SDC shortage depends on which storage was searched.** **EXTRACTED:** of **19** units without capsule or live kit, STACK-TOOLS saw **4** golden constraints and **15** with no SDC in its local metadata root. QC-MINKIT found exact `sle_stm_v3` `6_final.sdc` and **14** with no SDC on reachable hosts, with AGIdock inaccessible to that lane. QC-KEEPOUT subsequently reports all **19** exact-archive directories have `6_final.sdc`. That changes ECO feasibility. r84 enables the optional post-route donor; r85 records its provenance and forces NOT SIGNED by default. The QC-KEEPOUT wording “postroute-SDC, real golden SDC” still needs per-unit reconciliation. **Owner:** QC-KEEPOUT for its live batch. Publish path, SDC hash, ODB SHA and golden/post-route provenance per unit; regenerate a golden timing basis where needed. `QC-MINKIT.md`, SDC TABLE; `QC-KEEPOUT.md:26–30`; `STACK-TOOLS.md:179–183`.
21. **R46-21 · QC · A clean keepout recount still lacks the exact selected output proof.** **EXTRACTED:** example `slw_hc1__cl68f9248e__cle683a076` went **47 → 0** on a reported edited copy which was hard-linked but SHA-unverified in the post; the netlist check reports **2,159,193** instances and zero diffs. Fresh DRC and timing were still pending. Earlier an ECO ended with the same **1,737** reported markers as the seed. `sle_su_l1__clc6d66f5b` is in both keepout and DRC work. Independent ECO edits could invalidate each other’s clean results. **Owner:** QC-KEEPOUT and QC-KITLESS-DRC to nominate one live replacement writer for the shared unit. Require one final SHA with a before/after census, untouched-net checks, fresh DRC and applicable timing. `QC-KEEPOUT.md:20–30`; `QC-KITLESS-DRC.md:8`; `R45-TRIAGE-1211.tsv`, T45-34.
22. **R46-22 · QC · Band 18–19 launched before its inputs were verified.** **EXTRACTED:** band 16–17 `oth-ubuntu-1331227-1797008461` had **93/93** hashes; 18–19 `oth-ubuntu-1558278-1797009180` had **100/107** verified, **7 unverified** due to lost SSH and zero reported mismatches. Completed copy parts and a running merge are insufficient proof. **Owner:** QC-CL622B. Verify the seven from the resumable transfer, confirm both band artifact identities, then attach opens, seam violations and coverage to each result. `QC-CL622B.md:34–35`.
23. **R46-23 · QC · Band merges expose source opens; the wire combiner has no real combined ODB yet.** **EXTRACTED:** all **65** band-1 opens had a wire in exactly one of their two source tiles. The combiner mapped **659** cross-band connections across **6** boundaries and **686** tiles; it tested synthetic logic and staged **17/17** input files with hashes. Its actual unit `oth-ubuntu-1470716-1797008932` was stuck before container creation. The **22-band** replay and memory cost remain **ESTIMATE**. **Owner:** QC-WIRE-COMBINE for its live tool and checkpoint, QC-CL622B for tile inputs. Run the staged replay on a functioning create path, repair the source tile opens, then measure combined wired coverage, opens, per-layer shorts and PG. `QC-CL622B.md:22,33–35`; `QC-WIRE-COMBINE.md:9–27`.
24. **R46-24 · QC · The census now reconciles inventory, but most tiles still lack the corrected verification.** **EXTRACTED:** latest direct-count post reports **2,193** tiles, **2,005** routed ODBs, **2,004** exports, **180** held and **1,164** deleted `region.odb`. Only **27** checks used the corrected all-layer predicate, about **1.35%** of routed tiles from the reported inputs. Five SHA samples do not establish all identities. Historical die-level zero shorts on an unwired/abstract DB, and older tile passes before the inherited VDD/VSS overlap check, can pass without release coverage. **New lane:** independent tile rescreen using QC-CENSUS; DIE-QC supplies live manifest and checkpoints. Publish per-tile hashes and screened populations and run the die check on the actual assembled route. `QC-CENSUS.md:3–11`; `BLOCKERS.tsv:9,13`; `R43-TRIAGE-1211.tsv`, R43-C01.
25. **R46-25 · QC · Residual types and the sliver have incomplete ownership and different root causes.** **EXTRACTED:** the gap audit assigns `sle_ctl__cla4f6f12f` and `slw_su_c__cl19bb38ef` to ATTEND without agent IDs. The `sle_ctl` arm stalled at **1,530** then a placement fix hit `DPL-0033` on **9,078** cells. `cbf_q00_s2` has off-plan evidence and a queued in-plan route; `cbf_q01_s2` has an unpowered macro in the residual brief. The sliver/PG work still lacks a release result. **New lane:** QC-RESIDUAL scope from B5, with distinct tickets and IDs per defect. Read actual placement and PG for each, resolve ATTEND ownership, and export the in-plan replacement. `QC-CL622B.md:12–13,32,34`; `GAP-AUDIT/GAP-UNITS.tsv`, exact unit rows; `BLOCKERS.tsv:37,48`; `R45-LANE-BRIEFS-1211.md`, B5.
26. **R46-26 · QC · Layer use needs a production disposition.** **EXTRACTED:** R45 carries **124** tiles with M10 die clock and a distinct **125** M10 signal cohort. Owner stack rules reserve M12/M13 for die PG/clock/reset and require measured physical work before exceptional M10/M11 block signal use. A successful private M2–M13 signal harness is evidence for the mechanism only. **New lane:** independent QC stack audit using DIE-QC’s live roster and STACK-TOOLS policy. Join both cohorts to actual ODB wires and the exception list, then rebuild the violating population. `R45-TRIAGE-1211.tsv`, T45-40; `STACK-TOOLS.md:89`; `OWNER-RULES-1206.md:75–98`.

### S81

27. **R46-27 · S81 · The new outline already exceeds the accepted width.** **EXTRACTED:** `34.24032 × 25.98048 mm`, **0.24032 mm** over the stated **34 mm** width, with **115/403** type outlines changed in that die-map cut. **ESTIMATE:** adding PVG_E **0.6048 mm** in height gives about **26.59 mm** tall before other changes; courts may take the width to **34.45–34.9 mm**, with t60 integration still to reconcile. Those estimates cannot be added blindly across alternate maps. **Owner:** DIE-S81-KV for the live combined plan. Publish one bound-size proposal with each growth contribution and the changed counted hashes; ask COORD for a width decision on that proposal. `DIE-S81-KV.md:222,240`; `REVIEW-R45-1211.md`, S81 growth entry; `OWNER-RULES-1206.md`, Dec 9 size decision.
28. **R46-28 · S81 · A wrapper exit hid both G0 and bind failure.** **EXTRACTED:** chain Q exit 0 concealed **11 G0 errors** and **11 strict-bind errors** on **6 types**. The G0 classes were four hops, two latency rows, two SERDES fits, one geometry, one first-station window and one reset. Egress remaps addressed four types; there were still no suitable reset relays for two fstart consumers. Q2/Q3 launched, Q4 has the SERDES geometry rows, and their final combined verdict is absent. **Owner:** DIE-S81-KV for Q; give the independent missing-relay insertion mechanism a separate lane using STACK-TOOLS and S81-WIDEN-BIND inputs. Verify the same final plan through both report files, use child return codes, and treat timing-only advisories according to the stage rules. `DIE-S81-KV.md:248–264`.
29. **R46-29 · S81 · Counted-column pad allegations used the wrong evidence.** **EXTRACTED:** `unit38_pad_check` compared pre-route tap and pin snapshots, not counted metal. The six counted sign-off ODB checks say zero; five independent rescans match (`pv0c1de895`, `pvcc166a6d`, `clac068e56`, `pv0012ba28`, `pvf71da13a`), with `pv082a7609` pending on epyc13. COL-CREDIT stood down six replacement arms and left at least one paused. A genuine separate hit class remains. **Owner:** S81-PAD-RESCAN for its pending unit, COL-CREDIT for its own existing arms. Close the sixth scan, retain the proxy as a labelled obligation, and release superseded memory once checkpoint disposition is verified. `COL-CREDIT.md:360,379–380`; `S81-PAD-RESCAN.md`, final entry.
30. **R46-30 · S81 · t15’s real boundary-wide pad collisions need a different repair.** **EXTRACTED:** counted ODB `82730a196782` has **417 M8** hits, **394 PG-site + 23 tap-pad**, with only **45** on `leafup_o0`. The first ten hits had overstated that bus’s share. Report mode never fails, and the landed kit lacks die-spot reservation. **Owner:** PLACE-S81-LEAF for the live t15 rebuild. Cover all boundary-bus M8 crossings and re-scan the actual final ODB before replacing credit. `S81-PAD-RESCAN.md`, ~09:45 full split; `BLOCKERS.tsv:12`.
31. **R46-31 · S81 · Column composition has no production witness.** **EXTRACTED:** **173** counted columns lack a valid deck; **65** have provisional open-pin marks. The column-seam experimental arms include a **7.17 mm²** spread example and a bounded iteration diagnostic; the present abstracts obstruct M1–M8, with initial GRT overflow reported at **1.84 million**. Owner permission to credit repaired flat routes does not establish the seam or CFG7 connectivity. **New lane:** independent TILE-ABSTRACT scope from S81-COLMERGE’s request. Build exact-pin obstructions from actual tile metal and verify over-tile shorts; S81-COLMERGE retains the live seam arms and records a routed, powered example before replication. `STAGE1-SUMMARY.txt`, COLUMNS rows; `S81-COLMERGE.md:45–51`; `MARKS-JOBS.tsv:14–18`.
32. **R46-32 · S81 · Leaf and service evidence is still mixed across stages and controls.** **EXTRACTED:** t60’s recorded trajectory goes **37,799 → 2,771** violations without a qualifying export. The widened-leaf resite cohort has **7/12** failures in the triage, and the IQF control shared both obstruction sets on one DB. The S81 GRT counter-wrap tool fix exists, while a production rerun on the selected grown plan is absent. **Owner:** S81-WIDEN-BIND for its live kits; give the independent obstruction negative control its own lane. Compare isolated obstruction variants on identical inputs, inspect actual placement files, then export the routed example and retry die GRT on the selected plan. `R45-TRIAGE-1211.tsv`, T45-48,52,54,55; `DIE-S81-KV.md:48,248–264`; `R42-TRIAGE.md:162`.

### KV

33. **R46-33 · KV · Grown arms are not bound to production RTL.** **EXTRACTED:** the reflow G0 passes are on specific static plans. G/G2a/G2b fit the cap at roughly **20.08 × 29.05/30.55/32.05 mm**; G2b has about **0.95 mm** height margin. The latest available `KV-AREA.md` native-station probe shows split `hroot_ES` with **10** outgoing lanes versus **12** at comparison instances, including two missing elaborated crossings although the plan has ports. G2a had failed prepass; G2b was still running in that post. The brief reports subsequent bind errors **166 G2b / 157 G2a / 48 → 32 G**, `resetrefresh/resetfix2/resetfix3`, and unexplained `TYPE_SPLIT kv3_pc_v3__i1` (`pc_ES_7`/`pc_WS_7`). Those final reports and step outputs are absent. **Owner:** KV-AREA-HUB for the live chain. Give the independent split-copy RTL/port ownership defect its own lane, and retain exact per-step plan, sidecar, reset tree and elaborated endpoint comparisons. `KV-REFLOW.md`, RESULT4 and 06:56 entry; `KV-AREA.md:532–541,563–570`; `DIE-S81-KV.md:246,266`.
34. **R46-34 · KV · Narrow varF3 is usable for examples; wide selection still lacks a common proof.** **EXTRACTED:** varF3 `99cab437cee1548f` reports **93** types, zero bind errors, **4.0 µm** halo, START **796/447**, and a missing historical parent stamp. It is explicitly examples-only. A previous seven-kit varF generation was wrong-lineage and was cancelled. Grown plans also need native legal sites and pair parameters. **Owner:** KV-AREA-HUB for plan handoff, TOKEN for the live pair image. Freeze the narrow example lineage, compare narrow/wide exact PV, PC, HG and hub route proofs, then name one production plan and its replication cut. `KV-AREA.md:526–544`; `KV-PVPC.md:85–89`; `MARKS-JOBS.tsv:20`; `KV-HG2.md:2–5`.
35. **R46-35 · KV · PRE, START and step receipts can be false positives.** **EXTRACTED:** R45 documents seeded `pre.json`, PRE-only stopping at tapname, empty marker files and wrappers that exit 0 on failed child steps. A full varF3 PRE is reported at **943 s** with zero findings, but old reports have missing parent stamps and grown arms still hit sidecar and START mismatches. `START 796/447` on narrow does not validate `821/472` on the grown candidate. **Owner:** KV-AREA-HUB for its chain; give the independent stale-receipt negative test a separate lane using TOOL-CHECKS. Require fresh outputs, explicit final stages and hashes, and exercise intentional stale-PRE and child-failure controls. `KV-AREA.md:526–541`; `KV-REFLOW.md`, 06:56 entry; `R45-TRIAGE-1211.tsv`, T45-58,59,69–71.
36. **R46-36 · KV/S81 · Channel demand and actual placement inspection are incomplete.** **EXTRACTED:** `CHANNEL-AUDIT` repeatedly fails to measure PVG_A/B/C. PVG_D/E measures **17.50 µm** against **43.2 µm** in the cited comparison. **14.88 µm** is a fallback constant with no live caller found, not per-channel demand. PC records include a **46 vs 38** baydrop mismatch and a numbers-only `3_place` release. The seven varF3 hot-cell comparisons are plan renders; the authors explicitly defer actual placed-layout review. **Owner:** KV-CHANNEL for its independent measurement, KV-PVPC for its live placed kits. Count actual crossing demand on matched before/after sections, open layout/density and pin-face views, and record the SHA and any skipped checks. `KV-CHANNEL.md:9–25`; `KV-AREA.md:546–561`; `R45-TRIAGE-1211.tsv`, T45-65,68.
37. **R46-37 · KV · Family examples and old-stack rollovers lack a replication trigger.** **EXTRACTED:** **11** old-stack KV counted routes; KV-HG2’s staged varF3 job has no launch ID or completion estimate. Its scratch census is of attempts and does not match the exact old-stack count roster. `pv2` reported **54** route markers, **66** fresh real, and an ECO made router violations **773**. PC `13c0b8691bc7` is a different DB from the r872 clock-wire-loss case. Hub W/O reports still lack a DRC artifact in the prior audit. **Owner:** KV-HG2 for its staged example, KV-PVPC for active PV/PC and PLACE-KV for live hub diagnostics. Repair PV landing geometry at generation, confirm preserved PC clock wires, and publish one current-stack exported example and sibling matrix per family. `STAGE1-SUMMARY.txt`, OLD-STACK UNITS; `KV-HG2.md:1–5`; `KV-CHANNEL.md:25`; `R43-TRIAGE-1211.tsv`, R43-C12.
38. **R46-38 · KV · Holds and parameters are still an execution backlog.** **EXTRACTED:** the audit shows **26 DEAD**, **12 NEVER-STARTED**, **17 PAUSED**, **5 RUNNING**, **1 QUEUED** out of **61**. The larger **83** hold ledger includes conditions and populations beyond this snapshot. Two counted routes have default parameters; TOKEN’s cited passing pair image is on an older plan. The extra QC station conflicts with pair admission in the R45 ledger. **Owner:** KV-PVPC for live wave holds, TOKEN for the live paired build. Publish exact hold edits, plan SHA, trigger and owner per row; distinguish a physical dependency from stale controls. `GAP-AUDIT/GAP-UNITS.tsv`, KV rows; `KV-PVPC.md:54,97`; `MARKS-JOBS.tsv:20`; `R45-TRIAGE-1211.tsv`, T45-62–67.

### Fleet, tooling and ownership

39. **R46-39 · Fleet · epyc8 disk fell below the stated stop line.** The brief reports **231 → 183 GB**, stop line **220 GB**, no single writer, and EPYC8-DISK launched. **EXTRACTED:** the older pack post saw **68 GB** in pack scratch and about **300 GB** free. That does not attribute the newer loss. No direct `df` series or EPYC8-DISK unit/ETA is supplied. KV’s varF3 source and active kit/export consumers are exposed. **Owner:** EPYC8-DISK as named in the brief. Get a time-aligned filesystem, open-deleted-file and writer census; verify the live varF3 copy and record one safe placement plan. `EXPLORER-PACKS.md:212–213`; `KV-AREA.md:543–544`.
40. **R46-40 · Fleet · COORD placement overcommitted epyc13’s I/O path.** **EXTRACTED:** QC-WIRE-COMBINE reports NVMe write wait **~344 ms**, queue depth **169**, live Docker queries while new create calls stalled, and load climbing to **232**. QC-CL622B separately reports interrupted transfers and SSH drops. The brief reports **104 dockerd D-state threads** and a MaxStartups drop-in `99-fleet-maxstartups.conf`; the underlying process census and config are absent. The B1/B2/B3/B5/B7/B8/B9/B10/B12 placement guidance converges heavily on epyc13. **Owner:** FLEET for live host control. Give storage incident measurement its own lane; rank by I/O and memory together, reuse one SSH connection per active owner, and validate a real Docker create and route micro-run before returning write-heavy work. `QC-WIRE-COMBINE.md:4–9,21–27`; `QC-CL622B.md:31,34–35`; `FAIRSHARE-STATUS.txt:7`; `R45-LANE-BRIEFS-1211.md`.
41. **R46-41 · Fleet · epyc14 disk headroom and memory are volatile.** **EXTRACTED:** historical snapshots show **644 GB** free and falling about **90 GB/h** during one burst, **742 GB** in R45, and near **100 GB available memory** during the overnight critical-path incident. Latest fairshare says **203 GB** available, **343 GB** fairshare-paused plus **8 GB** externally paused, **188/192** running threads. Staged QC bands, pack scratch and HEAD checkpoints share the host. **Owner:** FLEET for live admission with QC-CL622B and PLACE-HEAD as consumers. Measure a current writer/peak-space ledger, coordinate the band copies, and check exact protection and restore paths before releasing critical checkpoints. `EXPLORER-PACKS.md:212`; `AUTO-CLOSE2.md:2`; `QC-CL622B.md:31,34`; `FAIRSHARE-STATUS.txt:8`; `REVIEW-R45-1211.md`, host snapshot.
42. **R46-42 · Fleet · Paused memory and historical thread-cap excursions are still expensive.** **EXTRACTED:** latest paused residency sums to **1,728 GB** across listed hosts, including **282 GB** on epyc9 and **214 GB** on epyc10. Free-memory readings are **126 GB** and **313 GB** respectively, with tighter epyc9 readings reported during QC census. epyc7 reports **45 GB** on the host line and a separate earlier **77 GB** gate sample with a **100 GB** minimum. All quoted latest thread counts are below their printed cap; prior cap excursions and OOM histories remain relevant. **Owner:** FLEET for live scheduler state. Reconcile actual thread/controller counts, distinguish which paused runs have valid restart checkpoints, and prioritize exact-ID recovery of memory where authorized. `FAIRSHARE-STATUS.txt:2–10`; `QC-KEEPOUT.md:29–30`; `FLEET-PAUSER-DAMAGE-1210.tsv`; `FLEET-UTIL.md:15`; `CODEX3-HICHAIN.md:226`.
43. **R46-43 · Fleet/S81 · Swept paths and counted records have not been joined end to end.** **EXTRACTED:** of **39** missing S81 kit dirs, **3** had counted EVIDENCE (`pvd2159f4a`, `pvf71da13a`, `pv082a7609`). Fresh rescans establish that some selected ODB copies are readable elsewhere; they do not restore the deleted kit path. The epyc14 plan-of-record restore and precise epyc14 deletion-to-count match have no closure evidence. The guard was **WARN**, **795** listed units on five tested hosts, with synthetic WARN only. Separate child-view canaries show **63 candidate absences** over six hosts versus an older **42**; different coverage prevents a confirmed loss count. **Owner:** COUNTED-DB-SAFETY for the live audit. Join `ot-sweep` events, live queued holders, counted SHA and verified archive location; check both omitted hosts and bring COORD a decision on guard enforcement consistent with active-holder cleanup rules. `S81-RESUME.md:104–110`; `COUNTED-DB-SAFETY.md:1–6`; `S81-PAD-RESCAN.md`, final entry; `OWNER-RULES-1206.md:8–9,17–19`.
44. **R46-44 · Fleet · Repeated launch failures consume usable windows.** **EXTRACTED:** deprecated DRT flags, M8 guides with an absent `MAX_ROUTING_LAYER` falling back to M7, root-owned seed files, missing macro libs, basename staging, noninteractive PATH and empty/mismatched workdirs all recur. LAUNCH-PREFLIGHT landed on main `12392d116e02`; `--signed-tally` is opt-in, matches basenames and fails open. The gate covered **2** files and **22** dots. **Owner:** LAUNCH-PREFLIGHT for its live rollout. Exercise the actual host launch paths and validate guide/layer, permission, runtime SHA and signed-unit input before relaunching the failed families. `PLACE-HEAD.md:72`; `QC-KEEPOUT.md:21–24,29`; `AUTO-CLOSE2.md:3–5`; `SIGN-HQ.md:198`; `STACK-TOOLS.md:184`.
45. **R46-45 · Tools · Targeted gates do not prove fleet rollout or physical equivalence.** **EXTRACTED:** r83 `fe3b2be33369` renamed only `legacy_strict_*` with fallback (**31** test files, approximately **425** dots). r84/r85 ran one kitless file and a sign-off subset (**17** and approximately **360** dots); r86 `64cc3021252b` ran one file (**20** dots), with no real `slw_fe_v2__cle312294d` rerun and an explicit donor-dir escape hatch. T45-30 `01d3acbad6ff` adds RULE to `still_there()` matching, keeps fallback when RULE is absent, and ran one file (**18** dots). Counts from approximate dot tallies are **ESTIMATE**; file scope, merge SHAs and absence of pytest totals are **EXTRACTED**. A changed rule at unchanged geometry can show as removed plus added, and a frozen net can survive an ECO keepout. **New lane:** independent promoted-runtime validation using STACK-TOOLS. Repeat one real old-schema read, wrong-SDC donor, changed-RULE/coincident-box, and frozen-net keepout test. Record tool hashes and output geometry. `STACK-TOOLS.md:173–184`; `R45-TRIAGE-1211.tsv`, T45-27 and T45-30.
46. **R46-46 · S81/KV/tools · Dead-unit recovery and stale-guide hold ECO lack execution receipts.** **EXTRACTED:** the 09:22 audit has **46 + 12** S81 and **26 + 12** KV dead or never started. The brief reports KV-DEAD-RESUME and S81-DEAD-RESUME for about **60** selected units, plus HOLD-ECO-GRT for stale-guide insert failures; none of those named launch receipts is supplied. AUTO-CLOSE records insert and incremental route failures while recovery lists include missing dirs and existing owners. **Owner:** the three new lanes named in the brief, each with its own scope. Publish selected units, overlap disambiguation with S81-NO-RECORD/S81-RESUME/KV-PVPC, last good file, child status, worker ID and ETA. Reproduce the stale-guide remedy once on a real saved checkpoint before broad restart. `GAP-AUDIT/GAP-UNITS.tsv`; `S81-NO-RECORD.md:1`; `S81-RESUME.md:104–110`; `AUTO-CLOSE.md:495,577,581`.
47. **R46-47 · All · Watchers, duplicate jobs and agent status waste capacity.** **EXTRACTED:** epyc13 requests name AUTO-CLOSE2’s two **15/20 s** wait loops and QC-KITLESS-DRC PID `1030575`; QC-CL622B also sees old sessions and supervisors. Three posts are zero-byte, and LIVE-LANES lists many live lanes with agent `-`; its author and process claims conflict with source posts. `OWNER-ALIAS.tsv` sends FLEET-TRIAGE to KV-PVPC, while ATTEND retains critical QC rows without a live ID. Examples of duplicate risk include `hd_tile`, cl622, t11, PC/PV branches and the overlapping QC ECO. **New lane:** FLEET-HYGIENE scope from B11. Join process IDs, authorship and output identities, retire redundant polling by verified PID, and resolve each duplicated unit with one named writer and disposition. `AUTO-CLOSE2.md:5`; `QC-KITLESS-DRC.md:14`; `QC-CL622B.md:35`; `LIVE-LANES.tsv:2–16,27–55`; `OWNER-ALIAS.tsv`, FLEET-TRIAGE; `BLOCKERS.tsv:4–5`; empty `SIGN-HQ-PG.md`, `SIGN-HQ-DRC.md`, `TOKEN-PAIR.md`.
48. **R46-48 · Codex · Useful results lack a canonical intake path, and silent jobs still appear in blockers.** **EXTRACTED:** t11 `b118271a6833…` has a routed export, router DRC **19** and **2** all-layer short pairs; its later stage-2 pause holds **75 GB** beside the **63 GB** S81-DISPATCH t11 closer. S81-DISPATCH adopted t11/t69/t3, with exact cleanup gates. QCNODE and HEADCLK older status remains in BLOCKERS; no newer closure receipt or signed credit join is supplied. STACK-TOOLS posts a successful Codex-origin t22_19 physical-test handoff, with **114/117** wired coverage. **New lane:** independent Codex intake using S81-DISPATCH, STACK-TOOLS and RECORDS-HYGIENE. Assign one reader and log/output SHA per job, resolve the silent scopes by exact ID, and add a tally/`DIE-BOUND` link for each accepted database. `CODEX3-HICHAIN.md:222–226`; `BLOCKERS.tsv:4–5`; `STACK-TOOLS.md:89`; `OWNER-RULES-1206.md:13,132`.
49. **R46-49 · COORD · Decisions and dated milestones are incomplete.** **EXTRACTED:** D9 is resolved in HEAD-ROSTER. Outstanding or not closed in the bundle are the strict count treatment of fresh DRC failures, die-bay mark disposition, current S81 width authorization, KV narrow/wide selection and split-copy RTL responsibility, protected restore or guard policy, exact archive access, whether to release paused duplicate jobs, and the older PID `4053287`, intel3 24-hour floor and `80f3985178af` merge questions. The signed DRC rule and R-MINIMAL versus local-release semantics need one displayed decision basis. The actual newest COORD queue is absent, so this is the visible decision set. **Owner:** COORD for owner rulings; use a new lane for the independent schedule ledger. Assign four production export dates and two sign-off dates, with the specific SHA, execution ID and escalation point for each. `HEAD-ROSTER.md:2`; `OWNER-RULES-1206.md`, Dec 9 decisions; `KV-AREA.md:570`; `COUNTED-DB-SAFETY.md:6`; `MILESTONES.md`, latest entry; `R45-TRIAGE-1211.tsv`, T45-87–89.

## Previous review status

**DONE** means the specific corrective action has a visible result, including a documented correction of a stale premise. **IN PROGRESS** means partial execution or a partial result. **NOT STARTED** means the requested work has no execution evidence in this bundle. A bare owner assignment is insufficient. Short evidence references use the file names above, or the named ledger row for historical evidence where a newer result is absent.

### R42 status table

| ID | Status | Evidence and remaining check |
|---|---|---|
| T01 | DONE | `R42-TRIAGE.md`, T01 restoration and guards. Attribution and recurring reverts remain separate. |
| T02 | IN PROGRESS | `STAGE1-SERIES.tsv:224` current. No stale-input negative test for the alarm. |
| T03 | IN PROGRESS | `PUBLISHED-COUNT.txt:9` reflects serdes; `SIGN-HQ.md:199` has mesh_e result. Exact two-row lift ledger absent. |
| T04 | DONE | `SIGN-HQ.md:199–201` and `HEAD-FIX.md:135` establish mesh_e zero and serdes four. Repair remains. |
| T05 | IN PROGRESS | `RECORDS-HYGIENE.md:6` and current zero inequivalences in `STAGE1-SUMMARY.txt`; exact old/new signed SHA reconciliation absent. |
| T06 | DONE | R42 T06 records tracking fix. |
| T07 | IN PROGRESS | `HEAD-FIX.md:134` named-pin controls; current **15** pending and coverage incomplete. |
| T08 | IN PROGRESS | `BLOCKERS.tsv:8–18` now labels stale rows; fresh replacement rows missing. |
| T09 | DONE | Published split, summary denominator and current viewability arithmetic reconcile. |
| T10 | NOT STARTED | QC layer-cohort disposition missing, T45-40. |
| T11 | DONE | Parent-stamp tool change in `R42-TRIAGE.md:162`; old varF3 reports still lack it. |
| T12 | DONE | Collector audit correction recorded in R42 T12; current PV fixes include relay-under-core. |
| T13 | DONE | `KV-AREA.md:527,544` fresh narrow PRE and START; grown-arms are separate. |
| T14 | IN PROGRESS | `HEAD-LEP.md:7–11`: v8g paused, v8h routes, final die legality open. |
| T15 | NOT STARTED | `QC-WIRE-COMBINE.md:1,4,9,25` timestamps conflict with cut; no enforcement. |
| T16 | IN PROGRESS | `QC-MINKIT.md` and `STACK-TOOLS.md:179–183` restore tooling; same-DB golden timing still incomplete. |
| T17 | DONE | R45 signed-daily split shows fresh versus lift; current per-die trace remains open. |
| T18 | NOT STARTED | `OPS-WRITEUP.md:427` and `HOURLY-WRITEUP.md:414` still use secondary headline. |
| T19 | IN PROGRESS | EXPLORER-PACKS active; publication still **506** viewable and **202** pending. |
| T20 | NOT STARTED | `MARKS-JOBS.tsv:14,16`; **173** deck and **65** provisional open-pin marks remain without a production job. |
| T21 | IN PROGRESS | `MARKS-JOBS.tsv` lists some IDs and several explicit no-job classes. |
| T22 | IN PROGRESS | `S81-NO-RECORD.md:1` assigns dispositions; zero new records by that lane. |
| T23 | IN PROGRESS | `COUNTED-DB-SAFETY.md:3–6` rescan partial, zero restores. |
| T24 | IN PROGRESS | `HEAD-LEP.md:9`, `KV-HG2.md:2–5`; **12** still counted old-stack. |
| T25 | IN PROGRESS | `HEAD-TILE-HOLD.md:1` selected and launched; no signed witness. |
| T26 | IN PROGRESS | `HEAD-LEP.md:9–13` and `AUTO-CLOSE.md:578`; both types open. |
| T27 | IN PROGRESS | `STACK-TOOLS.md:155` retracts signed; no exact final fresh pass. |
| T28 | IN PROGRESS | `SIGN-HQ.md:200` parent method underway, real closure absent. |
| T29 | IN PROGRESS | `SIGN-HQ.md:198` absolute-path retries; QC partial in T45-38. |
| T30 | IN PROGRESS | `AUTO-CLOSE.md:577–580` records takeover for named jobs; complete reader ledger absent. |
| T31 | IN PROGRESS | `DIE-ASSEMBLY.md:221`, `PLACE-HEAD.md:70–72`, `HEAD-ROSTER.md:1`; no production export. |
| T32 | IN PROGRESS | `HEAD-ROSTER.md:2` resolves criterion; physical repair remains. |
| T33 | IN PROGRESS | `PUBLISHED-COUNT.txt:4,9`; signed growth and QC repairs, remaining PG and timing cases. |
| T34 | DONE | `R42-TRIAGE.md:75` reports removal of old 2-per-host gate. Separate resource issues remain. |
| T35 | DONE | R42/R43 ledger records the `sle_sc_v3` intake; distinct `slw_sc_v3` retry remains open. |
| T36 | IN PROGRESS | `QC-CENSUS.md:4–9` reconciles census; **27** corrected checks. |
| T37 | DONE | `QC-CL622B.md:22,33–35` proves bands merged. Full-die combine remains open. |
| T38 | NOT STARTED | R45 T45-40 has no M10 clock disposition. |
| T39 | IN PROGRESS | `QC-CL622B.md:32,34` documents placement failure and retry queue. |
| T40 | IN PROGRESS | `STACK-TOOLS.md:113`, `QC-CL622B.md`, live cl622 arms; release unresolved. |
| T41 | DONE | R42 addendum corrects wrong-side premise for t22; combined plan remains open. |
| T42 | IN PROGRESS | `DIE-S81-KV.md:222,240` provides one base size; wider combined map absent. |
| T43 | IN PROGRESS | `DIE-S81-KV.md:240,252–259` uses relay overrides; production bind fails. |
| T44 | IN PROGRESS | 09:22 audit still shows **46** S81 dead, **12** never started. |
| T45 | IN PROGRESS | OWNER-ALIAS assigns successor; 15 retirement cases need route outcomes. |
| T46 | IN PROGRESS | `S81-NO-RECORD.md:1` identifies owners; new DSDV success absent. |
| T47 | IN PROGRESS | `S81-COLMERGE.md:45–51`; new diagnostic arms, no production seam. |
| T48 | IN PROGRESS | `DIE-S81-KV.md:48` old GRT and current unbound plan; selected-plan legal site proof missing. |
| T49 | IN PROGRESS | `COL-CREDIT.md:379–380`; superseded arms addressed partly, current router marks remain. |
| T50 | IN PROGRESS | T45-55 t60 route trend; no routed export in the bundle. |
| T51 | IN PROGRESS | `KV-AREA.md:544`, current **61** KV remaining; no qualifying PV example. |
| T52 | IN PROGRESS | `BLOCKERS.tsv:21` current paused cohort; rebuilt PC work remains. |
| T53 | IN PROGRESS | `KV-AREA.md:529–544` one narrow lineage; grown-arm ownership open. |
| T54 | IN PROGRESS | `KV-PVPC.md:89` exact cancellations; complete orphan launcher check absent. |
| T55 | IN PROGRESS | `DIE-S81-KV.md:246,266`, grown map measured; no strict bind witness. |
| T56 | IN PROGRESS | `PLACE-KV.md`, hub corridor work; full native hub reset and route unproved. |
| T57 | IN PROGRESS | `KV-HG2.md:1–5` staged; no first rebuild ID. |
| T58 | IN PROGRESS | `KV-PVPC.md:97` hold owners and triggers; no reconciled per-row release. |
| T59 | NOT STARTED | `LIVE-LANES.tsv` still claims liveness without owner evidence. |
| T60 | IN PROGRESS | Latest fairshare tracks availability; paused memory and historical swap persist. |
| T61 | IN PROGRESS | T45-73 records snapshot cleanup progress; continued tight hub scratch. |
| T62 | NOT STARTED | `HOST-WATCH.md` and `UNIT-FAIL.md` lack full attribution/disposition. |
| T63 | IN PROGRESS | Previous sync fix in R42 addendum; `DIE-S81-KV.md:266` still waits for expected runtime. |
| T64 | IN PROGRESS | Exact waiters identified in `AUTO-CLOSE2.md:5` and `QC-KITLESS-DRC.md:14`; broad hygiene incomplete. |
| T65 | IN PROGRESS | OWNER-ALIAS partial; ATTEND rows in gap audit remain without agent IDs. |
| T66 | NOT STARTED | `MILESTONES.md` ends Dec 6. |
| T67 | IN PROGRESS | `CODEX3-HICHAIN.md:223` adoption; no general exact-hash intake path. |
| T68 | IN PROGRESS | `PLACE-HEAD.md:64` actual image look; `KV-AREA.md:546–561` planning renders only. |
| T69 | IN PROGRESS | `PUBLISHED-COUNT.txt:12`, summary exclusion counts; selected per-DB join missing. |
| T70 | IN PROGRESS | `S81-PAD-RESCAN.md` exact reads, **5/6** and t15 full split; sixth outstanding. |
| T71 | DONE | `R42-TRIAGE.md:162` tool fix on promoted runtime. Latest production rerun remains T45-48. |
| T72 | IN PROGRESS | Fairshare improved in last sample; epyc13 create stall and duplicate residency persist. |

### R43 status table

The supplied table contains **77 numbered rows plus 14 Codex counterpart rows**. All are included.

| ID | Status | Newest evidence or open check |
|---|---|---|
| R43-01 | IN PROGRESS | `PUBLISHED-COUNT.txt:9`; serdes still marked, repair in `AUTO-CLOSE.md:578`. |
| R43-02 | DONE | `SIGN-HQ.md:199`: exact mesh_e `19b4`, **5** class A, **0** real. |
| R43-03 | IN PROGRESS | `QC-KITLESS-DRC.md:4–13` confirms defects and repairs; release predicates remain. |
| R43-04 | NOT STARTED | No fresh complete clock/antenna result for the named kitless set. |
| R43-05 | IN PROGRESS | `SIGN-HQ.md:200` real parent tool unvalidated on the affected QC pair. |
| R43-06 | DONE | `PUBLISHED-COUNT.txt:3–10` and current summary reconcile headline sums. |
| R43-07 | IN PROGRESS | Basis interpretation is published; exact selected dual-record join still absent. |
| R43-08 | NOT STARTED | `OPS-WRITEUP.md:427` still leads 639/495. |
| R43-09 | DONE | R45 signed-daily attribution separates fresh and lifts; historical gap remains. |
| R43-10 | IN PROGRESS | `MARKS-JOBS.tsv:2–20` partly populated. |
| R43-11 | IN PROGRESS | `S81-COLMERGE.md:45–51` separate seam experiments; **65** open marks persist. |
| R43-12 | IN PROGRESS | **202** pending packs, **3** no-source suspects; exact join absent. |
| R43-13 | IN PROGRESS | `S81-RESUME.md:108` identifies swept counted dirs, some exact copies read; restore audit open. |
| R43-14 | IN PROGRESS | `HEAD-LEP.md:9`; KV-HG2 staged with no completed old-stack rollover. |
| R43-15 | NOT STARTED | No latest demonstrated removal of timeout/class-peak admission bypass. |
| R43-16 | IN PROGRESS | `KV-CHANNEL.md:18` candidate row-data cause, no successful A/B/C rerun. |
| R43-17 | IN PROGRESS | `KV-CHANNEL.md:9–18` documents shortfalls; exact placed repair evidence incomplete. |
| R43-18 | DONE | `HEAD-LEP.md:10`: v8g paused. |
| R43-19 | DONE | `HEAD-LEP.md:1,7–11`: active takeover, v8h monitored. |
| R43-20 | IN PROGRESS | `BLOCKERS.tsv:8–18` labels stale rows; QC census updates some numbers. |
| R43-21 | DONE | `R42-TRIAGE.md:162` tool stamped; historical binds require explicit provenance. |
| R43-22 | IN PROGRESS | `HEAD-FIX.md:134` named-pin controls; overall QC/S81 coverage incomplete. |
| R43-23 | IN PROGRESS | `QC-CL622B.md:33` explains band-1 source opens; broader bands still need checks. |
| R43-24 | IN PROGRESS | `QC-WIRE-COMBINE.md:11–26`, combine implemented, real run blocked. |
| R43-25 | IN PROGRESS | `KV-AREA.md:527,543–544` new narrow START proved; stale variants and PC recensus open. |
| R43-26 | DONE | `KV-AREA.md:529,544`: varP6 lineage and unchanged PV disposition published. |
| R43-27 | DONE | `KV-AREA.md:529–544`: superseding narrow varF3 view ready for examples. |
| R43-28 | IN PROGRESS | Static G0 passes; `KV-AREA.md:563–570` identifies native split fault. |
| R43-29 | IN PROGRESS | `KV-PVPC.md` cancellations and rebuilds; actual placed review and bay mismatch unresolved. |
| R43-30 | NOT STARTED | No root-cause closure tied to those three `src_manifest` failures. |
| R43-31 | IN PROGRESS | `KV-CHANNEL.md:25`: real sy mptom localized, generator repair proof absent. |
| R43-32 | DONE | Prior pitch test has a negative result; subsequent PV layout work takes other paths. |
| R43-33 | IN PROGRESS | `KV-PVPC.md:97` maps holds and triggers, exact wave edits unproved. |
| R43-34 | IN PROGRESS | Current KV **116**, **61** remaining plus **11** old-stack. |
| R43-35 | IN PROGRESS | `DIE-S81-KV.md:222,250` gives outline, strict bind fails. |
| R43-36 | NOT STARTED | No combined court-growth map or width decision. |
| R43-37 | IN PROGRESS | **115/403** changed, but counted rebuild intersection lacks a posted join. |
| R43-38 | DONE | `DIE-S81-KV.md:222` static tap pass on grown types; Q has other failures. |
| R43-39 | IN PROGRESS | R45 T45-55 records falling t60 DRT, export absent. |
| R43-40 | NOT STARTED | `AUTO-CLOSE.md:581–582` still records S81 stage-2 work. |
| R43-41 | NOT STARTED | `CODEX3-HICHAIN.md:226` exact paused duplicate cohort, no disposition. |
| R43-42 | DONE | `R42-TRIAGE.md:161`: attributable COL-CREDIT exact stops. |
| R43-43 | IN PROGRESS | S81 recovery identifies successors; no definitive wave supersession regression result. |
| R43-44 | IN PROGRESS | `S81-NO-RECORD.md:1` disposition work; audit still **46/12**. |
| R43-45 | IN PROGRESS | `S81-COLMERGE.md:45–51` diagnostics; current die GRT witness absent. |
| R43-46 | NOT STARTED | No accepted quantified court-width replacement plan. |
| R43-47 | IN PROGRESS | `HEAD-TILE-HOLD.md:1` new candidate and launch. |
| R43-48 | IN PROGRESS | `HEAD-LEP.md:7–13` and `AUTO-CLOSE.md:578`; neither type signed. |
| R43-49 | IN PROGRESS | `PLACE-HEAD.md:70–72`; actual GRT/DRT checkpoint, no production export. |
| R43-50 | IN PROGRESS | `STACK-TOOLS.md:155` retracts arm A; full current exact verdict absent. |
| R43-51 | IN PROGRESS | `STACK-TOOLS.md:184` optional signed skip; fail-open/default path remains. |
| R43-52 | IN PROGRESS | `HEAD-ROSTER.md:2` D9 settled, strict spot repair outstanding. |
| R43-53 | NOT STARTED | No fresh one-writer disposition for cl622 arms. |
| R43-54 | IN PROGRESS | QC-CENSUS and QC-WIRE-COMBINE split work; QC-CL622B still carries bands and residual types. |
| R43-55 | IN PROGRESS | `QC-CL622B.md:13,32,34` actual look, placement failure and retry queue. |
| R43-56 | IN PROGRESS | In-plan q00 queued in `QC-CL622B.md:34`; q01 PG remains. |
| R43-57 | IN PROGRESS | `AUTO-CLOSE.md:579` exact SPEF retry IDs; no new verdict. |
| R43-58 | IN PROGRESS | `AUTO-CLOSE.md:580` slw_fw_v3 timing read, FF hold unverified. |
| R43-59 | DONE | `QC-CENSUS.md:4–7` reconciles previous readings and reports **2,004** exports. |
| R43-60 | IN PROGRESS | `QC-CENSUS.md:9` corrected verifier and sample fixes; full screen/sliver pending. |
| R43-61 | NOT STARTED | No release ruling on M10 die clocks. |
| R43-62 | IN PROGRESS | `SIGN-HQ.md:198`, T45-38, partial QC PG recovery. |
| R43-63 | IN PROGRESS | New disk symptoms, transfers stopped by exact ID, writer and cleanup closure absent. |
| R43-64 | IN PROGRESS | `FAIRSHARE-STATUS.txt` current snapshot, still large paused memory and prior earlyoom risk. |
| R43-65 | IN PROGRESS | Current caps within lines; no sustained verification across pressure events. |
| R43-66 | IN PROGRESS | `R43-TRIAGE-1211.tsv` attributes t68, fleet-wide attribution incomplete. |
| R43-67 | NOT STARTED | No newer exact zombie-t17 outcome. |
| R43-68 | IN PROGRESS | R42 guards restored; current WARN and tracked revert issue remain. |
| R43-69 | IN PROGRESS | `STACK-TOOLS.md:175–184` main commits; `DIE-S81-KV.md:266` runtime lag. |
| R43-70 | NOT STARTED | No current successful epyc14 cleanup-cycle receipt. |
| R43-71 | NOT STARTED | `UNIT-FAIL.md` lacks complete resolved intel2 scope ledger. |
| R43-72 | IN PROGRESS | Older relay removed; fresh duplicate hourly/waiter noise persists. |
| R43-73 | NOT STARTED | `QC-WIRE-COMBINE.md` contains future-looking PST stamps and mismatched chronology. |
| R43-74 | NOT STARTED | Milestones still end Dec 6. |
| R43-75 | IN PROGRESS | Headline policy in `PUBLISHED-COUNT.txt:12`; lane numeric gaps remain. |
| R43-76 | NOT STARTED | Agent `-` live rows and empty posts persist. |
| R43-77 | IN PROGRESS | Codex t11 handoff known, silent jobs and selected credit intake unresolved. |
| R43-C01 | IN PROGRESS | HEAD GRT and QC band evidence exist; production die witnesses absent. |
| R43-C02 | IN PROGRESS | **506** viewable, **62** aliases and exact hold cohorts; complete join absent. |
| R43-C03 | IN PROGRESS | Fresh DRC now establishes failures; exact dual-record and parent joins open. |
| R43-C04 | IN PROGRESS | `AUTO-CLOSE.md:579` hash-bound SPEF retries queued. |
| R43-C05 | DONE | R43 ledger attributes exact COL-CREDIT stops and t68 earlyoom. |
| R43-C06 | IN PROGRESS | Latest caps better; paused memory and admission policy remain unresolved. |
| R43-C07 | IN PROGRESS | `STACK-TOOLS.md:184` preflight; no unified gate-policy readback on dies. |
| R43-C08 | IN PROGRESS | `COUNTED-DB-SAFETY.md:2–6` partial guard audit with zero restores. |
| R43-C09 | NOT STARTED | `BLOCKERS.tsv:4–5` superseded/orphan exact-job disposition absent. |
| R43-C10 | IN PROGRESS | `KV-CHANNEL.md:16–25` diagnosis and partial section measurements. |
| R43-C11 | IN PROGRESS | `HEAD-FIX.md:134`; one spot re-site and differing `hd_spn_end` verdicts. |
| R43-C12 | IN PROGRESS | PC different-DB credit isolated; clock preservation and hub DRC still open. |
| R43-C13 | NOT STARTED | No complete R40/R41 cross-reference ledger. |
| R43-C14 | NOT STARTED | No dated four-die production witness plan. |

### R45 status table

The table covers all **93** reconciled rows and their Fable/Codex source IDs through the mapping in `R45-TRIAGE-1211.tsv`. For open execution rows **`ID?`** flags no verified active unit ID for the outstanding work, **`ETA?`** flags no usable ETA, and **`partial ID`** flags coverage of only part of the assigned scope. A script or owner decision uses its commit or decision record where available.

| ID | Status | Newest evidence and assignment gap |
|---|---|---|
| T45-01 | DONE | `PUBLISHED-COUNT.txt:7–9` includes `cla2a78701`; six strict withholds recorded. |
| T45-02 | NOT STARTED | 09:45 headline still **401**, strict **395** alternative. COORD decision outstanding. |
| T45-03 | IN PROGRESS | `QC-KITLESS-DRC.md:4–14`, `AUTO-CLOSE.md:578`; IDs present, **ETA?** under host stall. |
| T45-04 | NOT STARTED | `STAGE1-SERIES.tsv:196–224`; no per-die fresh-versus-lift feed. **ETA?** |
| T45-05 | IN PROGRESS | `oth-ubuntu-4193704-1796990919` named; serdes exact fresh closure absent. **ETA?** |
| T45-06 | DONE | `BLOCKERS.tsv:12` ties t15 to `82730a196782` and names pad-hit class. |
| T45-07 | IN PROGRESS | `S81-PAD-RESCAN.md`, **5/6** matched; sixth **ID? ETA?** |
| T45-08 | IN PROGRESS | `COL-CREDIT.md:379–380` corrects proxy and stands down six; real class still open, **partial ID ETA?** |
| T45-09 | IN PROGRESS | `S81-NO-RECORD.md:1` action table, no retire-set closure, **partial ID ETA?** |
| T45-10 | IN PROGRESS | Exact dispositions start in S81-NO-RECORD and COL-CREDIT; cross-die **partial ID ETA?** |
| T45-11 | IN PROGRESS | **506** viewable, **202** awaiting, pack queue not clearing, **partial ID ETA?** |
| T45-12 | IN PROGRESS | `COUNTED-DB-SAFETY.md:3–6` read-only canary, zero restores, **ID? ETA?** |
| T45-13 | IN PROGRESS | Five-host WARN confirmed, no approved guard decision or all-host join, **ETA?** |
| T45-14 | IN PROGRESS | `HEAD-LEP.md:9` live, `KV-HG2.md:5` staged, **partial ID ETA?** |
| T45-15 | NOT STARTED | **65/173** open/no-deck cohort remains, `MARKS-JOBS.tsv:14,16`, **ID? ETA?** |
| T45-16 | NOT STARTED | Latest hourly posts retain alternative headline. **ETA?** |
| T45-17 | NOT STARTED | Selected routed/signed hash join not supplied. **ETA?** |
| T45-18 | IN PROGRESS | PC evidence is separated by ODB in prior triage; current exact two-row proof incomplete, **ID? ETA?** |
| T45-19 | DONE | `HEAD-ROSTER.md:1` reports table, flags gaps; table itself absent in this copy. Production proof remains T45-21. |
| T45-20 | IN PROGRESS | Named HEAD/QC repair and closer runs exist; net rate zero in recent window. **Partial ID ETA?** |
| T45-21 | IN PROGRESS | `PLACE-HEAD.md:70–72` corrected launch after two fails; no readback/export, **ETA?** |
| T45-22 | IN PROGRESS | `STACK-TOOLS.md:184` preflight merged and tested in subset; fleet adoption/real replay **ETA?** |
| T45-23 | IN PROGRESS | `HEAD-TILE-HOLD.md:1` pick and launch; exact signed closure **ETA?** |
| T45-24 | IN PROGRESS | `HEAD-LEP.md:7–13` confirms v8h running; west exact fix **partial ID ETA?** |
| T45-25 | DONE | `HEAD-ROSTER.md:2` D9 ruling. Separate physical fix **ID? ETA?** |
| T45-26 | NOT STARTED | Other strict roster repairs remain unassigned as a set, **ID? ETA?** |
| T45-27 | IN PROGRESS | `QC-KEEPOUT.md:25–30` output census, frozen-net regression still absent, **ETA?** |
| T45-28 | IN PROGRESS | `AUTO-CLOSE.md:578` thaw NOT SIGNED and receipt candidate; fresh output check **partial ID ETA?** |
| T45-29 | IN PROGRESS | `STACK-TOOLS.md:155` retraction; new exact arm-A closure **ID? ETA?** |
| T45-30 | DONE | `STACK-TOOLS.md:184`, RULE-aware comparison on main `01d3acbad6ff`; real replay remains desirable for rollout proof. |
| T45-31 | IN PROGRESS | Optional signed-skip merged; stale-guide repair from brief lacks receipt, **ID? ETA?** |
| T45-32 | IN PROGRESS | `SIGN-HQ.md:200`, real parent validation outstanding, **ID? ETA?** |
| T45-33 | IN PROGRESS | Two band IDs plus combiner ID in posts; final results blocked, **ETA?** |
| T45-34 | IN PROGRESS | `QC-KEEPOUT.md:25,29–30` 0-hit census and equal netlist; SHA/DRC/timing still open, **partial ID ETA?** |
| T45-35 | IN PROGRESS | QC-MINKIT and QC-KEEPOUT reconcile archive coverage partly; **4/19** kits/census, final ECO **partial ID ETA?** |
| T45-36 | NOT STARTED | No current resume/disposition for paused QC replica roster, **ID? ETA?** |
| T45-37 | NOT STARTED | No controlled change to disk trigger/no-change reporting, **ETA?** |
| T45-38 | IN PROGRESS | `SIGN-HQ.md:198` PATH fixed for retry; complete PG output **partial ID ETA?** |
| T45-39 | IN PROGRESS | `QC-CL622B.md:32,34` arm failed and two queued, q01/sliver **partial ID ETA?** |
| T45-40 | NOT STARTED | M10 clock/signal populations await exact rule disposition, **ID? ETA?** |
| T45-41 | IN PROGRESS | `QC-CENSUS.md:4–9` denominator resolved, corrected checks sparse, **ID? ETA?** for rescreen. |
| T45-42 | NOT STARTED | No new full face/hold/DRV rerun for named kitless set, **ID? ETA?** |
| T45-43 | NOT STARTED | cl622 one-writer disposition absent, **ETA?** |
| T45-44 | IN PROGRESS | `DIE-S81-KV.md:222,240–264` width known; selected combined bind **partial ID ETA?** |
| T45-45 | IN PROGRESS | Exact Q classes and Q2/Q3 IDs; reset/no-candidate defects remain, **ETA?** |
| T45-46 | NOT STARTED | No exact affected-counted join for PVG_E/court/t60 growth, **ETA?** |
| T45-47 | IN PROGRESS | `S81-COLMERGE.md:45–51` arm A ID, B queued; **partial ID ETA?** |
| T45-48 | NOT STARTED | Tool wrap fix exists; selected production GRT rerun **ID? ETA?** |
| T45-49 | IN PROGRESS | Recovery dispositions and audit exist; newest named resumes lack raw receipts, **partial ID ETA?** |
| T45-50 | NOT STARTED | `AUTO-CLOSE.md:581–582` and paused t11 work; COORD capacity disposition outstanding. |
| T45-51 | NOT STARTED | No verified epyc14 plan restore receipt, **ID? ETA?** |
| T45-52 | IN PROGRESS | S81-WIDEN-BIND supplies SERDES rows in Q4; full resite cohort **partial ID ETA?** |
| T45-53 | IN PROGRESS | `MARKS-JOBS.tsv:15` names some, **12** without jobs in that cut, **partial ID ETA?** |
| T45-54 | NOT STARTED | No separated IQF positive and negative controls, **ID? ETA?** |
| T45-55 | IN PROGRESS | t60 DRT trend in triage, no export **ETA?** |
| T45-56 | NOT STARTED | `PUBLISHED-COUNT.txt:3` still pins-only; **15** pending, **ID? ETA?** for wider proof. |
| T45-57 | DONE | `KV-AREA.md:527,544` varF3 verifies **93** types with **4.0 µm** halo. |
| T45-58 | DONE | Tool and launcher parent-stamp guard recorded. Historical reports still fail lint. |
| T45-59 | NOT STARTED | No demonstrated nonempty transactional step-marker rule, **ETA?** |
| T45-60 | IN PROGRESS | varF3 ready, planning comparisons posted, **25** actual kit outcomes **partial ID ETA?** |
| T45-61 | IN PROGRESS | Grown-arm attempts have IDs; `KV-AREA.md:563–570` split failure, **ETA?** |
| T45-62 | NOT STARTED | No new exact TOKEN image for selected varF3, **ID? ETA?** |
| T45-63 | NOT STARTED | No paired release artifact with QC extra station resolved, **ID? ETA?** |
| T45-64 | IN PROGRESS | `KV-HG2.md:5`, `KV-CHANNEL.md:25` stages HG and localizes PV failure, **partial ID ETA?** |
| T45-65 | IN PROGRESS | PC kits have names and jobs; corrected actual look and bay join **ETA?** |
| T45-66 | IN PROGRESS | `KV-PVPC.md:97` gives approved triggers; exact held-wave edit evidence **partial ID ETA?** |
| T45-67 | NOT STARTED | No capacity disposition for far-from-closing PC stage 2, **ETA?** |
| T45-68 | IN PROGRESS | `KV-CHANNEL.md:16–25` constant retired as a live premise; failed measurements remain, **ETA?** |
| T45-69 | DONE | Narrow `796/447` in `KV-AREA.md:544`; grown-arm START remains T45-61. |
| T45-70 | DONE | Fresh complete varF3 PRE cited with **943 s** and launcher stop-switch correction in ledger. |
| T45-71 | IN PROGRESS | Earlier arm G exit fixed; `DIE-S81-KV.md:250` demonstrates recurrence in Q. Shared regression **ETA?** |
| T45-72 | IN PROGRESS | Narrow fork resolved, die site readback stale, **ID? ETA?** for full proof. |
| T45-73 | IN PROGRESS | R45 snapshot reduction recorded; no latest stable reserve, **ETA?** |
| T45-74 | NOT STARTED | Main promotion remains owner policy; no pinned-per-plan cross-host proof, **ETA?** |
| T45-75 | NOT STARTED | **1,728 GB** still resident paused in latest sample; no exact disposition ledger, **ETA?** |
| T45-76 | IN PROGRESS | epyc13 changes from apparent idle capacity to I/O incident; host recovery **ID? ETA?** |
| T45-77 | IN PROGRESS | Historical disk observations and brief EPYC8-DISK launch; direct latest samples and **ID? ETA?** |
| T45-78 | IN PROGRESS | Latest thread snapshot within printed caps; sustained proof **ETA?** |
| T45-79 | NOT STARTED | No validated false-DOWN watchdog fix, **ETA?** |
| T45-80 | NOT STARTED | No tracked-generator reversion fix shown, **ETA?** |
| T45-81 | IN PROGRESS | Exact t68 attribution exists; newest fleet kill ledger/t17 disposition **ID? ETA?** |
| T45-82 | IN PROGRESS | Named waiters identified; complete owner/process sweep **ETA?** |
| T45-83 | NOT STARTED | `LIVE-LANES.tsv` still has agent `-` and post-based false positives, **ETA?** |
| T45-84 | NOT STARTED | No proven change-only publishing disposition, **ETA?** |
| T45-85 | IN PROGRESS | Some IDs in MARKS-JOBS, several whole classes without execution, **partial ID ETA?** |
| T45-86 | IN PROGRESS | Exact PV/COL duplicate stops documented; broader cl622/t11/hd_tile conflict unresolved, **partial ID ETA?** |
| T45-87 | IN PROGRESS | D9 resolved; newest overall COORD queue absent, **ETA?** |
| T45-88 | NOT STARTED | Three supplied posts still empty, oversized files reported in B11, **ETA?** |
| T45-89 | NOT STARTED | `MILESTONES.md` still lacks stated production dates. |
| T45-90 | NOT STARTED | Timestamp and label issues persist in new posts, **ETA?** for enforcement. |
| T45-91 | IN PROGRESS | `CODEX3-HICHAIN.md:223,226`, partial adoption; silent-job and count intake **partial ID ETA?** |
| T45-92 | IN PROGRESS | COUNTED-DB-SAFETY and EXPLORER-PACKS audit parts; no archive identity join, **ETA?** |
| T45-93 | NOT STARTED | `EXPLORER-PACKS.md:205,209,211` three KV no-source rows lack recovery **ID? ETA?** |

## Replication outlook by die

- **S81 — ESTIMATE: high schedule risk.** Headline unit credits increased materially across the day, but the **106** still missing include a large dead/never-started cohort and **43** column rows assigned to COL-CREDIT. A legal current-plan bind, exact restoration/record pass, real CFG7 landing and one routed seam example control how much of the family can be copied. The next count gain alone does not retire the width or full-die route problem.
- **HEAD — ESTIMATE: shortest unit backlog, substantial integration risk.** The tile family, the LEP north stand-in and west one-end fix, plus DRC and spot replacements, determine the usable roster. The first repeatable production witness is the selected real roster through DRT and then full-die TT/FF/DRC.
- **QC — ESTIMATE: closest in unit routing, still exposed at tile-to-die handoff.** A validated combiner can reuse band work. It cannot create the missing half of a source-tile connection. The critical path is verified bands, fixed source opens, a real combined ODB, followed by strict timing and DRC with golden SDC.
- **KV — ESTIMATE: current pace is insufficient.** The narrow plan can seed examples now. Growth changes the bind and native stations, so the wide option needs its own valid evidence before adopting its siblings. A routed PV example and PC/HG/hub family proofs, fresh pair parameters and exact hold releases determine whether the **61** missing and **11** old-stack routes are recoverable in time.

## Required versus observed rates

**EXTRACTED** current populations use `STAGE1-SUMMARY.txt` and `PUBLISHED-COUNT.txt:3–10`. The first observed column is net tally movement from Dec 10 **09:40** to Dec 11 **09:45** (`STAGE1-SERIES.tsv:158,224`), normalized to a day and rounded. The last uses Dec 11 **00:42–09:45** (`:196,224`), also normalized. **ESTIMATE** required rates assume the end of Dec 31 PST, about **20.59 days** from the review. Observed signed rates include net lifts/swaps. There is no per-die fresh-sign throughput series, so the observed signed column cannot be used as a physical closure rate.

| Die | Stage 1 credited / target | Route gap, published / excluding old stack | Route needed/day, published / excluding old stack | Route observed/day, day / recent | Signed credited / strict | Signed target | Signed needed/day, published / strict | Signed observed/day, day / recent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S81 | 368 / 474 | 106 / 106 | 5.15 / 5.15 | 26.91 / 18.56 | 117 / 117 | Out of scope | — | 0 / 0 |
| HEAD | 32 / 32 | 0 / 1 | 0 / 0.05 | 0 / 0 | 29 / 28 | 32 | 0.15 / 0.19 | 1.99 / 0 |
| QC | 192 / 195 | 3 / 3 | 0.15 / 0.15 | 1.00 / 0 | 166 / 161 | 195 | 1.41 / 1.65 | 12.95 / 0 |
| KV | 116 / 177 | 61 / 72 | 2.96 / 3.50 | 7.97 / 13.26 | 89 / 89 | Out of scope | — | 0 / 0 |
| Active four, HEAD/QC sign-off scope | 708 / 878 | 170 / 182 | 8.26 / 8.84 | 35.88 / 31.82 | 195 / 189 for HEAD+QC | 227 | 1.55 / 1.85 | 14.95 / 0 |

**ESTIMATE:** KV’s favorable snapshot is concentrated in a single overnight step. The supplied R43 ledger reports only **+3 KV routed credits in its earlier 24-hour window**; the fresh versus intake split for the newest **+8** is unavailable. Treat the short-window rate as tally movement, and budget replication against verified exports. Separately, the required milestones are **four full-die detailed-route exports and two full-die sign-offs**. **EXTRACTED:** the bundle has **zero completed witnesses** in either category. Dividing these discrete dependencies into daily fractions would hide the lack of a qualified first run.

## What would make Dec 31 fail

1. S81 never binds a combined outline that has an owner-approved width and a usable reset, hop and SERDES geometry.
2. S81 column and service teams count intermediate routes faster than they can export and replicate a current CFG7-connected production example.
3. KV waits on the wide fork while split-copy RTL and reset binding remain broken and narrow examples fail to produce a transferable route.
4. HEAD finishes detail route on a stand-in roster and cannot substitute a verified LEP and `hd_tile` without another integration pass.
5. HEAD timing and spot repairs create new real DRC or hold failures on the exact database selected for the die.
6. QC merges bands with unverified inputs, inherits one-sided source opens, or never gets a combined wired database through physical checks.
7. HEAD and QC keep adding sign-off lifts and receipts while fresh extracted TT, internal hold, DRC and export closure remain flat.
8. epyc8 crosses its usable disk limit, epyc13 stays blocked at container creation, or paused jobs consume the memory needed for recovery.
9. Sweep or archive drift removes the only recoverable counted checkpoint while WARN and name-based resolution make the row appear available.
10. COORD leaves the production milestones, owner decisions and exact job ownership unresolved until there is no time to rerun a failed die.
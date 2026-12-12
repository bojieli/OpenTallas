# OpenTallas R47 independent closure review

**Review cut: Dec 11, 2026, approximately 13:00 PST.** The latest published count is **401 signed and 708 routed**. Withholding the seven signed databases already marked for fresh, real DRC gives **394 signed**, including **188 of 227 HEAD/QC units**. The series shows **12 hours 2 minutes** without signed growth and **4 hours 30 minutes** without routed growth. The bundle contains no completed production full-die detailed-route export and no full-die HEAD or QC sign-off. The four die exports and two die sign-offs remain the critical path. **EXTRACTED.** `lanes/PUBLISHED-COUNT.txt:2–12`, `lanes/STAGE1-SERIES.tsv:196,220–235`, `OWNER-RULES-1206.md:133`, `lanes/posts/PLACE-HEAD.md:70–73`, `lanes/posts/QC-WIRE-COMBINE.md:28–36`.

I used the supplied `hub` snapshot. **EXTRACTED** identifies a value in a supplied file or arithmetic on identified rows. Where a post cites an underlying host artifact, the post is the evidence available here. **ESTIMATE** identifies forecasts and projections. I identify briefing claims whose corroborating files are absent. Several posts have conflicting time-zone labels, so I used artifact identity and explicit superseding entries for technical status, and the dated tally series for rates. In the prior-review tables, **DONE** means the specific requested action has evidence, **IN PROGRESS** includes an evidenced partial result or active attempt, and **NOT STARTED** means the snapshot contains no execution evidence for that action.

## Problems and actions

### Count, booking and release evidence

- **R47-01 · HEAD/QC · Seven signed credits fail fresh DRC.** **EXTRACTED:** the four kitless QC failures are `slw_su_l1__clcc9d0155` **8**, `sle_su_l1__cl5ea486db` **9**, `sle_su_l1__clc6d66f5b` **32** and `slw_su_l0__cl1e5219ea` **8**. QC also has `slw_su_l1__cla2a78701` **11** and `slw_hc1__cl68f9248e__cle683a076` **9**. HEAD `hd_serdes` has **4**. This accounts for all seven published withholds. The kitless repair target `sle_su_l0__cl7a55c676` has **15** real markers and is outside the published withholding list. Its repair entry alone does not establish signed membership. **Dec 31:** the headline overstates demonstrated DRC-zero progress. **Owner:** RECORDS-HYGIENE, with COORD for presentation policy. Use the strict split in the deadline ledger and reconcile the additional repair target by selected ODB and record ID. `PUBLISHED-COUNT.txt:4–10`, `QC-KITLESS-DRC.md:4–13`, `SIGN-HQ.md:211–215`, `RECORDS-HYGIENE.md:247`.

- **R47-02 · HEAD · The selected `hd_ctl` raises an additional strict-count discrepancy.** **EXTRACTED:** the counted row selects record `b7abd9e2ff0e`, ODB `f0936b698c2c`. HEAD-FIX lists **8 real** on that same ODB, plus **126 of 163** spot failures. The old arm-A export `7c4833921757` also had **8 real**, but is outside the 401. Its pre-gate INDEX still says R-MINIMAL SIGNED. **Dec 31:** applying the same exact-SHA exclusion to `f0936b698c2c` would reduce the strict figures to **393 total, HEAD 27, HEAD+QC 187**, subject to checking the classifier artifact. **Owner:** RECORDS-HYGIENE. Verify the `f093…` classifier and add the counted-DB mark if confirmed. Correct discovery of the separate, pre-gate export at its consumers. `HEAD-FIX.md:96–97`, `RECORDS-HYGIENE.md:252`, `EXPORT-GATE.md:8–15`, `PUBLISHED-COUNT.txt:9`.

- **R47-03 · HEAD · The repaired `hd_ctl` has a receipt dependency.** **EXTRACTED:** `2504eecda99a` returned **584 total markers, 0 real** twice. The later run returned TT **−32.51 ps**, complete internal FF hold with **0** violators, and passing PG, short scan, face guard and SDC lint. The **−113.7 ps** boundary hold is parent work. The recorded verdict is **NOT SIGNED**, solely because route DRC was unbound in that run. SIGN-HQ cites the exact ECO report and fresh classifier. The briefing says receipt approval and re-sign followed. The supplied post ends at the pending decision. **Dec 31:** the usable replacement cannot yet be selected as a signed export. **Owner:** SIGN-HQ. Post the authenticated route receipt, re-sign result and selected replacement row from real files on the same SHA. `SIGN-HQ.md:216–217`.

- **R47-04 · HEAD/QC tools · EXPORT-GATE leaves historical and compatibility routes open.** **EXTRACTED:** `9d07bd37a6ac` requires SHA-bound fresh `drc_truth`, no error and zero real for new HEAD/QC signed exports. Failure can fall to routed if the routed predicate passes. `9adf054d35cc` adds conditional CLI exit **6** and checks available netlist-identity records. Indexed SHAs are skipped, old kits may print “not evaluated,” die context controls the CLI check, and the drain does not re-read instance count. **Dec 31:** a pre-gate or old-kit release can still be mistaken for a qualified selection. **Owner:** EXPORT-GATE. Back-test already-selected HEAD/QC exports, exercise old-kit and missing-die-context paths, and post the identity evidence used for each replacement. `EXPORT-GATE.md:2–15`.

- **R47-05 · All · The current/any-plan headline has a different denominator.** **EXTRACTED:** `495 current = 401 active + 94 parked HBM`; `639 any-plan − 495 current = 144` credits outside that current population. The hourly split is S81 `71+46`, HEAD `5+24`, QC `67+99`, KV `83+6`, HBM `90+4`. `413/520` VIS and `12` probes measure other populations. The active headline derives from the counter scan and selected stage-1 evidence and marks. The counter-source-failed alternative is **389** after **12** withholds, distinct from the strict-DRC alternative. Their intersection is unavailable. **Dec 31:** operators can overstate completion or subtract overlapping exclusions twice. **Owner:** RECORDS-HYGIENE for the tally, HOURLY-WRITEUP for display. Publish the active headline and a SHA-keyed exclusion join. `HOURLY-WRITEUP.md:406–417`, `OPS-WRITEUP.md:417–430`, `PUBLISHED-COUNT.txt:2–15`.

- **R47-06 · All · Tally movement hides fresh throughput.** **EXTRACTED:** the signed split stays `117/29/166/89` from 00:42 to 12:44. The early QC gain of **4** was current-plan intake with no same-window AUTOPILOT sign-off in the hourly accounting. The series first shows **708** at 08:14, so the briefing’s roughly 13-hour plateau applies to signed progress. **Dec 31:** use the recent zero signed delta and lack of fresh-sign attribution for capacity decisions. **Owner:** RECORDS-HYGIENE. Emit per-die fresh route, fresh sign, lift, swap and loss events with source SHA. `STAGE1-SERIES.tsv:194–235`, `HOURLY-WRITEUP.md:406–417`.

- **R47-07 · All · Name resolution does not establish a recoverable export.** **EXTRACTED:** `708 = 506 viewable + 202 awaiting pack`. The summary also reports **62 same-ODB donor aliases**, against **0** formal alias credits, and three KV no-source suspects in the pack queue. The explorer lookup was taken Dec 10 at 19:25. **Dec 31:** name-based lookup can mask an unavailable input to die assembly. **Owner:** EXPLORER-PACKS. Publish one selected record, ODB SHA, donor, readable source and pack status per unit, and resolve `kv_cland_w65_ew_43b80`, `kv_cland_w83_ew_4b021` and `qkd_pv_fin_s8_pin`. `PUBLISHED-COUNT.txt:3,12`, `STAGE1-SUMMARY.txt`, `EXPLORER-PACKS.md:205–213`.

- **R47-08 · S81 · The gap audit omits part of the release denominator.** **EXTRACTED:** the summary has **106** open S81 rows and the 12:20 audit has **91**. The other dies agree numerically, making the active discrepancy **170 vs 155**. The retire request lists **15** DSDV arm/unit dispositions, including a named successor. That equal cardinality does not prove the sets match. **Dec 31:** omitted required types do not get a route or an ETA. **Owner:** PLACE-S81-DSDV for rebuilds, RECORDS-HYGIENE for the join. Enumerate missing exact keys and attach each successor or live rebuild. `STAGE1-SUMMARY.txt:1–19`, `GAP-AUDIT/GAP-UNITS.tsv:1–2` and row counts, `S81-RETIRE-REQUEST-1211.tsv:1–16`, `OWNER-ALIAS.tsv:9–10`.

- **R47-09 · S81/KV/QC · The “43 routed with no record” class is wrong.** **EXTRACTED:** RECORD-BOOKING read **44 candidates** in its earlier cut and found **one** missing record, `pv5c8f2166` `9b380a23c667`. That route had router DRC zero and subsequently showed **8 M5 shorts** and passing PG during backfill. Count delta **0**. The newer audit still puts **44 rows** in the old class by my row count, **34 S81, 8 KV, 2 QC**. The booking note’s approximate subgroup totals are not an exact partition. Copy mtimes and inherited `5_2_route.json` contributed to the original false premise. **Dec 31:** dozens of repairs would be scheduled as clerical work. **Owner:** RECORD-BOOKING. Reclassify each audit row using final route log, process, record, selected SHA and physical verdict. `RECORD-BOOKING.md:3–16,52–58`, `GAP-AUDIT/GAP-UNITS.tsv`, `AUTO-CLOSE.md:588`.

- **R47-10 · S81/KV · The routed-failure ledger mixes observed and inherited classifications.** **EXTRACTED:** ROUTED-FAILS lists tap pads, isolated PG opens, PG opens plus shorts, KV macro landings and hub shorts, older timing-plus-overlap records, and die-bay failure. The stated **31** is the high end of its table because tap-pad class A is **14–15**, and D/D2 are one family of issue in the six-class summary. Some entries rely on booking text. The lane’s two repair copies have local tap clearance, with the full stage-1 record pending. The posts also disagree on whether example source hashes were selected or merely matched their original records. **Dec 31:** neither local window DRC nor the cohort headline is sufficient to lift a row. **Owner:** ROUTED-FAILS. Join exact selected hashes, separate stage-2 timing from stage-1 overlaps, and release the tap-pad family only after the full-DB record. `ROUTED-FAILS.md:1–36`, `RECORD-BOOKING.md:55–57`.

- **R47-11 · All · Marks and job tables disagree after ownership edits.** **EXTRACTED:** **328** routed and **280** signed are unmarked. Overlapping marks include **153** layout replacements, **91** keepouts, **18** slot mismatches, **15** missing bay readbacks, **12** old-stack routes, **4** unchecked slots and **2** unverifiable signed hold gates. The summary’s shorter KV old-stack list names only **6** of the **11** identified in the published list. MARKS-JOBS still says no running old-stack job and no die-obligation job while the new HG example covers part of the risk and other work lacks exact linkage. The equivalence rows conflate pending proof with a true failure even though the current count has **0** known inequivalences. **Dec 31:** a claimed owner can hide a missing job. **Owner:** RECORDS-HYGIENE. Regenerate mark-to-job rows from the same count snapshot and owner overrides, with scope, exact DB, fix ID and ETA. `PUBLISHED-COUNT.txt:6,11,16–32`, `STAGE1-SUMMARY.txt`, `MARKS-JOBS.tsv:2–20`, `RECORDS-HYGIENE.md:253`.

- **R47-12 · All · Block-pin scans have a coverage hole.** **EXTRACTED:** **693/708** have pins-only scans, **15** pending. Holds include **20** genuinely shorted databases and **105** CFG7-clock-open databases. The old QC die zero-short observation used **0 wired nets** out of **1,468,679**, and the HEAD result used abstracts. **Dec 31:** a check can pass with expected pins, real metal or routed nets missing. **Owner:** TOOL-CHECKS. Give the independent coverage check its own lane. Require expected and inspected pins, wiring coverage, actual metal, PG, all-layer shorts and exact SHA for selected die witnesses. `PUBLISHED-COUNT.txt:16`, `STAGE1-SUMMARY.txt`, `BLOCKERS.tsv:10,14`, `HEAD-FIX.md:134`.

### HEAD

- **R47-13 · HEAD · The full-die run still uses provisional inputs.** **EXTRACTED:** T3 reports **52,696** globally routed nets and a DRT-ready checkpoint. Two launches failed on `DRT-0509` before useful detail work. Corrected epyc14 arms remained at “Reading design” in the last PLACE-HEAD check. T4’s roster contains an `hd_lep0N` stand-in, and the supplied T5 candidate list predates the clean `hd_ctl` repair. **Dec 31:** the unit tally of **32/32** does not produce a production die. **Owner:** PLACE-HEAD for DRT, DIE-ASSEMBLY for roster. Issue a unit and checkpoint status for each live arm, and start the production route on a named, hash-bound roster as soon as its physical inputs are ready. `PLACE-HEAD.md:70–73`, `HEAD-ROSTER.md:1`, `DIE-ASSEMBLY.md:221–235`.

- **R47-14 · HEAD · The north LEP still owes a current-stack replacement.** **EXTRACTED:** v8h had **110** outstanding violations at its last substantive observation, v8g was paused, and the selected north LEP route is old stack. The v8h trend was not independently confirmed in the post. **Dec 31:** HEAD die replication still depends on a substitute or a late roster change. **Owner:** HEAD-LEP. Read current DRT artifacts and record the first qualifying late-stage and exported ODB, with spot and PG readback. `HEAD-LEP.md:7–13`, `RECORDS-HYGIENE.md:254`.

- **R47-15 · HEAD · West LEP hold and real DRC must converge on one DB.** **EXTRACTED:** `e9e0bb1d8cf1` is unpadded, with **10 real markers** and the separate timing observation TT **−38.37 ps**, hold **−5.70 ps** at **one** end. Its repair unit is `oth-ubuntu-593665-1797019171`. The counted west route is `b51199abd078`, unsigned. The pad trial initially opened PG rails until filler restoration. **Dec 31:** either ECO can change the other arm’s physical or timing evidence. **Owner:** HD-LEP0N-REAL10 for the DRC arm, HEAD-FIX for the pad. Nominate one output writer, chain the pad and DRC changes by SHA, remeasure both gates and book the final export. `HD-LEP0N-REAL10.md:2–6`, `HEAD-FIX.md:138–165`, `AUTO-CLOSE.md:578`, `RECORDS-HYGIENE.md:254`.

- **R47-16 · HEAD · `hd_tile` has split hold, DRC and roster candidates.** **EXTRACTED:** the selected hold arm `d6badc81788f` has **4 real markers** and **2,855** internal hold violations at **−178.59 ps**. The pick differs from the roster ODB and other trial bases. **ESTIMATE:** the inherited inventory assigns this family **609 of 851** tiles. **Dec 31:** replicating a hold-only repair can propagate a physical defect across most of the die. **Owner:** HEAD-TILE-HOLD. Assign the independent four-marker repair its own lane and converge DRC, hold, spot and pin evidence on one tile before die substitution. `HEAD-TILE-HOLD.md:1`, `HEAD-FIX.md:121,127,134`, `HEAD-ROSTER.md:1`.

- **R47-17 · HEAD · `hd_spn_end` evidence transfers between incompatible candidates.** **EXTRACTED:** `22d9b123…` has **4 real** and **34** strict spot hits. `6771b4afd026` was signed on a bound DRC receipt. A newer AUTO-CLOSE result still has **916** internal ends at **−88.87 ps** on its own arm. **Dec 31:** a timing result or a spot fix on one arm cannot qualify another. **Owner:** HEAD-FIX. Read the selected SHA’s fresh DRC and spot list, and record each competing arm’s disposition. `HEAD-FIX.md:134`, `AUTO-CLOSE.md:578,586`.

- **R47-18 · HEAD · The `hd_serdes` spot repair and DRC repair remain separate.** **EXTRACTED:** the D9 census has **808** signal-wire spot hits and **360** strap-only sites. D9 permits the strap relaxation. The four-real DRC set includes an M6 macro-view marker, and the recorded serdesflip ECO was refused. **Dec 31:** neither the legalizer nor a signal-only reroute proves final sign-off. **Owner:** HEAD-FIX for DRC, with a separate spot lane under the Dec 11 ownership rule. Post the D9-selected SHA, fix the macro-pin and signal geometry, then rescreen the combined output. `OWNER-RULES-1206.md:132`, `HEAD-ROSTER.md:2`, `HEAD-FIX.md:123–125,135`, `RECORDS-HYGIENE.md:235,240`.

- **R47-19 · HEAD · The rest of the roster and small ECO refusals lack a disposition ledger.** **EXTRACTED:** HEAD-FIX lists **12** retained types with strict spot failures. Examples are `hd_spn` **414/436**, `hd_host_w` **180/231** and `hd_ctl_e` **6/17** on the cited lists. HEAD-ROSTER flags census discrepancies, and `AUTO-CLOSE` posts two `hd_host_e` failures. The briefing’s later `hd_ctl_e` and small-arm refusal set lacks a matching exact-unit ledger in the snapshot. **Dec 31:** the final roster can depend on candidate substitutions that nobody has qualified. **Owner:** HEAD-ROSTER. Assign the independent spot rebuild lane, and publish each refusal, replacement SHA, owner and next phase. `HEAD-FIX.md:128,131–135`, `HEAD-ROSTER.md:1–2`, `AUTO-CLOSE.md:583–586`.

- **R47-20 · HEAD · `hd_mesh` and `hd_mesh_e` can be confused.** **EXTRACTED:** `hd_mesh_e` `19b42862ae4e` has **5 class-A** and **0 real**. The `hd_mesh` closer on `ada281f28eab` failed with **15,929** hold ends, and a separate marker ECO names `fc0e0d70a653`. **Dec 31:** substituting the neighbor’s verdict can select an unsigned mesh. **Owner:** HEAD-FIX. Put both unit names, roster SHAs, exact closer inputs and fresh verdicts in the roster handoff. `SIGN-HQ.md:198–199`, `HEAD-FIX.md:132–133`, `AUTO-CLOSE.md:577–578`.

- **R47-21 · HEAD/QC · Parent hold remains integration work.** **EXTRACTED:** the owner assigns input-port hold to the parent. Examples include **7,516** input-port starts on repaired `hd_ctl`, **4,335** on one `hd_spn_end` arm and **−110.26/−80.74 ps** on QC kitless records. The parent-buffer method has no production validation in the bundle. **Dec 31:** correctly passing block internal hold can coexist with a failing die. **Owner:** SIGN-HQ. Give the parent repair its own integration lane and validate on real selected sender/receiver views before running the final die corners. `OWNER-RULES-1206.md:10`, `SIGN-HQ.md:198–200,217`, `AUTO-CLOSE.md:578`.

### QC

- **R47-22 · QC · The combined seven-band ODB has open clocks.** **EXTRACTED:** SHA `04fe14242f03c…` has **441 open clock nets**, **401** from band inputs and **40** spanning a bridge. **619/659** bridged nets are connected. The later probe sees a shape on each side of all **40** open bridges. A floating tile stub can satisfy that probe. The checks-only report’s zero band-net totals are inapplicable. **Dec 31:** seam bridging cannot substitute for terminal-to-terminal clock continuity. **Owner:** QC-CLOCK-GAPS for tile routes, QC-WIRE-COMBINE for bridge and check evidence. Trace the opens to exact source-tile terminals and rerun the combined connectivity check. `QC-WIRE-COMBINE.md:28–36`.

- **R47-23 · QC · The seam screen is narrower than die DRC.** **EXTRACTED:** the seven-band check found **0** shorts under its seam-neighborhood predicate and **54 M12** spacing rows across **14** net pairs. The post uses a **0.36 µm** spacing rule and has no EOL table verification. The spacing rows are away from bridge seams. **Dec 31:** labeling the sample clean would hide spacing and unscreened full-die geometry. **Owner:** DIE-QC. Commission independent full-ODB PG, connectivity and all-layer DRC on the production merge, including actual M12 rule provenance. `QC-WIRE-COMBINE.md:28–36`.

- **R47-24 · QC · Band launch and input verification diverged.** **EXTRACTED:** band 16–17 had **93/93** verified inputs, band 18–19 launched with **100/107**, and larger staged bands lost transfer or host access. The real seven-band replay advances the methodology, with no production coverage proof for the remaining bands. **Dec 31:** stale or unverified inputs can force a whole merge rerun. **Owner:** QC-CL622B. Close the seven outstanding file hashes explicitly and hand every released band to the combiner with its manifest, output SHA and connectivity summary. `QC-CL622B.md:33–36`, `QC-WIRE-COMBINE.md:28–36`.

- **R47-25 · QC · Tile verification is sparse and historical checks can pass on the wrong DB.** **EXTRACTED:** the census reconciles **2,193 materialized**, **2,005 routed**, **2,004 exported**, **180 held**, and **1,164 deleted `region.odb`**. Only **27** used the corrected all-layer predicate in the cited **294** checked cohort. The historical **2,194** count lacks a demonstrated extra tile identity. **Dec 31:** full-die assembly can inherit sliver or PG defects missed by old tile PASS rows. **Owner:** QC-CENSUS. Assign the independent rescreen, publish per-tile selected hashes, and work the sliver cases in parallel. `QC-CENSUS.md:3–11`, `DIE-QC.md:321–337`, `BLOCKERS.tsv:10,14`.

- **R47-26 · QC · Residual routes have distinct causes and incomplete ownership.** **EXTRACTED:** the latest gap lists `sle_ctl__cla4f6f12f` under QC-CL622B, `cbf_q00_s2` under NONE despite the lane’s in-plan work, and `slw_su_c__cl19bb38ef` under ATTEND. `sle_ctl` hit `DPL-0033` on **9,078** cells after its halo change. `cbf_q01_s2` still has an unresolved PG path. **Dec 31:** the last three routing gaps and the sliver’s assembly defects need explicit execution owners. **Owner:** QC-CL622B for its existing arms, QC-PLACE for placement. Assign independent residual and PG work to separate lanes with route and readback IDs. `GAP-AUDIT/GAP-UNITS.tsv`, QC rows, `QC-CL622B.md:12–13,32–36`, `RECORDS-HYGIENE.md:253`.

- **R47-27 · QC · Keepout ECO can leave frozen-net crossings.** **EXTRACTED:** QC-KEEPOUT’s first clean claim came from a hard-linked but SHA-unverified copy. Its later two recounts match **47→0** on the edited example, while SIGN-HQ shows **9** real DRC markers unchanged box-for-box. AUTO-CLOSE documents keepouts failing to hold in ECO, especially where a crossing net is outside the rip/thaw set. **Dec 31:** an obstruction declaration or IMPROVED return can pass while a forbidden shape survives. **Owner:** QC-KEEPOUT for the cohort, TOOL-CHECKS for a separate frozen-net regression. Verify full output census on the selected SHA and use a seeded crossing that the check must detect. `QC-KEEPOUT.md:25,36–41`, `SIGN-HQ.md:213–215`, `AUTO-CLOSE.md:578`.

- **R47-28 · QC · Two lanes are editing `clc6d66f5b` independently.** **EXTRACTED:** the keepout arm names **310** hits and a separate kitless repair targets **32 real** DRC markers. `real_first` exposes only **20**, and the initial rip list comes from that capped view. **Dec 31:** competing outputs can regress one repair, and unsurfaced markers can survive both. **Owner:** QC-KITLESS-DRC to write the DRC repair, QC-KEEPOUT to take the resulting SHA. Record one writer and order, obtain the uncapped classes and rerun full checks after both edits. `QC-KITLESS-DRC.md:8,14`, `QC-KEEPOUT.md:21–30,37–41`.

- **R47-29 · QC · Availability of SDC files is being conflated with golden provenance.** **EXTRACTED:** local metadata showed **4 golden of 19**, QC-MINKIT reported **14** without SDC on reachable hosts, and QC-KEEPOUT reports **19/19** with exact-export `6_final.sdc`. These searches have different storage scope. The keepout post calls an archived post-route SDC golden and flags a different-SHA FF overlay. The newer sibling batch records the post-route provenance and forced NOT SIGNED. **Dec 31:** recovery can proceed for routing, while sign-off needs a trusted basis. **Owner:** QC-MINKIT for its kit work and a separate provenance lane for the audit. Publish ODB, SDC and overlay hashes and who can access each archive. `QC-MINKIT.md:4–12`, `QC-KEEPOUT.md:26–41`, `STACK-TOOLS.md:178–183`.

- **R47-30 · QC · Kitless reruns still need complete FF, face, clock and PG evidence.** **EXTRACTED:** kitless counted records showed `release_qualified=false`, face and clock checks unrun and some DRV failures. The PG retry stands at **95 PASS of 128** in the last substantive fresh PG update. Two shadow PG/DRC posts are empty. **Dec 31:** a DRC recheck alone cannot recover signed eligibility. **Owner:** SIGN-HQ. Reassign the independent PG and face/FF cohorts by exact SHA and publish completed result rows over the full selected roster. `RECORDS-HYGIENE.md:152`, `SIGN-HQ.md:198–211`, `AUTO-CLOSE.md:579–580`, `SIGN-HQ-PG.md`, `SIGN-HQ-DRC.md`.

- **R47-31 · QC · M10 clocks and M10 signals need separate dispositions.** **EXTRACTED:** the carryover ledger identifies **124** M10-clock tiles and a distinct **125** M10-signal cohort. The owner’s stack puts die clock/reset on M12/M13, with M10/M11 block signals allowed as an exception after a physical fix attempt. **Dec 31:** private layer experiments cannot silently select the production cohort. **Owner:** STACK-TOOLS. Have DIE-QC enumerate exact exported hashes and route the clock rule and signal exceptions through the correct owner decisions. `R45-TRIAGE-1211.tsv`, T45-40, `OWNER-RULES-1206.md:75–98`.

### S81

- **R47-32 · S81 · Die growth already exceeds the recorded width decision.** **EXTRACTED:** the die map is **34.24032 × 25.98048 mm**, with **115 of 403** types changed, against an accepted **33.90 × 26.53 mm** candidate and recorded **34 × 28 mm** cap. **ESTIMATE:** if PVG_E adds **0.6 mm** directly to width, the map reaches about **34.84 mm before any additional court growth**. The brief gives that increment and earlier posts discuss other court projections. The combined map is absent, so the increments cannot be assumed additive in the selected design. **Dec 31:** coupled geometry can invalidate kit fit, windows, reset and the counted roster. **Owner:** DIE-S81-KV. Produce one combined die map and exact changed-counted intersection for COORD’s width decision. `DIE-S81-KV.md:153,222,238–242`, `OWNER-RULES-1206.md:132–133`, `R42-TRIAGE.md:117`.

- **R47-33 · S81 · G0 completion and strict bind are different milestones.** **EXTRACTED:** chain Q exited `0` while G0 and bind each had **11 errors**. Q3 reduced G0 to **7** and still had **11** bind errors. Q5 reached **0 G0** after hopfix and long-reset tools, then bind unit `oth-ubuntu-3363632-1797013489` received SIGKILL. Q6 moved to epyc8. OOM attribution is unconfirmed. **Dec 31:** advancing from a false green would spend the die-route window on an unbound input. **Owner:** DIE-S81-KV. Publish Q6 child return codes, G0 and strict-bind reports, plan/sidecar SHA and durable completion markers. `DIE-S81-KV.md:250,268–275`, `S81-HOPS-RESET.md:1–7`.

- **R47-34 · S81 · Collector egress failures read a stale sidecar root.** **EXTRACTED:** a debug bind on t36/t38/t39/t40 uses the plan tree with stale tap-indexed `collector_root_node`. The earlier `RT.for_type` theory is withdrawn. On t36 the example root choice changes the measured leg from about **1,258 to 281 µm**. The proposed fix checks equal depth and legal egress, with **5** tests reported and a real bind replay underway. **Dec 31:** progressing with an offline egress PASS can leave the actual bind blocked. **Owner:** S81-EGRESS-BIND. Complete the Q5/Q6 replay and hand the exact tool and sidecar to DIE-S81-KV. Instrument KV separately before carrying over the diagnosis. `S81-EGRESS-BIND.md:2–6`, `DIE-S81-KV.md:268–275`.

- **R47-35 · S81 · Leaf overflow fixes have yet to produce a transferable routed example.** **EXTRACTED:** S81-GRT-OVERFLOW posts `m52d`, `m22a` and `m22d` in bind. t46 has a measured gap only and waits on the pair. t60 has falling route violations in prior records, without a selected exported result in the bundle. The GRT wrap guard is absent from the die-trial consumer. **Dec 31:** the large leaf and service cohorts still need real placement, valid congestion numbers and exports. **Owner:** S81-GRT-OVERFLOW for the corridor variants, PLACE-S81-LEAF for production kits. Read GRT and DRT results on the same promoted plan, and wire wrap detection into die reporting. `S81-GRT-OVERFLOW.md:44–51`, `BLOCKERS.tsv:18`, `R45-TRIAGE-1211.tsv`, T45-48,55.

- **R47-36 · S81 · Six previously alleged hidden-pad defects were measured clean.** **EXTRACTED:** final exact-ODB rescans on all **6** columns show **0 PG and 0 tap hits**, including `pv082a7609` `ea38af232356`. The earlier tap/pin pre-route proxy was the wrong evidence for routed metal. The obligation wording was changed before all independent rescans returned, and the shared commit identity prevents author attribution. **Dec 31:** false-positive rework consumes route slots, while weak provenance can hide real changes. **Owner:** S81-PAD-RESCAN for the evidence, RECORDS-HYGIENE for the writer. Join the six final results to the actual selected hashes and publish the mark history separately from genuine replacement obligations. `S81-PAD-RESCAN.md:26–34`, `RECORDS-HYGIENE.md:244–245`, `COL-CREDIT.md:379–380`.

- **R47-37 · S81 · t15 has real counted pad collisions and a separate mechanism.** **EXTRACTED:** `82730a196782` shows **417 M8 hits**, **394 PG sites and 23 taps**. The kit lacks die-spot reservation, and report mode did not block credit. `leafup_o0` accounts for only **45**, so the initial sample did not describe the full defect. **Dec 31:** PG or reset landings can conflict on the assembled die even when block route credit stands. **Owner:** PLACE-S81-LEAF for t15. Commission the independent reservation census of selected S81 kits, then rebuild t15 with real reservations and a full boundary scan. `S81-PAD-RESCAN.md:29–34`, `RECORDS-HYGIENE.md:240–242`, `BLOCKERS.tsv:13`.

- **R47-38 · S81 · Column composition lacks a production seam witness.** **EXTRACTED:** **65 of 173** counted column rows have provisional CFG7 open-pin marks and **173** lack a valid merged deck. The two seam arms include a spread example and a bounded-congestion/DRT diagnostic. Tile-abstract trials timed out while paused, and the freed-layer short control was not run despite real M8 PG. **Dec 31:** S81 sign-off is out of scope, while connected CFG7, blocks and PG remain essential for an assembled route. **Owner:** S81-COLMERGE for the seam, TILE-ABSTRACT for the independent metal proof. Require actual pin-metal landings, all-layer shorts and a powered seam DRT witness before copying it. `S81-COLMERGE.md:45–78`, `TILE-ABSTRACT.md`, `STAGE1-SUMMARY.txt`, `MARKS-JOBS.tsv:14–18`.

- **R47-39 · S81 · PG islands and M5 sliver shorts need separate remedies.** **EXTRACTED:** ROUTED-FAILS class B names **five** island cases already assigned to S81-PG-REPAIR. Class C adds **three** examples with **178–184** VDD/VSS shorts and unpowered macros. Repairing the supply island leaves the repeated M5 sliver problem. The class-C handoff names S81-SLIVER-SHORTS and says work is untouched. **Dec 31:** replicating the island-only remedy can leave structural shorts. **Owner:** S81-PG-REPAIR for islands, S81-SLIVER-SHORTS for macro geometry. Compare actual macro metal and view, and run full VDD/VSS checks after both changes. `S81-PG-REPAIR.md`, `ROUTED-FAILS.md:7–8,23,35`.

- **R47-40 · S81 · Service/DSDV recovery still mixes supersession, physical defect and execution state.** **EXTRACTED:** the latest 91 audit rows include **46 DEAD, 13 NEVER-STARTED, 4 PAUSED and 28 RUNNING**. These are audit states and include mislabeled failed-record candidates. S81-DEAD-RESUME recorded t47 and t54 resume units. t35/t34 stale banks and the t65 self-waiver remain, and `S81-SVC-PLANROWS.md` is empty. **Dec 31:** stale arms can restart while necessary court/relay placement rows have no executable kit. **Owner:** PLACE-S81-SVC and S81-SVC-PLANROWS for their own scopes. Split superseded IDs from physical work, put actual placed-bank readback behind any waiver, and publish required DSDV successors. `GAP-AUDIT/GAP-UNITS.tsv`, `S81-DEAD-RESUME.md:33–36`, `S81-WIDEN-BIND.md`, `S81-SVC-PLANROWS.md`, `RECORDS-HYGIENE.md:248–253`.

### KV

- **R47-41 · KV · The wide die is a live fallback with unresolved production binding.** **EXTRACTED:** grown G/G2a/G2b measure about **20.08 × 29.05/30.55/32.05 mm** within **26 × 33 mm**, with zero on their stated static G0 checks. `kv_arm_republish.py` is on main `ce4a596f87` and the reported offline sequence clears several PRE classes. Strict binding still exposes two missing native split-copy crossings at `hroot_ES` in the cited probe and a separate `kv3_pc_v3__i1` signature problem. The briefing’s `48→32→4→3` strict-error sequence lacks a complete matching log in the snapshot. **Dec 31:** a wide plan selected from G0 alone changes the family replication basis without a bound release. **Owner:** KV-AREA-HUB for bind, with a separate split-netlist lane. Publish per-arm bind reports, native endpoints and sidecar identities, then select the narrow example path or wide production path explicitly. `KV-REFLOW.md:12–20`, `KV-AREA.md:563–570`, `OWNER-RULES-1206.md:133`.

- **R47-42 · KV · PRE and step receipts are vulnerable to inherited success.** **EXTRACTED:** varH/D/V carried copied `pre.json` and `pre.done` from the e17 plan. The first varF2 PRE-only run stopped at tapname via `EX_STOP_AFTER`. A genuine later PRE exposed stale `763/414` versus `796/447`, and varF3 has a substantive **943 s** PRE with historical parent-stamp lint still flagged. An offline zero-finding subset omits native-station binding. **Dec 31:** resume automation can inherit a false pass and hide the actual restart point. **Owner:** KV-AREA-HUB for its chain, TOOL-CHECKS for a separate negative-control lane. Bind every nonempty final receipt to plan, sidecar, runtime and completed stage, and test stale PRE, early stop and failed child exit. `KV-AREA.md:359,375,439–466,526–544`, `KV-REFLOW.md:18–20`, `R45-TRIAGE-1211.tsv`, T45-58–59,69–71.

- **R47-43 · KV · varF4 launch retries expose host capability gaps.** **EXTRACTED:** intel3 lacks usable `bwrap`; a copied binary hit user-namespace permission denial. epyc14 also lacks `bwrap`, and epyc7/epyc10 were the checked compatible hosts. The briefing reports **33 types**, three failed launches and the fourth at prepass1. The supplied raw posts do not establish that full sequence. **Dec 31:** serial retries delay the release of repaired PV/HG/hub kits. **Owner:** KV-AREA-HUB. Pin the eligible host and tool image in preflight and post the active chain ID, last good state and plan/sidecar SHA. `KV-AREA.md:598–608`, `KV-HG-REBUILD.md:15–18`.

- **R47-44 · KV · Clock-landing band geometry has moved ahead of real placement proof.** **EXTRACTED:** off-margin repair `ec8befbc85a7` and halo repair `9ebc5881d782` are reported on main. The plan scan finds **126 of 2,529** bands in violation over **28 types**, with **78** clips and **48** re-seats. The earlier off-margin screen flags **52 of 93** types. Its `0.8074` need ratio comes from one logged case, and the plan screen omits real row availability, PG and reset/collector sites. **Dec 31:** a static repair can still fail `3_3` or exhaust area after PDN. **Owner:** KV-CLAND-BAND. Validate the generator output on a real PV and HG kit at `3_3`, then check hub_C’s independent in-margin undersizing. `KV-AREA.md:598–602`, `KV-CLAND-BAND.md:8–31`.

- **R47-45 · KV · HG’s launched example is diagnostic and old-stack obligations remain.** **EXTRACTED:** `kv3_hg_v1p5` `oth-ubuntu-1251070-1797016372` launched on intel3 from narrow varF3 with hand-patched bands. It lacks `die_bays_halo.json`. The other live `kv3_hg_v3` has stale varH lineage. The published KV count still includes **11** old-stack routes. **Dec 31:** the diagnostic example cannot itself retire the production HG backlog. **Owner:** KV-HG-REBUILD. Use its placement result to validate the cause, generate a canonical halo-clear kit, and attach a dated current-stack rollout list. `KV-HG-REBUILD.md:13–20`, `KV-DEAD-RESUME.md:80`, `PUBLISHED-COUNT.txt:18,25,28`.

- **R47-46 · KV · PV geometry still fails and the channel audit repair has a narrow scope.** **EXTRACTED:** PV2 had **66 fresh real** candidates and its ECO increased router markers **54→773**. The same corridor has measured **17.50 µm** width against a cited **43.2 µm** need for PVG_D/E. The PVG_A/B/C measurement failure came from a slash in the generated pathname and the repair landed at `b410bfd2cec`. Historical R0/R1 claims were not supported by the old macro-bbox code. **Dec 31:** recovering the measurement script does not widen a channel or fix macro-pin landing geometry. **Owner:** CHANNEL-AUDIT-REPAIR for the measurement, PLACE-KV for real layout. Rerun A/B/C on their current ODBs and assign the independent PV generator/landing repair. `KV-CHANNEL.md:9–25`, `CHANNEL-AUDIT-REPAIR.md:1–2`, `STACK-TOOLS.md:189–191`, `PLACE-KV.md:244` and subsequent PV entries.

- **R47-47 · KV · PC, hub and PV proofs still mix wrong closures and stages.** **EXTRACTED:** PC’s edited-bay PASS removed **29 bays**, some reviews used numbers only at `3_place`, and the PC PASS used a different DB from the clock-wire-loss case. Conflicting M8/M9 declarations were recorded. The KV macro-landing class has three PC examples with **24 shorts and four suspicious opens apiece**, and hub_Wo has **3 shorts**. **Dec 31:** a route that uses a different bay set or loses clock metal cannot qualify a sibling. **Owner:** KV-PVPC. Use the actual ODB/DEF and density and pin-face images, verify effective layers, identical bays and clock preservation, then hand off a selected powered export. `KV-PVPC.md:85–101` and LAYERS entries, `KV-AREA.md:546–561`, `ROUTED-FAILS.md:9–10,24`.

- **R47-48 · KV/QC · Holds and pair parameters still block replication.** **EXTRACTED:** KV’s **61** audit rows are **24 DEAD, 16 PAUSED, 12 NEVER-STARTED, 7 RUNNING and 2 QUEUED**. Nine are paused in CTS. The older **83-hold** ledger has a broader population. **2** counted routes carry default parameters, and TOKEN’s positive pair image cited in MARKS-JOBS is tied to an older plan. A mutant passed a wide-pair test. **Dec 31:** a route-ready family can remain held, and the chosen QC/KV pair can carry an untested contract. **Owner:** KV-PVPC for wave rows, TOKEN for the pair. Publish exact held-row edits and an as-bound pair image with a negative control that detects the missed mutant. `GAP-AUDIT/GAP-UNITS.tsv`, KV rows, `KV-PVPC.md:54,97`, `MARKS-JOBS.tsv:20`, `TOKEN.md`, Dec 11 wide-pair entry.

### Flow, fleet and ownership

- **R47-49 · Flow policy · Later-stage receipt checks still interfere with route work.** **EXTRACTED:** owner rules put stage-1 physical proof first and make latency, equivalence and parent-port hold advisory at that stage. The S81 p3 retry hit `KW_PREPLACE_LEC UNVERIFIED` alongside a real floorplan failure. HEAD T5 planning cites signed candidates for a route arm. KV/S81 stage-2 jobs consume resources while required routes remain unproved. The owner separately directed equal CPU priority and continued sign-off work. **Dec 31:** entangling stage-1 launch with sign-off paperwork postpones both. **Owner:** TOOL-CHECKS for policy at entry points, COORD for scarce-host placement. Trace which conditions actually block each launch, admit by physical dependency and memory, and reserve parallel HEAD/QC sign-off capacity. `OWNER-RULES-1206.md:3–12,17,119–131`, `COL-CREDIT.md:382`, `DIE-ASSEMBLY.md:235`, `AUTO-CLOSE.md:581–587`.

- **R47-50 · Flow policy · Fixed-offset and local-patch approaches need a release decision.** **EXTRACTED:** owner rules prefer elastic/valid-ready capture and extra register stages over fixed latency and padding. TOKEN still records exact-calendar controls and missing as-bound pair proof. S81’s t35/t34/t65 banks and KV’s west PV station pile are physical placement failures. **Dec 31:** repeated padding, waiver and one-corridor edits can preserve the design condition that causes integration rework. **Owner:** TOKEN for the as-bound interface, PLACE-S81-SVC and PLACE-KV for actual physical fixes. Document the fixed-offset dependencies that affect the selected release, then use the owner-approved staging or re-layout remedy where required. `OWNER-RULES-1206.md:4–7,93–98`, `TOKEN.md:160–182`, `S81-WIDEN-BIND.md`, `PLACE-KV.md:244`.

- **R47-51 · Tools · Launch preflight has incomplete coverage of real entry points.** **EXTRACTED:** `12392d116e02` ran `test_ot_run_preflight.py` and `test_stage2_scan.py`, **22** test dots. The signed-skip feature is opt-in, basename-based and fail-open. Failures in the bundle include deprecated DRT flags, missing `MAX_ROUTING_LAYER`, root-owned `seed_shorts`, missing libraries, stale tools, noninteractive PATH, unsafe pair-dump layout, missing kit environment and unavailable `bwrap`. **Dec 31:** these are repeatable losses of usable windows. **Owner:** TOOL-CHECKS. Wire the applicable preflights into real launchers and post a saved-checkpoint resume test for each affected host class. `STACK-TOOLS.md:184,192–194`, `PLACE-HEAD.md:72`, `QC-KEEPOUT.md:20–30`, `SIGN-HQ.md:198`, `AUTO-CLOSE.md:578`, `KV-AREA.md:604–605`.

- **R47-52 · Tools · Closer retries need a real stale-guide replay.** **EXTRACTED:** HOLD-ECO-GRT distinguishes KV `RSZ-0074`, S81 `SIGSEGV 139`, and the HEAD west frame guard. `fe34e66efae` refreshes global guides before setup repair. Gate `test_hold_eco_internal_run.py` passed **26**. Manual `test_hold_eco_internal.py` had one reported pre-existing failure, and the `test_stage2_close.py` tail showed no failure. No real OpenROAD replay is posted in that lane. **Dec 31:** repeated retries can still fail on the same checkpoint. **Owner:** HOLD-ECO-GRT. Exercise it on a saved failing route, check PG and route layer scope, and surface the separate frame-guard class. `HOLD-ECO-GRT.md:1–5`, `AUTO-CLOSE.md:583–588`.

- **R47-53 · Tools · Push summaries improved, with production regression coverage still partial.** **EXTRACTED test scope:**

  | Change | Gate actually reported | Remaining check |
  |---|---|---|
  | `fe3b2be33369` `legacy_strict_*` rename | 31 sign-off files, including 6 chain and 25 die-plan files. **ESTIMATE:** about 425 dots | Read a real old-schema record with promoted tools |
  | `7eccafb7096f` kitless post-route SDC | `test_kitless.py`, 17 dots | Check golden and post-route donors against selected hashes |
  | `63f239fe2bed` forces NOT SIGNED on post-route SDC | Sign-off file subset. **ESTIMATE:** about 360 dots | Record explicit override and real production behavior |
  | `64cc3021252b` exact-SHA SDC | `test_kitless.py`, 20 dots | Exercise real wrong-SHA donor and explicit donor escape hatch |
  | `01d3acbad6ff` `still_there()` RULE comparison | `test_eco_reroute.py`, 18 dots | Replay changed rule at coincident geometry and missing RULE |
  | `b0feb06ea728` originals and IMPROVED | `test_eco_reroute.py`, 22 passed | Real DB replay including frozen nets and residual markers |
  | `b79dc0494fb7` stack13 kitless donor | `test_kitless.py`, 23 passed | Verify selected kit donor carries all required files |
  | `74c2b70f9750` M9 census | 25 sign-off files plus `test_m9_reservation.py`, 386 passed. Reservation geometry and stack13 tests ran manually | Run promoted on exact full output. A same-SHA, nonempty census with no M9 is required |
  | r89 stack13 PG, through `4b7c77b174e` | `test_stack13_die.py`, 15 passed. `test_die_pg_connect_check.py`, 5 passed manually | Actual die PG connectivity and opposite-net geometry |
  | EXPORT-GATE | First push ran 20 `test_auto_export*` files. Follow-up ran those plus `test_export_gate_1211.py` and 24 sign-off files | Old kits, indexed SHAs, missing die context and selected release replay |
  | PUSH-GATE `622508b0a62` | `test_pytest_summary.py`, 9 passed. Nightly restarted at 12:19 on epyc10 with lower CPU and I/O priority | Capture completed nightly baseline and test the final merged tree after retries |
  | QC combiner `992d837f167c` | `test_band_wire_combine.py`, 24 passed and a standalone rerun. Final no-overlap retry used the prior test receipt | Production input coverage and terminal-level continuity |

  **Dec 31:** targeted green tests cannot validate promoted physical behavior. **Owner:** PUSH-GATE for reporting, STACK-TOOLS for runtime evidence. Assign independent promoted-runtime regressions. The M9 correction also needs to supersede the earlier `wire_layers` misread wherever quoted. `STACK-TOOLS.md:175–184,196–212`, `EXPORT-GATE.md:5,15`, `PUSH-GATE.md:4`, `QC-WIRE-COMBINE.md:36`.

- **R47-54 · Fleet · Hub clone and merge-queue disk emergency can recur.** **EXTRACTED:** PUSH-GATE reports **77–78 GB** and **23 GB** clone figures, hub free as low as **29 GB**, then **433 GB**. STACK-TOOLS reports another **36 GB** by `du` with **69.2 GB** freed by `df`. Hardlinks and concurrent deletes make the measurements non-additive. **Briefing claims without raw corroboration in `hub`:** `93→28 GB`, two clones of `55+48 GB`, queue packs `172.6 GB→24 MB`, `.git 180→8 GB`, README/`.keep`, and about `170` alternate-dependent worktrees. **Dec 31:** if the reported alternate dependency is live, pruning or deleting the providing store can strand the queue and many builders. **Owner:** PUSH-GATE for clone use, COORD to assign a separate merge-queue storage lane. Inventory actual alternates, verify reachable objects and queue refs before and after `ot-git-mirror gc`, and test the delete guard against the dependency. A `.keep` marker alone cannot establish protection under the owner’s cleanup rule. `PUSH-GATE.md:1–4`, `STACK-TOOLS.md:195,200`, `OWNER-RULES-1206.md:8–9,19`.

- **R47-55 · Fleet/KV · epyc8 recovered space with single-copy dependencies.** **EXTRACTED:** host reads show the descent through **189 GB**, a low of **144.8 GB**, and recovery to **467 GB** at 19:02 UTC. The deletes include pv3ch, older kvG trees and `pvwestA4/B3`; those two pvwest `df` steps sum to **159 GB**. `CODEX2-COLREP` was transferred, reverified across **9,373 files**, then removed from epyc8 after two exact orphan stops. The epyc10 copy is now the only reported copy. Record edits change one hold path and three merged-DRC paths, with unchanged **401/708**. The briefing’s exact `231 GB` start and `168 GB` attribution lack matching snapshots in the supplied posts. **Dec 31:** recovering disk can still leave the only live resume inputs concentrated on one host. **Owner:** EPYC8-DISK. Keep one time-aligned writer and transfer ledger and verify reachability of the surviving KV view and Codex records from their actual consumers. `EPYC8-DISK.md:3–16,133–147`, `KV-AREA.md:594–608`, `RECORDS-HYGIENE.md:251`.

- **R47-56 · Fleet · epyc13 was over-assigned on the same I/O path.** **EXTRACTED:** the combiner cites about **344 ms** write wait and queue depth **169**, with Docker create stalled and SSH instability. QC-CL622B counted **17** hub SSH sessions during its incident. The latest fairshare line shows **27 jobs**, **221/192** running threads and **289 GB** available, which does not establish storage recovery. An exact concurrent disk-writer count is unavailable. **Dec 31:** pushing band copies, ECO and sign-off launches to the same apparent spare-memory host can stop all of them. **Owner:** FLEET-OPS-R. Independently census active writers, Docker create latency and admitted phases. Set returning work against proven I/O and memory, and reuse owner SSH connections. `QC-WIRE-COMBINE.md:4–9,21–27`, `QC-CL622B.md:34–35`, `HOST-WATCH.md:1302–1309`, `FAIRSHARE-STATUS.txt:7`.

- **R47-57 · Fleet · epyc7 SSH starvation and kills need exact attribution.** **EXTRACTED:** HOST-WATCH shows the epyc7 timeout and recovery. Q5 bind received SIGKILL, and `pvd2159f4a` was killed after **8 h 10 min** in DRT. The lane acknowledges the Q5/Q6 launches ignored the FLEET notice. `UNIT-FAIL` still shows epyc7 store GC and death-recorder failures. The briefing reports a retracted MaxStartups diagnosis and aligned sshd limits across **8** hosts. Effective configs and the retraction are absent from the supplied FLEET posts. **Dec 31:** handshake recovery alone cannot establish why progress was lost. **Owner:** FLEET-OPS-R. Post effective limits per host and time-correlate exact kill IDs with admission, cgroups, OOM and controller logs. Resume protected checkpoints under verified IDs. `HOST-WATCH.md:1310–1313`, `DIE-S81-KV.md:273–275`, `COL-CREDIT.md:381–382`, `UNIT-FAIL.md:2–9`.

- **R47-58 · Fleet · Paused residency and thread caps still consume capacity.** **EXTRACTED:** summing both paused-memory columns at 12:51 yields **1,309 GB** across the listed hosts, including **279 GB epyc9**, **234 GB epyc10**, and **193 GB epyc14**. Available memory is **265/175/225 GB** respectively. The briefing’s **1,056 GB** has no matching timestamp or definition in the supplied snapshot. epyc13 and epyc14 exceed their printed caps at **221/192** and **200/192**. The earlier “epyc10 plenty” assessment does not survive the later sample, particularly with the full suite running there. **Dec 31:** paused jobs reserve memory even when they use few threads. **Owner:** FLEET-OPS-R. Reconcile scheduler and external pauses by exact ID, verify recoverability before releasing memory, and meter the test job alongside route demand. `FAIRSHARE-STATUS.txt:2–10`, `PUSH-GATE.md:4`, `FLEET-PAUSER-DAMAGE-1210.tsv`.

- **R47-59 · Fleet · epyc14 disk intervention missed the active writers.** **EXTRACTED:** scratch fell from **670 GB** at 09:09 to **594 GB** at the 10:13 trigger. The trigger paused **zero** lane-owned containers. Free space reached **530 GB** at 11:39 and **550 GB** at 12:39, below the **700 GB** resume line. HEAD checkpoint and QC bands share the host. **Dec 31:** a lane-local trigger cannot protect the critical routes if another scope owns the bytes. **Owner:** FLEET-OPS-R. Identify per-writer peaks, verify the cleanup cycle and run holders, and post an epyc14 checkpoint recovery read. `DIE-QC.md:321–337`, `PLACE-HEAD.md:70–73`, `QC-CL622B.md:31–36`, `FAIRSHARE-STATUS.txt:8`.

- **R47-60 · Fleet/S81 · Counted-DB delete safety remains WARN and the sweep join is incomplete.** **EXTRACTED:** the guard tested on five hosts is `enabled=2/WARN`, **795** listed units and only synthetic alerts. The six-host canary found **63 of 67** missing at staged candidate paths, with epyc8 and epyc10 omitted and **0** restored. **ESTIMATE:** 63 is an upper bound on missing live copies. Among **39** lost S81 kit dirs, **3** were tied to counted records, and t31 has a reported archive restore. This is not an epyc14 `ot-sweep` manifest-to-selected-count join. **Dec 31:** a count can remain while its only usable assembly checkpoint is gone. **Owner:** COUNTED-DB-SAFETY. Join sweep and delete manifests to selected ODBs, queued holders and verified archive copies. Resolve WARN versus REFUSE and the archive access path with COORD. `COUNTED-DB-SAFETY.md:1–6`, `S81-RESUME.md:104–110`, `S81-NO-RECORD.md:1`, `OWNER-RULES-1206.md:8–9,17–19`.

- **R47-61 · Fleet · Cleanup and watcher activity obscures actual execution.** **EXTRACTED:** exact orphan stops for CODEX2-COLREP worked, but HEAD-DECKFIX2 and CODEX3-QCNODE still appear in stale blockers. CHANNEL-AUDIT-REPAIR found the hub ARM loop alive after earlier reports that it had no owner process. Hourly writeups repeat flat counts, and host-down notifications duplicate. The newer `UNIT-FAIL` reports intel2 OK but contains no diagnosis for the old wave-config failure. **Dec 31:** repeated polling, stale status and launcher churn compete with real repair. **Owner:** FLEET-OPS-R. Give watcher and sync hygiene a dedicated lane, publish change-only updates, and disposition every live waiter by PID, output and reader. `EPYC8-DISK.md:133–147`, `BLOCKERS.tsv:5–6`, `CHANNEL-AUDIT-REPAIR.md:1`, `STACK-TOOLS.md:189–191`, `HOURLY-WRITEUP.md:409–417`, `HOST-WATCH.md:1302–1313`, `UNIT-FAIL.md:2–9`.

- **R47-62 · All · Live-lane and owner indexes lag actual work.** **EXTRACTED:** the 41-row override improves the `sle_ctl`, HG and t52/t22 assignments. `LIVE-LANES.tsv` still marks jobs or timestamps as liveness, omits some posting lanes, and lists numerous `-` agent IDs. S81-RESUME is the kit-wave alias for a substantial class without an answering lane. FLEET-TRIAGE still aliases into KV-PVPC. QC-MINKIT’s post conflicts with its dead-lane handover. **Dec 31:** overload, duplicate writers and unattended failures remain invisible in aggregate status. **Owner:** RECORDS-HYGIENE for the registry, COORD for actual assignment. Reconcile author, agent, live unit, single mechanism and intended reader, with one lane per independent defect. `RECORDS-HYGIENE.md:253`, `LIVE-LANES.tsv:2–61`, `OWNER-ALIAS.tsv:2–28`, `QC-MINKIT.md:7–12`, `QC-KEEPOUT.md:28–30`.

- **R47-63 · Codex · Adopted Codex outputs need a canonical intake and job disposition.** **EXTRACTED:** S81-DISPATCH adopted t11/t69/t3, but the t11 routed result carried **19 router markers and 2 all-layer short pairs**. Two t11 closers had **75 and 63 GB** paused in the cited post. The Codex-origin t22_19 proof had **114/117** wired. CODEX3-QCNODE and HEADCLK blocker rows are old, and the relocated CODEX2-COLREP archive is real without a count gain. **Dec 31:** useful results can be overlooked while stale jobs occupy memory. **Owner:** S81-DISPATCH for adopted S81 work, COORD for an independent Codex intake lane. Give each result a reader, exact job and selected DB disposition, and each silent job a verified keep/resume/retire decision. `CODEX3-HICHAIN.md:222–226`, `STACK-TOOLS.md:89`, `BLOCKERS.tsv:5–6`, `EPYC8-DISK.md:141–147`.

- **R47-64 · All · Numeric provenance and time labels are inconsistent.** **EXTRACTED:** the headline has a label dictionary, while hourly VIS/PROBE figures, some lane ETAs, scope assumptions and several host or tool status figures omit labels. `QC-WIRE-COMBINE.md` prints evening PST for activity with same-day afternoon-or-earlier UTC-based unit IDs. EPYC8-DISK explicitly mixes host-clock entries with later PST lane posts. Group totals such as the booked-failure estimate and individual class counts must carry their source and scope. **ESTIMATE:** growth projections, route capacity, ETA, trial need ratios and approximate dot counts should remain marked as such. **Dec 31:** stale numbers can be treated as fresh or read from the wrong experiment. **Owner:** RECORDS-HYGIENE. Give independent receipt/provenance lint its own lane and require time zone, stage, population, source, SHA and provenance. `PUBLISHED-COUNT.txt:12`, `QC-WIRE-COMBINE.md:25–36`, `EPYC8-DISK.md:1,141`, `KV-CLAND-BAND.md:25–31`, `HOURLY-WRITEUP.md:417`.

- **R47-65 · COORD · Owner decisions and milestones lack a current durable ledger.** **EXTRACTED:** `MILESTONES.md` ends Dec 6, and the newest standalone COORD decision queue is absent. Visible unresolved questions are strict treatment of counted real DRC and post-route SDC proof, whether die-bay marks require rebuild by Dec 31, the combined S81 width and spot-6 exception, which KV plan becomes production and who owns split-copy outputs, guard enforcement and archive access, exact duplicated-job disposition, and the older PID `4053287`, intel3 24-hour floor and merge item `80f3985178af`. The Dec 11 independent-lane rule is in the brief and absent from the supplied owner-rules file. D9 and the example-first policy have recorded decisions. **Dec 31:** unresolved policy can delay a qualified roster or hide an actual blocker. **Owner:** COORD. Record the open rulings with recommendations and publish dated IDs and output milestones for each of the four die exports and two sign-offs. `MILESTONES.md`, `OWNER-RULES-1206.md:132–134`, `HEAD-ROSTER.md:2`, `KV-AREA.md:570`, `COUNTED-DB-SAFETY.md:6`, `MARKS-JOBS.tsv:3`.

## Previous review status

Evidence below is **EXTRACTED** from the cited bundle entries unless qualified as a briefing claim. The dedicated R42/R43 TSVs referenced in the brief are absent. I used the R42/R43 Markdown issue and triage records for the original IDs, and execution posts for the latest available status. R44 and R45 carryover appears under the same underlying problems above. The R45 source-to-triage TSV is supplied, while the separate Codex R45 review and lane briefs it references are absent.

### R42 status table

| ID | Status | Latest evidence |
|---|---|---|
| T01 | DONE | `R42-TRIAGE.md`, restoration recorded. Recurrence tracked separately. |
| T02 | DONE | `R42-TRIAGE.md:78` records alarm merge; series now reaches `:235`. |
| T03 | IN PROGRESS | `PUBLISHED-COUNT.txt:9` carries serdes disposition; full historical lift join absent. |
| T04 | DONE | `SIGN-HQ.md:199–201`, mesh_e and serdes classified. |
| T05 | DONE | `R42-TRIAGE.md:78` verifies replacement l0–l7 tally; current count has zero known inequivalences. |
| T06 | DONE | `R42-TRIAGE.md`, T06 tracking correction. |
| T07 | IN PROGRESS | `PUBLISHED-COUNT.txt:16`, pending scans; named-pin controls in `HEAD-FIX.md:134`. |
| T08 | IN PROGRESS | `BLOCKERS.tsv:10,14` labels old die evidence; `QC-WIRE-COMBINE.md:28–36` supplies partial real-DB evidence. |
| T09 | DONE | `PUBLISHED-COUNT.txt:3–10` and summary reconcile published sums. |
| T10 | NOT STARTED | R45 T45-40, separate QC M10 cohorts still await disposition. |
| T11 | DONE | Parent-stamp tool fix in `R42-TRIAGE.md:162`; historical varF3 lint remains. |
| T12 | DONE | R42 collector audit correction incorporated; new collector-root bind issue is distinct. |
| T13 | DONE | `KV-AREA.md:527,544`, substantive narrow PRE/START. |
| T14 | IN PROGRESS | `HEAD-LEP.md:7–13`, winning arm routing and losing arm paused. |
| T15 | NOT STARTED | `QC-WIRE-COMBINE.md:25–36`, clock labels remain inconsistent. |
| T16 | IN PROGRESS | `QC-KEEPOUT.md:26–41`, recovered SDCs and a disputed provenance basis. |
| T17 | IN PROGRESS | `HOURLY-WRITEUP.md:406–417` shows intake versus autopilot; fresh per-die event series absent. |
| T18 | NOT STARTED | Both hourly writers still publish 639/495. |
| T19 | IN PROGRESS | `PUBLISHED-COUNT.txt:3`, 202 awaiting pack. |
| T20 | NOT STARTED | `MARKS-JOBS.tsv:14,16` explicitly defers deck/open-pin mark jobs; production connectivity still owed. |
| T21 | IN PROGRESS | `MARKS-JOBS.tsv:2–20`, partial job allocation. |
| T22 | IN PROGRESS | `RECORD-BOOKING.md:55–58` resolves premise and one record attempt; table still uses old class. |
| T23 | IN PROGRESS | `COUNTED-DB-SAFETY.md:2–6`, partial canary and zero restores in that pass. |
| T24 | IN PROGRESS | `KV-HG-REBUILD.md:17–20`, new example; published old-stack set unchanged. |
| T25 | IN PROGRESS | `HEAD-TILE-HOLD.md:1`, attempt on a four-real-marker base. |
| T26 | IN PROGRESS | `HEAD-LEP.md:7–13`, `HD-LEP0N-REAL10.md:2–6`. |
| T27 | IN PROGRESS | `SIGN-HQ.md:216–217`, clean `hd_ctl` classifier and timing; receipt still open in the post. |
| T28 | IN PROGRESS | `SIGN-HQ.md:200,217`, method/cases without final parent result. |
| T29 | IN PROGRESS | `SIGN-HQ.md:198,210–211`, retry and 95-pass partial result. |
| T30 | IN PROGRESS | `AUTO-CLOSE.md:577–588`, job-specific takeover and exceptions; whole reader ledger absent. |
| T31 | IN PROGRESS | `PLACE-HEAD.md:70–73`, real GRT and DRT launch; production export absent. |
| T32 | IN PROGRESS | `HEAD-ROSTER.md:2`, criterion settled and repair open. |
| T33 | IN PROGRESS | `PUBLISHED-COUNT.txt:4,9`, exclusions and new repairs still leave signed backlog. |
| T34 | DONE | `R42-TRIAGE.md:75` records removal of the old two-per-host gate. |
| T35 | DONE | R42/R43 triage records `sle_sc_v3` intake; `slw_sc_v3` is a separate retry. |
| T36 | IN PROGRESS | `QC-CENSUS.md:4–11`, denominator reconciled with partial corrected screens. |
| T37 | DONE | `QC-WIRE-COMBINE.md:28–36` proves real band combination. Production breadth is separate. |
| T38 | NOT STARTED | R45 T45-40, no later exact-layer release decision. |
| T39 | IN PROGRESS | `QC-CL622B.md:32–36`, physical failure and retries. |
| T40 | IN PROGRESS | `QC-CL622B.md:34–36`, band attempts without one selected cl622 release. |
| T41 | DONE | R42 addendum corrects wrong-side t22 premise; `S81-GRT-OVERFLOW.md:46–51` uses revised arms. |
| T42 | IN PROGRESS | `DIE-S81-KV.md:222,273–275`, base map and Q5/Q6; combined width decision absent. |
| T43 | IN PROGRESS | `DIE-S81-KV.md:240,273–275`, relay overrides and Q5 G0 zero; bind pending. |
| T44 | IN PROGRESS | `S81-DEAD-RESUME.md:33–36`, resumes; audit still has 46 dead S81 rows. |
| T45 | IN PROGRESS | `RECORDS-HYGIENE.md:253` updates successors; retirement cohort still missing from audit. |
| T46 | IN PROGRESS | `S81-RETIRE-REQUEST-1211.tsv:1–16`, successors named in part. |
| T47 | IN PROGRESS | `S81-COLMERGE.md:45–78`, seam diagnostics without production export. |
| T48 | IN PROGRESS | `DIE-S81-KV.md:273–275`, new G0 result and pending production bind/GRT. |
| T49 | IN PROGRESS | `COL-CREDIT.md:379–382`, proxy corrected and resumes named; real defects remain. |
| T50 | IN PROGRESS | R45 T45-55 and `MARKS-JOBS.tsv:15`, route progress with no verified selected t60 export. |
| T51 | IN PROGRESS | `KV-CLAND-BAND.md:25–31`, tool fixes; PV production witness absent. |
| T52 | IN PROGRESS | New audit has nine KV CTS pauses; `KV-PVPC.md` covers rebuilt arms only in part. |
| T53 | IN PROGRESS | `KV-REFLOW.md:19–20`, narrow lineage and remaining wide bind discrepancy. |
| T54 | IN PROGRESS | `KV-PVPC.md:89` cancellation evidence; current orphan and hold join absent. |
| T55 | IN PROGRESS | `KV-REFLOW.md:13,19–20`, measured grown plans and incomplete bind. |
| T56 | IN PROGRESS | `KV-CLAND-BAND.md:27`, hub_C undersizing; full native hub route unproved. |
| T57 | IN PROGRESS | `KV-HG-REBUILD.md:17–20`, diagnostic launch. |
| T58 | IN PROGRESS | `KV-PVPC.md:97` hold triggers; exact wave releases incomplete. |
| T59 | IN PROGRESS | `RECORDS-HYGIENE.md:253` supplies overrides; `LIVE-LANES.tsv` still has missing agents. |
| T60 | IN PROGRESS | `FAIRSHARE-STATUS.txt:2–10`, current measurements and continued cap/residency issues. |
| T61 | IN PROGRESS | `PUSH-GATE.md:1–4`, immediate disk recovery and unfinished retention/dependency verification. |
| T62 | IN PROGRESS | `DIE-S81-KV.md:275`, `COL-CREDIT.md:382`, IDs and times posted, kill attribution incomplete. |
| T63 | IN PROGRESS | `STACK-TOOLS.md:208–212` reports main; promoted-runtime proof incomplete. |
| T64 | IN PROGRESS | `EPYC8-DISK.md:133–147` retires two orphans; `CHANNEL-AUDIT-REPAIR.md:1` finds another loop. |
| T65 | IN PROGRESS | Owner overrides applied; two QC execution rows still NONE/ATTEND. |
| T66 | NOT STARTED | `MILESTONES.md` ends Dec 6. |
| T67 | IN PROGRESS | `CODEX3-HICHAIN.md:223–226`, partial adoption; selection/reader join absent. |
| T68 | IN PROGRESS | `S81-GRT-OVERFLOW.md:46–51` reports render review; KV actual placement still incomplete. |
| T69 | IN PROGRESS | `PUBLISHED-COUNT.txt:12–15` inputs known; selected per-DB join absent. |
| T70 | DONE | `S81-PAD-RESCAN.md:34`, six exact live rescans complete. |
| T71 | DONE | `R42-TRIAGE.md:162`, tool change recorded. Die-level consumer integration remains open. |
| T72 | IN PROGRESS | `FAIRSHARE-STATUS.txt:2–10`, over-cap lines and paused memory persist. |

### R43 status table

| ID | Status | Latest evidence |
|---|---|---|
| R43-01 | IN PROGRESS | `PUBLISHED-COUNT.txt:9` excludes serdes in strict view; repair unproved. |
| R43-02 | DONE | `SIGN-HQ.md:199`, exact mesh_e classifier split. |
| R43-03 | IN PROGRESS | `SIGN-HQ.md:211–215`, fresh defects established; release predicates and headline open. |
| R43-04 | IN PROGRESS | `EXPORT-GATE.md:2–15` protects new releases; selected kitless clock/face/DRV proof incomplete. |
| R43-05 | IN PROGRESS | `SIGN-HQ.md:200`, no production parent validation. |
| R43-06 | DONE | Published active and alternate count sums reconcile. |
| R43-07 | IN PROGRESS | `RECORDS-HYGIENE.md:252,254`, exact joins for two types; whole ledger absent. |
| R43-08 | NOT STARTED | `HOURLY-WRITEUP.md:417`, `OPS-WRITEUP.md:430` retain separate headlines. |
| R43-09 | IN PROGRESS | Hourly intake/autopilot evidence and R45 daily split exist; current per-die fresh ledger absent. |
| R43-10 | IN PROGRESS | `MARKS-JOBS.tsv:2–20`, partial new IDs and stale assignments. |
| R43-11 | IN PROGRESS | `S81-COLMERGE.md:45–78`, work underway and 65 provisional opens remain. |
| R43-12 | IN PROGRESS | `PUBLISHED-COUNT.txt:3`, awaiting-pack population 202. |
| R43-13 | IN PROGRESS | `S81-PAD-RESCAN.md:34` proves some exact copies; sweep/count formation incomplete. |
| R43-14 | IN PROGRESS | HG diagnostic launched; 12 total old-stack credits remain. |
| R43-15 | NOT STARTED | No measured removal of the class-peak/admission issue. |
| R43-16 | IN PROGRESS | `CHANNEL-AUDIT-REPAIR.md:2`, path defect fixed and deployed; complete current placed results not posted. |
| R43-17 | IN PROGRESS | `S81-GRT-OVERFLOW.md:46–51`, widened S81 arms; matched relocated KV route pending. |
| R43-18 | DONE | `HEAD-LEP.md:10`, v8g paused. |
| R43-19 | DONE | `HEAD-LEP.md:7–13`, v8h assigned and monitored. |
| R43-20 | IN PROGRESS | Actual combined QC evidence now exists; old die blockers not fully refreshed. |
| R43-21 | DONE | `R42-TRIAGE.md:162`, tool parent-stamp change. |
| R43-22 | IN PROGRESS | Pins-only backlog and broader coverage remain, `PUBLISHED-COUNT.txt:16`. |
| R43-23 | IN PROGRESS | `QC-WIRE-COMBINE.md:32–36`, source and bridged opens separated; tile repairs open. |
| R43-24 | IN PROGRESS | Real seven-band combiner and check exist; production coverage still open. |
| R43-25 | IN PROGRESS | `KV-AREA.md:526–544`, narrow START established; stale kit and wide-arm recensus open. |
| R43-26 | DONE | `KV-AREA.md:529,544`, narrow lineage and unchanged-PV disposition posted. |
| R43-27 | DONE | `KV-AREA.md:493–499,544`, bound narrow example chain available. |
| R43-28 | IN PROGRESS | `KV-REFLOW.md:19–20`, grown bind problem remains. |
| R43-29 | IN PROGRESS | 12:20 audit still shows nine KV CTS pauses. |
| R43-30 | NOT STARTED | No exact resolution for the three original `src_manifest` failures. |
| R43-31 | IN PROGRESS | PV geometry/landing diagnosed, generator and exact route unproved. `KV-CHANNEL.md:25`. |
| R43-32 | DONE | `KV-CHANNEL.md` and R45 carryover retain the negative pitch result; physical fix stays open. |
| R43-33 | IN PROGRESS | `KV-PVPC.md:97`, owners and triggers without complete wave edits. |
| R43-34 | IN PROGRESS | `STAGE1-SUMMARY.txt`, KV at 116 with 61 open and 11 old-stack. |
| R43-35 | IN PROGRESS | `DIE-S81-KV.md:222,273–275`, over-cap base and Q6 in flight. |
| R43-36 | NOT STARTED | No combined service-court/PVG_E map. |
| R43-37 | IN PROGRESS | 115 changed plan types measured; exact counted intersection still absent. |
| R43-38 | DONE | `DIE-S81-KV.md:222` records clean static taps for the 15 grown types. |
| R43-39 | IN PROGRESS | t60’s route trend in R45 T45-55 and route-done note in MARKS-JOBS lack selected export. |
| R43-40 | NOT STARTED | `AUTO-CLOSE.md:581–587`, S81 stage-2 continues without capacity disposition. |
| R43-41 | NOT STARTED | `CODEX3-HICHAIN.md:226`, exact duplicate t11 disposition absent. |
| R43-42 | DONE | `R42-TRIAGE.md:161`, attribution for the specified COL-CREDIT stops. |
| R43-43 | IN PROGRESS | `RECORDS-HYGIENE.md:253` separates superseded rows; wave regression unproved. |
| R43-44 | IN PROGRESS | t47 and t54 resumed; updated S81 audit still has 46 dead. |
| R43-45 | IN PROGRESS | `S81-COLMERGE.md:45–78`, seam arms; current die GRT unproved. |
| R43-46 | NOT STARTED | No accepted quantified replacement for the service court growth. |
| R43-47 | IN PROGRESS | `HEAD-TILE-HOLD.md:1`, changed base and live arm, no selected signed tile. |
| R43-48 | IN PROGRESS | v8h and west DRC/pad efforts live without final signed exports. |
| R43-49 | IN PROGRESS | `PLACE-HEAD.md:70–73`, DRT prepared/live on provisional basis. |
| R43-50 | IN PROGRESS | `SIGN-HQ.md:216–217`, A meets physical and timing measurements; signed receipt missing. |
| R43-51 | IN PROGRESS | `STACK-TOOLS.md:184`, optional signed-skip implementation only. |
| R43-52 | IN PROGRESS | `HEAD-ROSTER.md:2`, D9 settled and spot/DB work open. |
| R43-53 | NOT STARTED | No exact cl622 one-writer disposition; `QC-CL622B.md:34–36` lists multiple arms. |
| R43-54 | IN PROGRESS | QC-CENSUS, QC-WIRE-COMBINE and QC-CLOCK-GAPS scopes exist; residual ownership incomplete. |
| R43-55 | IN PROGRESS | Real placement failure and successor, `QC-CL622B.md:32–36`, `RECORDS-HYGIENE.md:249`. |
| R43-56 | IN PROGRESS | In-plan arm posted; gap row still NONE and replacement absent. |
| R43-57 | IN PROGRESS | `AUTO-CLOSE.md:579` identifies exact SPEF retries; no later qualifying result. |
| R43-58 | IN PROGRESS | `AUTO-CLOSE.md:580`, slw_fw_v3 timing read, FF qualification unresolved. |
| R43-59 | DONE | `QC-CENSUS.md:4–7`, inventory and 2,004 exports reconciled. |
| R43-60 | IN PROGRESS | `QC-CENSUS.md:9–11`, corrected screen subset and remaining sliver work. |
| R43-61 | NOT STARTED | No evidenced M10 die-clock disposition. |
| R43-62 | IN PROGRESS | `SIGN-HQ.md:210–211`, 95 QC PG passes and unfinished retries. |
| R43-63 | IN PROGRESS | epyc8 relief landed; epyc14 remains below trigger and epyc13 writer census open. |
| R43-64 | IN PROGRESS | Current sample has 1,309 GB paused and renewed pressure. |
| R43-65 | IN PROGRESS | `FAIRSHARE-STATUS.txt:7–8` still over printed caps. |
| R43-66 | IN PROGRESS | q5 and p3 exact kills posted; causal fleet ledger missing. |
| R43-67 | NOT STARTED | No newer exact t17 zombie disposition. |
| R43-68 | IN PROGRESS | Restored earlier; WARN and repeat sync risks remain. |
| R43-69 | IN PROGRESS | Main updates and fresher series exist; real fleet runtime mapping incomplete. |
| R43-70 | NOT STARTED | No verified completed epyc14 cleanup cycle in latest evidence. |
| R43-71 | IN PROGRESS | `UNIT-FAIL.md:2` now says intel2 OK, without resolved cause/receipt. |
| R43-72 | IN PROGRESS | Exact orphan removal on epyc8; hourly and host alert duplicates persist. |
| R43-73 | NOT STARTED | Conflicting QC combiner and routed-failure post times remain. |
| R43-74 | NOT STARTED | `MILESTONES.md` still ends Dec 6. |
| R43-75 | IN PROGRESS | Headline provenance dictionary is present; lane provenance holes persist. |
| R43-76 | IN PROGRESS | Owner overrides now exist, but empty posts, redundant jobs and agent `-` remain. |
| R43-77 | IN PROGRESS | Codex result adoption and archive transfer established; exact output and silent-job intake incomplete. |
| R43-C01 | IN PROGRESS | Real HEAD GRT and QC combined subset; no production die witness. |
| R43-C02 | IN PROGRESS | Published viewable/alias arithmetic and limited selected SHA joins only. |
| R43-C03 | IN PROGRESS | Exact fresh DRC and older selected `hd_ctl` conflict expose incomplete release reconciliation. |
| R43-C04 | IN PROGRESS | `AUTO-CLOSE.md:579`, retries identifiable with no new qualifying artifacts. |
| R43-C05 | DONE | R42/R43 addenda identify the original COL-CREDIT stops and t68 earlyoom. |
| R43-C06 | IN PROGRESS | Incident recurrence and two over-cap host lines. |
| R43-C07 | IN PROGRESS | Export and launch checks landed; no unified promoted route policy replay. |
| R43-C08 | IN PROGRESS | Partial canary and guard audit, no restore proof for candidate set. |
| R43-C09 | NOT STARTED | No new disposition for the named blockers on old HEAD/QCNODE jobs. |
| R43-C10 | IN PROGRESS | Channel measurement fixed; exact before/after placed channel repairs missing. |
| R43-C11 | IN PROGRESS | HEAD spot re-site evidence and divergent spn_end results persist. |
| R43-C12 | IN PROGRESS | Distinct KV PC DBs identified; clock preservation and hub DRC incomplete. |
| R43-C13 | NOT STARTED | No complete R40/R41 cross-reference ledger in the bundle. |
| R43-C14 | NOT STARTED | No dated plan for the production witnesses. |

### R46 Fable status table

| R46 | Status | Latest evidence |
|---|---|---|
| 01 | IN PROGRESS | Published strict alternative now 394, headline policy still open. |
| 02 | DONE | `SIGN-HQ.md:214–215`, `RECORDS-HYGIENE.md:247`, counted keepout DB classified and marked. |
| 03 | IN PROGRESS | `RECORDS-HYGIENE.md:252` joins counted `hd_ctl`; `HEAD-FIX.md:96` exposes an additional strict conflict. |
| 04 | IN PROGRESS | `EXPORT-GATE.md:2–15`, new gate and further classifiers; historical sweep absent. |
| 05 | IN PROGRESS | `SIGN-HQ.md:216–217`, exact repaired arm measured and awaiting evidenced signature. |
| 06 | IN PROGRESS | Both export commits and CLI follow-up landed; old-kit and already-indexed handling open. |
| 07 | IN PROGRESS | Series extends signed plateau to 12:44; fresh signed ledger still absent. |
| 08 | NOT STARTED | Both hourly writers retain the alternate headline. |
| 09 | IN PROGRESS | Latest publication still 506 viewable, 202 awaiting and 15 pin scans pending. |
| 10 | IN PROGRESS | Retirement request and successor work posted; 91 versus 106 still unresolved. |
| 11 | DONE | `RECORD-BOOKING.md:55–58` audited and superseded the premise, and attempted the one missing record. |
| 12 | IN PROGRESS | `S81-PAD-RESCAN.md:34` returns 6/6; shared writer identity and audit remain. |
| 13 | NOT STARTED | t15 measured; no counted-wide reservation census. |
| 14 | IN PROGRESS | `ROUTED-FAILS.md:16–24`, two tap-pad copy repairs; no family generator qualification. |
| 15 | NOT STARTED | Exact counted pv082 rescan is complete; exact paused replacement disposition absent. |
| 16 | IN PROGRESS | Guard and canary evidence exist; WARN, archive access and omitted-host probes open. |
| 17 | IN PROGRESS | Owner override and HG example posted; missing job links persist. |
| 18 | IN PROGRESS | QC example keepout repaired on a copy with nine real markers remaining; marks persist. |
| 19 | IN PROGRESS | `PUSH-GATE.md:4`, summary gate working and nightly restarted, no complete nightly result. |
| 20 | IN PROGRESS | `STACK-TOOLS.md:184`, preflight available; live default wiring unproved. |
| 21 | IN PROGRESS | QC repair arms posted; no uncapped, fresh final `clc6…` proof. |
| 22 | NOT STARTED | Both QC lanes still cite `clc6…`, with no confirmed one-writer chain. |
| 23 | IN PROGRESS | Archive SDC source found for the batch; golden-versus-post-route provenance table absent. |
| 24 | IN PROGRESS | `QC-KEEPOUT.md:36`, two recounts and timing read; nine real and questionable overlay remain. |
| 25 | IN PROGRESS | Minimal-kit work exists and newer ECO handoff exists; live/minikit ownership conflict remains. |
| 26 | NOT STARTED | No fresh classifier on the exact `6771b4afd026` candidate. |
| 27 | IN PROGRESS | Hold attempt exists; separate four-marker repair and signed tile absent. |
| 28 | IN PROGRESS | Tool exists; freed-layer real short proof and pause-aware timeout evidence absent. |
| 29 | IN PROGRESS | Combined run now real; explicit 107/107 verification for band 18–19 absent. |
| 30 | IN PROGRESS | `QC-CENSUS.md:4–11`, reconciled census and partial corrected screen. |
| 31 | IN PROGRESS | New KV parts use halo tools; exact unedited PC bay-window proof absent. |
| 32 | IN PROGRESS | `KV-REFLOW.md:19–20`, more offline checks and actual bind diagnosis; bind still open. |
| 33 | IN PROGRESS | Narrow PRE and new HG example exist; actual placed and stamped production proof still missing. |
| 34 | IN PROGRESS | RECORD-BOOKING, S81-DEAD-RESUME, CHANNEL-AUDIT-REPAIR and HG launch moved beyond audit; not all prior lanes executed. |
| 35 | NOT STARTED | New QC combiner and routed-fail posts preserve incompatible time labels. |
| 36 | NOT STARTED | Owner file still ends Dec 9. |
| 37 | NOT STARTED | Missing R45 Codex and triage source files remain missing in this copy. |
| 38 | IN PROGRESS | `PLACE-HEAD.md:73`, latest read still at design loading. |
| 39 | IN PROGRESS | Edited `hd_ctl` is a real candidate, T5 production export and signed set pending. |
| 40 | IN PROGRESS | New HEAD-FIX evidence on west LEP, but no complete batch manifest. |
| 41 | NOT STARTED | No independently assigned D9 808-spot execution receipt. |
| 42 | NOT STARTED | No separate full strict-spot rebuild assignment. |
| 43 | IN PROGRESS | v8h still routing in cited status; west fresh DRC arm launched. |
| 44 | IN PROGRESS | Kit-path and missing-lib failures identified; exact mesh/ctl retry receipts incomplete. |
| 45 | IN PROGRESS | `HOLD-ECO-GRT.md:1–5` gives class fix and tests, real replay absent. |
| 46 | IN PROGRESS | New boundary number in `SIGN-HQ.md:217`; no actual parent closure proof. |
| 47 | IN PROGRESS | Seven-band combined DB exists; remaining band coverage and input receipts unresolved. |
| 48 | IN PROGRESS | QC-CLOCK-GAPS has handoff for 441 opens; no repaired tile result. |
| 49 | IN PROGRESS | Residual retries and `sle_ctl` owner override; q01 PG and ownerless gap rows remain. |
| 50 | IN PROGRESS | `AUTO-CLOSE.md:579–588` advances other closers; no exact disposition for the stagnant QC cohort. |
| 51 | IN PROGRESS | SIGN-HQ posts actual new DRC, PG remains partial and both shadow files empty. |
| 52 | IN PROGRESS | Current ECO timing results exist with overlay caveat; complete kitless FF/face set absent. |
| 53 | NOT STARTED | M10 QC clock rule unresolved. |
| 54 | IN PROGRESS | DIE-QC confirms trigger fired, paused zero and disk remains below floor. |
| 55 | IN PROGRESS | q3 result read, q5 G0 zero, q6 running; strict bind remains open. |
| 56 | IN PROGRESS | Measured 34.24032 mm base and Q updates; selected combined width remains open. |
| 57 | IN PROGRESS | More running S81 jobs in 12:20 audit; dead and never-started remain material. |
| 58 | IN PROGRESS | `S81-COLMERGE.md:45–78` diagnostic arms with no assembled production route. |
| 59 | IN PROGRESS | New leaf corridor plans, stale register-bank and waiver resolution absent. |
| 60 | NOT STARTED | `AUTO-CLOSE.md:583–587`, additional S81 stage-2 activity and no capacity decision. |
| 61 | IN PROGRESS | Exact recovery of some dead jobs and improved overrides; divergent route and stale watchers remain. |
| 62 | IN PROGRESS | `S81-PG-REPAIR.md` exists; six-DB completion and distinct sliver checks absent. |
| 63 | IN PROGRESS | KV-REFLOW isolates `TYPE_SPLIT`; native missing outputs and final bind open. |
| 64 | IN PROGRESS | Republish main and ordered remaps posted; unified production chain unproved. |
| 65 | IN PROGRESS | Narrow examples proceeding; production plan selection and family export pending. |
| 66 | IN PROGRESS | 12:20 KV audit has 7 running and 16 paused, plus 36 dead/never. |
| 67 | IN PROGRESS | Band repair and macro landing handoff exist; selected PV generator route absent. |
| 68 | IN PROGRESS | `KV-HG-REBUILD.md:17–20`, M9 example, hand-patched. |
| 69 | IN PROGRESS | Channel tool fixed and new probes possible; width repairs still require matched actual layout proof. |
| 70 | IN PROGRESS | New example kits show explicit M9 and preflight; conflicting PC config population not demonstrated resolved. |
| 71 | NOT STARTED | No newer as-bound paired build or fixed mutant proof. |
| 72 | IN PROGRESS | epyc13 work diverted and combiner replay done; writer attribution and sustained recovery absent. |
| 73 | IN PROGRESS | SSH incident and repeated waiters observed; fleet sshd fix remains briefing-only here. |
| 74 | DONE | epyc8 returned to 467 GB in KV ledger; CODEX2-COLREP copy verified and path edited. |
| 75 | IN PROGRESS | Paused total fell versus R46; latest cut still 1,309 GB. |
| 76 | IN PROGRESS | New work moved to epyc10 and other hosts, available headroom is time dependent. |
| 77 | IN PROGRESS | epyc9 recovered to 265 GB available at latest cut but keeps 279 GB externally paused. |
| 78 | IN PROGRESS | Current fairshare and unit failures posted; fleet-wide swap/OOM and cap controls unsettled. |
| 79 | IN PROGRESS | `UNIT-FAIL.md:2` says intel2 OK, no specific wave-config root-cause closure. |
| 80 | NOT STARTED | Sync reversion remains documented, no append-only or equivalent fix receipt. |
| 81 | IN PROGRESS | Owner override improves assignment; LIVE-LANES and OWNER-ALIAS still lag. |
| 82 | IN PROGRESS | Exact stale-process cleanup in EPYC8-DISK; duplicate hourly and ARM loop remain. |
| 83 | IN PROGRESS | Two COLREP orphans stopped; old HEAD/QCNODE exact disposition remains absent. |
| 84 | IN PROGRESS | Codex archive transfer and prior adoption documented; current intake and orphan ledger open. |
| 85 | NOT STARTED | Milestones still stop Dec 6. |
| 86 | IN PROGRESS | New jobs and owner overrides have some IDs; the uniform R46 ID/ETA ledger remains absent. |

### R46 Codex status table

The Codex R46 post reused `R46-01` onward. The **C** prefix below disambiguates those source rows.

| R46 Codex | Status | Latest evidence |
|---|---|---|
| C01 | IN PROGRESS | Seven published withholds, plus counted `hd_ctl` discrepancy and kitless 15-real-row check. |
| C02 | IN PROGRESS | Kitless fresh retry IDs exist; uncapped lists and same-ODB final qualification absent. |
| C03 | NOT STARTED | Latest HOURLY/OPS still lead with 639/495. |
| C04 | IN PROGRESS | Current series and prior lift attribution exist; fresh per-die event ledger absent. |
| C05 | IN PROGRESS | Exact path fixes for COLREP; general alias/pack/selected-DB join absent. |
| C06 | IN PROGRESS | 15-row S81 difference persists despite retire cohort and override work. |
| C07 | IN PROGRESS | Actual QC combined DB checks exist; pins-only and full die coverage still incomplete. |
| C08 | IN PROGRESS | Marks have partial jobs and persistent identity gaps. |
| C09 | IN PROGRESS | PUSH-GATE uses actual test counts; timestamp and number provenance gaps continue. |
| C10 | IN PROGRESS | Latest corrected HEAD DRT arms still reading design in `PLACE-HEAD.md:73`. |
| C11 | IN PROGRESS | `SIGN-HQ.md:216–217`, repaired ctl arm qualified by measurements; signed record pending. |
| C12 | IN PROGRESS | New spn_end timing failure, selected-SHA fresh DRC and spot join absent. |
| C13 | IN PROGRESS | `PUBLISHED-COUNT.txt:9` retains serdes mark; separate spot repair lacks execution proof. |
| C14 | IN PROGRESS | mesh_e class split established; actual hd_mesh roster candidate remains unqualified. |
| C15 | IN PROGRESS | Dedicated west real-marker arm launched, separate from live north arm. |
| C16 | IN PROGRESS | `HEAD-TILE-HOLD.md:1`, hold pick and distinct DRC/roster candidates. |
| C17 | NOT STARTED | No full retained-roster spot repair ledger following D9. |
| C18 | IN PROGRESS | Latest ctl boundary read and partial QC PG, no parent integration proof. |
| C19 | IN PROGRESS | Some exact HEAD ECO IDs appear in HEAD-FIX and SIGN-HQ, complete batch manifest absent. |
| C20 | IN PROGRESS | Archive SDC availability clarified; exact golden/overlay table incomplete. |
| C21 | IN PROGRESS | Reported clean keepout census on repaired DB, nine exact real markers remain. |
| C22 | IN PROGRESS | No explicit verification of seven unverified files for band 18–19. |
| C23 | IN PROGRESS | Real combiner result and handoff, 441 opens still need fixes. |
| C24 | IN PROGRESS | QC census and corrected subset established; production full rescreen absent. |
| C25 | IN PROGRESS | `sle_ctl` resolved to QC-CL622B; q00 and ATTEND ownership gaps persist. |
| C26 | NOT STARTED | Production layer disposition unresolved. |
| C27 | IN PROGRESS | S81 base size extracted; final combined outline and approval missing. |
| C28 | IN PROGRESS | q3 and q5 raw reports read; shared fail-propagation fix unproved. |
| C29 | DONE | Six exact live rescans zero and proxy wording corrected. |
| C30 | NOT STARTED | t15 diagnosed; no selected clean rebuild or broader reservation census. |
| C31 | IN PROGRESS | Seam/abstract trials run without production witness. |
| C32 | IN PROGRESS | Leaf corridor arms and resumes active; t60 selected export and isolated controls open. |
| C33 | IN PROGRESS | KV `TYPE_SPLIT` and remaps diagnosed; no production grown bind. |
| C34 | IN PROGRESS | Narrow examples including HG under way; production fork unselected. |
| C35 | IN PROGRESS | Real PRE and launcher corrections documented; common transactional receipt absent. |
| C36 | IN PROGRESS | Channel path repair deployed; actual placed comparisons incomplete. |
| C37 | IN PROGRESS | HG example launched and band tools landed; current-stack family exports absent. |
| C38 | IN PROGRESS | New owner overrides and current paused ledger, as-bound pair and exact releases unfinished. |
| C39 | DONE | epyc8 recovered, writer/copy/delete evidence posted. |
| C40 | IN PROGRESS | Real QC replay moved off epyc13; contention closure and writer count missing. |
| C41 | IN PROGRESS | epyc14 trigger and latest disk reads posted; below threshold with no complete cleanup proof. |
| C42 | IN PROGRESS | Current paused and over-cap evidence, exact release ledger missing. |
| C43 | IN PROGRESS | Partial audit and readable copies, no epyc14 manifest/count/restore join. |
| C44 | IN PROGRESS | Preflight merged, new varF4 host capability and kit failures show remaining gaps. |
| C45 | IN PROGRESS | Test scopes and new tools documented; promoted real-DB negative tests pending. |
| C46 | IN PROGRESS | S81 resume IDs and HOLD-ECO-GRT merge now present; broad recovery and real Tcl replay open. |
| C47 | IN PROGRESS | Exact orphan cleanup and overrides in place; redundant writers and missing owners remain. |
| C48 | IN PROGRESS | Prior Codex adoption and COLREP archive update, silent-job and selected-credit intake incomplete. |
| C49 | IN PROGRESS | D9 and some technical choices recorded; no current decision queue or dated milestone set. |

### R46 proposed lanes and evidence of existence

| R46 proposed lane | Evidence in R47 |
|---|---|
| SIGNED-DRC-SWEEP | No dedicated lane found. SIGN-HQ covers a subset. |
| EXPORT-GATE | Exists, two commits and release-gate post. |
| RECORD-BOOKING | Exists, audit and corrected premise posted. |
| PUSH-GATE | Exists, summary gate and nightly restart posted. |
| QC-SDC-TABLE | No dedicated lane found. QC-MINKIT, QC-KEEPOUT and STACK-TOOLS have partial inputs. |
| QC-TILE-CHECK | No lane by that name found. QC-CENSUS has partial measurement. |
| QC-TILE-CLOCK-GAPS | Functional successor **QC-CLOCK-GAPS** is named in the combiner handoff. Its own execution post is absent. |
| QC-RESIDUAL | No dedicated execution post found. QC-CL622B and QC-PLACE still cover subsets. |
| HD-SERDES-808 | No dedicated execution post or unit found. |
| HEAD-SPOT-REBUILD | No dedicated execution post found. |
| HD-TILE-DRC4 | No dedicated execution post found. HEAD-TILE-HOLD owns its separate arm. |
| KV-SPLIT-NETLIST | No dedicated lane found. KV-REFLOW reports the diagnosis. |
| KV-PV-GENFIX | No dedicated lane found. PLACE-KV and KV-PVPC cover related work. |
| S81-DSDV-REBUILD | No dedicated lane found. PLACE-S81-DSDV/PLACE-S81-SVC and the retire list cover subsets. |
| S81-NOSTACK-CENSUS | No dedicated census found. S81-PAD-RESCAN covers the named examples. |
| FLEET-HYGIENE | No dedicated lane found. EPYC8-DISK and CHANNEL-AUDIT-REPAIR did specific hygiene work. |

Additional new scopes with substantive posts are **ROUTED-FAILS**, **S81-GRT-OVERFLOW**, **S81-EGRESS-BIND**, **KV-CLAND-BAND**, **KV-HG-REBUILD**, **CHANNEL-AUDIT-REPAIR** and **HD-LEP0N-REAL10**. **S81-SLIVER-SHORTS** has a named handoff and no executed fix in the supplied evidence. **S81-SVC-PLANROWS** has an empty post. The gap owner overrides cover some of these lanes before the live-lane registry does. `RECORDS-HYGIENE.md:253`, `ROUTED-FAILS.md:35–36`, `QC-WIRE-COMBINE.md:32–36`, `LIVE-LANES.tsv:39–60`.

### R44/R45 carryover that still changes the release path

The R45 triage rows remain actionable where they demand **selected-hash exports** or a **production readback**. The newer evidence closes particular subtasks, including the seventh DRC mark, six-column rescans, the M9 census rule, the seven-band combiner run and exact epyc8 moves. The unresolved carryover is the strict headline and source join (T45-02, 04, 09–18), HEAD real-roster and spot/timing handoff (19–32), QC ECO, bands, tile and PG coverage (33–43), S81 combined width and production checkpoints (44–56), KV varF4/pair/production selection (57–72), and host, ownership and reproducibility (73–93). R44’s reopened count, runtime, placement and safety issues carry into these same assignments. The latest posts supply new execution IDs for only part of that workload. `R45-TRIAGE-1211.tsv`, `REVIEW-R44-1211.md`, `REVIEW-R44-codex-1211.md`, `RECORDS-HYGIENE.md:247–254`.

## Replication outlook

- **S81 · ESTIMATE: highest volume and geometry risk.** The published backlog is **106**, with substantial dead work, a missing audit cohort and no bound combined die. Start replication from a valid reset and collector bind, a current routed leaf/service example and a powered CFG7-connected column witness. S81-only sign-off work can continue where it does not consume the critical route host or writer. `STAGE1-SUMMARY.txt`, `DIE-S81-KV.md:268–275`, `S81-COLMERGE.md:45–78`.

- **HEAD · ESTIMATE: shortest counted block-route backlog, high roster risk.** HEAD has **32/32** in the published unit tally and one old-stack obligation. The main risk is replacing provisional LEP, ctl and tile inputs late enough to require rerunning the die. A selected exact roster and an actual DRT export define when full-die timing and DRC can close. `STAGE1-SUMMARY.txt`, `PLACE-HEAD.md:70–73`, `HEAD-ROSTER.md`, `SIGN-HQ.md:216–217`.

- **QC · ESTIMATE: strongest integration checkpoint so far, with a large repair cohort.** The real seven-band combination can be replayed, and terminal-level repairs for **441** clock opens plus M12 and remaining bands determine its value for die replication. The signed unit shortfall and exact-SDC repair path need independent progress in parallel. `QC-WIRE-COMBINE.md:28–36`, `QC-KEEPOUT.md:36–41`, `PUBLISHED-COUNT.txt:4,9`.

- **KV · ESTIMATE: example-to-production transfer is the schedule risk.** Narrow varF3 gives examples a usable basis. Wide arms may meet the outline cap but lack the production bind. A complete PV, PC, HG and hub example set, exact pair parameters and canonical repaired bands must become reproducible before a wave of sibling launches can retire the backlog. `KV-AREA.md:544,563–570,598–608`, `KV-REFLOW.md:13–20`, `KV-HG-REBUILD.md:17–20`.

## Required versus observed rates

**ESTIMATE:** required rates assume the deadline is end of Dec 31 PST, **20.46 days** from Dec 11 at 13:00. **EXTRACTED:** targets and counts come from the published tally. Observed rates are net credits per day over **Dec 10 09:40 to Dec 11 12:44** and **Dec 11 00:42 to 12:44**. They include intake and swaps. The reroute basis excludes all 12 published old-stack credits. The strict signed basis uses published 394 pending the `hd_ctl` discrepancy. Source files are `STAGE1-SERIES.tsv:158,196,220–235`, `STAGE1-SUMMARY.txt:1–23`, and `PUBLISHED-COUNT.txt:3–10,15,18,25,28`.

| Die | Stage 1 credited / target | Stage 1 gap published / with old-stack reroutes | Stage 1 needed/day published / with reroutes | Stage 1 observed/day long / recent | Signed credited headline / strict | Signed target | Signed needed/day headline / strict | Signed observed/day long / recent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S81 | 368 / 474 | 106 / 106 | 5.18 / 5.18 | 23.94 / 13.96 | 117 / 117 | Outside scope | — | 0 / 0 |
| HEAD | 32 / 32 | 0 / 1 | 0 / 0.05 | 0 / 0 | 29 / 28 | 32 | 0.15 / 0.20 | 1.77 / 0 |
| QC | 192 / 195 | 3 / 3 | 0.15 / 0.15 | 0.89 / 0 | 166 / 160 | 195 | 1.42 / 1.71 | 11.53 / 0 |
| KV | 116 / 177 | 61 / 72 | 2.98 / 3.52 | 7.09 / 9.97 | 89 / 89 | Outside scope | — | 0 / 0 |
| Active four, signed scope HEAD/QC | 708 / 878 | 170 / 182 | 8.31 / 8.90 | 31.92 / 23.93 | 195 / 188 | 227 | 1.56 / 1.91 | 13.30 / 0 |

If `f0936b698c2c` is confirmed as an additional strict withhold, HEAD needs **5**, or **0.24/day**, and HEAD/QC need **40**, or **1.96/day**. Those are unit rates. The required production-level results are **four full-die routed exports and two full-die sign-offs**, with **zero** completed witnesses in the supplied evidence.

## What would make Dec 31 fail

1. S81 never obtains a strict bind on a combined outline that the owner accepts.
2. S81 replicates column or leaf arms before proving the CFG7 landings, relay reservations and powered seam on an exported route.
3. KV keeps switching between narrow examples and wide bind repairs without selecting a production plan or publishing reproducible family kits.
4. HEAD completes DRT on a provisional roster and needs another die run after substituting LEP, ctl or `hd_tile`.
5. HEAD or QC relies on signed receipts from a different SHA, an old exported record or a route with fresh real DRC.
6. QC retains source-tile clock opens or leaves the production merge without full PG, connectivity and M12 rule checks.
7. HEAD/QC signed throughput stays flat because DRC, hold and SDC provenance are each proven on different databases.
8. epyc13 stalls under I/O pressure, epyc14 loses usable disk, or paused residency and repeated launch failures consume the fleet’s remaining route windows.
9. Sweep, mirror GC or archive path drift removes a counted checkpoint or Git object store that downstream jobs still need.
10. COORD leaves the six production witnesses without dated owners and recovery windows until a failed die run can no longer be repeated.
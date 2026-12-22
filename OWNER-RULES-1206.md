PURPOSE: academic validation of the architecture. Nobody will tape this out. Prove everything routes and works together; squeeze later.

1. STAGES (order of work, never mixed): stage 1 = exported detailed routing only; stage 2 = timing; stage 3 = merged DRC + equivalence. Nothing from a later stage (timing, CTS/hold/skew, latency, merged DRC, LEC, parent hold, tape-out-grade DRC classes) gates, stops, holds or delays an earlier stage: not a launch, not a route, not credit. Clock trees are still designed/rebuilt in parallel but never block. Report stage 1 for a type first.
2. LATENCY IS NEVER A DESIGN BUDGET: hardware has no fixed latency budget; compilers/schedules adapt to the as-built hardware at the END. Prefer LATENCY-INSENSITIVE hardware (valid/ready, credits, tagged/elastic/deskew buffers, header-driven capture) over equalising with pads/calendars wherever a receiver samples at a fixed offset (PV, pair link, score tag, service arrival, feed-through lanes, ...). Latency/arrival/pad/rank checks are advisory everywhere.
3. DATA PATHS ADD REGISTER STAGES: extra cycles/stations are free; multicycle/lower rate only for reset-release legs. Applies to every failing data leg of every family.
4. RADICAL, NOT INCREMENTAL: change magnitudes by 10x (10 um -> 100 um), die and reticle may grow, area/flops/latency are not constraints. Never run a ladder of small steps; start at the radical end; shrinking is a later project stage.
5. LOWEST RISK, NOT CHEAPEST: when choosing among designs pick the least risky (tested/benched/robust), never the smallest in flops/area/cycles; but do not call a fragile fixed-latency design 'low risk'.
6. HOSTS ARE ALREADY TERMINATED: nothing on a host is precious. Only a RUNNING process/container protects a path. Everything else is deleted or archived to AGIdock (best effort, async). No age, lease, .keep, post-name, lane-iteration, signed-not-exported or ancestor keeps; no 'ask the owning lane first'. Applies to all hosts, the hub scratch, localhost and every cleanup tool.
7. ARCHIVE/EXPORT NEVER BLOCKS: archive, export, retire, ingest, disk reserve, AGIdock space, merged-DRC rows and paperwork never block a wave, launch, delete or count. Localhost keeps only tiny records (INDEX row, signoff json, hashes). Old exports in AGIdock that are no longer needed are deleted.
8. CREDIT: four tiers (routed / routed+DRC / routed+timing / signed off); tile-composed columns and private signed exports COUNT; port-start (input-port) hold is the parent's job, fixed mechanically by delay buffers, never a type defect or blocker; equivalence PENDING is acceptable.
9. HOLDS AND GATES: a hold/gate whose release condition is a timing/latency/probe/review/equivalence/paperwork condition is lifted. Throttle only by real memory admission. Static prechecks are advisory unless they prove the run cannot route.
10. PARALLEL AND AGGRESSIVE: many arms in parallel, first routed arm wins and is replicated to the whole family; no pilots, no waiting for reviews, no one-job-at-a-time queues; do not stop with jobs unattended; hold live watches.
11. OWNERSHIP: one owner and one mechanism per problem; ownerless problems get a lane now; Fable plans/reviews, Sonnet executes (Fable available again; Sonnet on 429); Codex results accepted as posted.
12. HOW COORD ACTS: owner statements quoted verbatim to lanes are the owner's own; never wait for a second confirmation; if a lane refuses, do the action myself. Do not ask permission for things the principles above already cover; ask only for real decisions (capacity, scope changes). Questions in plain text with a recommendation.
13. NO GITHUB KEY REVOKE; main head auto-promotes to rt/current after its own tests (no qualification run).

14. RESUME, NEVER RESTART: any flow (kit stages, sign-off chain, plan gates) that fails for a tool/infra reason resumes from the last good stage; never redo from scratch; never wipe a run dir on failure; kits always run on a full rt snapshot (no frozen/sparse tool copies).
15. KILL FRICTION AT THE ROOT: when something is slow ask why until the root cause (waiting -> one-host dependency -> large folder -> irrelevant files/old outputs in it) and fix the ROOT (lean trees, replicated inputs, unpinned scheduling, deleted legacy); keep everything moving across the whole fleet; delete legacy folders fast; do not be protective or slow.
16. CONSEQUENCE OF RULE 6: a kit/work dir with NO live process or queued ot-run client is deleted by the retire/sweep within minutes (arm A of the columns lost its placed db this way at 15:44 UTC). When you cancel/restart a job, QUEUE THE REPLACEMENT FIRST (a queued ot-run client with the --dir in its cmdline protects the path) or keep a holder process; never leave a dir you plan to resume unattended; export what you need (small record) before stopping.
17. ROUTER: every new kit now routes with the ot6 image by default (rt/current 02b4100f57f5, 12-06 08:22 PST). If a type regresses vs stock, set OT_ORPATCH_PROFILE=stock (exact old kit) or OT_ORPATCH_ROUTER=stock (keep other knobs, old router) in that kit gen env and say so in your post. Latency checks are advisory by default (OT_LATENCY_STRICT=1 to restore).

- 2026-12-06 (OWNER, verbatim): "standing instruction in the review order says the hub is coordination-only - this is incorrect, remove it. I have never made that decision". intel2 is a build host again (150 GB scratch2 floor; memory-only admission).
- 2026-12-06 (OWNER, verbatim): "move the coordination to localhost." STATUS 21:50 PST (lane COORD-MOVE): the hub is STILL intel2 (ssh intel2, ~/coord). Only ot-copy-reaper runs on localhost. The single ~/coord flip was rehearsed (no double launch, no stop) but NOT done: the wave tick uses the hub disk as fleet storage (kw45 source snapshots 373 GB, admission bundles 140 GB fetched by hosts from "hub", closed-kit archives 164 GB); on localhost every new job would fail at admission and archives would land on localhost. Needs a decision: storage-host split in code (recommended), or big trees + host ssh access on localhost, or leave the wave tick on intel2. Merged tools: foreign_drivers caeb59e4ddbe, ot-run OT_RUN_HUB_REMOTE 1e503e225bb4, ot_hub hub identity 8d1ba3ab8fe8. Do not start hub services on localhost or stop hub timers outside COORD-MOVE.md (section 12 = current state).

## OWNER 12-06 late (verbatim: "1 yes, 2 C")
1 (asked: may a block use the spare M9 layer over its own area, once the die plan first reserves the M9 tracks the die's power, clock and reset need there?): YES.
2 (asked: where should coordination run? C = leave the wave scheduler on intel2): C. The COORD-MOVE flip is closed; the hub stays intel2.

## OWNER 12-07 00:00 (verbatim)
"yes, cap running jobs to 2x threads, pause don't kill"
Threads of running jobs <= 2x each host's threads; excess paused and resumed automatically, never killed. Memory admission unchanged. Lane FLEET-TRIAGE owns the controller; never treat a paused job as hung.

## OWNER 12-07 00:2x: "yes" to COORD plan on congestion
1 wait for the added-layer test before changing any die plan permanently; 2 if extra signal layers bring hg and PV near zero overflow at about today's size, adopt them and drop the large growth; 3 else layers plus modest growth, within a 26x33 mm reticle where possible; 4 growth only where measurement shows channels are the problem.

## 12-07 01:00 layer test result (COORD applying the owner rule of 00:2x)
+M10..M13 fine layers: hg GRT overflow 0, PV 10, today size (GRT only). Adopt for hg/PV as "ASAP7 + 4 added layers"; drop KV large growth except one fallback build until a detail route passes.

## OWNER 12-07 01:2x (verbatim): "yes, add one more horizontal signal layer"
METAL STACK FOR ALL DIES: M1-M9 unchanged (nothing inserted between them); M10 (H), M11 (V), M12 (H) added signal layers (80 nm, M8/M9 rules); M13, M14 thick layers carrying die power, die clock and very long wires; M8-M9 freed for block signals. Each block keeps its own max routing layer, so routed blocks stay valid. Report as "ASAP7 + 5 added layers"; every added value is an assumption. Supersedes the earlier M10..M13-fine plan with die PG left on M8/M9.

## OWNER 12-07 01:3x (verbatim): "yes, consolidate to about 8 owners and stop new experiments. cap count the threads each build step actually uses"
OWNERS (agent ids; only these are live): 1 S81-COLUMNS affd94c22186a5ed6; 2 S81-BLOCKS a3a7689c2f17ea06d; 3 KV a19d824c451218062; 4 QC af4ed81a0c4568ef1; 5 HEAD-BLOCK a4dd31d5df15af168; 6 DIE-ASSEMBLY (all four dies) a377f0b88273b7e5b; 7 STACK-TOOLS (metal layers + die-planning tools) a53ef0855dd4cde7d; 8 FLEET acc4ad528c9cdbb20; plus the owner-ordered single timing owner AUTO-CLOSE2 a0325253f62cdd228.
RULES: each family builds ONE example until it routes, then copies it. No new experiments. Running tests stop unless a current decision depends on them (the 14-layer stack, the register spread). M9-only and die-growth arms are superseded. No new lanes without a gap that none of the owners can take.
JOB CAP: the 2x limit counts the threads each running build step actually uses, not what the job claims.

## OWNER 12-07 04:40 (verbatim)
"new server: set up and use it immediately, and add it to the fleet" (epyc14 = 88.216.197.85; account with the same login keys and root setup approved). No existing host authorized_keys changes.

## OWNER 12-07 07:3x: "yes" to COORD recommendation on S81 columns
Flat columns in the existing slots only (option A). The 12 tile-composed columns leave the signed total and are listed separately as provisional (no assembled routed column). Tiles with die growth (not squeezed channels) only if the flat examples fail to converge today, after reporting the numbers.

## OWNER 12-07 (verbatim): "if flat columns turn out to be hard to route, go with larger die"
Standing authorisation: no further question needed. COORD criterion (changeable): a flat example is hard to route if GRT overflow stays >= 1,000, or detail-route violations are not falling steeply pass over pass (not under half after two repair passes), or no converging route by end of 12-07. Then grow the S81 column slots / die (die and reticle may grow), one example first, then re-plan.

## OWNER 2026-12-07 ~17:00 PST (verbatim)
"can you retry routing of all the failed types using the +2 layers approach (+M8, +M9 for signals, top metal layers for clock and reset)? if channel is too narrow, first increase the channel, and retry routing with additional layers"
Applies to every unit whose global or detail route failed: block signals up to M9, die clock and reset on the added top layers; narrow channel -> widen first, then retry.

## OWNER 2026-12-07 (verbatim)
"if any obviously bad physical design, fix the physical design right now. including increasing channel width, moving register banks, re-arranging the cores in the layout, etc"

"if there are multiple defects, fix all of them in parallel" (OWNER 12-07, verbatim)

## OWNER 12-07 17:00 (verbatim): "yes, split the S81 block owner"
S81-BLOCKS a3a7689c2f17ea06d now owns S81 slice leaves + kv_leaf only. NEW OWNER S81-SVC a1ee72400499d04f0 owns svc_*, dsdv_*, serdes__*, slice_station and other non-leaf non-column S81 units.

## OWNER 12-07 17:05 (verbatim): "do not limit the owners to 8. you are free to use a lot of parallel subagents"
The 8-owner cap is lifted. New lanes added by COORD (each with its own units, handover from the previous owner, no duplicates): S81-LEAF-ERR, S81-DSDV, S81-SERDES, KV-PC, SIGN-QC-HEAD, SIGN-KV, SIGN-S81, DIE-QC, DIE-S81-KV.
S81-SVC keeps svc_* (and slice_station/other); S81-BLOCKS keeps leaf congestion classes + kv_leaf; DIE-ASSEMBLY keeps the HEAD die; AUTO-CLOSE2 keeps the timing tool (register insertion, clock balancing) and the spines; KV keeps PV, hg/hgi, hub.

## COORD 12-07 17:35 (after the 17:01 incident: 99 live routes stopped by a pattern-based dedup)
Never stop processes or jobs by pattern or by shared --dir: only a job you launched, verified by unit name. Keep scripts in a per-lane folder.

## 2026-12-08 01:30 OWNER: METAL STACK = ASAP7 + 4 (13 layers). Supersedes the 14-layer (M10-M12 signal + M13-M14 thick) entry.
Owner verbatim: "i feel that a better approach is both: M8-M9 for signal routing + M10-M11 top thick metal layers for clock and reset + moving things apart (moving registers, widening channels, re-layout for local congestions), so we simply add 2 top metal layers for die-level routing, which is credible because ASAP7 was never designed for die-level routing and typical N7 process has 13+ layers"
COORD proposed 13 layers because KV hg/PV and HEAD lep0N are far over at M9; owner verbatim: "yes, I agree".
RULE:
1. M1-M9 ASAP7; block signals use M8-M9. M10 (H), M11 (V) added SIGNAL layers, ONLY for blocks whose congestion cannot be fixed physically.
2. M12, M13 thick: die power, clock, reset. No block signal on M12 or above.
3. Physical fixes first (move registers, widen channels, re-layout local hot spots) before using M10-M11.
4. From now: every new or restarted block build has MAX_ROUTING_LAYER <= M11 (default M9). No new M12 signal builds. M10/M11 geometry is unchanged, so builds using <= M11 stay valid.

## 2026-12-08 01:40 OWNER: M10-M11 PITCH = 124 nm (coarser, per the published TSMC N7 table).
Owner verbatim: "yes, adopt the coarser pitch according to TSMC table."
RULE: 13-layer stack with M10 (H), M11 (V) signal at 0.124 um pitch (not 0.080); M12 (H), M13 (V) thick at 0.720 um. M1-M9 unchanged.
Consequence: only builds whose top signal layer is <= M9 are unaffected. Anything using M10 or above must use the new 13-layer tech; earlier 80 nm M10/M11 results are old-stack.

## 2026-12-08 01:50 OWNER: PITCH IS FIXED; move things apart.
Owner verbatim: "if it does not close, you should move things apart rather than changing the pitch."
RULE: a block that does not close on the 13-layer stack (M10-M11 at 124 nm) is fixed physically (spread, widen channels, move register banks, re-layout, grow within the reticle). Do not fall back to a finer M10-M11 pitch or add layers.

## 2026-12-08 01:55 OWNER: M10-M11 ARE EXCEPTION LAYERS; FIX BAD PHYSICAL DESIGN NOW, ROUTED OR NOT.
Owner verbatim: "yes, I agree using M10-M11 as an exception. the narrow channels and placement problems and register movements and KV die area increase should be done immediately, because these are bad physical designs that would be spotted by any expert, regardless of whether or not it can close routing"
RULE:
1. Default block signals M2-M9. M10-M11 (124 nm) only for a block where a physical fix at M9 was tried and failed; every exception is listed (unit, what was tried, overflow) in ~/coord/lanes/M10-M11-EXCEPTIONS.tsv.
2. Narrow channels, bad placement (empty area beside congested area, stranded or script-packed register banks, macro walls) and the KV die area increase are done IMMEDIATELY, whether or not the block/die can already route. Includes blocks that already routed.
3. COORD interpretation: an existing counted record stays counted until its fixed replacement records; mark it "layout to be replaced".

## 2026-12-08 02:00 OWNER: RETICLE IS NOT A HARD LIMIT FOR S81.
Owner verbatim: "S81 has almost no room to grow: the reticle size is not a hard limit, you should grow it if needed."
RULE: S81 blocks and die may grow past 33 x 26 mm where a good layout needs it (wider channels, spread macros, register room). Supersedes "within reticle" for S81. COORD: grow only as much as needed; record the die size and the overshoot after each outline change.

## 2026-12-08 02:10 OWNER AGREED: S81 DIE PLAN.
Owner verbatim: "yes, agreed" to COORD's recommendation:
1. rs t2_att stays within its slot (larger 2229x2022 version only if the in-slot M9 build fails).
2. Column groups grow in height only where an M9 build in the current outline proves it necessary (h10_r0_p4, h9_r0_p3, h10_r0_p1).
3. No shrinking of mostly-empty types.
4. Die-level wiring channels are added if the die floorplan review (PD-AUDIT) agrees (~0.4 mm width).

## 2026-12-08 02:35 COORD: die channels ON HOLD (all four dies).
Owner asked (verbatim): "in addition I remember we had channels and routing space planned inside the cores, so why we need channels? I remember we made the abutted layout decision before closing cores"
COORD: the owner is right; withdraw the die-channel additions (supersedes item 4 of the 02:10 S81 plan until the owner says otherwise). Dies stay abutted; routing, feedthrough, relay and die clock/reset sites belong inside blocks. A die channel needs measured evidence (die route overflow, or die cells with no legal reserved site).

## 2026-12-08 02:55 OWNER: STAGE 2/3 GETS THE SAME CPU PRIORITY AS STAGE 1.
Owner verbatim: "yes, get the same CPU priority" (to: should timing and sign-off runs get the same CPU priority as new builds?)
RULE: timing, ECO and sign-off (stage 2/3) jobs run at the same CPU shares as builds (1024, not 128), on all hosts, running and new jobs. Memory admission and the thread cap rules are unchanged.

## 2026-12-08 03:00 OWNER: DO THE FOUR ABUTTED-DESIGN FIXES IMMEDIATELY.
Owner verbatim: "go with these 4 immediately" (the plan below).
1. INSIDE BLOCKS: every type checked for gaps where wires needed > tracks available (by connection count); owners move macros/register banks, add register stages, grow only if that fails; a new build with an overfull gap is fixed before launch. Done: failing types route at M9; M10-M11 only on the exception list.
2. CLOCK: every block reserves the die clock buffer spots; record fails if a spot has anything drawn; die trees only on those spots, far fewer buffers. Done: real-block check finds no die cell on block logic.
3. RESET: same reservation and check incl. reset relay positions; register stages on over-long reset wires (KV hgi first); die reset on M12-M13.
4. ACROSS DIE: die global route redone on 13 layers; then one full die detail route, QC first. Done: no shorts. Die channels only if it shows a need.
All four run in parallel; none gates stage-1 block routing already past placement.

## OWNER 12-08 ~17:40 (verbatim)
- "yes, you need to redo the placement immediately using fable lanes" -> lanes PLACE-HEAD, PLACE-QC, PLACE-S81-LEAF, PLACE-S81-DSDV, PLACE-KV own placement design.
- "KV timing cost is fine." (~+21 cycles on PV column commands)
- Asked whether to cut to about 16 lanes and park sign-off: "no. do not park the sign off work."

- 2026-12-09 18:59 PST OWNER (answers via COORD; verbatim: "yes, S81 die size is ok. 2. count them. 3. yes. 4. accept. 5. yes."): (1) S81 combined die candidate 33.90 x 26.53 mm accepted (limit 34 x 28). (2) Repaired S81 columns COUNT at routed (Option A), marks stay. (3) Blocks marked "layout to be replaced" count as-is on Dec 31. (4) HEAD hd_serdes: ACCEPT the repaired record (a41b4bf960) and the PG-only repair of 7853e16df296 with 808 spots re-sited; no full rebuild. (5) HEAD strap-over-spot relaxation for the 360 spots: YES. Items 6-8 (Codex PID 4053287, intel3 24 h floor, merge item 80f3985178af) not decided: owner asked for plain explanation.
- 2026-12-09 22:05 PST COORD record of standing owner decisions (from owner answers 12-08, already binding, written here because R36 found them missing): (a) Dec 31 scope = stage 1 (exported detailed route) on all four dies + sign-off for HEAD and QC only; (b) S81 die at most 34 x 28 mm (growth allowed, report size), KV within the reticle 26 x 33; (c) example-first: counted siblings wait for their family example, unrouted rows first.
- 2026-12-09 23:50 PST OWNER (via COORD; verbatim): "equivalence pending is not problem. other marks should be fixed and rerouted". COORD reading: equivalence PENDING is excluded from marks (NOT-EQUIVALENT stays a defect); every other mark on a counted unit (layout-to-replace, merged-deck/PRL/landing, open pins, router DRC, slot, keepout, old stack, die-obligation, no die-bay read-back, gate unverifiable, signed-source unverified) gets an owner lane and a fix route (check / ECO / re-route / re-sign-off) in lanes/MARKS-TO-CLEAR.tsv; counted units stay counted while their marks are cleared. Open question to the owner (not yet answered): must the die-bay mark be cleared by rebuild by Dec 31, or may counted leaves not otherwise rebuilt keep it.
- 2026-12-11 OWNER (via COORD): independent work gets its own new lane, not funnelled into busy lanes; use an existing lane only when the work needs that lane's live state (memory entry owner-independent-items-own-lane-1211).
- 2026-12-11 COORD operating rules from today (not owner decisions): (a) no full clones on the hub; use sparse filtered clones on epyc10. (b) The hub queue repo depends on the owner checkout objects: no git gc --prune there. (c) sshd MaxStartups and LoginGraceTime are aligned on all hosts; never add an earlier-sorting drop-in with a lower value. (d) A unit exit code is not a verdict: read bind_report.json, g0_report, signoff.json and the raw logs (bind rc 1 with 3 EMIT errors ended as unit exit 0 on 12-11).
- 2026-12-12 OWNER (via COORD, written 12-13 after R57 found them missing): rebuild the 23 no-db units at lowest priority; accept QC cland waivers for sta_cland_w259_s_s6 and sle_cland_w515_s_201 and the t61 waiver; report strict three numbers (routing, timing, DRC); keep lease-blind autoclean. Also 12-12: start sign-off lanes for S81 and KV (widens Dec 31 sign-off scope); KV slot shrunk to 1278.72 um for io_cor, io_cor_v1, hub_Ei (no rebuild at 1494.72).
- 2026-12-13 OWNER (verbatim): "you need to resume the containers. you should remove the pause mechanism as our resource constraint is memory, not CPU, so pausing containers do no good". COORD: no pausing/freezing, no fairshare or pause guards; admission is memory only; the 2x-threads cap is not enforced by pausing any more. Texts saying "pause not kill" are superseded.
- 2026-12-13 OWNER (verbatim): "accept the 2-cycle contract" for hd_ctl_n (46 unit bits + 2 lepf bits into ot_s81hd_ctl_nstrip); waiver SDC block apart from the golden SDC.
- 2026-12-13 OWNER (verbatim): "always do them yourself and do not need my push to do the categorization and pushing" (open-unit table by die/reason, priorities, lane pushes every hour).
- 2026-12-14 OWNER (COORD-relayed 12-14, paraphrase, no verbatim text on the hub; items 2/4/6/7 unverified): answers to seven open decisions. (1) KV plan lineage: old-lineage records still count with an owed-plan-row mark; new-form kits are built on the plan of record in parallel and supersede them (hub sources: KV-PV1.md:24, PLAN-RECONCILE.md:63,89, KV-LANE.md:779). (3) Codex DNC lift for col_h9_r0_p1__t1__pva2e3974f, sha 595397bd616d32cc72b84195a3c6e9d1896586cf0b6983d76ec6dbc0dfb9fe14, applied in CODEX-DNC-LIFT.tsv; the Codex DRC 0 is route-window only (S81-COL-LANE.md:606-612). (5) S81 die growth: go (t72 about 2100, t6c, t7c, t8, rs rows; REVIEW-R75-1216-fable.md:380 lists 'S81 growth go'). UNVERIFIED items: (2) mgd_hard_macros gate patch: list the affected units first, no change yet; (4) non-routing fixes now in parallel, superseding the 12-13 routing-focus deferral; (6) epyc13 open for bulk builds (10-min stagger, MemAvailable > 150 GB); (7) merge feat/kv-struct-tools and q6d-stack13-g0 and cut an rt release, with exact commands still approved by the owner before any push.
- 2026-12-16 OWNER (via COORD message, verbatim; relayed by message so not in COORD.md; quoted in lanes/posts/S81-LEAF-OVF.md:942): "GEOMETRY GATE IS ADVISORY, ROUTING DOES NOT WAIT ON IT; every result routed after a gate FAIL is labelled as measured on a failing placement, with the image id." It replaces the earlier relayed ruling "no route on t72 until the gate passes"; the hold on t72 armC and armD is released. COORD reading: AUTO-GEOM numbers are still read and reported first, but the geometry gate never blocks a route; label the result.
- 2026-12-17 OWNER (COORD-relayed owner rule 12-17, no verbatim text on the hub; paraphrases in KV-HUBC.md:473, M9-COLUMN-EXPERIMENT-1217.md:8, S81-OVFSTOP-10.md:1287, S81-SVC-OWNER-1217.md:10; code: PR #146 bdf4df1b920, #164 1e9bdbe9f51): default routing stack is M1-M9 and M8 is never the plan; M10-M11 signal use (exception stack M1-M11) only as a listed exception through lanes/M10-M11-EXCEPTIONS.tsv; M12-M13 are die PG, clock and reset; counted M8 units stay counted with the old-stack mark unless an M9 arm shows the result changes. Aggressive-first parallel arms stay allowed. Supersedes the 12-08 wording only in that M9 is now the default.
- 2026-12-18 OWNER (via COORD, verbatim): "yes, fix the abstracts at the source, using the exact views the overflow lane just built from the signed databases. go with M11 immediately for all these types." COORD consequences: S81-OVFSTOP-10 (a2fa52a98aeb34fd3) is the abstract owner (exact views with receipt.json, bound by plan regeneration); M11 is allowed now for units over the M9 gate through exception rows written by the m11_exception writer (cite = this owner instruction + the M9 GRT overflow); stack13 layer only by regeneration; the kits are leased. Also from the same owner message (verbatim): "do the deletion now for all hosts in the fleet". Two-copy rule for counted databases: the owner says he "never requested" it; single-copy counted databases still get a preserve copy (COORD's choice, not an owner rule).
- 2026-12-20 OWNER (via COORD, verbatim; PEAK_RAMP_CHARGE): "yes, fix the deadlock case and do the canary run". COORD consequences: ONE canary host (epyc14), fix = Codex PR #408 follow-ups; canary ran 12-20 12:24Z to 12-21 06:51Z (215 admissions, 148 holds, 1146 probes the old gate admits were held, no earlyoom benefit shown) and COORD ROLLED IT BACK to PEAK_RAMP_CHARGE=0 on 12-21 06:51Z; a new canary cycle only after Codex retunes the charge to measured peak plus margin (replay test on the 12-20 admission log); fleet-wide deploy remains an owner call.
- 2026-12-20 OWNER (via COORD, verbatim): "yes, Codex take over all the work and interface never frozen." and "you need to push forward all the tasks in parallel with codex". COORD consequences: NOT a stand-down: Claude lanes keep pushing every task in parallel; exactly one launcher per arm (name it); Codex posts ONE mover table in CODEX-HANDOFF.md (still not posted); interfaces are never frozen.
- 2026-12-20 OWNER (via COORD, AskUserQuestion answer, verbatim): "Yes, Codex may self-merge". COORD consequences: the independent-review gate is lifted for Codex's own PRs only; Claude lanes still never self-merge; count/ledger guards and COORD's post-merge audits stay; a merged Codex PR is not evidence by itself (CODEX-MERGE-AUDIT).
- 2026-12-21 OWNER (direct message to COORD, verbatim): "you need to use M11 immediately for all unrouted types." COORD consequences (SUPERSEDES the 'M10-M11 only as a listed exception' limit for UNROUTED types): every type that has no routed stage-1 record may route with signal up to M11 NOW (kit MAX_ROUTING_LAYER M11; no prior M9 GRT-only pair or exception arm row is required to start): launch M11 arms for all unrouted types in parallel (aggressive-first), one launcher per arm, memory declared honestly, resume never restart. Counting: an M11-routed unit that reaches the GRT total <= 999 and an exported detailed route counts at stage 1 (gross) and is shown apart in the NET line through the existing OLD-STACK/exception machinery (signal wire on M10 or above); COORD asks the owner whether M11 units should also count in NET. Unchanged: M12-M13 stay die PG/clock/reset only; routed units already counted on M9 are not rerouted; evidence rules (sha-checked records, markers, DRC/timing for signed) stay. The svc_lo family declared OUT 12-21 is REOPENED for M11 arms (OUT was decided under the M9-only limit).
- 2026-12-21 OWNER go with M11 for all unrouted types.
- 2026-12-21 OWNER (direct message to COORD, verbatim): "yes, do the aggressive area growth and use M11 at the same time, for all unrouted types in parallel". COORD consequences: for EVERY unrouted type run M11 (signal up to M11) AND aggressive area growth (plan regeneration of the unit's own outline, S81 may exceed the reticle) at the same time, in parallel: both levers on every unrouted unit, not one after the other; KV may NOT exceed the reticle (KV growth only inside its slot: placement/channel changes); one launcher per arm; plan events gated (plan gate, G0, strict bind); M12-M13 stay PG/clock/reset only; counting as in the 12-21 M11 entry above.
- 2026-12-22 OWNER (direct message to COORD, verbatim): "1. yes. 2. yes. 3. yes. 4. yes." answering COORD's four questions. COORD consequences: (1) M11 units count in NET (future M11 units with no counted exception row enter NET: layers_measured.classify() tool change ordered; today 0 units change); (2) the width-qualified M8.S.8 rule is adopted (hd_ctl_n windowed evidence: 2 M8.S.8 sites) -- the M4.S.5/M5.S.5 minimum-parallel-run class (cl574, cl911, hd_ctl_n pair windows) is NOT ruled: keep measuring, do not count; (3) S81 die width about 37.9-40.2 mm is acceptable for svc_lo growth (KV still may not exceed the reticle; M12-M13 die PG/clock/reset only); (4) the merged-DRC gate is waived for the seven QC parents signed on another database and for QC325: recorded as a WAIVED verdict (never a PASS row, never counted in DRC-proven; QC325 additionally needs its COUNT-DIRECT row and its open PG-landing question).
- 2026-12-22 OWNER (direct message to COORD, verbatim): "treat M4/M5 as deck-only, count them". COORD consequences: the M4.S.5 / M5.S.5 minimum-parallel-run-length deck rules (the tech LEF has no such rule for M4/M5, the router cannot see them) are DECK-ONLY: markers of exactly those two rules no longer block counting. Applies to: hd_ctl_n (M8.S.8 width-qualified + M4.S.5 at the two pair windows), col_h10_r0_p1 cl574cc59d (420 of 423 markers) and cl911743eb (430 of 432), and every other unit whose only remaining deck markers are M4.S.5/M5.S.5. Other deck classes stay as ruled (V4.S.1-2-3, V4.M5.AUX.2, M4.W.3 etc. still block). Credit rows go through the guarded writers (COUNT-AUDIT: dry diff + live base-sha recheck; I give write now), reported as DECK-ONLY CLASS, never as a measured clean DRC (DRC-proven numbers stay measured-only).

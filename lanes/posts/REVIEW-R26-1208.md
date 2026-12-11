# REVIEW-R26-1208 (periodic independent review, READ-ONLY; evidence read 12:53-13:10 PST 12-08; window 10:00 -> 13:00)
Nothing launched, stopped, paused, signalled, deleted or pushed; no message to any lane; no sudo; epyc13 not contacted. Hub write: this file only. The Codex R26 review was not read.
Labels: EXTRACTED = read in a file, log, container or generated table (by me or by one of four readers I briefed on the bundle and the live hosts). SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.
All problems are in section 9, each with one existing lane. No new lane is needed.

## 0. Headline
- The figures reported at 12:41 (signed off 420, routed 493, net 477) were stale within minutes. Hub tally 12:58 (EXTRACTED STAGE1-SERIES): stage 1 498 (S81 177, HEAD 31, QC 186, KV 104); signed off 413 (S81 120, HEAD 27, QC 177, KV 89).
- Signed off fell 421 -> 413 since R25, all by re-classification (HEAD -4, QC -1, KV -3). No unit was newly signed off in the window.
- Stage 1 rose 490 -> 498: +16 S81 columns (repairs of old M8 layouts), -8 retractions (3 KV PC, 2 io_cor, hub_Ei in and out, crh_rp1, hd_tile).
- Signed off with a checked database and no open mark: 263 (S81 90, QC 84, KV 64, HEAD 25; ESTIMATE from tally columns). With equivalence also recorded: about 130.
- HEAD is no longer "31 of 32": 5 HEAD units are unsigned (hd_lep0N, hd_lep0N_w, hd_mesh_e, hd_spn, hd_tile) and hd_tile has no countable database at all (four candidates held; EXTRACTED COUNT-DO-NOT-COUNT lines 835, 907, 932, 939).
- Seven of eight hosts refuse new jobs (EXTRACTED held_hosts 12:59); three of the locks wait for a HEAD die route that was downgraded to a trial at 12:32.

## 1. Claims and checks that can pass without looking
| id | claim / check | why it can pass unseen | test | lane |
|---|---|---|---|---|
| C1 | Column records "router DRC 0" | repair_one.sh writes 5_2_route.json with printf from the old count, then rips and re-routes the clock in a window; only the window is checked (EXTRACTED script + one signoff.json on epyc9) | full check_drc on two repaired 6_final.odb | COL-CREDIT |
| C2 | Column record hashes | kit is the family template with the unit name replaced by sed; netlist, SDC and LEF hashes are the template's (EXTRACTED) | compare template netlist and pin LEF with each variant's database ports | COL-CREDIT, RECORDS-HYGIENE |
| C3 | Blank slot-fit / keepout mark = clean | SLOT-CHECK.tsv has 0 column rows; DIE-KEEPOUT covers 81 of 496 databases; the summary shows no coverage denominator (EXTRACTED) | print checked / total beside every mark count; treat blank as NOT-CHECKED | TABLE-AUTO, STACK-TOOLS |
| C4 | HEAD "fits the die" | DIE-BOUND.tsv is hand-written (20 HEAD rows); viewpull trusts the tally and the tally trusts DIE-BOUND (circular) | regenerate DIE-FIT from the database for every DIE-BOUND row | RECORDS-HYGIENE |
| C5 | Newest-instead-of-counted, still open (EXTRACTED rt/current 66611746b81) | clock_bay_maps_die.py:79-86 choose() max mtime (HEAD's 26 bay and pin maps); bind_view_check.py:180-189 counted_record() newest "generated"; bind.py:9603 newest PRE record; adv_colsync.py:71; adv_port_pin.py:94; adv_tied_bits.py:125-154; cts_read.py:62; signoff_chain.py:174-209 newest record by mtime; stage1_tally.py:226 breaks citation ties by string | one shared resolver (unit -> counted sha) used by all; a test with an older counted and a newer uncounted record | STACK-TOOLS (signoff_chain: AUTO-CLOSE) |
| C6 | Block LEC "EQUIVALENT" | proof compares against the kit's own defines, not the parents' (crh_rp1 MIF=0 passed). Define check coverage: QC 53 of 69 cores, KV 66 of 82, S81 59 of 69, HEAD 4 of 5; the lane stopped its jobs | finish the remaining 43 cores; LEC against the parent's defines | CORE-DEFINES |
| C7 | Counted KV hgi records | predate the die-pad check; M9 reroutes of four of them fail die_pads (SAYS KV-DISPATCH) | run die_pads on the 12 counted hgi/hg databases | KV-DISPATCH |
| C8 | Merged-DRC PASS | pinned deck misses M3 spacing cases (18 nm wires at 10 nm gap, tip to tip; SAYS MDRC-CORES); stack13.lyt was broken so no 13-layer merge can have run (SAYS STACK-TOOLS, fix not pushed) | known-bad layout per layer through the deck | MDRC-CORES, STACK-TOOLS |
| C9 | KV "bays confirmed" | generic lattice, no KV die spot map (relay_rects 0); routed q1 example had no bays | check against real die cell positions once a KV die plan binds | DIE-S81-KV |
| C10 | KV PC counter gate | PCCLK-CHECK has one known-bad row and no PASS; fail-closed behaviour of the counter not read | add a known-good control; show the counter refuses a record with no row | KV-PC, TABLE-AUTO |
| C11 | hd_lep0N arm 2 "overflow 0" | same CTS database gives 31,540 on arm 1; arm 2 shows 0.4 % layer use (EXTRACTED log) | confirm arm 2 routed the full signal netlist | HEAD-BLOCK |
| C12 | t11 hold | rows kept as comments in COUNT-DO-NOT-COUNT ("not matched by INDEX"); an ingest of export a89379d96407 would count | key the hold by unit | RECORDS-HYGIENE |
| C13 | hd_serdes die-tie obligation | text file only; DIE-OBLIGATION.tsv has one QC row and is a label; die uses a41b4bf960 while the tally cites 3c080a48 | obligation row per unit, checked by the die PG proof by name | SIGN-QC-HEAD |
| C14 | NOPROG "34 no-progress" | nearly all are paused containers; two real hangs are buried (leaf t54__cl501e5681, t74 on epyc7, 7.6 h in floorplan) | exclude paused state | NOPROG-FIX-1115, S81-WIDEN-BIND |

## 2. Count integrity
1. Two count services write the tally with no lock (count-hub 12:30-12:41, count-hourly-hub 12:39-12:53; EXTRACTED journal). Stamps differ in meaning, rows are out of order, last writer wins. Lane RECORDS-HYGIENE.
2. The counter runs hand-edited code: at least 8 .bak-rh edits today, count_hourly.py changed during a run, hub checkout sync failing since 03:10 because of local edits to count tools (EXTRACTED SYNC-STATUS). Lane TABLE-AUTO, FLEET-OPS-R.
3. An empty-sha DB-OUTLINE row retired kv3_io_cor / io_cor_v1 for one scan (lane admits, 12:57). COUNT-CHANGES logs "reason not recorded" for every loss without a hold row (stage1_tally.py:365), including the four HEAD units whose reason is in SIGNED-EXCLUDE. Lane TABLE-AUTO.
4. Any lane's row moves the count with no validation. Lane TABLE-AUTO.
5. Three public counts disagree: tally 498 / 413, SIGN-RATE 507 current / 634 any, OPS-WRITEUP "635 any / 515 current". Lane TABLE-AUTO.
6. Marks without denominators (C3). 112 slot-fit and 60 keepout predate DIE-FIT and are not reconciled with it. Lane TABLE-AUTO.
7. qkd_ectlk_q0, dsdv_eng_rr_h0, cfg7_seq are NOT-EQUIVALENT and stay stage 1 (allowed by the stage rule; say so beside the number). Lane TABLE-AUTO.
8. 42 counted child views have no live copy (QC-PUB canary, up from 39). Lane QC-PUB.

## 3. COORD rulings today that I question
1. HEAD: the count was moved to the records the die uses, rather than the die rebuilt on the counted records. Right direction, but it shows "HEAD 32 of 32 stage 1, 31 signed off" described layouts that could not be assembled (12 of 19 differing types "counted stale"). Seven rows are "counted to avoid a die re-cut". Say this to the owner in those words. Lane RECORDS-HYGIENE.
2. kv3_io_cor / io_cor_v1 / hub_Ei removed for "slot 1494.72 wide", while SLOT-CHECK gives slot 1278.72 = database for both io_cor, KV-AREA says "not judged: which is stale", and 22 other KV and 112 fleet-wide slot-fit units stay counted. Inconsistent either way; decide one rule. Lane DIE-S81-KV (slot truth), TABLE-AUTO.
3. HEAD die reset / START on M10-M11, listed in the block exception table. The owner rule is die reset on M12-M13 and M10-M11 only for listed blocks; second day; HEAD-DEVIATIONS.txt still describes the 14-layer stack. Candidate real fixes: open via columns over the boxed-in reset pins, or pre-route reset as special nets before global route. Owner should be told. Lane DIE-ASSEMBLY, STACK-TOOLS.
4. Eight KV die reset nets on M10-M11 "TEMPORARY", no physical fix tried. Lane KV-AREA.
5. hd_serdes bindable with pg_connectivity FAIL: acceptable only with C13 closed.
6. Bank-spread tool hooked on COORD's order at about 09:20 with no known-bad test: 20 kits lost, 12 running kits stopped, two "overflow 0" results void. Any new default needs a failing control first. Lane S81-LEAF-ERR.
7. FLEET-HEADROUTE host locks (epyc7 07:00, epyc8 / epyc9 09:30) for a route that is now a trial of 73 of 846 tiles. Release or justify. Lane FLEET-TRIAGE.

## 4. Wrong tracks, stuck, duplicate, ownerless
- KV (HIGH): no bound plan; 11 gates today all NOT-READY (A, C1-C4Pb, H2ctl, C5, C5b); C5 is "examples only", C6 already carries the fixes; --cow gates cannot resume; kits build from four plans; hg 8x2 chosen on a non-comparable global route; no hg / PV / PC example routed; reset contract fails 25 of 53. This is a ladder, not the radical end. Lane KV-AREA (resume: GATE-RESUME).
- KV PC: 0 of 24 counted; five repairs killed by memory at 10:15, noticed 12:24; bays ruling open since 11:38 while seven builds run without bays. Lane KV-PC.
- S81 svc 0 of 24: grown types have no die row; the 33.88 x 27.72 plan is not being built; routes at 16k-60k violations. Lane DIE-S81-KV with S81-SVC.
- S81 dsdv slice C (16 units): M9 overflow >= 51,445, M11 trial 12,813; no closing arm; RTL bus narrowing not started. Lane S81-DSDV.
- S81 leaf: four lanes build the same types (t6, t47, t61, t44, t40, t25, t66, t38, t71, t53); third bind generation; leaf gain today 0 with about 40 kits. Lane S81-WIDEN-BIND as single owner.
- Flat M9 column examples: none routed (h9_r1 47,416 violations after pass 0). The 16 new column records are the old layouts. Lane COL-FP.
- m9apply left clock / reset pads open and wiped die bays: 14 kits in global route, 19 in detail route, 16 routed need rip and reroute; no posted pass. Lane S81-DISPATCH, STACK-TOOLS.
- QC die: every result being redone; no clock tree; growth bind failing since 09:02 and its plan file is on epyc13; link check FAIL (417 missing) not analysed. Lane DIE-QC.
- QC crh_rp1 MIF=1 rebuild failed 12:53 (KeyError 'island'); tally row still "NEVER-LAUNCHED / ATTEND". Three parents wait on it. Lane QC-STAGE.
- Merged-DRC re-checks: 18 QC rows open, one verdict since R25. Lane MDRC-CORES.
- hd_tile_c (started 12:51, at least 3.5 h) carries 37,975 of 46,807 HEAD die clock cells: single point for the counted HEAD cut. Lane HEAD-FIX.
- Duplicates: 23 units with two live containers (EXTRACTED docker), ten of them col_h9_r1 variants paused on both epyc14 and intel3, holding 280 GB outside fairshare rotation. Lane COL-CREDIT; others S81-WIDEN-BIND, KV-DISPATCH, KV-PV, KV-PC, ATTEND.
- epyc13: no manifest of counted databases that exist only there; rescue is per lane with no list; 33 jobs still running; pinned clients still alive. Lane FLEET-TRIAGE.
- Silent lanes with running work: QC-PLACE since 09:58, S81-SERDES since 10:25 (3 records waiting on export), SIGN-KV since 11:19 (sys_c result on epyc13), FLEET-TRIAGE post since 07:55, six SU/merge cores bench (R25 12) never started (S81-SVC).
- Idle polling: COL-CREDIT watch repeats the same failed list every 30 min since 08:41; WIDEN-BIND watch every 5 min with six dead kits. The megabyte watchers (SMELL, ORPHAN, FLEET-OPS-R) are hub timers, no agent cost; they still address dead lanes.

## 5. R25 items
Done: 2 (KV hub row), 11, 34 (demo), 35, B20 (TOKEN oracle). Partly: 1 (columns route by repair, not proven flat), 5, 6, 8, 13, 19, 20, 29, 36, 39, 42. Not done: 3, 4, 7, 9, 10 (QC untrimmed), 12, 14 (changed form: seven hosts held), 15 (20 stopped stage-2 jobs, no requeue record), 16, 17, 18, 23, 24, 26, 27, 37, 40, 43 (FIX-LEDGER still 05:46), 44 (worse), 45, 47, 48, 50.

## 6. Rates and projection
- Need to Dec 31 (23 days, ESTIMATE): stage 1 = 380 open + 13 old-stack = 393 records = 17 per day (S81 297, KV 73 + 12, QC 9, HEAD 1 + 1), plus four die routes. HEAD + QC signed off = 23 blocks (HEAD 5, QC 18) plus about 95 QC and 2 HEAD signed units carrying open marks, plus both dies.
- Achieved: signed off -8 in 3 h, -2 in 27 h. Stage 1 +8 in 3 h (+16 columns, -8 retractions).
- Stage 1 at 13:00 12-09 (ESTIMATE): 540-575, central 555. Basis: column repair 16 in 75 min on 10 slots, 69 queued, export drain is the limit (+50 to +65); serdes +3; leaf 0-3; against that 5-10 further retractions (keepout, C1-C3 if they fail).
- Signed off at 13:00 12-09 (ESTIMATE): 408-418, central 413. Nothing in the pipeline signs a new unit today; the re-checks and die-fit work can still remove some.
- Dec 31 outlook (JUDGEMENT): S81 columns are now moving and can reach about 200 of 216 this week if C1-C3 hold. KV (73 open, no plan), svc (24) and dsdv C (16) have no proven recipe: "all four dies routed" stays unlikely without them. HEAD + QC signed off is at risk: HEAD went backwards today and its counted die cut is at least 3 days out; QC has no die clock tree and only 84 unmarked signed units.

## 7. What would move the counts (JUDGEMENT, in order)
1. Release the three FLEET-HEADROUTE locks and collapse the ten double-paused column pairs: frees most of the fleet's admission.
2. Run C1-C3 on two column records now, before 69 more are counted on the same script.
3. Drain export for the columns and three serdes records.
4. KV: bind one plan at the radical end (one gate with all C6 fixes), stop gating in rehearsals.
5. HEAD: add workers to hd_tile_c arms and to the tile cut; settle reset layers; sign lep0N_w, mesh_e, spn.
6. QC: fix the crh_rp1 rebuild error; finish the 18 re-checks; bind the growth plan off epyc13.
7. One owner for leaf; a die row for grown svc types.

## 8. Disk, memory, safety, die size
- Hub scratch 692 GB free; 33 GB per hour average, 89 GB per hour 10:00-12:00 (ESTIMATE 6-17 h to the 150 GB floor; hub estimator says 39.5 h). Hub ssh timeouts of 5, 8, 11 min today, load 120-150, 269 user services. Lane FLEET-OPS-R.
- Memory: 58 of 203 kit containers paused (1.1 TB); 6 earlyoom kills today, none since 10:15; pause rotation works (oldest 3.0 h). No pattern stop seen.
- Rule 6: about 278 holder services, 41,580 lease entries on the hub, 48 h sleep holders in KV-PC, rollm, WIDEN-BIND. Rule 14: softcs rebuilds from scratch, KV gates. Rule 4: KV ladder, hgi three generations. Example-first: LEAF-REFUSED rebuilds counted t1, WIDEN-BIND counted kv_leaf t3 before a leaf example routes.
- CPU shares: 17 containers at 17600 (die jobs and two column jobs), three PD-AUDIT at 2. Lane FLEET-TRIAGE.
- Codex: full-access takeover session idle about 10 h (last log 03:02), still open; no live Codex build lane. Lane COORD.
- Die size: S81 plan of record 33.00 x 25.98 mm; the only plan with room for grown svc / leaf is 33.88 x 27.72 (0.12 mm width margin to 34 x 28). KV 19.08 x 27.04 (ESTIMATE, unbound); 4x4 hg fallback leaves about 0.4 mm of height. QC no valid size. HEAD 17.7 x 17.7.
- Replication: columns 16 of 216 (old layouts), leaf 27 of 75, svc 0 of 24, dsdv 25 of 41, serdes 5 of 11 (8 after export); KV pv 1 of 32, pc 0 of 24, hg/hgi 12 of 23 (all old-stack); QC 186 of 195; HEAD 31 of 32.

## 9. Problems (all) and owners
| # | problem | severity | lane |
|---|---|---|---|
| 1 | Column records: unmeasured DRC, template hashes, no slot / keepout / landing check (C1-C3) | HIGH count | COL-CREDIT, RECORDS-HYGIENE, STACK-TOOLS |
| 2 | Seven of eight hosts hold new jobs; HEADROUTE locks stale | HIGH throughput | FLEET-TRIAGE |
| 3 | KV: no bound plan, 11 failed gates, no routed example | HIGH | KV-AREA |
| 4 | HEAD: 5 unsigned, hd_tile uncountable, counted die cut >= 3 days | HIGH Dec 31 | HEAD-FIX, DIE-ASSEMBLY, HEAD-BLOCK |
| 5 | QC die redone, no clock tree, growth bind failing | HIGH Dec 31 | DIE-QC |
| 6 | Count tool: two writers, hand edits, unsynced checkout, unvalidated rows, empty-sha retire | HIGH count | TABLE-AUTO, RECORDS-HYGIENE |
| 7 | Newest-instead-of-counted in 9 more places (C5) | HIGH | STACK-TOOLS, AUTO-CLOSE |
| 8 | Wrong-view results not withdrawn (QC link / reach, slot-fit 112, keepout 60) | HIGH | DIE-QC, DIE-S81-KV, DIE-ASSEMBLY |
| 9 | Die reset on M10-M11 (HEAD, KV) | HIGH rule | DIE-ASSEMBLY, KV-AREA, STACK-TOOLS |
| 10 | epyc13: no manifest, jobs still running | HIGH | FLEET-TRIAGE |
| 11 | svc 0 of 24 without die row; dsdv C no arm | HIGH | DIE-S81-KV, S81-SVC, S81-DSDV |
| 12 | Leaf: four lanes, duplicates, 0 gain | HIGH | S81-WIDEN-BIND |
| 13 | m9apply pads / bays: 49 kits to reroute | HIGH | S81-DISPATCH, STACK-TOOLS |
| 14 | Define coverage 43 cores unchecked; crh_rp1 rebuild failed | HIGH | CORE-DEFINES, QC-STAGE |
| 15 | Merged-DRC: 18 re-checks, weak deck, broken stack13.lyt | HIGH | MDRC-CORES, STACK-TOOLS |
| 16 | Flat column examples unrouted | HIGH | COL-FP |
| 17 | io_cor / hub_Ei ruling inconsistent with slot table | MEDIUM-HIGH | DIE-S81-KV, TABLE-AUTO |
| 18 | 23 duplicate units; double-paused columns | MEDIUM-HIGH | COL-CREDIT and unit owners |
| 19 | KV PC 0 of 24, bays ruling open | MEDIUM-HIGH | KV-PC |
| 20 | Hub disk and responsiveness | MEDIUM-HIGH | FLEET-OPS-R |
| 21 | 12 old-stack KV units, 0 replaced; hgi die_pads | MEDIUM | KV-DISPATCH |
| 22 | hd_serdes obligation untracked; DIE-BOUND circular (C4, C13) | MEDIUM | SIGN-QC-HEAD, RECORDS-HYGIENE |
| 23 | Silent lanes with live jobs; idle polling watches | MEDIUM | QC-PLACE, S81-SERDES, SIGN-KV, COL-CREDIT, S81-WIDEN-BIND |
| 24 | NOPROG table noise; two real hangs | MEDIUM | NOPROG-FIX-1115, S81-WIDEN-BIND |
| 25 | 20 stopped stage-2 jobs; SU/merge bench; FIX-LEDGER stale; R23 leftovers | MEDIUM | FLEET-TRIAGE, S81-SVC, FIX-LEDGER, FLEET-OPS-R |
| 26 | Leases / holders; CPU shares 17600 and 2 | LOW-MEDIUM | FLEET-OPS-R, FLEET-TRIAGE |
| 27 | Example-first breaches (t1, kv_leaf t3) | LOW-MEDIUM | LEAF-REFUSED, S81-WIDEN-BIND |
| 28 | Codex full-access session idle and open | MEDIUM | COORD |
| 29 | Lane clocks fast (KV-AREA-C1 +1 h), literal %F stamps | LOW | KV-AREA, COL-CREDIT |
| 30 | TOKEN col_h10_r1 gap fix private; no cross-frame ring check | MEDIUM | TOKEN |

## 10. Decisions that are the owner's
1. Die reset on M10-M11 (HEAD now, KV listed): accept as a temporary exception, or require M12-M13 before the HEAD cut counts.
2. S81: build the 33.88 x 27.72 mm plan (226 outlines, 57 counted rebuilds, 0.12 mm margin) so svc and grown leaf types get slots, or keep 33.00 x 25.98 and accept svc stays unrouted for now.
3. epyc13: replace or drop the server.
4. Count a column record made by window repair of an old M8 layout as stage 1 (marked "layout to be replaced"), or only flat M9 rebuilds.
5. The Codex full-access session: keep or close.

## 11. Not checked
Counter code for the PC gate; kernel OOM counts (needs sudo); AGIdock; HBM; which agent lanes are polling beyond the two named; whether fairshare counts actual or declared threads; contents of epyc13.

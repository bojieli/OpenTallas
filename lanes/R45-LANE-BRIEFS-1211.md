# R45 lane briefs 12-11 (REVIEW-TRIAGE, for COORD to start in parallel). Skipped, already covered today: HEAD-SIGN, QC-KITLESS-DRC, QC-MINKIT, S81-PAD-RESCAN, S81-HOPS-RESET.
# Items that need a live lane state keep their owner in lanes/R45-TRIAGE-1211.tsv (DIE-S81-KV, KV-AREA-HUB, KV-REFLOW, PLACE-HEAD, PLACE-KV, KV-PVPC, S81-WIDEN-BIND, S81-COLMERGE, SIGN-HQ, QC-KEEPOUT, HEAD-FIX verdict).

## B1 QC-SEAM-MERGE (sources: T45-QC seam merge (F44-35 F45-36 C44-20 C45-39))
1. Goal: finish the QC die banded seam merge (7 of 22 bands done, none since 01:09 PST) and write the combine pass.
2. Inputs: /srv/opentallas-scratch2/claude/QC-CL622B/band_*/ (band_r8_9 is the newest, 09:09 UTC), hub lanes/posts/QC-CL622B.md (C08/C09 cost notes: 20-25 GB peak, 23-28 min per band, merged.odb 4.1 GB), plan of record per DIE-QC.md.
3. Hosts: use epyc13 (600 GB avail) for bands; epyc14 holds the existing band dirs (read, copy by tar+sha). Avoid epyc8 (disk) and epyc10 (memory).
4. Work: run the 15 remaining bands 2 at a time; then classify the 299 clock opens (290 ck_n*) and 46 M12 seam-spacing reports against the real rule; write the combine step and one exported die database.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/QC-SEAM-MERGE/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: one line per band finished (band, opens, wall, ODB sha); one line when the combine ODB exists; STOP-LINE if a band fails twice. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B2 HEAD-TILE-HOLD (sources: hd_tile hold plan (F44-30 F45-32 C44-13 C45-29))
1. Goal: get hd_tile (609 of 851 HEAD tiles) from routed-unsigned to signed: TT >= -42 ps, internal hold >= 0, DRC 0.
2. Inputs: candidates d6badc81788f and 50cde4f3dbd0 (routed, unsigned); last failed close AUTO-CLOSE.md 12-10 22:58 (7,208 hold ends, 'incremental route failed (ins/route.log)'); HEAD-FIX.md; tools under rt/current/tools/autopilot.
3. Hosts: use epyc13 first, epyc14 second. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: run spot census and drc_truth on both candidates; pick one; read ins/route.log to find why the incremental route fails; run the stage-2 close on the pick with a unit id.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/HEAD-TILE-HOLD/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: unit id, chosen sha, hold ends before/after, TT, DRC real count; no repeat lines. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B3 HEAD-LEP (sources: hd_lep0N and hd_lep0N_w (F44-31 F45-33 C44-12,57 C45-30))
1. Goal: produce one signed hd_lep0N (old-stack today) and hd_lep0N_w on the production stack.
2. Inputs: hub lanes/posts/HEAD-LEP0N.md (silent since 02:35), HEAD-FIX.md (hd_lep0N_w TT -58.49, hold -128.98 on 1,882 ends), v8g/v8h/v9/v10 dirs named there; stale stack13 kit/PDN inputs on epyc10 kits (do not run there).
3. Hosts: use epyc13, epyc14. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: stop v8g, decide among v8/v8c/v8d/v8h by one table (parity, nosite b8317, hidden pads 197/229); regenerate kit with current stack13 inputs; route, spot census, drc_truth, close.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/HEAD-LEP/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: decision table first, then unit ids; say if v10 ever existed. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B4 HEAD-ROSTER (sources: HEAD roster proof and owner memo (F44-05,32 F45-31,35 C44-11 C45-28,32))
1. Goal: one table per HEAD type: signed DB sha | roster DB sha | same? | spot fails | fresh DRC real; plus the 808-spot owner question with a recommendation.
2. Inputs: hub lanes/STAGE1-TALLY.tsv (HEAD rows), DIE-ASSEMBLY.md (roster f0c313c526e1, 8 swaps), HEAD-FIX.md R43-52 reconciliation, hub evidence/HEAD-FIX/serdes_spot_identity_7853.tsv, evidence/DIE-ASSEMBLY/serdes_7853_spot_join.tsv.
3. Hosts: use hub or epyc13, read-only. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: build the table from files only; list the 12 types with strict-spot hits (hd_spn 414/436, hd_host_w 180/231, hd_host_e 117/127 ...); write the D9 owner question (legalizer rule vs strict census, 808 signal-wire cases) with one recommendation.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/HEAD-ROSTER/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: table file path in lanes/, the owner question text, and which roster sha each die route belongs to. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B5 QC-RESIDUAL (sources: QC residual types (F44-37 F45-41 C44-25 C45-43))
1. Goal: close sle_ctl, cbf_q00_s2, cbf_q01_s2 and the tile sliver fix.
2. Inputs: BLOCKERS.tsv rows (sle_ctl__cla4f6f12f placing in place, 1,530 markers 86% in one 100 um tile; cbf_q00_s2 off-plan route plus generator input failure; cbf_q01_s2 unpowered macro, no PG repair owner), QC-PLACE.md, QC-CL622B.md.
3. Hosts: use epyc13, epyc14. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: one unit per type with an id; fix generator input of cbf_q00_s2 first, PG repair of cbf_q01_s2, review sle_ctl placement picture before routing.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/QC-RESIDUAL/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: unit id and first result per type; do not touch sle_ctl running in place. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B6 QC-CENSUS (sources: QC die census integrity (C44-19,21,22 C45-40,41 F44-36 F45-38))
1. Goal: make the QC die census trustworthy: every census line names its ODB sha and population (wired vs abstract), and decide the 19 keepout units without SDC.
2. Inputs: DIE-QC.md (2004 tiles exported, 1164 region.odb deleted), PUBLISHED-COUNT.txt, QC-KEEPOUT.md, MARKS-JOBS.tsv, the 'tile bay-box' verifier (omits all-layer shorts; t33_19 shows 14 VDD/VSS overlaps).
3. Hosts: use epyc13, epyc14 read-only. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: reconcile 1,237/1,808/1,980/2,003/2,004 and 2,193/2,194 into one table with ODB shas; fix the verifier to include all-layer shorts; test regenerating SDC from the plan row vs accept-with-mark for the 19 units and give COORD the option cost.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/QC-CENSUS/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: table path and one-line verdict per question. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B7 LAUNCH-PREFLIGHT (sources: launch preflight and flow-step failures (F44-29,65 F45-66 C44-18 C45-62 F44-24 F45-25 C44-16 C45-36))
1. Goal: stop launch failures: one preflight before every ot-run, root cause of 'insert failed (ins/drv.log) rc 1', and RULE/RECT-aware ECO comparison.
2. Inputs: tools/autopilot, tools/physloop (eco_reroute.tcl) in rt/current; AUTO-CLOSE.md 05:36, 06:01, 06:38, 08:08 failures; PLACE-HEAD.md 07:10 (DRT-0509); QC-KEEPOUT.md (DRT-0155, root-owned seed_shorts); the eshim_tx case (route DRC 0 vs fresh 832).
3. Hosts: use epyc13; tests in own clone only (no clones on localhost). Avoid epyc8 (disk) and epyc10 (memory).
4. Work: script checks inputs exist, config keys, writable work dir, tool on path, deprecated DRT options; read ins/drv.log of 3 failed closes and name one cause; make the DB comparison include RULE and RECT records; also skip stage-2 rows whose unit is already signed.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/LAUNCH-PREFLIGHT/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: branch + test result; one line per root cause; ask COORD to merge (do not merge yourself). Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B8 KV-HG2 (sources: KV old-stack and hg/hub examples (F44-15,52 F45-12,52 C44-30 C45-53,54))
1. Goal: give hg and hub a routed example on varF3 and rebuild the 11 old-stack KV units.
2. Inputs: varF3 view /srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/varF3/out/view (epyc8: copy the plan only, never the 65 GB tree; use bind_report.json plan 99cab437cee1548f), PLACE-KV.md, KV-HG.md (silent since 02:42), MARKS-JOBS.tsv old-stack rows.
3. Hosts: use epyc13, epyc14. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: list the 11+1 old-stack units with their current DB; rebuild the first hg unit on varF3 (halo 4.0, halo check first); fix the band/blockage overlap in the plan; example first, siblings wait.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/KV-HG2/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: unit id per rebuilt unit, GRT numbers, picture path. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B9 KV-CHANNEL (sources: KV/S81 channel measurement and pv2 M5 shorts (F44-53,54 C44-55,59 C45-22,24))
1. Goal: replace the 14.88 um constant with measured crossings per channel and fix pv2 M5 shorts at generation.
2. Inputs: hub lanes/posts/CHANNEL-AUDIT.md ('measure failed' for PVG_A/B/C hourly), PLACE-KV.md 04:55, PC sample 34.56 um (routed), PLACE-S81-LEAF.md channel numbers 23.38/23.76 and 38.5/38.88 um.
3. Hosts: use epyc13. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: count crossings per channel on one routed family per type (PC, HG, hub, PV); repair CHANNEL-AUDIT measure step; locate where M5-to-VSS landing shorts are made in the generator.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/KV-CHANNEL/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: one table: type, routed or placed, measured um, need um. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B10 S81-NO-RECORD (sources: S81 units without record, retired, dead (F44-09,45 F45-08,09,44,51 F44-47))
1. Goal: give every S81 routed-no-record, retired and dead unit one reason and one action; restore the plan tree on epyc14.
2. Inputs: hub lanes/ROUTED-NO-RECORD-R44-09.tsv, GAP-AUDIT/retired_units.tsv (15), GAP-UNITS.tsv (S81 46 dead, 12 never started), S81-RESUME.md 04:50 table, S81-RECORDS.md.
3. Hosts: use epyc13, epyc14. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: per unit: record now / rebuild / held with cause; list the 15 retired as RETIRED-NEEDS-REBUILD with a date; restore the small plan subtree on epyc14; resume 10 units per day from the last stage file via ot-run.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/S81-NO-RECORD/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: TSV path plus count of records created; not the units of S81-PAD-RESCAN or S81-HOPS-RESET. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B11 FLEET-HYGIENE (sources: fleet hygiene (F44-25,63,64,66,70 F45-27,60,65 C45-63,64))
1. Goal: remove noise and false state: LIVE-LANES by author, host watch false DOWN, hub_git_sync reverts, stale processes, empty and oversized posts.
2. Inputs: hub lanes/LIVE-LANES.tsv, HOST-WATCH.md, hub_git_sync.sh (git checkout of lanes/NOPROG-TABLE.md every 15-30 min, COORD.md 07:32), posts SIGN-HQ-PG.md/SIGN-HQ-DRC.md/TOKEN-PAIR.md (0 bytes), SMELL-WATCH.md 3.1 MB, ORPHAN-WATCH.md 1.8 MB.
3. Hosts: use hub only, read first; change files in a clone, ask COORD to merge. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: mark a lane live only if its last post line is its own; longer timeout for the hub check; move NOPROG-TABLE.md and FLOW-HEALTH.tsv out of the tracked tree; list 268 ot-run, 24 sleep keep-alives, 43 old loops by lane (list only, do not stop).
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/FLEET-HYGIENE/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: list file and a diff, never a kill. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

## B12 COUNTED-DB-SAFETY (sources: counted database safety and views (F44-13,16,60 F45-11 C44-46,47,56 C45-13,14))
1. Goal: no counted database may be lost: audit all hosts, restore missing child views, finish archive identity.
2. Inputs: ~/.local/state/ot-delete-guard/counted_dbs.txt (enabled 2 = WARN), PUBLISHED-COUNT.txt, EXPLORER-PACKS.md, tools/autopilot ot-sweep (every 20 min), 42 child views list in R44-13.
3. Hosts: use read-only on all hosts; copies to epyc13. Avoid epyc8 (disk) and epyc10 (memory).
4. Work: join counted_dbs.txt with existing paths on every host; list counted units whose path is gone; restore the 42 child views from AGIdock to the staged path with sha; propose REFUSE mode to COORD with the list of blocked paths.
5. Rules: model sonnet; read-only on the owner checkout; own scratch dir only under /srv/opentallas-scratch2/claude/COUNTED-DB-SAFETY/ on epyc13 or epyc14; AVOID epyc8 (disk 97%) and epyc10 (memory); ot-run memory-only admission, never stop by pattern, exact ids only, no deletes outside own dir; label every number EXTRACTED or ESTIMATE; post only on change.
6. Post: list path, count of missing, restored with sha. Stamp posts with date PST; say EXTRACTED or ESTIMATE; one line, no repeats.
7. Done when: the Post items exist and the Goal check passes on a raw file you read.

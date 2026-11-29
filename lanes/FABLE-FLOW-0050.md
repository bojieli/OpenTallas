# FABLE-FLOW-0335 (delta since 11-28 22:50): 4 new candidates; open classes unchanged in the table: S81 58, HEAD 46, QC 48, KV 39, FLEET 26

Clock: the request is stamped 03:35, but `date` on intel2 read 00:47 PST on 11-29 when I started. Everything below is in hub time. The file keeps the name you asked for.
CLASSES.tsv has had no class change since 22:33 and CLASS-TRACK-R3 has not posted since 21:58, so nothing from FLOW-2250 is registered yet. Candidates per review: 23, 15, 7, 8, 9, 5, 2, 2, 2, 4, 3, 6, 4.
Read 00:47-01:05, read-only: CLASSES.tsv, CLOSURE.tsv (unchanged since 21:06), 10 COORD posts 22:51-00:29, 69 post files, the autopilot journal since 22:50, the hub timers.
Not done: sub-lane posts read at 260-420 characters, 9 expanded; TOOL-*, PROP-* and REVIEW-NOW-* bodies mostly not read; KIT-WAVE, VIS-REOWN, FLEET-OPS-R skipped; no host sampled; main not checked.
Format: class | die | evidence | fix | owner lane.

## Your nine suspects
1. HH bootstrap regression via rt/current | CONFIRMED, new (a1) | df06818343d (the dead-host fix) put HH.run into ADMISSION_BOOTSTRAP, a standalone script that never imports host_health; every private chain with more than one source host died in about 10 s with "name 'HH' is not defined"; 8 of the 9 "no cause line" deaths; fixed by 81954e993fa, in rt/current from 23:10
2. Plan-visual receipts invalidated by form-sha refresh | CONFIRMED, new (a2) | SHARED-CODE 23:13: same plan, manifest and tools; the form key changed only because gen_args named the sidecar once through <src>_postbind_<n>/ and once through <src>/; fix 90f7d7faab12
3. Fork disk guard at 739 GB | CONFIRMED, lane-filed (a3) | FLEET-OPS-R5's own rule from 11-28, floor = max(150 GB, 10 % of the disk); on epyc7 (7,393 GB) it refused every fork at 654 GB free; now capped at 300 GB (250fd978fdc)
4. rt dir cleaned while still referenced | CONFIRMED, not new: P-RUNTIME-MANIFEST | 180574c46c04 (HEAD form script default; HEAD-TAPMODEL died HELPER_MISSING twice) and 779cd222ef5e were gone from the hub and the hosts, and seven older rts too; all rebuilt 00:11-00:13. The 11-27 prune fix protects only rts named in permit files
5. KV seat_miss 0/1916 on hg in core8n | NOT FOUND | no post I read carries that figure; the only trace is 2 job deaths "GEN_LINT FAIL seat_miss". I can neither confirm nor reject it
6. QC 77f2 staging incomplete on epyc8/10 | REJECTED for epyc8, CONFIRMED for epyc9 and epyc10 | epyc8 has the full copy (404 files, bind.f 220 of 220); its kit_rtl deaths are a second rewrite path in kit_rebase_path that 15093c8997f8 does not cover, so P-KIT-REBASE-POSTBIND is reopened (cb kits died on rt 49b789e75451, which has the first fix). epyc9 and epyc10 have the tree and seal but no postbind copy (220 of 220 missing); QC is staging them
7. C-LEGACY-VIEW-EOL on S81 col h10_r0_p1 | CONFIRMED as a fact; the table folds that id into C-POROUS-VIEW-EOL-STALL | 4 variants fail kit_preflight before place: 1,182 M5 signal pins with OBS inside the line-end keep-out (limit 16), 1,179 of them from dsfd_cfifo_crs4.lef; the 3000-sink siblings share the LEFs; FAIL-ROUTE 00:38 lists 34 S81 items at KIT_PREFLIGHT FAIL
8. Place-stage proxies used as BAD verdicts | CONFIRMED, not new: P-VISUAL-UNMEASURED-HOLD on all dies | KV: 63 of 66 types fail at place, 7 at CTS. Your first evidence line for the ruling was itself a model figure (+47.7 ps zero-wire against -116 ps measured), corrected in a minute
9. intel1 load 1245 | CONFIRMED as reported, candidate (a4) | FLEET-OPS-R5 23:10: 150 at 23:08, peak 1,245 earlier; CPU oversubscription, not I/O: 118 runnable python workers, including the same KV seatgeo gate running twice with 32 workers each, a 48-thread HEAD die job, a 13-worker KV bind and PROP gates

## (a) NEW-CLASS candidates (4)
1. P-RT-UNQUALIFIED-RELEASE | all | main reaches every die within minutes with no flow test. Tonight: the HH bootstrap (suspect 1), the kit_rebase path bug (QC kits), TAPOFF-UNCHECKED turning a WARN into 6 FAILs on S81 because a path resolved under the rt root (fixed 47dcc39e4bec), and COMPOSEDROP becoming blocking for forms gated on older rts. rt/current moved at least eight times between 21:40 and 00:39 | TOOL-RELEASE (started 00:45): main -> rt/candidate -> a frozen regression (multi-source private chain, kit_rtl, PRE/G0/LATCHECK per live plan) -> rt/current | TOOL-RELEASE, SHARED-CODE until it lands
2. P-FORMKEY-PATH-UNSTABLE | QC, S81 | suspect 2: a receipt key built from path spelling, so reviews were voided with no design change; S81 col rows sat at WAIT-PLAN-VISUAL until 64 receipts were rewritten at 23:02 | key on content digests only; fix 90f7d7faab12 is in | SHARED-CODE
3. P-FORK-COST | FLEET | suspect 3; filed by FLEET-OPS-R5 00:28; also adds ot-tree-fork --only and a copy-on-write view | register; lanes move to --only forks | FLEET-OPS-R5
4. P-DIE-HOST-OVERSUBSCRIBED | FLEET | suspect 9. Thread caps are off by owner rule, so the fixable part is duplicates: one gate launched twice, and about 40 new lanes each starting 32-48 worker gates on the one die host | refuse a second copy of the same gate (same lane, plan, command); spread die-level gates over intel1, epyc9, epyc10 | FLEET-OPS-R5
Lane-coined names that are aliases: P-COMPOSEDROP-BASELINE-RETAP (S81) = P-COMPOSE-DROP.

## (b) Classes that rose
1. P-COMPOSE-DROP | S81, HEAD | S81: the D3 sealed bind would have failed after 4 h on 1,237 intended drops (1,012 collector relay taps and 217 reset anchors renamed by the re-tap, 8 stale bank rows); cancelled and relaunched at 00:06 with a drop list, on rt/current. HEAD: W13s fails PRE on rt/current without a drop list for 3 PINREG drops | every re-tap or drop row ships its drop list | S81-INT-R3, HEAD-FORM-R3
2. P-KIT-REBASE-POSTBIND | QC | suspect 6, reopened 00:39 | QC-R3-REBASE, ETA 30-45 min; route QC kit_rtl off epyc8 meanwhile | QC-INT-R3
3. P-RUNTIME-MANIFEST | all | suspect 4; S81 moved to tools_sha "current" at 00:02; HEAD and KV still pinned for the 09:00 applies | prune keeps any rt named by a script, spec or timer | SHARED-CODE, FLEET-OPS-R5
4. P-AUTOPILOT-TICK-OVERRUN | FLEET | ticks 1,404 s (23:10) and 1,325 s (23:35), TICK-DEAD alert 23:33; after e9f48f74b187 they are 589-619 s (00:17-00:43), one at 895 s; retry_unversioned_spare still takes 235 s against a 180 s budget | provenance memo | FLEET-OPS-R5
5. P-HOLD-OVERDUE | QC, S81 | the journal since 22:50 has 25 QC refusals on LBL-FAIL and 7 S81 on LBL-DRAFT; the new PARK-STALE lane lists 203 stale holds | REVIEW-NOW re-judging under the 00:28 rule | REVIEW-NOW-*
6. P-VISUAL-UNMEASURED-HOLD | all | suspect 8; S81 leaf still 80 BAD (75 leaf, 5 kv_leaf) but on measured CTS numbers (t12 -635 ps, kv t3 -917 ps) | CTS or quick-GRT probe before BAD | REVIEW-NOW-*
7. C-POROUS-VIEW-EOL-STALL | S81 | suspect 7 | view fix for dsfd_cfifo_crs4 as one class row | S81-INT-R3 (eta 11-29 18:00)
8. P-FLEET-LOCALITY | QC, S81 | QC postbind copy absent on epyc9/10; two S81 run-dir partials on epyc9/10 that ot-delete refuses; 11 NOT-RUN SETUP deaths | staging in progress; COORD or S81-INT-R3 releases the partials | QC-INT-R3, FLEET-OPS-R5
9. P-KIT-BIND-PLAN-MISMATCH | KV | a one-key clock row staled the whole bind (two kit-time keys sat in the bind context); fixed 65086e97a28e | - | KV-INT-R3
10. P-DEATH-UNCLASSIFIED | FLEET | 13 deaths carry the cause "WARN ADV-LEG405-TAIL summary", a warning line taken as the cause; 5 more "no cause line" | cause = first ERROR or FAIL line, never WARN | FLEET-OPS-R5
11. P-STAMP-DRIFT | FLEET | COORD stamps now run about 2 h 45 min ahead (02:35, 02:50, 03:35 against 00:39-00:47; "owner ~01:20" in a post at 00:24), and lanes copy them; drift was 15 min on 11-27 | run date | COORD
12. C-CELLCAP-NATIVE / C-OVERSIZE | KV | kv3_pv_v1n about 589k cells and kv3_hub_Wi 406,762, over the 400k cap; KV-SPLIT started 00:40 | type split | KV-INT-R3
Down: S81 launches flow (90 LAUNCH lines since 22:50; first col kits 23:16) and QC 36; P-PARK-STALE checker live; P-R8STALE-INTREE-BASE fixed (f43f6741d74f); KV postbind staging complete on all hosts; coord-side epyc11 names removed; C-NEWROOT-TAPOFFSET resolved on core8n; KV sys_c cone row READY; PILOT r2 estimate: M6/M7 wire RC turns t12 WNS -634 into -5.5 ps (not routed yet).

## (c) Items with no owner
1. CLASS-TRACK-R3 silent since 21:58 | six FLOW-2250 registrations, three aliases, and everything in (a) | COORD restarts or re-owns
2. Three FAIL-ROUTE "NEEDS-LANE -> COORD" classes on S81 (23:58 kit_rtl unclassified; 00:28 PLAN-SRC-MACRO, 2 items; 00:38 KIT_PREFLIGHT, 34 items), each routed to a dead owner (DIE-S81-92, FABLE-FIX-S...) | S81-INT-R3
3. S81 svc_hi_dsdv_svc_rs__t5_att | NO-ADVANCE: 2 attempts ending at kit_rtl on the same input (23:43) | S81-INT-R3-PARAM
4. S81 slice_station__t45 | RETRY-KEY-LAUNCH on 21 ticks | S81-INT-R3
5. Two c085 replicate partials on epyc9 and epyc10 | the guard needs COORD or S81-INT-R3 to release them (FLEET-OPS-R5 00:47) | COORD
6. Duplicate KV seatgeo gate on intel1 (two 32-worker runs of one check) | KV-INT-R3
7. epyc7 HOST-DOWN then HOST-UP twice at 00:30, "0 min" | flap or probe artifact, nobody looked | FLEET-OPS-R5
8. Thirteen TOOL-* lanes started 00:25-00:46 (scheduler, action cache, LEC guidance, status, release, ECO, multi-VT) | no post says which integrator accepts their output or when; only TOOL-RELEASE touches tonight's failures | COORD
9. Suspect 5 (KV seat_miss 0/1916) | no post found; whoever measured it should post it | KV-INT-R3, PROP-SEATKEY
10. Owner checkout revert; four owner questions from 11-27; HBM parked | owner

09:00 state: HEAD W13s and KV core8n timers are armed (09:00:20, 09:00:30) and their pinned rts b71c5218e0b5 and dd297e399df5 are present on the hub and all hosts. S81 D3 runs as a chain unit that applies on green; its bind restarted 00:06. QC has no timer; D r002 applies on green.

Counts: new 4; risen 12; unowned 10. Suspects: 2 new, 1 lane-filed new, 1 candidate, 3 confirmed under existing classes, 1 split (epyc8 rejected, epyc9/10 confirmed), 1 not found.

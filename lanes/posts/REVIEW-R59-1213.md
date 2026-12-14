# REVIEW R59 (Fable) - 2026-12-13 ~06:55 PST - independent, read-only

Sources, all inside /tmp/codex_race_r59. Read in full: BRIEF.md, PUBLISHED-COUNT.txt, STAGE1-SUMMARY.txt, FAIRSHARE-STATUS.txt, codex.err, run_codex.sh, MILESTONES_and_OWNER_tail.txt, posts/REVIEW-R58-1213.md, posts/REVIEW-R58-codex-1213.md, BLOCKERS.tsv (rows cut at about 500 characters), posts/OPS-LANE.md lines 436-476. By script: STAGE1-TALLY.tsv, GAP-AUDIT/GAP-UNITS.tsv. posts/latest-posts-tails.txt: lines 1-340 and 423-456 in full, the watcher sections (PLACE-S81-LEAF, SMELL-WATCH, DIE-QC, SIGNED-DRC-SWEEP2, DIE-ASSEMBLY, ORPHAN-WATCH, CBC-RULES, OPS-WRITEUP) by first and last lines. Other posts/*.md by grep only. AGENTS.md skimmed for the sign-off corner rule.
Not done: no host was contacted, no file outside the packet was read, the R58 tally was not available for a row diff, R57 items are taken through the R58 tables.
Labels: EXTRACTED = read from the file and line named, or counted by script from the file. ESTIMATE = my inference.
Severity: CRIT (loses work or makes the count wrong now), HIGH (blocks Dec 31), MED, LOW.
Evidence short names: PC = PUBLISHED-COUNT.txt, SS = STAGE1-SUMMARY.txt, T = STAGE1-TALLY.tsv, G = GAP-AUDIT/GAP-UNITS.tsv, B = BLOCKERS.tsv, PT:n = posts/latest-posts-tails.txt line n, OL:n = posts/OPS-LANE.md line n, O = MILESTONES_and_OWNER_tail.txt.

## 0. Verdict

1. EXTRACTED: routed 750 -> 753 in 3 h (all S81 columns: a lift, two new export records, one more, minus one withdrawal). Timing 401, flat since 12-11. Strict DRC 269 -> 265 and DRC fail 132 -> 136, because the S81 sweep found four more failures. Open 125.
2. EXTRACTED: KV has routed no new unit since 12-11 and needs 2.7 per day. S81 service and DSDV (39 open) have no routed example.
3. EXTRACTED: four HEAD blocks now have a DRC-clean repaired database (he_epc, kp4_dchn, elemA_cv, hd_st_n3_turn). None is adopted or re-timed. That is the only measured path to a new strict sign-off and it is not being used.
4. EXTRACTED: memory admission starves large jobs. A 72 GB route waited 246 min on epyc10 while about 450 GB there was declared and unused. earlyoom killed a 3.3 GB step and a 43 GB yosys on epyc8.
5. EXTRACTED: ot-sweep deleted five input directories of queued run-items. The cause is structural (liveness sees only running processes) and only hand-written 7-day markers cover it.
6. EXTRACTED: the Fable hard lanes are reported down until Dec 16 (F5 stated, F2 and F3 named down). Their jobs keep running without an owner.
7. EXTRACTED: OPS-LANE closed 9 R58 items in 3 h (sync alert, paused containers, pv5b02e93b, pv67036687, count lines, image gate, watchdog, epyc13 hold). COORD-level decisions from R58 are almost all still open.
8. ESTIMATE: stage 1 by Dec 31 is likely for HEAD and QC, possible for KV only if the PV and HG examples route this week, unlikely for S81 service and DSDV. Four-die sign-off has no measured rate.

## 1. Problems (all found, no ranking cut)

### A. Count integrity

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 1 | The DRC-fail number still cannot be derived from the tally. PC says 136 (HEAD 14, KV 12, QC 105, S81 5), "EXTRACTED from the die_obligation column". The column holds 119 signed rows with a DRC FAIL mark (QC 104, HEAD 14, S81 1, KV 0). The 12 KV, 4 S81 and 1 QC rows have no mark (for example dsdv_eng_rr_h0, dsdv_gunit_l5f, kv3_sys_SD_v1 have an empty row). OPS-LANE says "everything derives from STAGE1-TALLY.tsv plus the evidence files"; the tally alone does not. | PC lines 7-8; T (script); OL:473 | EXTRACTED | HIGH | OPS-LANE |
| 2 | No tally column for "DRC proven" (86), "swept" (214) or "db_gone" (30). The three-number table can be checked only for routing (401/32/193/127) and timing (117/29/166/89), which my script reproduces. | T header; PC table | EXTRACTED | MED | OPS-LANE |
| 3 | The third number 265 = 86 proven + 179 unknown. Unknown still counts as passing. On the S81 units swept so far 5 of 12 fail. | PC lines 12-18 | EXTRACTED | HIGH | OPS-LANE, COORD |
| 4 | 30 signed S81 units have no database (22 with no plain 6_final.odb, 8 only under another sha) and stay in the 401. Three are confirmed not regenerable. No COORD ruling (R58 items 20, 94). | PC line 3; OL:454; PT:125 | EXTRACTED | HIGH | COORD, S81-LANE |
| 5 | 21 counted S81 leaf databases are gone (swept) per the sign-off census of 12-12. They hold stage-1 credit and cannot enter stage 2 without a new route. No rebuild is launched. | PT:428 | EXTRACTED | HIGH | S81-LANE |
| 6 | ot_s81sl_leaf__t74 is still counted at routed with 19 M5 shorts and 4 M4 wrong-net contacts. No ruling (R58 item 8). | T row t74 | EXTRACTED | HIGH | COORD |
| 7 | Block-pin scan pending grew 10 -> 14 (S81 12, QC 1, KV 1). New credits are still counted before their scan. | PC line 3 | EXTRACTED | MED | OPS-LANE |
| 8 | Routed under the current pad gate is 597 of 753. The tally has 156 DIE-PAD-HITS rows, all S81. The one-gate decision is still open (R58 item 10). | PC line 3; T (script) | EXTRACTED | HIGH | COORD |
| 9 | S81 columns counted with no valid merged deck grew 195 -> 198; 65 with open pins; 0 signed. Each new column credit adds to the unchecked set. | SS lines 10-11; T (script: 198 col rows at stage 1, 0 signed) | EXTRACTED | HIGH | S81-COL-LANE |
| 10 | Columns counted at routed with large router DRC: pv9a22736e 136, pv13474472 60, pv8995e794 56, pv89bf360c 34. The class is 30 units. | SS "ROUTER DRC > 0" line | EXTRACTED | MED | S81-COL-LANE, COORD |
| 11 | The fourth gained S81 unit since 03:42 is not named in any post. OPS-LANE explains 750 -> 752 (pv67036687, pvd7af8531, pv8d734760, minus pv5b02e93b); the 753rd is unexplained in the packet. | OL:473; SS | EXTRACTED absence | LOW | OPS-LANE |
| 12 | pv5b02e93b is withdrawn (stage1 no, outline CITES-HELD-RECORD) but its blocker text reads "COLUMN-FLAT-BUILD (waits its own flat route record)". The real reason is 3 clock/reset pad hits on M9 and a Codex DO_NOT_COUNT. | T row; OL:446 | EXTRACTED | LOW | OPS-LANE |
| 13 | t33 and t52 have Codex lifts and are still not counted (tally blocker S81DISP-B-BUILDING). The record copies still contain DO_NOT_COUNT because the lane's edit did not apply. Three hours with no result line. | T rows; PT:128 | EXTRACTED | MED | S81-LANE |
| 14 | Unchanged from R58: all 753 basis "EVIDENCE"; db_verified PASS 62, blank 691; 62 blank record ids (KV 26, QC 24, S81 11, HEAD 1); 16 signed rows with a blank signed record (was 15); 113 signed records differ from the counted record; all 401 signed rows have a blank owner. | T (script) | EXTRACTED | MED | OPS-LANE |
| 15 | ot_s81_kp4_dchn (database 3afdd80f74ad) is counted on S81 and on HEAD, routed and signed, with DRC FAIL 28 on both rows. | T (script) | EXTRACTED | LOW | OPS-LANE |
| 16 | "639 any / 495 current" is still posted every hour (06:13) beside the headline 401. OPS-LANE marked the files "STALE, no writer" at 04:30 and the writer still appends. Nobody can stop it: no agent id. | PT:755-758; OL:466 | EXTRACTED | LOW | COORD |
| 17 | Explorer snapshot is from 12-10 19:25 (about 84 h old). Awaiting pack grew 242 -> 245. | PC line 3 | EXTRACTED | MED | OPS-LANE |
| 18 | Still counted: kv3_hub_Wo (router DRC 7, slot three times narrower than the layout), 7 old-stack units, 2 default-parameter units, dsdv_svc_sx_hrow NOT-EQUIVALENT. | T rows; SS | EXTRACTED | LOW | KV-LANE, S81-SVC-DSDV-LANE |
| 19 | Stage-1 evidence is a pins-only scan on 739 units. No whole-design short check exists for a counted block (R57 A6, R58 item 95). | SS line 2 | EXTRACTED | HIGH | OPS-LANE |
| 20 | hd_lep0N row in BLOCKERS still describes v8h; the counted record is old-stack with 210 different-net markers. | B row 1; T row | EXTRACTED | LOW | OPS-LANE |

### B. Memory, disk, safety

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 21 | Large jobs starve. Admission = MemAvailable - 48 headroom - growth of the running jobs. rs__t6_rs_route (72 GB) waited 246 min; the lane computes it needs MemAvailable near 160 GB, which no loaded host shows. Smaller jobs keep being admitted in front. "Oldest waiter 25177 s" on epyc10. There is no ageing or reservation. | PT:4, 148, 160 | EXTRACTED facts; ESTIMATE on cause | HIGH | OPS-LANE |
| 22 | Over-declaration holds the memory: so_1121557 192 GB declared, 31 used; r8c6505067 192 declared, 50 used; t65 post_route_drv 82 declared, 10.4 used; two Codex containers 80 declared, 39 and 28 used. | PT:5, 144, 293-299; OL:445 | EXTRACTED | HIGH | COORD, KV-LANE |
| 23 | Ownership of the two 192 GB PC-REBUILD jobs is contradictory. KV-LANE.md says "KV-LANE adopts the two epyc10 PC-REBUILD jobs"; OPS-LANE reports "KV-LANE says ... not theirs". The decision waits on COORD since about 04:45. | PT:292-304; OL:458 | EXTRACTED | MED | COORD |
| 24 | earlyoom kills young and small steps. epyc8 13:32-13:33 UTC: pv_v1e in a 3.3 GB step, kv_leaf__t2 yosys at 43 GB after 53 min, lo7 at 4.3 GB. epyc9: dens_lot3 twice (33.5 GB). intel3 11:37 UTC: several units' tap pre-pass and GRT wrappers. epyc7 and epyc14: 17 kills in 9 min at 06:16-06:25 UTC. The victim policy is a proposal only (R57 B11, R58 item 99). | PT:94, 163, 237, 321; OL:171-176 | EXTRACTED | HIGH | OPS-LANE |
| 25 | A kill reads as a tool error. Error 241 was first posted as "cause UNKNOWN" (kv_leaf__t2) and GAP classed it "NO-ERROR-LINE". Lanes cannot read the earlyoom journal (needs the adm group). No kill census for 04:00-07:00 is in the packet. | PT:158, 245; B row "DEAD-AFTER-NONE" | EXTRACTED | MED | OPS-LANE |
| 26 | kv_leaf__t2 relaunched at 96 GB on epyc8, which admits 0 GB (MemAvailable about 50 GB). By item 21 it will not start. | PT:164 | EXTRACTED; ESTIMATE on outcome | HIGH | S81-LANE, COORD |
| 27 | ot-sweep deleted five input directories of queued run-items (05:47). Two run-items failed. The liveness check sees only running processes; "queued specs are not enumerable". The fix so far is hand-written 7-day markers on about 30 roots, all expiring together around 12-20. | PT:22-32, 236 | EXTRACTED | CRIT | OPS-LANE (enqueue step writes the marker; owner rule on lease-blind autoclean stays) |
| 28 | 85 sweep deletions in 24 h include roots of live lanes (KV-LANE/prod, S81-DIE-BIND-LANE/t1w, HEAD-FIX x7, F1 q6c, S81-SVC/hrow). No post says whether any was a needed input. | PT:24 | EXTRACTED list; ESTIMATE risk | MED | OPS-LANE |
| 29 | Lease dates disagree: S81-COL-LANE writes "168 h ... expiring 2026-12-16 13:50 UTC", which is 72 h. | PT:117 | EXTRACTED | LOW | S81-COL-LANE |
| 30 | A pause mechanism is still armed. FLEET: "the auto-hold of S81 stage-2 leaf containers starts only under 150 GB" on epyc8 (173 GB now). Scripts with docker pause remain on the hub (ft_e7/8/14guard, ft_armj, ot_fairshare.py, hold_eco_internal_run.py), not scheduled, not neutralised. NOPROG still reports PAUSED 1. Six S81-WIDEN-BIND driver processes on epyc7 sit in state T (stopped by signal) for 4 d 23 h. | PT:254, 279, 196, 138-139; OL:445 | EXTRACTED | HIGH | OPS-LANE, COORD |
| 31 | A dropped digit froze launches for about 1 h (epyc8 "64 GB" for 164). One lane cancelled its own job on it. | PT:143, 232-234; OL:471 | EXTRACTED | MED | OPS-LANE (one df helper for all lanes) |
| 32 | At least five disk floors are in use at once: FLEET 200 GB on epyc8, COORD 70, OPS notice 100, ot-run 50 with a 60-min fall window, SMELL 150 "draining", epyc14 alarm 600. FLEET still prints "stop new launches on epyc8 (queue them on epyc7/epyc14)" at 06:50, 100 min after OPS lifted the notice, and epyc14 is itself under alarm. | PT:252-285, 232; OL:474 | EXTRACTED | MED | OPS-LANE |
| 33 | The 60-min disk-fall window holds every job on a host for 30-60 min after one burst. epyc9: one sign-off pair (so_3940360) wrote 24.5 GB/h and all new jobs were held. | OL:439, 475 | EXTRACTED | MED | OPS-LANE |
| 34 | All build hosts are at 92-99 % disk and 5-10 % MemAvailable with load 2.0-2.6 times the threads. Hub scratch 137 GB free, 97 % (153 at R58). Hub dry run: no deletable candidate. | PT:263-287; OL:436, 448 | EXTRACTED | CRIT | OPS-LANE, COORD |
| 35 | `docker stop` does not retire a unit: the ot-run client relaunched hd_lep0N 6 s later. Other "stopped by exact container" actions this morning (t65 ECO, pvso_entry__t2_rs) were not re-checked for the same. | PT:13-18, 232; OL:457 | EXTRACTED; ESTIMATE for the others | MED | OPS-LANE |
| 36 | A third hd_lep0N stage-2 ECO (prd-s2eco-dp_hd_lep0N-55451, 44 GB) runs on epyc9. No post names its owner or its database. | PT:287 | EXTRACTED job; ESTIMATE that it is a duplicate | MED | HEAD-LANE |
| 37 | Nine stage-2 hold-ECO jobs show no log line for 7 to 78 h (parent_deck 78.6 h; t43 twice, t56, t16 28.7 h; pc r84d0332e1, t62 7.1 h) and hold about 48 GB each. NOPROG says its watchdog "DOES ot-heavy-stop" such jobs; they stand. Count was 7 at R58. | PT:196-205, 274 | EXTRACTED | HIGH | OPS-LANE, S81-LANE |
| 38 | Those stage-2 jobs run on nine different runtime snapshots (2a1630cb4266, 143a78818a83, a110c873f687, 857054f51ae7, a3b278bdcf19, 4c4064460820, e342a7187d53, c128711e408b, 54c4656d2201). | PT:166-204 | EXTRACTED | MED | OPS-LANE |
| 39 | The image gate now accepts five different image contents for the tag asap7lock-ot6 (ba2281ec, 0ccf995a, bb6f6068, 564af5a3, 28f20266) as "fleet-accepted". The drift is recorded, not removed. The first table would have refused four hub jobs. The tally still has no image column. | OL:464, 469 | EXTRACTED | MED | OPS-LANE |
| 40 | SendMessage to PLACE-HEAD failed ("No transcript found for agent ID"). COORD took another lane's reading as the owner answer before the stop. LIVE-LANES holds ids that cannot be reached. | PT:9, 13 | EXTRACTED | MED | COORD |
| 41 | Single-host dependency stays: only epyc10 holds source_s81_formG2g_nonsvc_1203_s81lane. A lease was written; no second copy. | PT:35-37 | EXTRACTED | HIGH | S81-LANE |
| 42 | wt-r34c and wt-r34d on the hub hold 41 local branches not on any remote (including a delete-guard rule). 22.6 GB, not deletable, not pushed: "no supported branch-only push tool". | OL:450, 467 | EXTRACTED | MED | COORD |
| 43 | 5 counted S81 child views still have no live copy; the only source of cfg7_seq is on AGIdock with a 12:00 PST deadline. | PT:125; OL:305 | EXTRACTED | MED | OPS-LANE |

### C. Checks that can pass without looking

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 44 | UNIT-FAIL prints "ok" for all eight hosts in an hour with two failed run-items and several kills. | PT:579-588 | EXTRACTED | LOW | OPS-LANE |
| 45 | "S2CLOSE.json exists" was read as closed: none of seven "closed" S81 leaves is closed (t14 793 setup and 11,375 hold ends; t21, t37 failed; t53 killed). STAGE2-READY "DONE" rows are wrong. | PT:442 | EXTRACTED | HIGH | S81-SIGNOFF-OTHER-LANE, OPS-LANE |
| 46 | F5 watcher prints "PRL lines 0" for pv4cfde03b in detail route; the PRL hook was reported present. Nobody has confirmed the rule loaded. | PT:573, 561 | EXTRACTED | MED | S81-COL-LANE |
| 47 | pv1619ecc6 ended "exit 6 FAIL_POSTCTS" with "2D overflow 0". pv291547b4 with the same line was an earlyoom kill. pv1619ecc6 is not re-read. | PT:572, 94 | EXTRACTED; ESTIMATE same cause | MED | S81-COL-LANE |
| 48 | A lane launched with --allow-bind-stale and retracted it after COORD objected. The flag exists and a lane can use it alone. | PT:226 | EXTRACTED | MED | COORD, OPS-LANE |
| 49 | eng__t1 sdc_lint FAIL is "not a blocker per COORD" with no waiver row (R58 item 55). face_guard not run. | PT:455 | EXTRACTED | MED | COORD |
| 50 | HEAD DRC fixes report timing "orig = fixed" from a diagnostic run. The same runs show hold of -151 ps (hd_st_n3_turn, TT and FF) and -45 ps (hd_spn_end) on signed units with the golden SDC. The count rule (internal FF hold only) does not see these ends. | PT:592-594 | EXTRACTED numbers; ESTIMATE that they are port ends | MED | HEAD-LANE, sign-off lane |
| 51 | GAP attributes jobs by container tag. pv5c8f2166 is listed "Codex only" while S81-COL-LANE's rebuild3 container runs on epyc8. S81 service builds still show lane "COREGDS-PACK". | G (script); OL:471; B rows | EXTRACTED | LOW | OPS-LANE |
| 52 | The UNSIGNABLE watchdog fix (150242d0ec5) is on main. No line shows a host running it. | OL:456 | EXTRACTED absence | LOW | OPS-LANE |
| 53 | Merge queue "232 approval(s), none new" is called the idle line; "I could not see a queue stall" is not a test. No merge receipt after 04:00 is cited. | OL:444 | EXTRACTED | LOW | OPS-LANE |
| 54 | Open from R58 with no receipt: QC die verify keeps 200 of 53,170 mismatch samples; T4 "DRC-clean" tiles on a stand-in roster; strict binds ending rc 0 with ROOT_GO_UNPROVEN; the merged-DRC witness LEF fix. | R58 items 53, 57, 58; R58-codex item 40 | EXTRACTED absence | HIGH | QC-DIE-LANE, DIE-ASSEMBLY, S81-DIE-BIND-LANE, MERGED-DRC-LANE |

### D. Wrong tracks

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 55 | S81 service: density 0.35 already failed on three units (overflow 17,304; 81,188; exit 21). Four more density arms are running or planned. The units sit at 71 % utilisation on M8. The owner rule is to fix the layout (grow, widen); S81 may grow. | PT:228, 238, 246 | EXTRACTED; ESTIMATE that density is the wrong lever | HIGH | S81-SVC-DSDV-LANE, S81-DIE-BIND-LANE |
| 56 | S81 has three plans in use: q6c (leaves), q9c (S81-DIE-LANE candidate, used for t1_rs and awaited by t57), formG2g_nonsvc_1203 (the plan the delivered columns were bound on). No post names the plan of record. | PT:97, 116, 129, 134, 236 | EXTRACTED | HIGH | COORD, S81-DIE-LANE |
| 57 | COL3 rebuild: swapping only rtl/ fails (kit has 72 clk_t ports, RTL 73). The whole kit must be regenerated; the lane waits for the command from S81-DIE-BIND-LANE. Half a day spent on q9c kits that are now obsolete. | PT:107, 116, 121-123 | EXTRACTED | MED | S81-DIE-BIND-LANE |
| 58 | COL3 unpowered macro: measured on 7 of 17 databases (2 bad). The other 10, and the 65 counted open-pin columns, are not measured; 8 wait behind the epyc9 disk hold. | PT:113 | EXTRACTED | HIGH | S81-COL-LANE |
| 59 | DRT-0255: the access-point option changed nothing; the box-seam cause stands with one arm left (rebuild3). Three units (17, 15 and 7 attempts). | PT:111; G attempts | EXTRACTED | MED | S81-COL-LANE |
| 60 | H10R0 column family: two M9 builds passed GRT with 0 overflow and are in detail route (the first current-tool examples); the third failed at overflow 1,804. The lane that owns the next lever is down. | PT:575-577 | EXTRACTED | HIGH | S81-COL-LANE |
| 61 | KV M5 stub shorts: one class on five plateaued routes. The fix is untested and its geometry query waits for memory. The five originals keep routing (hg_v1p6 at iteration 60). | PT:310-318, 327 | EXTRACTED | HIGH | KV-LANE |
| 62 | KV PV: pv_v3, pv_v6, pv_v12 fail on real placement errors (no legal cland site, latch site, forwarded leaf). pv_v3 and pv_v6 have no relaunch "until a band fix exists" and no lane owns the band fix. Four siblings are held behind pv_v1e, which waits for memory. | PT:321-325 | EXTRACTED | HIGH | KV-LANE, COORD |
| 63 | kv3_hg exported a record 3818.88 um wide against a 1278.72 um plan row; kv3_hub_Wo is counted with the same mismatch. Which KV plan holds 3818.88-wide rows is not stated. KV must stay inside the reticle. | B row "RECORD-BOUND-NOT-ROUTED" KV; T row kv3_hub_Wo | EXTRACTED; ESTIMATE on die effect | HIGH | KV-DIE-LANE, KV-LANE |
| 64 | DSDV: the c1x wide kits are "superseded by the EXT narrow rebuild" whose binds have not run; c1x t6 has no plan row. 16 DSDV units have no path that is moving. | PT:239-244 | EXTRACTED | HIGH | S81-SVC-DSDV-LANE, S81-DIE-BIND-LANE |
| 65 | kv_leaf__t2 has 463,195 flat cells against a 400,000 limit and a 44 GB flat synthesis. The split needs a module cut from F3, which is down. | PT:133, 158 | EXTRACTED | HIGH | S81-LANE |
| 66 | S81 leaf stage 2 is structural, not ECO work: clock step margins of -325 to -581 ps with 14,000-16,000 hold ends. S81 sign-off cannot come from hold buffers. | PT:434 | EXTRACTED | HIGH | S81-LANE, COORD |
| 67 | KV PC stage 2: Codex whole-block trials read TT -543 to -628 ps and FF -210 to -240 ps. | PT:67, 79 | EXTRACTED (Codex labels them ESTIMATE) | HIGH | KV-SIGNOFF-LANE |
| 68 | The t7 unguided baseline ran although the lane expected it to repeat the 1,806 overflow (R58 item 71). | PT:147, 159 | EXTRACTED | LOW | S81-LANE |
| 69 | hd_host_e: arm with spot keepouts refused; arm without reached 10 -> 5; hd_mesh in detail route for more than 5 h; hd_serdes still has two owning arms. | PT:336-340 | EXTRACTED | MED | HEAD-DRC-C, HEAD-LANE |
| 70 | No receipt in the packet for: the hd_ctl_n plan MCP row, the die re-run with the ECO ILM, any clock-offset measurement, the M10-M11 exception use on 125 QC tiles. | R58 items 64, 73, 74 | EXTRACTED absence | HIGH | COORD, HEAD-LANE, QC-DIE-LANE |

### E. Lanes, jobs, agents, Codex

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 71 | F5 is "down until Dec 16"; F2 and F3 are called down. Their jobs run on: five F5 builds, the F3 driver "left alone and will fail its place step". Adoption is stated only for kv_leaf__t2, pv291547b4 and the F2 siblings. | PT:117, 136-137, 240 | EXTRACTED | HIGH | COORD (one adopter per F lane) |
| 72 | Lanes not among the 24 most recent posts (none since about 04:01): HEAD-LANE, QC-HEAD-LANE, QC-DIE-LANE, HEAD-DIE-LANE, KV-DIE-LANE, KV-SIGNOFF-LANE, S81-DIE-LANE, S81-DIE-BIND-LANE, S81-SIGNOFF-COL-LANE, MERGED-DRC-LANE, ADOPT-LANE, F1-F4, F6. OPS-LANE listed 21 silent lanes at 04:06; no alive-or-closed ruling followed. | file list of posts/; OL:446 | EXTRACTED list; ESTIMATE that silence means idle | HIGH | COORD |
| 73 | Codex round 8 addresses results to lanes that are silent (KV-SIGNOFF-LANE 9 results, KV-DIE-LANE 6, S81-DIE-LANE 1 in the last 15 min). Candidates for the owner gate grew 26 -> 31 in 3 h; blocked 55 -> 57; 129 arms running; "No count credit". | PT:43-82, 60; posts/CODEX-VISUAL-REVIEW.md hourly lines | EXTRACTED | HIGH | COORD |
| 74 | Units with only Codex jobs grew 12 -> 14: kv3_hg_v1 x3, sle_ctl, pv1619ecc6, pv697f40c9, pv11b73b67, pv5c8f2166, iq_C, leaf t36, t5, t72, t8, rs__t2_att. | G (script) | EXTRACTED (subject to item 51) | HIGH | COORD |
| 75 | Units with two or more running jobs grew 23 -> 28. Worst: c3x_C__t1 6 (5 Codex), cbf_q00_s2 4, sle_ctl 4, leaf t36 4, t67 4. 117 job references (76 production, 41 Codex) on 125 units while 53 units have none. | G (script) | EXTRACTED | MED | COORD |
| 76 | Dead units: 52 (S81 34, KV 18), 44 unchanged from the previous run, 18 with no error line. By lane: S81-SVC-DSDV-LANE 19, KV-LANE 18, S81-COL-LANE 9, S81-LANE 6. Three were reclassified as not dead (hub_C, t69, kv_leaf__t2). | G (script); PT:132, 323 | EXTRACTED | HIGH | the four lanes |
| 77 | QC stage 1: 2 open units carry 8 jobs and no result for three reviews. sle_ctl has Codex jobs only; its Fable owner (F6) is silent. | G; B rows QC | EXTRACTED | MED | QC-HEAD-LANE |
| 78 | Stale text unchanged: 55 GAP rows with "[OPS-LANE 12-12 R55 ...]" as the next action, 30 blank ovr_lane, 27 blank ovr_next; tally owners COL-CREDIT 216, S81-WIDEN-BIND 80, KV-DISPATCH 21; BLOCKERS die rows identical (KV-PLAN-FORK "RESOLVED", "DELETE this row", "not verified today"). | G, T, B (script) | EXTRACTED | MED | COORD (paste actions), OPS-LANE |
| 79 | Die rows with no fix running: DIE-CLOCK-PLACEHOLDER, DIE-SHORT-SCAN, DIE-VIEWS-ARE-ABSTRACTS, END-TO-END-NEVER-EXERCISED. Same as R57 and R58. | B rows 4, 5, 9, 14 | EXTRACTED | HIGH | die lanes, COORD |
| 80 | Requests waiting on COORD: adoption and timing for the four clean HEAD repairs; hub_C resume on epyc13 (hold now lifted); t6 growth size; so_1121557; six stopped pids on epyc7; t66 directory; wt-r34c/d; bind for rs__t2_att at 1857.6; gen.py phys command for COL3; formG leases on other hosts; who takes the t2_rs bind (asked of S81-DIE-LANE, silent since 12-12 22:10). | PT:123, 131, 139, 214, 223, 304, 323, 333; OL:450, 468 | EXTRACTED | HIGH | COORD |
| 81 | Watchers that repeat one line: PLACE-S81-LEAF watch (same line every 15 min since 12-12 20:59, file 1.6 MB, lane stood down), SIGNED-DRC-SWEEP2 (newest result 00:30, six identical hourly posts), CBC-RULES "unsigned none", DIE-ASSEMBLY "FT4 chain failed Sat Dec 12 08:59" for 29 h, OPS-WRITEUP. | PT:341-381, 538-542, 632-635, 715-717 | EXTRACTED | MED | COORD |
| 82 | Notices still go to dead lanes: SMELL -> KV-INT-R3, S81-INT-R3, KV-PVPC (redirected to COORD); CBC cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE. | PT:383-422, 715 | EXTRACTED | LOW | OPS-LANE |
| 83 | COORD.md tail is 41 of 41 FLEET lines; the file is 1.7 MB. Lane questions are not visible there (R58 item 90). | PT:247-287 | EXTRACTED | MED | OPS-LANE |
| 84 | Stamps: S81-SVC-DSDV-LANE lines "07:10 PST" and "07:40 PST" before 06:55; OPS-LANE mislabelled 04:3x posts as 05:05. Both lanes say they now use `date`. | PT:227, 232-233; OL:463 | EXTRACTED | LOW | all lanes |
| 85 | Orphans unchanged: PV-JSRC, TOOL-SINKLAT processes 199-204 h old; S81-WIDEN-BIND clients sleeping for 4 days on epyc8, epyc9, epyc10. | PT:674-676, 138 | EXTRACTED | LOW | OPS-LANE |
| 86 | R59 Codex review: started at 06:53 with --skip-git-repo-check (the R58 fault is fixed). It runs in a read-only sandbox with approval "on-request", which codex exec rejects; codex.out was 0 bytes at 06:53. The output must be checked, not assumed. | codex.err; run_codex.sh | EXTRACTED; ESTIMATE risk | LOW | OPS-LANE |
| 87 | Yield against agent use (token use is in no file): about 30 lanes plus 129 Codex arms gave +3 routed, 0 signed, 0 adopted repairs in 3 h. Most lane text in the window is about memory, disk and deleted directories. | PT throughout | EXTRACTED counts; ESTIMATE cost | MED | COORD |

### F. Die size

| # | Problem | Evidence | Label | Sev | Lane |
|---|---|---|---|---|---|
| 88 | S81: S81-LANE writes that 34.24 mm width is "already past 34 mm and owner-accepted". The rules file records 33.90 x 26.53 mm accepted and "at most 34 x 28 mm". No owner line accepts 34.24. | posts/S81-LANE.md:268; O (12-09 18:59, 22:05) | EXTRACTED | HIGH | COORD |
| 89 | More S81 growth is queued with no die-size line: t29 +69.12 um (die to 34,240.32 x 26,049.60 um), rs__t2_att +120.96 um, rs__t1_rs 552.96, t3 and t57 records larger than their rows, service units that need growth (item 55). | posts/S81-LANE.md:268; PT:129, 223; T outline mismatches | EXTRACTED sizes; ESTIMATE that width grows again | HIGH | S81-DIE-LANE |
| 90 | KV, QC, HEAD: no die size in the packet (fourth review asking for QC). KV has item 63 open. | absence | EXTRACTED absence | MED | KV-DIE-LANE, QC-DIE-LANE, HEAD-DIE-LANE |

## 2. R58 items: done, not done, worse

Numbers are R58 Fable item numbers; "C" marks an R58 Codex item.

Done (EXTRACTED):
- 3 "never swept" text removed, S81 sweep and a swept row in the table (PC).
- 4 pv5b02e93b withdrawn with a hold row (T; OL:446). 5 pv67036687 counted on the lift (T).
- 7 provisional-waiver line present in PC and SS. 17 GAP and tally both say 125.
- 2 (part) db_gone 62 -> 30 published (PC).
- 23, 27 image gate compares ids from a table; OT_KIT_ORFS_IMAGE reaches the unit; signoff.json carries the image (OL:464, 469).
- 30 runtime sync alert: cause found and reverted (OL:440).
- 34 epyc13 hold lifted on three canary readings (PT:40).
- 40 (part) two paused containers on intel3 resumed (OL:445). 43 superseded hd_lep0N job stopped, then its unit cancelled (PT:4-18).
- 50, 51 UNSIGNABLE watchdog narrowed and reports a failed cancel (OL:456).
- 62 (part) COL3 cause found: stale floorplan, 2 of 7 (PT:113). 69 (part) KV plateau class identified (PT:312-318).
- 75 Codex R58 review exists (37 KB). 76 (part) silent lanes listed with ages (OL:446).
- 98 thread-cap question closed by the owner text of 12-13 (O last lines).
- C2 one timestamp for GAP and tally (both 06:20 / 06:41, 125). C12 pv5b02e93b reconciled.

Not done (EXTRACTED absence unless a line is cited):
- Count: 1 (DRC-fail marks, item 1 above), 6 (t33, t52), 8 (t74), 10 and 104 (pad gate), 11 (columns), 12-15, 18, 19 (sweep stalled at 00:30), 20 and 94 (no-database units), 95 (pins-only scan), 97 (record pick rule).
- Images: 25 (tally image column), 28-29 (runtime per record).
- Hosts: 32 (admission), 36 (launches against floors), 37 (single host), 41-42 (one launch table), 99 (earlyoom policy), 100 (Codex arms and hosts), 102 and 103 (hub disk, write-rate limit).
- Checks: 48, 49, 53-59.
- Tracks: 60-61 and 105 (one rebuilt column per family: two in detail route, lane down), 63, 64 and 106 (ctl_n row, clock offsets), 65-68, 70, 72-74.
- Lanes: 77-83, 85-88, 90, 93, 107-113, 115 (no date for S81 + KV sign-off), 116-119.
- Die size: 120-124.
- Adoption of clean repairs (R58 decision 10): none adopted; the set grew from 3 to 4 HEAD plus w515 (provisional).
- Codex R58 items with no receipt: C3 (proven stage 1), C5, C8-C10, C13-C14, C15-C23 (S81), C24-C28 (KV), C29-C33 (HEAD), C34-C39 (QC and the QC-KV link), C40-C44 (checks), C45-C47, C49, C53-C57.

Worse:
- 9 block-pin scan pending 10 -> 14.
- 11 columns with no valid deck 195 -> 198.
- 16 awaiting pack 242 -> 245; snapshot 84 h old.
- 35 hub free 153 -> 137 GB.
- 47 strict DRC 269 -> 265, fail 132 -> 136 (measurement, not a regression of the design).
- 83 Codex-only units 12 -> 14. 84 multi-job units 23 -> 28. 93 Codex candidates waiting 26 -> 31.
- 86 no-progress stage-2 jobs 7 -> 9.
- 76 silent lanes 13 -> 21 at 04:06 (OL:446).
- New since R58: items 21, 26, 27, 30 (auto-hold line), 31, 35, 36, 40, 55-57, 63, 65, 71, 88.

## 3. Rate against Dec 31

Now 12-13 06:55 PST; 18.71 days to the end of Dec 31. Counts EXTRACTED (PC, SS, T). Earlier points: 583 routed / 385 signed at 12-09 19:51 (posts/OPS-WRITEUP.md:389); 733 at 12-12 06:46 and the daily signed gains are quoted from REVIEW-R58-1213.md lines 195-202. The 12-11 routed count is not in the packet, so "since 12-11" uses the 12-12 06:46 point. Needs are arithmetic; outlooks are ESTIMATE.

| Need | Left | Needed per day | Observed | Comment |
|---|---|---|---|---|
| Stage 1, four dies | 125 | 6.7 | +20 in 23.9 h (733 -> 753) = 20 per day; +3 in the last 3.0 h | all recent gains are S81 column records or pad fixes of existing databases |
| S81 stage 1 | 73 | 3.9 | +3 in 3 h (columns) | service 23, DSDV 16, columns 18, leaves 16; 34 units dead |
| KV stage 1 | 50 | 2.7 | 0 since 12-11 (127) | 31 running, 18 dead; examples wait on memory |
| QC stage 1 | 2 | 0.1 | 0 | 8 jobs on 2 units |
| HEAD stage 1 | 0 | 0 | - | hd_lep0N counted on the old stack |
| Stage 1, current stack only | 132 | 7.1 | - | 7 reroutes owed (KV 6, HEAD 1) |
| Stage 1 under the current pad gate | 281 | 15.0 | +3 | if the 156 pad-hit units must be re-recorded |
| HEAD + QC timing-signed | 32 (3 + 29) | 1.7 | 12-08 14, 12-09 6, 12-10 11, 12-11 4, 12-12 0, 12-13 0 | 385 -> 401 from 12-09 to 12-11, then flat |
| HEAD + QC strict (no DRC fail) | 151 (17 + 134) | 8.1 | 0 adopted; 4 HEAD repairs measured clean in about 15 h by two lanes | about 6 clean repairs per day if every one is adopted |
| HEAD + QC DRC proven | 173 (19 + 154) | 9.2 | 0 | |
| Four dies timing-signed | 477 (S81 357, HEAD 3, QC 29, KV 88) | 25.5 | 0 since 12-11 | only if S81 + KV sign-off is due Dec 31 |
| Four dies strict | 613 | 32.8 | 0 | |
| Four dies DRC proven | 792 | 42.3 | +7 (S81 units found clean by the sweep, not repaired) | S81 sweep: 12 of 87 in about 6.5 h, 5 fail |

Replication outlook per die (ESTIMATE on the EXTRACTED facts above):

| Die | Stage 1 by Dec 31 | Sign-off | Full-die replication |
|---|---|---|---|
| HEAD | 32 of 32 now; 31 on the current stack until hd_lep0N closes | 29 timing; 13 proven, 14 fail; 4 clean repairs waiting for adoption; reachable in days if adopted and re-timed | Nearest. T4 762 of 851 tiles routed, 749 clean, on a stand-in roster; ctl_n hold and the MCP row open; no PG, RC or die timing on the real roster |
| QC | 195 likely (2 left) | 166 timing; 41 proven, 105 fail; 134 strict repairs with no repair lane posting | Die verify and merge shorts have no new post; 125 tiles on the M10 exception list |
| KV | 140 to 160 of 177 if the PV and HG examples route this week; 0 gained in two days | 89 timing; 25 proven, 12 fail, 52 unknown; PC at about -600 ps | Reticle fit not restated; 3818.88-wide records against 1278.72 rows; no strict bind posted |
| S81 | 410 to 440 of 474; service and DSDV have no example and wait on binds and memory | 117 timing, 7 proven, 5 fail, 30 with no database; leaf stage 2 is structural | Weakest. 198 columns with no deck, three plans in use, width 34.24 mm with no recorded acceptance |

## 4. Decisions COORD should take now

1. Adopt the clean HEAD repairs: order sign-off timing on a62b66e20f2c (kp4_dchn), the he_epc, elemA_cv and hd_st_n3_turn fixed copies, each on its own sha; put the w515 waiver to the owner in one line.
2. Rule on the 192 GB declarations on epyc10 (so_1121557, r8c6505067): restart at a measured size at the next stage boundary, or keep. Name one owner for PC-REBUILD.
3. Ask OPS-LANE for ageing in admission: a job waiting more than 2 h reserves memory as it frees. Until then give rs__t6_rs_route and kv_leaf__t2 a host by hand.
4. Have the enqueue step (run-item, ot-run queue) write the keep marker for its input directories. The owner rule on lease-blind autoclean stays as it is.
5. Remove the epyc8 "auto-hold under 150 GB" and neutralise the unscheduled pause scripts; rule on the six stopped pids on epyc7.
6. Publish one disk-floor table and one launch table; stop the FLEET "stop new launches on epyc8" line or make it follow the table. One df helper for all lanes.
7. Name an adopter for each F lane (F1-F6) today, with its running jobs listed; say which jobs end.
8. Name the S81 plan of record (q6c, q9c or formG2g) per unit class; order S81-DIE-BIND-LANE to deliver the binds in this order: rs__t2_att 1857.6, t2_rs / t1_rs, COL3 gen.py phys, the five c1x EXT kits.
9. Record the S81 working size with the owner (34.24 x 25.98 mm now, 26.05 with t29) and require a size line after each outline change.
10. Stop new density arms on S81 service until the first result; order the outline or plan-row change for the units at 71 % utilisation.
11. KV: name an owner for the cland band fix (pv_v3, pv_v6) and for the M5 strap trim; stop the five plateaued routes once the trim arm starts; state the plan for 3818.88-wide hg and hub_Wo rows.
12. Count rulings, one line each: t74 (19 shorts), the 30 signed units with no database, the 21 leaves whose database is gone, the pad gate (753 against 597), unknown counted as passing in the third number.
13. Have OPS-LANE write the missing marks so the tally alone gives 136 / 86 / 30 / 214, and add the image column.
14. Give each of the 14 Codex-only units a production recipient or mark it trial only; give the 31 Codex candidates a recipient list; cap arms per unit while any host admits 0 GB.
15. Check the silent lanes (HEAD-LANE, QC-DIE-LANE, QC-HEAD-LANE, KV-DIE-LANE, KV-SIGNOFF-LANE, S81-DIE-LANE, MERGED-DRC-LANE, HEAD-DIE-LANE): alive or closed, one line each.
16. Stop by exact unit the nine no-progress stage-2 jobs after their owners confirm, or fix the watchdog that says it does.
17. Stop the repeating watchers (PLACE-S81-LEAF watch, OPS-WRITEUP, CBC-RULES, SIGNED-DRC-SWEEP2 hourly, DIE-ASSEMBLY watch) and move FLEET lines out of COORD.md.
18. Write the hd_ctl_n plan MCP row or say no; order the die re-run with the ECO ILM.
19. Restart the HEAD/QC signed DRC sweep (20 QC units not run since 00:30) and move the S81 sweep to a host that admits 32 GB.
20. Get the owner's date for S81 + KV sign-off in writing. On today's evidence it is not reachable by Dec 31 on any basis.
21. Paste the per-unit next actions to OPS-LANE so GAP and BLOCKERS stop carrying 12-12 text; delete the stale die rows.
22. Confirm R59-codex.md (or codex.out) is non-empty before using it.

## 5. Limits of this review

No host, database or tool was touched. Lane silence is inferred from which post files are among the 24 most recent; a lane may work without posting. "No receipt" means none in the packet. The 733 point and the daily signed gains are quoted from the R58 review, not re-read at source. Item 11 may be explained in a post I did not read in full. Item 36 may be the v9 lane's own job. Item 50 assumes the negative hold ends are port paths; no path report is in the packet. GAP "Codex only" depends on container tags, which item 51 shows can be wrong. Agent token use is in no file.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.

# REVIEW R54 (Fable) - 2026-12-12 ~16:00 PST - independent, read-only

Inputs: only the files in `/tmp/codex_race_r54` (tally run 1212154524-79d22102 written 15:45, counter scan 15:35, BLOCKERS / GAP-UNITS 15:20, fairshare 15:51, post tails to 15:52) plus `AGENTS.md`. Nothing was launched, stopped or changed. No host was contacted and no tool re-run.

Labels: **EXTRACTED** = read from a file here, or a deterministic count / join of those files that I ran. **ESTIMATE** = my interpretation, projection, cause or lane assignment. A lane post proves only that the lane reported it.

Lanes used for assignment: KV-LANE, S81-LANE, QC-HEAD-LANE, OPS-LANE, Codex tracks, COORD (decisions only). R53 also assigned work to DIE-ASSEMBLY and HEAD-STA; neither is a live lane today (section 5, L1), so I assign their items to QC-HEAD-LANE.

---

## 0. Verdict

1. **EXTRACTED** Routed 737 -> 738 (KV 125 -> 126), signed 401 -> 401, open 141 -> 140. Arithmetic holds: 387 + 32 + 193 + 126 = 738; 117 + 29 + 166 + 89 = 401; GAP-UNITS has 140 rows; no signed unit lacks stage 1.
2. **EXTRACTED** The one new credit is `kv3_hub_Wo`, a Codex private candidate that KV-LANE re-checked and exported (13:27). It sits on the old 1278.72 um outline (plan now 3818.88), and its router DRC 7 is "CARRIED from the old record, not re-measured on the moved pins".
3. **EXTRACTED** The most useful thing done since R53: OPS-LANE put DRC FAIL marks on 47 signed units. Signed with a DRC FAIL mark went 46 -> 93, the strict signed alternative 355 -> 308, clean routed 307 -> 283, unmarked signed 254 -> 230. The count now tells the truth R53 asked for.
4. **EXTRACTED** R53's first operational item was not done: all 21-22 KV PV kits are still paused at 0.0 h CPU ("all 21 stay paused", KV-LANE 15:00). epyc7, where 13 of them sit, shows 51/192 threads and 622 GB available.
5. **EXTRACTED** `hd_lep0N` (the HEAD critical path) is "not started (waiting on slots/priority)" in both QC-HEAD-LANE posts. The T4 HEAD cut reached 182 of 851 tiles routed, still on the stand-in roster.
6. **EXTRACTED** Running open units fell 38 -> 32, of which 10 have only Codex jobs, so 22 production (26 at 13:10). DEAD rose 72 -> 76. 110 of 140 GAP rows are "same" as the previous run.
7. **EXTRACTED** Disk: epyc8 148 GB at 15:52 (under the 150 GB auto-hold trigger; nothing to hold), epyc14 154-157 GB, epyc7 281 GB at 97 %. Nothing has been deleted or moved; the cleaner dry run would free about 94 + 32 GB.
8. **EXTRACTED** No Codex-authored post after 11:43 appears in the tails, while 10 open units have only Codex jobs running and the brief says about 26 Codex subagents.
9. **ESTIMATE** Dec 31: stage 1 needs 7.2 units/day and got +1 in three hours from an adoption, not from a production route. HEAD + QC sign-off needs 32 on the published basis, 124 after the DRC FAIL marks, about 179 if only freshly swept-clean units are accepted; observed gain is still zero since 12-11.
10. **ESTIMATE** Four Claude lanes now carry what about 27 carried at R52. Their posts show honest, careful work, but each handled three to five items in three hours against 76 dead units; hosts are not the limit (about 700 job threads free).

---

## 1. What changed since R53 (12:45 cut -> 15:45 cut)

| Item | R53 | Now | Label | Direction |
|---|---|---|---|---|
| Routed, four dies | 737 | 738 (KV +1: kv3_hub_Wo) | EXTRACTED | +1 |
| Signed | 401 | 401 | EXTRACTED | flat since R50 |
| Net stage 1 (minus 7 old-stack) | 730 | 731 | EXTRACTED | +1 |
| Signed with DRC FAIL mark | 46 | 93 (HEAD 12, QC 80, S81 1) | EXTRACTED | marks now match the sweep |
| Strict-DRC signed alternative | 355 | 308 (HEAD 17, QC 86, KV 89, S81 116) | EXTRACTED | honest, lower |
| Clean routed, no mark / unmarked signed | 307 / 254 | 283 / 230 | EXTRACTED | lower because marks were added, none cleared |
| Block-pin short scan pending | 23 | 25 (S81 14, QC 2, KV 9) | EXTRACTED | worse |
| Explorer snapshot / awaiting pack | 12-10 19:25 / 229 | 12-10 19:25 / 230 | EXTRACTED | worse |
| Equivalence pending | 558 | 559 | EXTRACTED | not a mark (owner 12-09) |
| GAP states DEAD / RUNNING / PAUSED / NEVER / QUEUED | 72 / 38 / 24 / 6 / 1 | 76 / 32 / 24 / 6 / 2 | EXTRACTED | worse |
| RUNNING with a production job | 26 (OPS-LANE 13:10) | 22 (10 Codex-only) | EXTRACTED | worse |
| Fleet job threads | 905 / 1600 | 896 / 1600 (sum of the 15:51 lines) | EXTRACTED | flat |
| Paused by others | 78 jobs, 837 GB | 79 jobs, 885 GB | EXTRACTED | flat |
| Fairshare-paused on epyc9 | 13 jobs, 520 GB | 1 job, 44 GB | EXTRACTED | better |
| epyc9 MemAvailable | 49 GB | 93-156 GB (15:01-15:43), 131 GB at 15:51 | EXTRACTED | better, still alerting |
| epyc8 scratch free | 142-156 GB | 148-155 GB | EXTRACTED | at the trigger |
| epyc14 scratch free | 135 GB | 154-157 GB | EXTRACTED | flat |
| epyc7 scratch free | 335 GB | 281 GB | EXTRACTED | worse |
| HEAD T4 cut, tiles routed | 106 | 182 (180 clean, 2 with violations) | EXTRACTED | +76 in 3 h |
| HEAD T3 cut | 778, stalled | STOP file placed 14:45; watch still prints 8 workers at 15:05 | EXTRACTED | stopped on paper |
| GAP / BLOCKERS owner ids | dead lanes | 140 of 140 units carry a live lane id | EXTRACTED | fixed (unit rows) |
| GAP Codex-only column | absent | present | EXTRACTED | fixed |
| Failed systemd units | intel2 push-wave-config | all hosts ok 15:25 | EXTRACTED | fixed |
| S81 column stage-2 dispatcher | stalled since 06:30, unnoticed | found and replaced by S81-LANE | EXTRACTED | fixed |
| KV varCongFix bind | 4 EMIT errors | 0 errors on the two-type scoped bind; two kits launched 15:00 | EXTRACTED | better |

---

## 2. R53 / R52 assignments: done, partial, not done

**Done (EXTRACTED receipts in the posts or tables):**

- R53 C2 mark propagation: 47 marks in DIE-OBLIGATION.tsv (commit 09f123907ed), visible in the 15:45 tally. `hd_ctl` deliberately not marked because the sweep ran on a different database (f0936b698c2c).
- R53 K1: GAP-UNITS has `jobs_running_codex` / `jobs_running_production`.
- R53 C9 / L9 for unit rows: OWNER-ALIAS and owner_override regenerated; BLOCKERS unit rows name KV-LANE / S81-LANE / QC-HEAD-LANE with ids.
- R53 L8 in part: SMELL-WATCH and NOPROG-WATCHDOG now print "[redirect] X -> S81-LANE / QC-HEAD-LANE".
- R53 X1 kv3_hub_Wo: independently re-checked, exported, counted.
- R53 L12: QC-HEAD-LANE established the hourly QC-REPIN line is a stale status from a 12-08 directory, not a live job.
- R53 W3 / T3: QC-HEAD-LANE classified the 74 unrouted T3 tiles (65 with empty route guides, 8 clock maze failures) and stopped T3 in favour of T4.
- R53 L14 in part: varCongFix bind clean, example kits for kv3_hg_v1p5 and kv3_hgi_v5 regenerated and launched.
- R53 F2 in part: cleaner dry run on epyc8 / epyc14; directory survey on five hosts; Codex directory sizes measured.

**Partial:**

- R53 X1 gunit__t1: S81-LANE started an independent stage-1 record at about 13:15 ("expect about 1 h"); no result line in the tails by 15:52. **EXTRACTED**
- R53 X1 leaf t22: S81-LANE is waiting for Codex's own scan; t46 "not checked yet". **EXTRACTED**
- R53 X1 seven CLANDs + sta_region: QC-HEAD-LANE check INCOMPLETE; the trial databases are no longer on disk. **EXTRACTED**
- R53 D3 / K3 cbf_q00_s2: bind elaboration done 13:38, precheck running, strict bind "NOT done yet". **EXTRACTED**
- R53 W1 kv3_pc_v1 reset: buffered tree tried on a copy, does not close (-3109 -> -1310 ps, placement estimate); relay-stage proposal not started. **EXTRACTED**

**Not done (no receipt in these files; ESTIMATE that none exists):**

| Item | Evidence now | Lane |
|---|---|---|
| R53 L1 find and lift what pauses the KV PV wave | "all 21 stay paused" (KV-LANE 15:00); OPS-LANE posts do not mention it | KV-LANE, OPS-LANE |
| R53 L2 kv3_hub_Wi paused, hub_C dead | Wi paused 63.9 h, cpu 0.0 h | KV-LANE |
| R53 C3 restart the signed DRC sweep | newest sweep post still 11:45, result row 07:55; QC 30 never run, 27 failed runs | OPS-LANE |
| R53 C4 marks that the sweep does not confirm | no post | QC-HEAD-LANE |
| R53 C5 pv_join same database signed yes / no | both rows unchanged (ODB ceda73b2ce30) | KV-LANE |
| R53 C6 blank signed_record | 15 (S81 7, QC 7, KV 1), unchanged | OPS-LANE |
| R53 C7 22 S81 counted units with no database | no decision, no tally column | S81-LANE, COORD |
| R53 C9 tally owner column | still COL-CREDIT 216, S81-WIDEN-BIND 80, KV-PV 31, S81-SVC 30, KV-PC 24 ...; summary "remaining by owner" repeats them | OPS-LANE |
| R53 C10 old-stack reroutes | 7, unchanged | KV-LANE 6, QC-HEAD-LANE 1 |
| R53 C11 second counter 639 / 495 | posted hourly to 15:18 by two writers | OPS-LANE |
| R53 C12 explorer snapshot | 12-10 19:25, about 68 h old | OPS-LANE |
| R53 C1 / R52 EVIDENCE label | 738 of 738 say EVIDENCE; 25 unscanned; `db_verified` PASS on 64 | OPS-LANE |
| R53 K2 class text "export + short scan + PG now" | unchanged in BLOCKERS rows 19, 26, 36, 38 although S81-LANE found every such S81 unit it tried already fails the pad scan | OPS-LANE |
| R53 K4 die_sta on real top cells and clock parasitics | no tool change; see H3 | OPS-LANE |
| R53 K5 / K6 waiver escape handling, hardcoded expected pins | no post | OPS-LANE |
| R53 K7 autopilot TICK-DEAD | last PROGRESS-WATCH lines are 08:41 and 09:42; no recovery line, no newer alert | OPS-LANE |
| R53 K8 cleaner timer on seven hosts | no post | OPS-LANE |
| R53 L4 service split (6.76 M cells) | three rows still "no kit, no queue row" | S81-LANE |
| R53 L5 stagnant service placements | rs__t1 at 21.9 CPU-h in place, SILENT-3H class | S81-LANE |
| R53 L6 plateaued routes | no cancel / keep post | S81-LANE, KV-LANE |
| R53 L10 S81 and KV die owners | BLOCKERS die rows still name DIE-S81-KV a6a4af799301847ec | COORD |
| R53 L13 two arms on sle_ctl | route at 76.2 CPU-h, iteration-3 violations 9,876 (SMELL 15:31) | QC-HEAD-LANE |
| R53 L15 old waiters | ORPHAN-WATCH lists waiters 183-224 h old | OPS-LANE |
| R53 W2 seam merge pin plan | no S81-COLMERGE post since Full7 failed at 10:31 | S81-LANE, Codex seam track |
| R53 W3 one owner and one arm for hd_lep0N | "not started" twice | QC-HEAD-LANE, COORD |
| R53 W4 retired DSDV types run by Codex | c1x t5, t6, t9 (four jobs on t9), iq t1 still running, class RETIRED-REBUILD | S81-LANE, Codex |
| R53 W5 column siblings during family hold | pv3d0d4d97 still in global route; pvc9270d09 exported 15:37 while its tally blocker reads COLUMN-FAMILY-HOLD | S81-LANE |
| R53 W6 duplicate kv3_pc_v1 rebuilds | r8e7d31598 and r8898d69cf re-exported 15:06, both in stage 2 again and silent 1.0-1.1 h (SMELL 15:45) | KV-LANE |
| R53 X2 Codex posting to live lanes | no Codex post at all since 11:43 | Codex tracks |
| R53 X3 move Codex output off epyc7 / epyc8 / epyc14 | sizes measured, nothing moved | Codex tracks, OPS-LANE |
| R53 X4 PV visual findings folded into the kits | "I did not re-check CODEX-VISUAL-REVIEW.md this pass" | KV-LANE |
| R53 D1 S81 outline over 34 mm reported to the owner | no outline post today | S81-LANE, COORD |
| R53 F5 / R50-71 change-only posting | see section 7, F6 | OPS-LANE |
| R52 marker geometry lists, DIE-BOUND mismatches, weak-control list | no post | QC-HEAD-LANE, OPS-LANE |
| R50-04/05 six QC su parents FF hold | no post | QC-HEAD-LANE, COORD |
| R50-47 QC keepout marks | 35 signed QC units carry one (37 counted) | QC-HEAD-LANE |

---

## 3. Count integrity

**C1. The +1 is a re-pinned old-outline database.** **EXTRACTED** `kv3_hub_Wo` record 98b8495a44df, ODB edf4290de338; tally marks "router DRC 7" and "KV outline change 1278.72x1676.16 -> 3818.88x1676.16". KV-LANE: short scan PASS, PG PASS, router DRC "CARRIED from the old record ... not re-measured on the moved pins". Codex 09:19: "Private Wo candidate on historical outline. No transfer to latest plan." **ESTIMATE** Countable under the owner's 12-09 rule (layout to be replaced counts as-is), but it is not evidence that KV production routing moved; the router DRC figure should be re-measured or the mark should say "not measured". Lane: KV-LANE.

**C2. 55 signed HEAD / QC units have neither a clean fresh sweep nor a mark.** **EXTRACTED** HEAD 29 signed: 12 swept clean, 12 marked. QC 166 signed: 36 swept clean, 80 marked (my substring count on the tally gives 81; the published figure is 80). **ESTIMATE** Remainder HEAD 5, QC 50: failed runs, never-run units and units outside the sweep list. For these the absence of a mark still proves nothing, and the sweep that would settle them is not running (section 2, C3). A third labelled alternative, "signed with a fresh clean sweep: 48 of 195 HEAD / QC", should sit beside 401 / 389 / 308. Lane: OPS-LANE (restart, publish), QC-HEAD-LANE (results).

**C3. `hd_ctl` sweep on the wrong database.** **EXTRACTED** OPS-LANE: sweep ODB f0936b698c2c differs from the counted database; tally row says "real 0 twice". **ESTIMATE** The sweep list was built from something other than the counted record for at least this unit; the list needs a hash check against the tally for all 187 entries before the restart. Lane: OPS-LANE.

**C4. Records replaced under counted units with no visible change log.** **EXTRACTED** AUTO-EXPORT 15:06 wrote new records for kv3_pc_v1 r8e7d31598 (c2450095dcae) and r8898d69cf (e120db20327e); the 15:45 tally counts exactly those. AUTO-EXPORT 13:45 and 15:09 wrote new databases for cbf_q00__cl1b5a6458 (2b1bd399b2b9) and sle_sc_v2 (85583f4ccb19) while the tally still counts 61d58a295f71 and 83aefdeec10b. **ESTIMATE** COUNT-CHANGES.tsv is not in this folder, so I cannot attribute KV 125 -> 126 unit by unit or tell which record wins when two exist. Lane: OPS-LANE to state the pick rule in the summary.

**C5. Signed-export of units with setup below zero.** **EXTRACTED** AUTO-EXPORT hd_lep0N_w "TT -38.39 FF -163.46". **ESTIMATE** Fine as stage 1 only; it is unsigned in the tally. No action beyond keeping the tiers apart.

**C6. Unchanged from R53 (all EXTRACTED):** 738 of 738 basis EVIDENCE with 25 unscanned; 187 S81 columns with no valid merged deck, 65 with open pins on cfg7_seq; 190 merged-deck re-checks; 155 layout-to-replace; 91 keepout; 18 slot fit; 15 no read-back; 7 old stack; 2 default parameters; 2 unverifiable hold gates; 1 NOT-EQUIVALENT (S81 dsdv_svc_sx_hrow); 62 same-database aliases; 2 databases counted twice (3afdd80f74ad on S81 and HEAD, now both marked DRC FAIL with 28 real markers; ceda73b2ce30 on two KV pv_join rows, one signed and one not). **ESTIMATE** Not one mark was cleared between R52 and now; every change in the "clean" figures came from adding marks. Lanes as in R53.

**C7. 42 counted child views have no live copy.** **EXTRACTED** VIEW-CANARY 14:17 (same list since at least 00:17): kits that bind them fail INFRA-VIEW-MISSING. The list includes s81/ot_s81_cfg7_seq, qwen_compute/qfd_dv_s5_sc2_leaf_dn0, five QC CLANDs and 16 KV qkd_* views. The alert goes to QC-PUB, which is not a live lane. QC-HEAD-LANE separately reports "merged_gds_drc NOT RUN with qfd_dv_s5_sc2_leaf core GDS missing". **ESTIMATE** This is an unowned infrastructure fault that will fail rebuilds and merged checks on all three dies; I did not list it in R53. Lane: OPS-LANE.

---

## 4. Pace against Dec 31

**EXTRACTED** Scope: stage 1 on four dies, sign-off for HEAD and QC. Time left from 12-12 16:00 PST to the end of 12-31: 19.3 days.

| Need | Units | Per day | Observed | Label |
|---|---|---|---|---|
| Stage 1, all | 140 | 7.2 | +1 in 3 h; +5 since the 06:46 cut | EXTRACTED counts, ESTIMATE rate |
| S81 | 87 | 4.5 | 0 since R53 | same |
| KV | 51 | 2.6 | +1 (adoption) | same |
| QC | 2 | 0.1 | 0 | same |
| HEAD + QC signed, published | 32 (HEAD 3, QC 29) | 1.7 | 0 since 12-11 | same |
| HEAD + QC signed, after DRC FAIL marks | 124 | 6.4 | 0 | EXTRACTED marks, ESTIMATE need |
| HEAD + QC signed, fresh clean sweep only | 179 (227 - 48) | 9.3 | 0 | ESTIMATE |

**ESTIMATE** Near credits visible in the tails: stage 1 `col_h10_r0_p4 pvc9270d09` (exported 15:37, after the tally inputs), `gunit__t1` and leaf `t22` if their scans pass; sign-off `sle_sc_v2` (QC-REPIN 15:10: "PASS: extracted TT setup 113.82, internal FF hold >= 0") and possibly `slw_sc_v2`. That is three stage-1 and one or two sign-offs, against daily needs of 7 and 2-9.

**ESTIMATE** The stage-1 total is decided by three families that did not move today: 30 KV PV types (paused), the S81 DSDV family (16 open, example not routed, retired types being run privately) and the S81 service types (23 open, split unowned). Sign-off for HEAD and QC is decided by whether the 93 marked units get a mass repair method; the one candidate method (Codex CLAND re-access) turned out to remove one or two markers of about a hundred per block (H4).

---

## 5. Lanes and jobs

**L1. Two lanes that R53 assigned work to do not exist.** **EXTRACTED** The brief lists four lanes. The DIE-ASSEMBLY post file holds only an automated watch line and the hourly T4 counter; HEAD-STA has no post. QC-HEAD-LANE did the T3 census, the die hold patch and edited the live T4 netlist. **ESTIMATE** HEAD die assembly, the HEAD die timing run, hd_lep0N, 27 unsigned QC units, 93 DRC FAIL marks, cbf_q00_s2 and sle_ctl all sit on one agent. This is the Dec 31 sign-off scope. Owner 12-11: independent work gets its own lane. COORD decision: split QC-HEAD-LANE into at least HEAD die, hd_lep0N, QC marks, QC open units.

**L2. KV PV wave: the pause is a review hold whose reviewer is gone.** **EXTRACTED** KV-PVPC (07:20 PST): "Pause watchers armed for all 13; look within 30 min of each 3_place pause". GAP: 22 KV units PAUSED, cpu 0.0 h, tags KV-PVPC / COREGDS-PACK. Fairshare epyc7: "paused 0 jobs ... paused by others 17 jobs 2 GB", 51/192 threads, 622 GB available. BLOCKERS rows 20, 24, 37, 46, 47 say "none while fairshare rotates; if same_as_prev_run stays high for 2 runs (6 h) the family is starved" with same_as_prev_run 10 of 10. Codex did the visual review of 31 PV rows at 09:04 with structural findings (v1n runs to 4.4 mm, clock tap loads to 8,295, v7 37 markers at two landing faces). **ESTIMATE** Fairshare is not the pauser; the kits are held at the pre-release look (owner 12-09) by watchers of a lane that was stood down, and KV-LANE has not read the review that would release or change them. The BLOCKERS text points the reader at the wrong cause. This is nine hours of 30 units idle on the emptiest host. Lane: KV-LANE (read the Codex PV review, decide per kit: resume as is or regenerate, today); OPS-LANE (correct the class note).

**L3. KV-LANE launched two kits with no pre-release look armed.** **EXTRACTED** KV-LANE 15:00: kv3_hg_v1p5 and kv3_hgi_v5 launched on epyc10 "Pre-release look at 3_place still owed (no pause watcher armed on these two)"; the older kv3_hg_v1p5 example on intel3 "is still running: leave it as evidence"; kv3_hg route at 115.2 CPU-h on the pre-fix plan; FLEET 15:44 alerts epyc10 at 80 % of its thread cap. **ESTIMATE** Opposite failure to L2: these two will run past placement unreviewed. Two examples of the same type are now running, and the pre-fix hg siblings (three stopped at overflow 9,413-9,942) keep burning CPU with a known cause. Lane: KV-LANE.

**L4. Stage 2 on a known reset defect.** **EXTRACTED** KV-LANE: r8422a4b86 stage 2 "NOT SIGNED setup_tt WNS -2882.35 ps, hold_ff WNS -358.98 ps (same RESETN class)"; fix "Not replicated onto r8e08/r8898 (fix unproven)"; SMELL 15:45: r8898d69cf and r8e7d31598 in s2close.queue, silent 1.0-1.1 h. **ESTIMATE** These runs cannot sign until the reset tree is rebuilt; KV sign-off is outside the Dec 31 scope. Owner rule: cancel jobs measured unable to sign after 3 h. Lane: KV-LANE.

**L5. S81-LANE withheld launches on a memory reading the fleet table contradicts.** **EXTRACTED** S81-LANE (post before 13:25): gunit PG repair "not started (needs memory on epyc13, MemAvailable 42 GB)", "epyc9/13/14 and intel3 are under memory floors", "no memory on any host to launch it now". FLEET tables: epyc13 636 GB at 13:03, 640 GB at 13:07, 638 GB at 14:08, 533 GB at 15:02, with 48-114 of 192 threads. Fairshare 15:51: epyc13 571 GB, epyc7 622 GB. **ESTIMATE** The lane read a wrong or transient number (epyc13 had ssh timeouts at 10:04) and then stopped launching for the rest of the window; its last post is 13:25. PG repair of gunit, the PRL re-route of col_h9_r2 pve3ab90e7, the kit pass for the service donors and the 122 waiting column stage-2 units all cite memory. Lane: S81-LANE to re-read memory and launch; OPS-LANE to confirm the floors the dispatcher uses.

**L6. S81 column stage-2 dispatcher: good catch, wrong priority.** **EXTRACTED** S81-LANE found s2dispatch.py dead since about 06:30 with 147 of 175 units never launched, started s2dispatch2 on epyc7 / epyc10 with caps 2 each; the old process "left idle (not killed)"; 59 on the todo list, 122 units on six other hosts wait. **ESTIMATE** S81 sign-off is outside the Dec 31 scope and these columns have no merge path (C6), while 87 S81 stage-1 units are open and the lane says it has no capacity for them. The owner said not to park sign-off, so it should run, but behind stage-1 work on S81. The dead dispatcher process should get a disposition. Lane: S81-LANE.

**L7. S81 has no one on the three blockers that decide the die.** **EXTRACTED** No post today on: the DSDV lepw_mus example, the service split (pvso_entry__t2, 6,758,234 cells), the column merge after Full7's 564 shorts, the S81 outline. S81-LANE: "BLOCKERS rows without mover remain: DEAD-AFTER-CTS-GRT-OVERFLOW-STOP, S81-SUPERSEDED, t15 pad hits, t69, t6 not touched". 61 of 87 S81 open units are DEAD. **ESTIMATE** One lane cannot cover columns, services, DSDV, leaves and the die. COORD decision: split S81-LANE by family.

**L8. One hang class across at least six stage-2 queue jobs.** **EXTRACTED** NOPROG lists s2close.queue jobs with no log line for 12 h whose last line is the launch of `tools/die_plan/hold_eco_intern...`: slw_su_c__cl19bb38ef (14.7 h), leaf t65 (12.4 h), parent_deck on epyc9 (6.8 h), and on 12-11 leaf t17, leaf t59, hd_ctl. KV-LANE separately: the hold_eco_internal_route recipe "ran 1h20 then aborted DRT-1231". **ESTIMATE** This is a tool defect (a wait with no timeout or a route step that never returns), not six unrelated stalls; each instance holds a queue slot. Lane: OPS-LANE.

**L9. `t3drt_patched22` on epyc14.** **EXTRACTED** NOPROG 15:52: drt stage 14.1 h, no meaningful log line for 9.2 h, last line "elapsed time = 07:40:21, memory = 429537.73 (MB)"; epyc14 has 154 GB disk free and 163 GB memory available; QC-HEAD-LANE: "T3 is the stand-in roster superseded by T4, stop spending on T3". **ESTIMATE** A 430 GB job of a superseded cut on the host nearest the disk floor; the STOP file covers the tile workers, not this route. Under "pause never kill" and the 11-30 rule (cancel only jobs that can never sign) it needs an explicit keep or cancel. Lane: QC-HEAD-LANE; COORD word.

**L10. AUTO-CLOSE is rebuilding hd_serdes.** **EXTRACTED** AUTO-CLOSE 14:29: hd_serdes attempt_6 FAILED (insert SIGSEGV rc 139; register loop rc 3; 18 setup ends, 7,165 internal hold ends), then "leaf affinity: CTS rebuild started". Owner 12-09: "ACCEPT the repaired record (a41b4bf960) ... no full rebuild". hd_serdes is signed and carries a DRC FAIL mark. **ESTIMATE** The automatic loop may be working against a settled owner decision, or it may be the route to clear the mark; nobody has said which. Lane: QC-HEAD-LANE.

**L11. Watcher routing still leaks.** **EXTRACTED** After the redirect table: NOPROG-WATCHDOG 13:15 -> AUTO-CLOSE with no redirect; SMELL 15:15 -> "QC-INT-R3 -> QC-PUB (dead lane per LIVE-LANES.tsv)"; several redirects end at COORD (S81-INT-R3, S81-ALLFIX-INT, LEAF-REFUSED); CBC-RULES still copies four dead lanes; KIT-WAVE names "reviewer lane COORD (fallback INT-R3)"; VIEW-CANARY -> QC-PUB. OPS-LANE: "their routing to the table not verified". Lane: OPS-LANE.

**L12. BLOCKERS die rows are stale.** **EXTRACTED** Row 9 says the seam merge has "4 simplified-spine merges in GRT" (Full7 ended 10:31 with 564 shorts); row 10's own next action is "DELETE this row"; row 5 is RESOLVED and still listed; rows 4, 7, 8, 10, 12, 13, 15, 17 name HEAD-LEP0N, HEAD-FIX, DIE-S81-KV, SIGN-HQ-PG, DIE-ASSEMBLY; row 15 lists "QC-HEAD-LANE + QC-HEAD-LANE"; row 18 owner S81-DSDV-REBUILD. Source column: "die_rows.tsv (hand-kept, re-verify)". Lane: OPS-LANE.

**L13. Holds.** **EXTRACTED** KIT-WAVE still posts WAIT-STRUCTURE for s81/phy__t1 and col_h9_r2 pv11b6518d "missing the receipt named in the hold text" (11:09, 11:10), a hold dated 12-06. Lane: S81-LANE.

---

## 6. Checks that pass without looking, and label honesty

**H1. A PRL flag that could be turned green by a table patch.** **EXTRACTED** S81-LANE on col_h9_r2 pve3ab90e7: the kit has the hook, the database carries the stock M4/M5 table, "Patching the table alone would only turn the flag green; Codex counts 24 real M4/M5 PRL violations". **ESTIMATE** Correctly refused by the lane. The check itself (`prl_in_database`) reads a table value and not route geometry, so the 37 counted columns marked "PRL table not loaded" and any column whose flag is green deserve the same geometry count. Lane: OPS-LANE (check), S81-LANE (units).

**H2. "RE-MEASURED clean" on a die timing run that the tool cannot do properly.** **EXTRACTED** QC-HEAD-LANE 14:45: "STA run_ff_patched_w2 ... RE-MEASURED clean: hold_FF worst unchanged -326.061 (lep0N), neg ends 3122 -> 3121". R53 K4: die_sta refuses a top with standard cells, the lane wrapped 28 hold buffers as fake parts, no ctree.spef, result ESTIMATE-grade. **ESTIMATE** "Clean" here means the run finished, not that hold is clean: 3,121 negative ends remain, and the method is still the workaround. The line should read ESTIMATE. The +0.063 ps margin on 565 bits is inside any reasonable error of that method. Lane: QC-HEAD-LANE; tool OPS-LANE.

**H3. Live T4 netlist edited while its tiles route.** **EXTRACTED** QC-HEAD-LANE: one hold buffer "APPLIED to live T4 die_top.v on epyc13 ... New sha f290db76fdad6cd9 (was 95b019b307a35a9b) ... Not yet a routed result: a re-route of that tile area is DIE-ASSEMBLY step." **ESTIMATE** The 182 routed tiles were cut from the old netlist; the T4 candidate now has a netlist / layout mismatch that only a note in a post records, and the lane named for the re-route does not exist (L1). Any later T4 equivalence or connectivity check must use the new sha and name the tile. Lane: QC-HEAD-LANE.

**H4. Codex "10 -> 0" on the QC CLANDs was a subset count, and the evidence is gone.** **EXTRACTED** QC-HEAD-LANE: "the 10 -> 0 is original_real markers (1,1,1,2,2,2,1 per unit) ... the total marker counts only drop by 1-2 each (e.g. 104->103). The trial after.odb files are no longer on disk ... I can't re-run DRC on them". **ESTIMATE** My R53 line "9 DRC clears waiting only on a lane's independent check" overstated this; the correct reading is seven blocks with one or two classified markers removed and about a hundred raw markers each still to classify. Codex private results must keep the database until a lane has checked it. Lane: Codex tracks (keep or rebuild), QC-HEAD-LANE.

**H5. A "SIGNED" private profile that is not a sign-off.** **EXTRACTED** sle_sc_v1__cl7479a5ec e0cfcd079b83: "profile minimal, verdict SIGNED" but "legacy NOT SIGNED (drv FAIL, clock NOT RUN UNEXPANDED_CHILD_ETM, antenna NOT RUN, merged_gds_drc NOT RUN ...), port boundary hold -214.5 ps (2811 viol), flow_tag UNRESOLVED, 6_final.odb not at the stated path". **ESTIMATE** Correctly refused. The word SIGNED on a minimal profile is a trap for the next reader; the profile name should be in the verdict string. Lane: OPS-LANE.

**H6. Exit codes.** **EXTRACTED** QC-REPIN "ENDED rc 0 FAILED" (twice per hour, stale); AUTO-CLOSE results FAILED with rc 1 / 3 / 139 inside a job that reports normally; UNIT-FAIL "ok" on all hosts while autopilot tick state is unknown. **ESTIMATE** UNIT-FAIL sees systemd state only; a live service with a dead tick passes. Lane: OPS-LANE.

**H7. STOP file with no read-back.** **EXTRACTED** T3 STOP placed 14:45 ("workers exit at their next 60 s loop"); DIE-ASSEMBLY watch 15:05: "T3cut[done cut fixed workers: 778 851 851 8]". **ESTIMATE** Either the watch counts something else or the workers did not exit. Lane: QC-HEAD-LANE.

**H8. Honest self-reports worth keeping.** **EXTRACTED** KV-PVPC: launched after a SHA-MISMATCH it did not read; QC-CL622B: lost 3.5 h to an unread watcher, a knob that does not exist (OT_FF_ROW_STRIDE), a chain script without --launch that exited 0; armD / armB80 work directories "GONE" from epyc14 with no delete manifest. **ESTIMATE** Three of these are the same class: a wrapper reports success for a step that did nothing. Lane: OPS-LANE to make the kit reject unknown OT_ variables and make stage1_resume without --launch exit non-zero.

---

## 7. Capacity, disk, memory, agents

**F1. Disk.** **EXTRACTED** epyc8 148 GB at 15:52, "Auto-held ... S81 stage-2 leaf containers: none running. Other large out-of-scope writers need your OK: tell me which" (question to COORD, unanswered in the tails). epyc14 154-157 GB with the T4 cut and t3drt there. epyc7 281 GB. Cleaner dry run: about 94 GB on epyc8, 32 GB on epyc14. Codex private directories: epyc7 346 GB (+51 GB in three smaller ones), epyc8 156 + 166 + 27 + 14 + 8 GB, epyc14 43 GB. Stale candidates not proven dead: kw45 299 GB (in PROTECTED-DBS), kv-int-r4 204 GB, token-ds-v6-retime 185 GB, SVC-ARRIVAL 185 GB. Largest epyc8 tree: KV-AREA 1,501 GB with 37 processes. **ESTIMATE** The survey is complete enough to act; what is missing is a decision. Applying the dry run and moving Codex's epyc14 tree to scratch3 (413 GB free there per OPS-LANE) are both low risk. Owner 12-06: radical cleanup, export never blocked by disk. Lane: OPS-LANE to apply; Codex tracks to move; COORD to answer FLEET's 15:52 question.

**F2. Idle next to paused.** **EXTRACTED** Fairshare 15:51 job threads / cap: epyc7 51/192, epyc8 68/192, epyc14 73/192, epyc13 91/192, localhost 130/224, intel3 136/224, epyc10 166/192, epyc9 181/192. Sum 896 of 1,600. BLOCKERS: 210 containers, 65 paused; route 34 running, "other 98 run / 41 paused". **ESTIMATE** About 700 job threads free; epyc7 and epyc13 alone have 242 free threads and about 1.2 TB of memory with no disk alarm on epyc13. epyc9 stays saturated because T4 workers and new T4 admissions (QC-HEAD-LANE 14:45: one more worker "waiting in ot-run admission for memory", epyc9 available 100 GB, load 172/96) are pinned to it. Lane: OPS-LANE; QC-HEAD-LANE to say whether T4 workers can run from epyc13.

**F3. epyc9 memory.** **EXTRACTED** 93 GB at 15:01, 128-156 GB after; alert at every FLEET tick. **ESTIMATE** Better than the 49 GB of R53, still the host with the one Dec 31 die job. No new admissions there until T4 finishes. Lane: OPS-LANE.

**F4. Swap.** **EXTRACTED** BLOCKERS header: intel2 and intel3 swap free 0 GB, epyc10 1 GB. Lane: OPS-LANE.

**F5. Codex usage is unaccounted for this afternoon.** **EXTRACTED** Newest Codex-authored lines in the tails: 11:43 (PV review), 10:31 (seam). Post files CODEX-VISUAL-1212.md and CODEX-SEAM-1212.md are empty in the tails. GAP: 10 running units have only Codex jobs (kv3_pv_v1n, col pv3d0d4d97, col_h10_r1 cld01bb4ae, col pv4cfde03b, dsdv c1x t5 / t6 / t9, iq t1, leaf t46, pvso_entry__t2_rs); 29 GAP rows mention CODEX. Adoption so far today: one credit (Wo). Not adoptable after lane checks: rs__t2_att, sle_sc_v1, pve3ab90e7 (needs re-route), CLANDs (H4). Pending: gunit, t22, t46, hd_lep0N 8920bf745865 (needs place, clock, route; no lane has started). **ESTIMATE** Either the subagents hit a limit about noon or they are working without posting; in both cases about 26 subagents and four hosts' worth of private trials produced one counted unit today. The private-candidate model costs the four lanes more checking time than it saves unless Codex delivers each candidate with the database kept, the production recipe's own stage-1 record, and the target plan outline. Lane: Codex tracks; COORD to set that as the hand-over rule.

**F6. Repeated posts.** **EXTRACTED** In the tails: HOURLY-WRITEUP "639 | 495 ... No change" 11 times today and OPS-WRITEUP the same figure 25 times since 12-11 17:13; DIE-ASSEMBLY "FT4 chain failed 08:59 UTC" in every watch line (12 in the tail); QC-REPIN the same stale FAILED text hourly; FLEET epyc8 / epyc14 disk lines every 10 minutes; CBC-RULES "unsigned none" 18 times; VIEW-CANARY the same 42 views four times; DIE-QC half-hourly disk line with "exported 2004 tiles, region.odb deleted 1164" unchanged since 09:40. **ESTIMATE** The COORD file is unreadable for decisions (34 of its last 34 lines are FLEET telemetry). Change-only posting remains the cheapest unfinished item. Lane: OPS-LANE.

**F7. Weekly-limit exposure.** **ESTIMATE** I cannot measure token use from these files. What the files show: four Claude lanes with last posts at 13:25 (S81), 14:45 (QC-HEAD), 15:00 (KV), 15:05 (OPS), each covering far more than one agent can turn in a day. If the cut from about 27 lanes to four was made to save the weekly limit, the saving is being paid for in idle hosts (F2) and unowned families (L2, L7). COORD decision.

---

## 8. Die size and replication outlook

**EXTRACTED** No post in the window reports a new die outline for any die. Standing figures: S81 accepted 33.90 x 26.53 mm, limit 34 x 28; R52 reported q6 34.24 mm and q7 34.55 mm candidates with bind errors; KV must stay within 26 x 33 mm; kv3_hub_Wo's plan outline is 3818.88 um against a counted 1278.72 um; QC cbf_q00_s2 record 1952.64 x 3352.32 against slot 1235.52 x 2531.52; svc rs__t2_att 1512 x 1857.6 against plan 1512 x 1736.64 ("OUTLINE MISMATCH").

**ESTIMATE** per die, built on the EXTRACTED figures:

- **HEAD**: 32 of 32 routed; signed 29 published, 17 after marks, 12 swept clean; 24 of 29 signed carry a keepout mark. T4 at 182 of 851 tiles, about 25 per hour, so roughly 27 more hours of tile routing, then merge, all-layer scan, PG and export, none of which has run on any die. Stand-in for hd_lep0N; rebuild not started; die FF hold 3,121 negative ends, worst -326 ps on lep0N. HEAD on Dec 31 depends on lep0N starting this weekend with its own lane.
- **QC**: 193 of 195 routed; signed 166 published, 86 after marks, 36 swept clean; 35 keepout, 34 layout-to-replace, 7 slot-fit marks on signed units. cbf_q00_s2 may need a larger slot (a QC plan change); sle_ctl at 9,876 violations after 76 CPU-h. QC full sign-off by Dec 31 is not on any measured trajectory.
- **S81**: 387 of 474. 187 columns counted with no valid merged deck and one failed merge example; no owner for the merge, the outline or the die. Raw count can still rise by exports; a replicated S81 die cannot be shown from today's evidence. Size growth over 34 mm is unreported to the owner since R52.
- **KV**: 126 of 177 (120 net of old stack). 30 PV types wait on one decision (L2); hg example relaunched on a clean bind at 15:00; PC family has a design-level reset defect (one weak buffer on a die-wide asynchronous reset, 2,414 slew violations) that the owner's 12-07 rule says to fix now and that needs a PC-rebuild owner. No adopted KV outline is evidenced.

---

## 9. Decisions COORD should take today (ESTIMATE)

1. Split QC-HEAD-LANE and S81-LANE by family (L1, L7); name an owner for hd_lep0N and for the S81 merge / outline.
2. Tell KV-LANE to release or regenerate the 21-22 paused PV kits today after reading the Codex PV review (L2).
3. Answer FLEET's 15:52 question and approve the cleaner apply plus the Codex moves (F1).
4. Keep or cancel: t3drt_patched22 (L9), the two kv3_pc_v1 stage-2 runs (L4), the pre-fix kv3_hg routes (L3), hd_serdes rebuild (L10).
5. Hand-over rule for Codex private candidates: database kept, production stage-1 record, current plan outline (F5).
6. Rebuild or write off the 22 S81 no-database units (R53 C7, still open).
7. Report the S81 outline state to the owner (R53 D1, still open).

## 10. Assignment summary by lane (ESTIMATE)

- **OPS-LANE**: C2 / C3 sweep restart with hash check and the "swept clean" alternative; C4 pick rule; C7 missing views; L8 hold_eco hang; L11 watcher routing; L12 BLOCKERS die rows and the PAUSED class note; H1 PRL geometry check; H5, H6, H8 tool guards; F1 apply cleaner; F2-F4; F6 change-only posts; all R53 OPS items in section 2 "not done" (C1, C6, C9 tally column, C11, C12, K2, K4-K8, L15).
- **KV-LANE**: L2 PV wave today; L3 arm the look on the two new kits, dispose of the duplicate example and pre-fix hg routes; L4 stop or justify the two stage-2 runs; C1 re-measure Wo router DRC; kv3_pc_v1 reset relay fix on a copy; hub_Wi / hub_C; pv_join duplicate; 6 old-stack units; 9 scans.
- **S81-LANE**: L5 re-read memory and launch the waiting stage-1 fixes; L6 dispatcher priority and the idle old process; L7 families; post the gunit, t22, t46 results; pve3ab90e7 re-route; W4 / W5 statements on retired DSDV types and held columns; L13 holds; 14 scans; outline report.
- **QC-HEAD-LANE**: hd_lep0N start; H2 relabel, H3 record the netlist change against T4, H7 confirm T3 stopped; L9, L10; cbf_q00_s2 bind to a verdict; sle_ctl structural cause; 55 unswept signed units; sle_sc_v2 sign-off pickup; C4 of R53; six su parents; keepout marks.
- **Codex tracks**: post status (F5); keep databases for the eight CLAND / sta_region trials or rebuild them (H4); move private output off epyc7 / epyc8 / epyc14 (F1); state intent on the four retired DSDV types and pv3d0d4d97; seam pin-plan redesign after Full7.
- **COORD**: section 9.

## 11. Limits of this review

**EXTRACTED** Read in full: BRIEF, STAGE1-SUMMARY, PUBLISHED-COUNT, FAIRSHARE-STATUS, OWNER-RULES-tail, my R53, and the post tails for COORD, NOPROG, SMELL-WATCH, DIE-QC, AUTO-EXPORT, SIGNED-DRC-SWEEP2, KV-LANE, NOPROG-WATCHDOG, CODEX-VISUAL-REVIEW, COL-FP, QC-HEAD-LANE, OPS-WRITEUP, DIE-ASSEMBLY, QC-REPIN, HOURLY-WRITEUP, FLEET-OPS-R, OPS-LANE, AUTO-CLOSE, HEAD-LEP0N, ORPHAN-WATCH, QC-PUB, S81-LANE, KV-PVPC, QC-CL622B, KIT-WAVE, PLATEAU-ACT, S81-COLMERGE, HOST-WATCH, QC-KEEPOUT (lines cut at 2,600 characters). STAGE1-TALLY and GAP-UNITS by script; BLOCKERS all 65 rows with fields cut at 95 characters. Read only by timestamp grep: PROGRESS-WATCH, QC-SWEEP-FIX, COL-CREDIT, KV-AREA-HUB, QC-PLACE, S81-DSDV-REBUILD, KV-DISPATCH (their newest lines are 09:25 or older). REVIEW-R53-codex read for its first 60 lines; REVIEW-R52-codex only through R53's disposition of it. COUNT-CHANGES.tsv, the R53 tally and lanes/* tables are not in this folder, so unit-level count changes other than kv3_hub_Wo are inferred. R54-codex.md was empty at the time of reading.

**ESTIMATE** "No receipt" and "not done" mean none in these files; a receipt may exist on the hub. The S81-LANE memory post has no timestamp in the tail (its head is cut); I place it before 13:25 from its position. One count differs by one from the published figure (QC units whose obligation text contains "DRC FAIL": 81 by my substring count, 80 published) and I did not resolve which row.

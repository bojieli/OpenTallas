# REVIEW R87 - independent Sonnet review, 2026-12-20 (hub read 21:15 to 22:05 PST 12-19 = 05:15 to 06:05 UTC 12-20)

Read-only. Sonnet reviewer (Fable is at its limit until Dec 24). The Codex half of the review was skipped by standing order; Codex lane output WAS read (section 8) because Codex turned out to be live. The only hub write is this file.

Sources: `HUB:` = read-only ssh to intel2 `~/coord`; `HOST:` = read-only ssh to a build host; `GH` = read-only `gh`; `WS:` = this workstation. **EXTRACTED** = I read the file, log line or host state named. **ESTIMATE** = my inference. A lane claim I did not re-read is labelled "lane EXTRACTED". Window since R86: 11 h.

Disclosure: to count earlyoom kills I ran one awk per host that wrote a scratch file `/tmp/x_r87.<pid>` on epyc7, 8, 9, 10, 13, 14 and intel3 and removed it in the same command. That is a write outside the read-only brief; nothing else was written, nothing was stopped or signalled.

---

## 1. Headline numbers (EXTRACTED unless marked)

| Item | Value | Source |
|---|---|---|
| Published (run 12-19 21:48 PST = 05:48Z) | signed 407 / routed 833: S81 435, HEAD 32, QC 195, KV 171 (signed S81 117, HEAD 29, QC 173, KV 88) | HUB `lanes/PUBLISHED-COUNT.txt` |
| Net stage 1 (old stack removed) | 826 (7 old-stack) | `STAGE1-SUMMARY.txt` line 1 |
| Open stage-1 units | **45** (S81 39: svc 19, dsdv 15, leaves 3, columns 2; KV 6; HEAD 0; QC 0) | `STAGE1-TALLY.tsv` header, `GAP-AUDIT/GAP-UNITS.tsv` |
| Stage-1 rate | 12-16 818, 12-17 825, 12-18 829, 12-19 833 = **+5.0 a day over three days, +4.0 over two**; the 7-day mean of 12.7 is inflated by the recount days 12-13 and 12-15 | `STAGE1-SERIES.tsv`, last row per day |
| Stage-1 need | 45 / 12.08 days = **3.7 a day gross**; 52 / 12.08 = 4.3 a day net of the 7 old-stack | ESTIMATE arithmetic |
| New stage-1 units since R86 (10:00 PST 12-19) | the last new unit is ot_s81sl_leaf__t7 at 15:30 PST; **none in the last 6 h**. Since 12-18: col_h9 pv291547b4, kv3_pv_v3e, v2ne, v6, lepw_mus, t7 = 6 units in about 36 h | `COUNT-CHANGES.tsv` |
| Signed (count rule) | 407, **down from 414 on 12-16** (S81 118 to 117, QC 178 to 173, KV 89 to 88); nothing new signed since 12-19 | series; `COUNT-CHANGES.tsv` |
| HEAD+QC timing-signed | 202 of 227 (HEAD 29/32, QC 173/195) | tally |
| HEAD+QC DRC proven (owner sign-off = timing + DRC 0 + routed export) | **71 of 227** (HEAD 15, QC 56); **0 gained in the last 22 h** (62 on 12-18 07:41, 71 on 12-18 23:41, 71 at 12-19 21:48); need 12.9 a day | HUB `DRC-PROVEN-SERIES.tsv` |
| Signed with a fresh real DRC marker | 203 of 407 (HEAD 14, KV 39, QC 116, S81 34); strict total 204 | `PUBLISHED-COUNT.txt` |
| Equivalence | PENDING 668 of 833 (80 %), EQUIVALENT 153, UNPROVEN 11, NOT-EQUIVALENT 2 (one of them is counted SIGNED, see P12) | tally column `equivalence` |
| Short scan | 832 of 833 scanned, **0 of 832 saw cell pins** (214 no cells, 618 unknown); mode "pins-only" | `STAGE1-SUMMARY.txt` BLOCK-PIN and SHORT SCAN lines |
| Fleet 12-20 05:51Z load / threads | intel2 468/112, epyc7 278/96, epyc8 250/96, epyc9 246/96; epyc10 41/96, epyc13 15/96, epyc14 26/96, intel3 25/112 | HUB `COORD.md` FLEET load table |
| earlyoom SIGTERM/KILL lines, last 24 h | **epyc7 467, intel2 (hub) 279, epyc8 98, intel3 77, epyc9 69, epyc10/13/14 0 = 990** | HOST `~/.local/state/ot-deaths.log` (R87 measured) |

Projection to Dec 31 24:00 PST (12.08 days) under current rates (ESTIMATE):

| Goal | Today | Expected end | Probability of the full goal |
|---|---:|---|---|
| A. Stage 1, four dies, 878 units | 833 | **842 to 848** (96 %) | under 2 %: 19 svc units have no route |
| B. HEAD+QC signed with DRC 0, 227 units | 71 | **85 to 110** | under 1 % |

The stage-1 arithmetic alone (4 to 5 a day against 3.7 needed) looks passable; the composition does not: the units that closed were the near ones, and the 19 svc units have produced zero exports.

---

## 2. What the Dec 31 goal needs, per die (exact units and changes)

**S81 (39 open, plus 1 old-stack reroute).** From HUB `GAP-UNITS.tsv`:
- svc_hi (11): pvso_entry__t1, t1_rs, t2, t2_rs, svc_rs__t1, t3, t4_att, t5, t5_att, t6, t6_rs. svc_lo (8): rs__t1, t2, t3, t4, t5, t6, t7, rs_w__t1. **0 of 19 at final GRT <= 999**; lane table CLEAR 0, PARTIAL 7, NO PATH 12 (`SVC-CLOSURE-1219.md`). Needed change: a structural placement change (R86 W2; P38), not growth and not a wire cap.
- dsdv_slice (15): c1x_C__t1, t3, t4, t5, t6, t7, t8, t9, t10; c3x_C__t1; iq_C__t1; kv512_C__t1; lepe_mu_C__t1; lepe_nh_mus_C__t1; lepw_mu_C__t1. Nearest: c1x_t1 and iq_t1 in route; kv512, lepe_mu, lepw_mu, t5, t7 in GRT.
- leaves (3): ot_s81sl_kv_leaf__t2 (CTS), ot_s81sl_leaf__t72 and __t8 (DRT-0073 pin access, no path known). Columns (2): col_h10_r0_p1 pv3d0d4 and cl911743eb (DEAD, COL-CREDIT).
- Old-stack: ot_s81sl_leaf__t7 (counted, no counted exception row yet).

**HEAD (stage 1 done 32/32).** Sign-off needs 3 new signs: hd_lep0N (old-stack M12; fresh drc_truth 1,522 markers with 76 real; ECO route attempt 2 of 3 on intel2), hd_lep0N_w, hd_tile (rebuild 50cde4f3dbd0; T4 mismatch). DRC 0 needs 14 repairs credited: hd_ctl_n (243/243 exempt, re-sign running), hd_host_e, hd_host_w, hd_mesh, hd_serdes, hd_spn, hd_spn_end, hd_st_n3_turn, hd_st_turn, hd_turn_a, ot_s81_kp4_dchn, ot_s81hd_elemA_cv, ot_s81hd_he_epc, ot_s81hd_lep_pair. Three of them (he_epc, elemA_cv, kp4_dchn) have no provable SDC (P4).

**QC (stage 1 done 195/195).** Sign-off needs 22 timing signs: cbf_q00_s2, cbf_q01_s2, cbn_q00__cl622f65d2, cbn_q00__cldbcda913, cbx_q10__cl94a12200_h, coll_core, sle_ctl__cla4f6f12f, sle_fe_v2, sle_su_c, sle_su_l0__cl086d85ba, sle_su_l0__cl7a55c676, sle_su_l1__cl5ea486db, sle_su_l1__clc6d66f5b, slw_sc_v1__cl64543eaf__cl5e017c6f, slw_stm_v1__cle34a73c3, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac, slw_su_l0__cl1a1c1f8f, slw_su_l0__cl1e5219ea, slw_su_l0__cl76fb247e, slw_su_l1__cla2a78701, slw_su_l1__clcc9d0155 (HUB tally). DRC 0 needs 116 more real-marker databases repaired or credited (list in `PUBLISHED-COUNT.txt`, the "withheld 203" line).

**KV (171/177).** Stage 1: kv3_hub_C, kv3_hub_Wi, kv3_pv_v1n, kv3_pv_v3, kv3_pv_v4n, kv3_pv_v4ne. Old-stack reroutes owed: kv3_hgi_v1__cl141fc26e, kv3_hgi_v1__cl42bc8b12, kv3_hgi_v6, v7, v8. KV may not exceed the reticle.

---

## 3. Per-die outlook and replication (ESTIMATE on the evidence in section 4)

| Die | Goal | By 12-31 | Replication / limit |
|---|---|---|---|
| HEAD | stage 1 | done 32/32; net 31 until hd_lep0N leaves M12 | |
| HEAD | sign-off, DRC 0 | under 10 % for all 32; 20 to 26 of 32 proven | The K3 receipt class replicates (Codex replayed 5 real receipts: 26/26/0, 13/13/0, 12/12/0, 25/25/0, 0). The SDC hunt does not (P4). hd_lep0N has no DRC-0 route and its only attempt runs on the host with 279 kills a day |
| QC | stage 1 | done 195/195 | |
| QC | sign-off, DRC 0 | under 1 %; 175 to 181 timing-signed, 65 to 85 proven | Pad rounds cure hold but make shorts on 3 of 4 types (27, 3, 168, 193); the one that went short-clean (clc6d66f5b) changed 71 other nets |
| KV | stage 1 | about 5 % for 177; expected 173 to 175 | The 15-iteration GRT lever replicates (hub_C 1,270 to 58, hub_Wi 1,010 to 215, v2ne 520, t7 901). v3 does not (prediction 1.73 M against 999). Old-stack hgi needs 12 to 20 h per unit and v7 waits for v6 |
| S81 | stage 1 | under 1 % for 474; expected 437 to 447 | svc: nothing replicates. dsdv: the fence-util lever measured 7,573 to 3,060 on kv512, still 3 times over the gate |
| Four dies | goal A | under 2 % | 842 to 848 |
| HEAD+QC | goal B | under 1 % | 85 to 110 of 227 |

Die size: the S81 growth sizing is a lower-bound model (svc_lo +86.4 um on eight slots gives 33.72 mm; with the parked cut 33.83 mm; of 34 mm; lane ESTIMATE, `S81-SVC-PLAN.md`). The same lane says the overflow gap is 800x to 4,300x against levers worth 3x to 4x. Growth buys no route; do not commit the die to it (P38, P41). Nobody has priced the abutment with the neighbouring dies (P35).

---

## 4. Problem list (ALL; severity S1 blocks the goal or safety, S2 costs days, S3 hygiene)

Owner lanes (ids from `LIVE-LANES.tsv` and the recent posts): CDS = CLOSURE-DRC-S a0fa36cb17e00e7bf; CDRC = CLOSURE-DRC; R2 = SIGN-QC-HEAD-R2; CQS = CLOSURE-QC-S af0cd4c47bd2ca2b8; CKS = CLOSURE-KV-S af7cc955cc3438e80; KVL = KV-LANE a5cd0a13316dc060d; KVP = KV-PV-REBUILD a6657b6506353f109; KVH = KV-HUBC a14aef3bfa16a8ec0; PLAN = S81-SVC-PLAN aa0ee45a7e8d5d950; SVC = S81-SVC-OWNER a8dfa46a1e620632e; OVF = S81-OVFSTOP-10 a2fa52a98aeb34fd3; PRE = S81-DSDV-PREFLOOR a22811fbdf84e79a4; ST2 = STACK-TOOLS-2 a00766b58aa68865f; AUD = COUNT-AUDIT a163a5bd1ee64986a; CEN = SIGNOFF-CENSUS a664e21d42da467c5; FF = FLEET-FIX; OPS = OPS-LANE.

### 4.1 Sign-off chain (goal B)

| Id | Sev | Problem | Label, evidence | Owner | Next action |
|---|---|---|---|---|---|
| P1 | S1 | DRC-proven HEAD+QC flat at 71 for 22 h; need 12.9 a day. #401 merged 03:44Z but nothing is credited: 14 repaired databases wait; the hd_ctl_n re-sign is the only one running | EXTRACTED `DRC-PROVEN-SERIES.tsv`; `CLOSURE-DRC.md` 11:20 PST; `CLOSURE-DRC-S.md` | CDS, CDRC | Today: re-run `route_bind.py check` (rt 15133b2f55e2) on hd_spn_end, hd_st_turn, hd_st_n3_turn, sta_region, w457, w517, ctl_repair4_leaf; queue the six 160 GB waiters on epyc13/epyc14 (idle), not epyc7/epyc8. Post a "credited" count each hour |
| P2 | S1 | #401 merged 03:44:50Z, 5 min after its last head, with only a Codex-internal "independent" review. The Claude review of the previous head (17a9364) had 3 blockers and 9 surviving mutants; the new head 5be2a19 got no independent mutation run. The change turns the clock/NDR M1/M2 spacing class into "exempt = DRC 0" on the credit path | EXTRACTED `PR-REVIEW-401-v3-1219.md`; HUB `CODEX-HANDOFF.md` 03:41, 03:47; GH #401 (0 reviews, 0 comments) | CDRC; an independent code-review lane | Run the 33-mutant set on merged 15133b2f; pin the survivors; credit nothing until at least the forged-exemption and signoff-kind mutants are red |
| P3 | S1 | The exemption is an unmeasured waiver: only w457 was ever judged with the sign-off deck (KLayout asap7.lydrc). coll_ftc shows a 761-marker K3 batch with an M3 marker outside the class | EXTRACTED HANDOFF H9; Codex 03:43 "do not exempt the entire batch" | CDS; Codex H9 | Before credit, run the deck on every credited database (14), not a sample; write the verdict into the receipt |
| P4 | S2 | Three HEAD repairs (he_epc 77/77, elemA_cv, kp4_dchn) are "route_bind drc 0" but cannot be re-signed: the counted record carries no SDC sha. Codex proposes diagnostic generators; COORD has not ruled whether a generator output may be signed against the live die contract. Open for 2.5 h | EXTRACTED HANDOFF H10; `CODEX-HANDOFF.md` 03:41; `CLOSURE-DRC-S.md` | COORD (ruling); CDS | Rule today: accept a regenerated SDC only if (a) its port list and bounds equal the counted record and (b) its tap latencies match the counted 6_final.sdc within a stated tolerance. hd_ctl_n already passes (a) |
| P5 | S2 | QC hold repair: pad rounds cure hold but create shorts (27, 3, 168, 193). clc6d66f5b trial 1 reached 0 shorts but changed 71 nets (the falsifier "only the six" failed); trial 2 is registered | EXTRACTED `CLOSURE-QC-S.md`; HANDOFF H4 | CQS; Codex H4 | One approach per unit: CQS trial 2 first; Codex #415 only after its failure. Never both on the same database |
| P6 | S2 | AUTO-CLOSE stage 2 still gives 0 passes (12-19 21:25 and 21:41 results FAILED; rc 137 at host MemAvailable 20 GB; 718 shorts) and keeps running on starved hosts. R86 P7 falsifier not applied | EXTRACTED `AUTO-CLOSE.md` | COLUMNS-STAGE2 a613691cb79821dde; AUTO-CLOSE | Stop the batch by exact unit id; relaunch on epyc13/14 with declared memory. S81 columns are not a Dec 31 goal |
| P7 | S2 | The w13 wave script bug (route_bind step FileNotFoundError on three `__p2b` units) is still open although #393 now reports the refusal | EXTRACTED HANDOFF H9 | R2 | Fix `rip_unit_w13.sh` (restore the net-count gate, 160 GB route_bind) before any wave |
| P8 | S2 | Five QC units stay unsigned for reasons "reported, not re-measured by COUNT-AUDIT" (sle_su_c, slw_su_c__cl92142dac, slw_su_c__cl19bb38ef, slw_su_l0__cl1e5219ea, sle_su_l0__cl7a55c676) | EXTRACTED HUB `SIGNED-EXCLUDE.tsv` | AUD | Measure each (netlist fingerprint, MIF binding) or lift; they are 5 of the 22 unsigned |
| P9 | S2 | QC timing-signed fell 178 to 173 in 3 days (3 P13 withholds). clcc9d0155 passed (record e7a6445afc1b) but its export under die QC is refused "not in INDEX" | EXTRACTED `COUNT-CHANGES.tsv`; HANDOFF H4 | CQS; AUD | Finish the INDEX export of clcc9d0155 today; schedule the clc6d66f5b and cl5ea486db re-signs |

### 4.2 Count integrity

| Id | Sev | Problem | Label, evidence | Owner | Next action |
|---|---|---|---|---|---|
| P10 | S1 | The headline still leads with 407 / 833; the strict figure (204; HEAD+QC 71) is a labelled alternative. R86 P2 not done | EXTRACTED `PUBLISHED-COUNT.txt` lines 3 and 7 | AUD; COORD | Make line 3 "HEAD+QC sign-off (timing + DRC proven): 71 of 227; signed as counted 407" |
| P11 | S1 | **Short scan "0" cannot see cell pins**: 0 of 832 CELL-PINS-SEEN; mode pins-only (block pin shapes against routed shapes). Every counted unit carries "short scan done", yet a cell-pin short is outside the scan | EXTRACTED `STAGE1-SUMMARY.txt` SHORT SCAN lines | ST2; Codex H3 (#416 open) | Plant a cell-pin short in a copy of a counted database; the scan must go red. Until then label the number "block-pin only" in the headline |
| P12 | S2 | **A NOT-EQUIVALENT unit is counted SIGNED**: QC qfd_dv_s5_ctl_repair4_leaf (signed yes, equivalence NOT-EQUIVALENT). R86 P23 withheld the S81 twin (dsdv_svc_sx_hrow). Owner 12-09: NOT-EQUIVALENT stays a defect | EXTRACTED tally row; OWNER-RULES 12-09 23:50 | AUD | SIGNED-EXCLUDE row or an equivalence proof today. It also has a K3 receipt (25/25/0) that would count as DRC proven |
| P13 | S2 | Old-stack derivation: 379 of 833 counted records carry no wire census (R86 said 380; the 40-unit sample ordered at R85 has no result). The hourly OLD-STACK generator is a stray user-session loop (pid 228639, 11 days) calling a hub fork of the repo tool: 920 counted shas, 890 measured, **30 counted databases not measured**. Counted M11 units with only an arm row (kv3_pv_v2e, lepw_mus) are not marked old-stack while t7 is | EXTRACTED `FLEET-OPS-R.md` 19:21 PST; tally column `old_stack` | AUD; ST2 | Print the 30 unmeasured shas and measure them; replace the loop by a wrapper on rt/current (FF has the dry diff and waits for "write now"); one mark rule for arm-only M11 units |
| P14 | S2 | "GRT LAYER checked 3 of 833"; the `grt_layer` column is blank on 1,078 of 1,078 rows (R86 P21 not done; #405 only prints the line) | EXTRACTED `STAGE1-SUMMARY.txt`; tally | AUD; ST2 | Fill it from the record or drop the column; run the 30 of P13 first |
| P15 | S2 | **Shadow tally leak**: OPS-LANE ran a shadow tally through non-hub symlinks and appended rows to hub ledgers. The COUNT-CHANGES row was removed; four duplicate rows each remain in STAGE1-SERIES (19:23, 19:25, 19:35, 19:37) and DRC-PROVEN-SERIES and still feed the daily rate | EXTRACTED `COUNT-AUDIT-STRAY-W517-LEAK-1219.md` | AUD; OPS | Lesson: "one writer" is a convention. PR with a test: writers refuse when the ledger realpath is not the hub copy or the lock is not held; mutate it. Delete the eight duplicate rows through the guarded writer |
| P16 | S2 | Plan of record flipped twice in 2 h: #411 D3 (03:31Z, merged 11 min after opening) and #425 S3c (05:15Z, 10 min). #425: the gate's rt is unresolved (command-line `--rt dcdb0ae28da3` did not resolve and fell back to rt/current; ROW-READY names 774870d96e69); the review comment arrived 8 min after the merge. `adopted_plans.json` is a pointer: kit_wave, the counter and `tools/autoloop/shadow/s81.json` still point at the old plan (the 12-14 plan-fragmentation no-op class, 4th time). The five counted svc_hi types change placement if regenerated | EXTRACTED GH #411, #425 body and comment; `S81-SVC-PLAN.md` 21:22 PST | PLAN; COORD | Re-run the S3c gate with the rt pinned and resolved; list every consumer of the plan pointer and flip them or state "pointer only"; tally dry run before and after (unit count, layout_replace, slot marks); no third flip until done |
| P17 | S2 | M10/M11 ledger: three grandfathered rows (kv3_pv_v2e, c1x_t1, lepw_mus) fail the strict rule and cite run directories on host paths (epyc8, epyc10, epyc14) that the 12-20 sweep may have touched; t7 is counted with only an arm row, and its row cites "m9 receipt none (kit wrapper predates it; mtime rule)", a heuristic. Decision on lepw_mus is set for 12-24 | EXTRACTED HUB ledger tail; `COORD-RULINGS-1219.md` 1; `CODEX-HANDOFF.md` 03:45 | AUD; CLOSURE-LEAF-COL; PRE | Copy the cited 5_1_grt.log lines and shas to hub evidence and cite the hub path; write the t7 counted row after #420 and #421 reconcile; rule on lepw_mus now, not 12-24 |
| P18 | S3 | Three "signed" figures: 407 (counted, current plan), 501 "current" in HOURLY and OPS-WRITEUP (EXTRACTED: 407 + 94 HBM), 641 "any plan". The hourly posts never say so | EXTRACTED `HOURLY-WRITEUP.md`; tally | AUD | One footnote; stop the unchanged hourly lines (P40) |
| P19 | S3 | Known marks, unchanged: merged-DRC re-check 229, columns with no valid deck 214, open pins 66, keepout 84, slot fit 21, layout-to-replace 212 | EXTRACTED `STAGE1-SUMMARY.txt` | AUD | None this round; keep the labels |

### 4.3 Fleet, memory, disk, safety

| Id | Sev | Problem | Label, evidence | Owner | Next action |
|---|---|---|---|---|---|
| P20 | S1 | **990 earlyoom kill lines in 24 h**. epyc7 is now the worst (467; last at 04:03Z). The hub intel2 had 279 and runs at load 468 on 112 threads with 53 GB MemAvailable of 1,007 and 38 containers. Cause per Codex H2: admission with PEAK_GROWTH_FRAC=0 and a 600 s ledger release. Fix #408 (head 3134fad, OFF by default) is approved by a Codex reviewer; deployment is an owner decision pending since 03:41Z. R86 P32 not done | EXTRACTED HOST ot-deaths.log; HUB `FLEET-OPS-R.md`, `COORD.md` 21:51; HANDOFF H2 | FF; COORD | Ask the owner one line today: deploy PEAK_RAMP_CHARGE=1 for die-class jobs, canary on epyc7. Until then admit nothing new on intel2, epyc7, epyc8, epyc9 |
| P21 | S1 | The hub (coordination, tally, ledgers, git sync) is also a build host under earlyoom. A kill of a tally, git or ledger writer mid-write is a count-integrity risk | ESTIMATE from EXTRACTED loads and kills | FF | Admit no jobs on intel2 below 150 GB MemAvailable; set oom_score_adj negative for the coordination processes; move the running intel2 jobs to epyc14/intel3 |
| P22 | S1 | Capacity inverted for the third day: epyc7/8/9/intel2 at 2.5 to 4.1 x threads (owner cap 2x) with 20 to 255 GB free, while epyc13, epyc14, epyc10, intel3 run at 0.15 to 0.43 x with 694 to 733 GB free. R86 P34/P35 not done | EXTRACTED load table 05:51Z | FF | Re-queue the waiting jobs (CLOSURE-DRC list, AUTO-CLOSE, census) to epyc14/intel3 now; epyc13 after P23 |
| P23 | S2 | The epyc13 disk canary flaps: 2.6 s, 3.6 s, 4.8 s and 35 s, 57 s, 68 s within one day; HELD and released repeatedly (RE-HELD 21:53 PST on two samples above 20 s). A single 256 MB dsync sample on a host whose I/O pressure also moves with our own copies and starts | EXTRACTED `OPS-LANE.md` 21:53; `FLEET-OPS-R.md` 21:31, 21:42; `KV-HGI-OLDSTACK.md` | OPS; FF | Use the median of three samples plus the PSI line; cap starts at 3 big per 10 min instead of a full hold. The hold blocks KV hgi v6/v7 |
| P24 | S2 | **12-20 04:12Z delete sweep (owner order "no dry run")**: +2,649 GB by df; 107 trees; **16 trees (about 1.3 TB) had a lane post under 24 h old**: S81-INT-R3/formG 791 GB, KV-PV-REBUILD/c5_v6n_p9r2 113 GB, S81-SVC-PLAN plan_events_1219 104 + 15 GB, rowgate_t72b 93 GB, COLUMNS-STAGE2/hold 61 GB and others. Also deleted: MERGED-DRC/rec 466 (intel3) + 149 (epyc13) + 43 GB (epyc7), KV-HG-REBUILD/sibF5d 470 GB. Lane losses seen: S81-SIGNOFF-OTHER-LANE t26 db (needed) and eng_m9 kit; KV-HGI epyc10 hgi-reset-1217 | EXTRACTED `FLEET-OPS-R.md` 20:50 and 21:29 PST; `S81-SIGNOFF-OTHER-LANE.md`; `KV-HGI-OLDSTACK.md` | FF | A loss table per lane: needed / regenerable / on hub or AGIdock (sha). Check that the merged-DRC verdict evidence for the 229 re-check rows still exists on the hub before trusting any PASS |
| P25 | S2 | The sweep guard keeps what a process or a recent write names; lanes between jobs lose trees (35 min gap on fz_real_1219_e10; again 12-20). Plan-copy holders for the S81 plan were unconfirmed on 5 hosts at 21:22 PST and **intel2's copy is UNPROTECTED**; first attempts failed with "ot-run: command not found" (non-login PATH) | EXTRACTED `S81-SVC-PLAN.md` 21:22; `FLEET-OPS-R.md` 19:16 | FF; PLAN | Give lanes a one-line `ot-hold` that works over non-login ssh; confirm all seven holders by unit id today (the plan copy is the adoption precondition) |
| P26 | S2 | One lane killed by pattern (`pgrep -f ... \| kill` inside an ssh string) at 03:57:40Z, self-reported; no pid list was captured | EXTRACTED `SIGN-QC-HEAD-R2.md` 04:05Z | R2; FF | Read epyc14 ot-deaths and docker events at 03:57Z to confirm no other lane's process died; repeat the rule to R2 |
| P27 | S2 | Hung or idle holders still named by NOPROG: hubWi_ptb bind 16 h idle (epyc7), hubC_pt bind 14 h (intel3), v3band pre 11.7 h, two marker_keeper 10.5 h (epyc8), four s2close.queue 6 to 10 h (epyc7/epyc9), routed_copy_1219 16.5 h | EXTRACTED `NOPROG-FIX-1115.md` tail | KVH; CKS; FF | Stop by exact unit id after confirming the output is not needed |
| P28 | S3 | Codex evidence lives only on this workstation (`~/codex1220`, 5.1 GB; home filesystem at 89 %); hub posts cite `ubuntu:~/codex1220/...` paths nobody else can read | EXTRACTED WS | COORD; Codex | Copy small logs and results to hub `evidence/CODEX-1220/` with sha; keep big files local |
| P29 | S3 | Disk: hub scratch 674 GB free (81 %; 324 GB at R86), epyc8 641 GB (92 %), epyc10 624 GB (92 %). The "hub disk 95 %" in the brief is not reproduced (root 77 %) | EXTRACTED `df` | FF | None; watch epyc10 and epyc8 |

### 4.4 Stuck, duplicate, ownerless, conflicting

| Id | Sev | Problem | Label, evidence | Owner | Next action |
|---|---|---|---|---|---|
| P30 | S2 | **12-20 03:14Z double M11 launch (kv3_pv_v3, epyc13)**: unit oth-ubuntu-1569922 (03:12:37Z, parent pid 1567508, launcher unknown) and CLOSURE-KV-S oth-ubuntu-1589706 (03:13:58Z); the second was stopped by signal 15 from pid 1607528 at 03:15Z. The first launcher was never named. kv3_pv_v3 now has 6 jobs and 4 owner ids (CODEX-H6-1220, CLOSURE-KV, KV-PV-REBUILD, closurekv-hold) on a unit whose registered prediction (1.73 M) is 1,700 times the gate | EXTRACTED `CLOSURE-KV-S.md` 19:17 and 19:25 PST; `GAP-UNITS.tsv` row kv3_pv_v3 | KVL; CKS; Codex H6 | Read the epyc13 `ot-run` submit.jsonl for pid 1567508; make `ot-run` refuse a second unit with the same `--dir` and kit; name one launcher for v3 and end the rest (R86 W4) |
| P31 | S2 | Codex took H1 to H10 at once (03:36Z) while the handoff says the Claude lane keeps an item until COORD stops it on "TAKING". The "owner now" lanes still post: ST2 (21:22), KVP (21:41), CQS (21:51), PLAN (21:26), CDS (21:55), CLOSURE-LEAF-S. Result: conflicting PRs (#410/#421 against #419/#420 on `m11_exception.py`, joint resolution diff by Codex), two QC short-clean approaches on clc6d66f5b, two SDC hunts (OPS fetched hd_ctl_n from AGIdock while Codex rebuilt generators) | EXTRACTED HANDOFF section 0, `CODEX-HANDOFF.md`, lane posts | COORD | One table: item, single mover, the other lane told to stop by SendMessage. Until then each Claude lane keeps its item |
| P32 | S2 | The handoff and `CODEX-RESTART-1222.md` say Codex is down until 12-22 18:53 (UTC in one, PST in the other). Codex has worked since 03:36Z: about 20 PRs (#401, #408, #410 to #425) and jobs on epyc13/epyc10. Six `CODEX-*-1220.md` posts are zero bytes while LIVE-LANES lists them live-with-jobs | EXTRACTED HUB posts; GH list; WS `~/.codex` and process list | COORD | Correct both documents. Decide the Codex quota assumption: if it can stop mid-item, every H item needs a checkpoint line. Remove or fill the empty posts |
| P33 | S2 | Owner columns name non-lanes or silent lanes: S81-LEAF-OVF (last post 12-18), S81-DSDV-OUTLINE, DPL-HANG-2, RELAUNCH-ALL-M9 (a job tag), S81-WIDEN-BIND (12-12), COL-CREDIT (12-13): at least 7 of 45 `GAP-UNITS` rows. `LIVE-LANES.tsv`: 54 rows, agent id on 3; stale rows QC-PUB (12-09), explorer-store-r1 (12-10), LAYERS2, rt-data, S81-WIDEN-BIND | EXTRACTED HUB | COORD; GAP-AUDIT | One named mover per open unit; delete dead rows |
| P34 | S2 | Lanes silent since 11:2x to 11:37 PST (about 10 h) that own open units: CLOSURE-DSDV-B, CLOSURE-LEAF-COL, CLOSURE-KV, CLOSURE-SVC-LO, CLOSURE-SVC-HI, CLOSURE-TIMING, COLUMNS-STAGE2, CLOSURE-QC-STAGE; S81-LEAF-OVF 12-18. Their jobs run unattended. OVF (owner of about 14 units) last posted 12-19 19:11 | EXTRACTED post mtimes | COORD | Resume on Sonnet or reassign through the table in P31 |
| P35 | S2 | No die integrator: DIE-ASSEMBLY prints the same `STALL-T4(log>30min, no ctree.v)` line every 20 min, **249 lines since 12-11**; the HEAD T4 kit is stalled; Codex found T4 25/27 types match, hd_tile probe af7d64cb7bea differs from bound a406e9d44d81, and the hd_lep0N counted abstract is 259.2 um short. The S81 growth abutment is unpriced | EXTRACTED `DIE-ASSEMBLY.md`; HANDOFF H8; `CODEX-HANDOFF.md` 03:43 | NEW lane DIE-INTEGRATOR (independent work, no mover); COORD starts it | One agent: HEAD T4 kit first, then the S81 abutment price; retire the DIE-ASSEMBLY stall printer |
| P36 | S2 | Silent placers: svc_hi rs__t1 x2 (32 h and 30 h, last line DPL-1101 diamond search) and rs__t6 x2 (30 h); svc_lo rs__t2 and rs__t3 the same. R86 P41/P42 not done. PR **#262** "place_regions: cut region fence around hard die-bay blockages (DPL-HANG-2 C13)" has been open since 12-18 with no review, and Codex #424 (row-aware spreading) addresses the same hang | EXTRACTED `BLOCKERS.tsv`; `NOPROG-FIX-1115.md`; GH | SVC; PLAN | Keep one original per unit and end copies by exact id; review #262 and #424 together today and test one on rs__t1 |
| P37 | S3 | Jobs per open unit: kv3_pv_v3 6, hub_C 3, hub_Wi 3, c1x_t1 3, iq_t1 3, pvso_t2 3; 45 running jobs on 45 open units (GAP-UNITS 21:20 PST) | EXTRACTED | per row owner | One arm per registered change; end the others |

### 4.5 Physical design, die size, wrong tracks

| Id | Sev | Problem | Label, evidence | Owner | Next action |
|---|---|---|---|---|---|
| P38 | S1 | **The svc family is still undecided** (R86 asked for a decision 12-19 12:00). Codex measured on rs_w__t1: repair_design inserts **342,378 buffers at wire cap 100 and at 280 um, with a byte-identical placement (23abdaead9a4)**; slew margin 25 saves 81,820 buffers but worsens setup WNS by 251 ps; 81 % of wire is repeater hops; true overflow 788,005 to 4,289,077 | EXTRACTED `CODEX-HANDOFF.md` 03:57, 03:58; `CLOSURE-SVC-LO.md` | PLAN; COORD | Decide: regions per hcore cluster (rs_w__t1 first) or a type split. Stop growth rows and wire-cap arms. Tell the owner that the 19 svc units are the whole gap to 878 |
| P39 | S2 | Codex ARM W (wire cap 280) launched 04:08Z and relaunched 05:07Z although its own 03:57Z measurement says the setting changes nothing in placement; a full-flow run on epyc13 | EXTRACTED `CODEX-HANDOFF.md` 04:08, 05:07 | Codex H5; PLAN | Cancel by exact unit id unless the GRT run is wanted as a control; use the slot for the region experiment |
| P40 | S2 | Lanes that restate unchanged status (usage and reading cost): COORD.md 2.4 MB with 940 `fleet-watch ALERT` lines, PLACE-S81-LEAF 1,034 identical watch lines (3.8 MB), HOURLY-WRITEUP 478 "No change", OPS-WRITEUP 490 "+0 / +0", CBC-RULES-1119 35 identical hourly lines, DIE-ASSEMBLY 249, SMELL-WATCH 4.1 MB, SIGNED-DRC-SWEEP2 5.4 MB, ORPHAN-WATCH 2.9 MB (it lists processes up to 358 h old from dead lanes TOOL-SINKLAT, QC-WAVE, CODEX-AC that are still alive). The post directory is 1.5 GB in 3,324 files | EXTRACTED `grep -c`, `ls` | COORD; HOURLY-WRITEUP; OPS | Post on change only (one line "unchanged since HH:MM"); rotate the large files; end the 358 h orphans by exact pid |
| P41 | S2 | Die growth: S81 lower-bound sizing 33.72 to 33.83 mm of 34 mm; KV has no growth in flight and must not. A 6 % wider type does not close an 800x gap | lane ESTIMATE; EXTRACTED `S81-SVC-PLAN.md` | PLAN; COORD | See P38; no growth rows; report the size before any row |
| P42 | S2 | HEAD hd_lep0N stage 2 attempt 2 of 3 runs on intel2 (279 kills a day; oom score 672 against 1,000 for census jobs); each kill cost 13 h | EXTRACTED HANDOFF H8 | HEAD-FIX; FF | Move the checkpointed resume to epyc13 or epyc10 now |
| P43 | S2 | kv512 fence-util pilot: baseline 7,573, fence 0.15 gives 3,060 (misses the registered <= 30 %). The lever alone does not reach 999; the 15-iteration lever did on three units | EXTRACTED HANDOFF H7 | PRE; CLOSURE-DSDV-B | Run a 15 to 20 iteration GRT on kv512, lepe_mu, c3x and c1x_t9 (4,375) on the same database before any new plan event |
| P44 | S2 | DRT-0073 no access point on t8 and t72 pins (vq, vn_b, vs): the exact-view export is not router-checked. #423 cleared t8 in a reduced test, the full parent still failed, and an eight-window revision then cleared 10,826 pins. t8 and t72 are not counted | EXTRACTED `CODEX-HANDOFF.md` 03:48, 03:57, 04:09 | Codex H7 | Add the router-based pin-access gate to `abstract_exact.py`; re-export the three macros |
| P45 | S3 | c1x_t4 M11 baseline arm died at the kit preflight (rc 10), first reported as "image MISMATCH", corrected 03:50Z. The t3/t4 baselines were recomputed from the floorplan and are not the old placements | EXTRACTED `S81-DSDV-PREFLOOR.md` | PRE | None; keep the label in the readout |

### 4.6 Checks that can pass without looking

| Id | Sev | Check | Why it can pass without looking | Owner | Next action |
|---|---|---|---|---|---|
| P46 | S1 | Short scan 0 | See P11 | ST2 | Mutate |
| P47 | S2 | #401 "independent review" | Same vendor and session family, 2 min after the head; a consistent forged number is stated as undetectable | CDRC | See P2 |
| P48 | S2 | Strict M9 pair for kv3_pv_v2ne | The M9 copy hard-links the M11 4_cts, so "equal hash" holds by construction (lane statement). That is the rule's own requirement; the open question is whether the M9 arm can write into the shared inodes. 16,485 against 520 at 10 iterations is a clean difference | KVP | Stat the linked files before and after the M9 arm |
| P49 | S2 | #425 S3c gate | The gate rt is unresolved (P16): the check ran on rt/current | PLAN | Re-run pinned |
| P50 | S3 | PR flow: 16 merges since R86 for +1 stage-1 unit and -7 signed; 33 PRs open (23 at R86); #104, #117, #140 to #142, #242, #255, #257, #262, #267 untouched for 3 to 4 days; #380 (hub git sync discards a tracked file hourly) still open | EXTRACTED GH | COORD | Close or review the 9 oldest this round; merge #380 |

---

## 5. R86 items (done / not done / wrong)

| R86 | State | Evidence |
|---|---|---|
| P1 outlook 842 | unchanged (842 to 848) | section 1 |
| P2 lead with the strict number | **Not done** | P10 |
| P3 rule the K3 class and credit | **Ruled (ruling 6, #401 merged); credit 0** | P1, P2 |
| P4 w13 gate regression | **Not done** (#393 reports the reason; the bug stays) | P7 |
| P5 restored shas | **Done** (ruling 7) | `COORD-RULINGS-1219.md` |
| P6 160 GB per restage | **Done** (CLOSURE-DRC sizes requests from a NEED table) | `CLOSURE-DRC.md` |
| P7 AUTO-CLOSE falsifier | **Not done** | P6 |
| P8 capped overflow sums | **Done** in tooling (#399); re-registration of predictions not verified | GH |
| P10 fence lever | **Partly**: measured 3,060 on kv512 (P43); the lepe_nh_mus row is still gated | HANDOFF H7 |
| P11 svc growth drafts | **Done** (ruling 4 holds growth rows) | rulings |
| P13 per-parent census | **Done**: only 3 signed QC parents contain lane cores; all withheld | HANDOFF H4 |
| P14, P15 t7 | **Done**: M9 comparator ran (3,872 against 901, same 4_cts, 15 iterations); t7 counted 15:30; counted exception row still owed | ledger; P17 |
| P18 t44 placeholder test | **Done** (#400 real per-end lists) | GH |
| P19 #390 knob | **Done** (#407 compares the printed density) | GH |
| P20 #398 | **Done** (#398, #402 merged) | GH |
| P21 grt_layer | **Not done** | P14 |
| P22 K5, K6, K9 guards | **Not done** (no PR by title) | GH list |
| P23 hrow withheld | **Done**; its twin is signed (P12) | tally |
| P24, P25 grandfathered rows | **Pending to 12-26**; the v2ne row written 12-19 | P17 |
| P26 wire census sample | **Not done** | P13 |
| P27 stale OLD-STACK rows | **Done** (6 rows; header "skipped 0") | HUB `OLD-STACK.tsv` |
| P28 DIE-BOUND pin bypass | **Done** (#403) | GH |
| P29 mif1 consumer list | **Not seen** | |
| P30 unscanned units | **Done** (123 down to 1) | `PUBLISHED-COUNT.txt` |
| P32 epyc8 kills | **Not done**; cause found (H2), fix undeployed; the kills moved to epyc7 | P20 |
| P34, P35 host balance | **Worse** | P22 |
| P36 hub scratch | **Improved** (+488 GB by the sweep) | P29 |
| P38, P39 deleter unknown | **Found**: ot-sweep with a 15-min window | `FLEET-OPS-R.md` 19:16 |
| P41, P42 silent and duplicate | **Not done** | P36, P37 |
| P43 composite adopted | **Done** (D3 then S3c) but on an unresolved rt and pointer-only (P16) | GH |
| P44 owner ids | **Not done** | P33 |
| P45 die integrator | **Not done** (LIVE-LANES rows removed, the script still prints) | P35 |
| P46 live-lanes list | **Not done** | P33 |
| P47 growth report | **Not seen** | |
| P50 rulings in a file | **Done for 12-19** (`COORD-RULINGS-1219.md`, 12 lines); the 12-20 rulings (for example t3/t4 M11-FROM-FLOORPLAN) are not in it | |
| P51 #380 | **Not done** | P50 |
| R85 P16 light review for tests-only PRs | **Done** (ruling 9) | rulings |

---

## 6. Wrong tracks (cost, no Dec 31 gain)

| # | Track | Why | Owner | Action |
|---|---|---|---|---|
| W1 | svc wire-cap and growth arms (ARM W, F100/F280, gutter rows) | 342,378 buffers at both caps; 800x gap | PLAN; Codex H5 | P38, P39 |
| W2 | kv3_pv_v3 band pair: six jobs, four owners, prediction 1.73 M | KV closes 174 of 177 either way (R86 W4) | KVL | P30 |
| W3 | S81/KV stage-2 column and leaf waves on starved hosts (AUTO-CLOSE, CENSUS 47 units) | 0 pass, rc 137, not a Dec 31 goal | COLUMNS-STAGE2 | P6 |
| W4 | Hand-built SDC replays for he_epc, kp4_dchn, elemA_cv before a ruling | cannot sign without a recorded sha | Codex H10 | P4 |
| W5 | Hourly unchanged posts and 249-fold stall lines | reading and agent cost | COORD | P40 |
| W6 | Two parallel fixes for one defect (QC clc6d66f5b, m11_exception.py, SDC) | duplicated agent time | COORD | P31 |
| W7 | Tool PR churn: 16 merges for +1 unit | | COORD | P50 |

---

## 7. Count-integrity lessons

1. A second writer reached the ledgers through symlinks (P15): "single writer" needs a test that fails.
2. A counted unit can be NOT-EQUIVALENT and still signed (P12): the count rule and the tally disagree on one row.
3. "Short scan 0" has no cell-pin coverage (P11); "equivalence PENDING 668" is a label by owner decision.
4. Plan-of-record pointers move before their consumers (P16).
5. Three "signed" figures (407, 501, 641) need one footnote (P18).

## 8. Codex lanes

- Active since 03:36Z; the standing statement "Codex at its limit until Dec 22" is wrong or stale (P32).
- Merged: #401 (K3 exempt; P2), #410, #411, #412 (no refresh for existing kits: a reviewer correction after merge), #421, #425. Open and approved by a Codex reviewer: #408, #413 to #420, #422 to #424.
- On the Dec 31 critical path: H1 (done; credit open), H4 QC shorts, H10 three HEAD DRC units (needs a ruling, P4), H9 coll_ftc (761 markers), H8 HEAD T4, hd_tile and hd_lep0N, H6 and H7 KV and dsdv closure. Not on the path: H5 ARM W, H2 beyond the owner decision.
- What else to hand over (independent work with no mover): (1) the independent mutation run of merged #401 (P2); (2) the cell-pin short-scan mutation (P11); (3) the 30 unmeasured counted databases (P13); (4) a table that sorts the 116 QC and 14 HEAD DRC-fail databases into K3 (exemptable after P3) and real (repair); (5) the w13 script fix (P7); (6) review of #262 and #424 for the placement hang (P36); (7) the INDEX export of clcc9d0155 (P9).

## 9. Exact next actions by owner lane (today)

- COORD: P4 SDC ruling; P20 one-line owner question on PEAK_RAMP_CHARGE; P31 single-mover table; P32 fix the Codex quota text; P35 start DIE-INTEGRATOR; P38 svc family decision; P33 and P34 lane table.
- AUD: P10, P12, P13, P15, P17.
- CDS / CDRC: P1, P2, P3.
- FF / OPS: P20 to P26.
- PLAN: P16, P36, P38.
- KVL / CKS / KVP / KVH: P27, P30, P48.
- CQS / R2: P5, P7, P9.
- ST2: P11, P14.

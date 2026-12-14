# REVIEW R64 (Sonnet 5.5, independent, read-only; Fable limit is down until Dec 16) — 2026-12-13 22:10 PST (= 12-14 06:10 UTC)

Inputs: the bundle /tmp/codex_race_r64 (copied from /tmp/codex_race_r63 and refreshed from the hub at 21:54-22:00 PST: PUBLISHED-COUNT, STAGE1-SUMMARY, STAGE1-TALLY, BLOCKERS, COUNT-CHANGES, GAP-UNITS (re-fetched; the first copy was the 18:20 file), FAIRSHARE-STATUS, tails of the 66 post files written since 15:54 PST, OWNER-RULES / MILESTONES tails, R61-R63 reviews). Read-only checks on epyc7/8/9/10/13/14/intel3/intel2 (df, free, uptime, ls, journalctl, grep). Nothing was changed except this file.
Labels: EXTRACTED = read from a file or command output (path or post named); RE-MEASURED = I ran the command now (22:00 PST); ESTIMATE = my arithmetic or inference. Severity: H = can change a count, lose data or miss Dec 31; M = wastes capacity or hides state; L = hygiene.
Short names: PUB = PUBLISHED-COUNT.txt, SUM = STAGE1-SUMMARY.txt, TALLY = STAGE1-TALLY.tsv, CC = COUNT-CHANGES.tsv, GAP = GAP-AUDIT/GAP-UNITS.tsv, tails = posts/tails-r64.txt (hub posts, last 2.6 KB per file). Clock: hub clock is PST; 12-14 UTC stamps in posts are 8 h ahead.

State (EXTRACTED, PUB run 1213214100, 21:40 PST): routed 772 of 878 (S81 415/474, HEAD 32/32, QC 194/195, KV 131/177); signed 401 (S81 117, HEAD 29, QC 166, KV 89); strict DRC 255 = proven 103 + unknown 152; DRC fail 146; routed under the current pad gate 616; clean routed with no mark 263; net 766. Since R63 (18:44): routed +5 (cbf_q00_s2 19:12, t32 20:11, col pvb095fa2f and t67 20:41, col pvd8c0565f 21:40; CC), signed +0 (flat since 12-11, 2.9 days), DRC proven 87 -> 103 (S81 and KV sweeps), DRC fail 138 -> 146. Open units: PUB 106, BLOCKERS 107, GAP 107 (65 with no job, was 59 of 111). Fleet: 117 containers at 21:20 (147 at 18:20). Last 6 h: 8 routed adds (CC 15:43-21:40), of which 2 are record-layer lifts.
New today since R63 (EXTRACTED): (a) q6d, the stack13 die plan (spine, PG, reset on M12-M13), exists: G0 PASS 0 errors, pilot bind p_t6 rc 0 (S81-T9-BIND 20:41, 21:30); (b) OPS-LANE found the cause of the abrupt epyc10 deaths: earlyoom, 28 kills 05:02-05:42 UTC, 8 sign-off clients lost (OPS-LANE 21:54); (c) epyc10 scratch2 +512 GB free between 05:00 and 05:17 UTC with S81-T9-BIND/rows gone at 04:05:28 UTC; (d) intel3 scratch2 is at 0 GB free; (e) first stage-2 sign-off PASS in 3 days: ot_s81sl_kv_leaf__t5 TT -35.18, internal FF hold 0 (AUTO-CLOSE 21:33), exported 21:43, not yet tallied.

---

## 1. Problems

### A. Where COORD, a lane or a diagnosis is wrong or contradicts the record (checked against evidence)

1. [M] **R63 item 1 is now answered in substance, and the answer undercuts the growth work.** q6d_cand.json (sha 90f4648d3d50): clock spine, PG and reset rows on M12-M13, partition_signal_max M9, grants dropped; G0 0 errors on 403 types / 406 partitions; it changes no partition outline ("0 of all types differ"; S81-T9-BIND 19:06, 20:41). So the die-layer premise for row growth is gone for every type that routes on M8/M9 signal. EXTRACTED. Owner: S81-T9-BIND (already moving).
2. [H] **Row-growth work is still ordered against "layers before growth".** S81-T9-BIND 06:10 UTC "ROWS FROM COORD": t29c y cut +69.12 um, t72 row (+181.44 um die note), t8b; S81-LANE ran gen-only t8g. The full q6d bind (p_t57 running) has not finished, so nothing says t6, t7, t13, t29 need growth on q6d. R63 decision 2 (freeze row-growth kits until q6d is sized) not followed. EXTRACTED. Owner: S81-T9-BIND, COORD.
3. [H] **The q6d checker patch exists only in a local repo.** Branch q6d-stack13-g0 commit 486435744db, /home/ubuntu/q6d_repo, "local only, not pushed" (S81-T9-BIND 20:41); the patched tools/die_plan copy lives on epyc10 scratch2 next to the vanished rows/ tree (item 12). No other checkout passes G0 on q6d. AGENTS.md: merge at once. EXTRACTED. Owner: S81-T9-BIND, COORD (merge).
4. [H] **The abrupt epyc10 deaths are earlyoom kills, and the fix is not owned.** OPS-LANE 21:54: v1e 2_4 (exit 137) SIGKILLed at 05:15:38 UTC, v1e 2_2 relaunch (exit 247, 0.53 s) SIGKILLed 05:42:05 UTC with MemAvailable 55 -> 11 GB in 30 s; earlyoom lines are -m 3,2 (SIGTERM below 3 %, SIGKILL below 2 % of 1007 GB, about 30 / 20 GB). 28 kills in total (openroad 10, make 4, bwrap 3, 8 sign-off `docker run routed-final-signoff` clients). KV-PV-FLOORPLAN 21:44 posted "killer not identified" ten minutes earlier and relaunched into the same spikes (container dpkit-kv3_pv_v1e-2930835). OPS-LANE's fixes are "not applied". EXTRACTED. Owner: OPS-LANE / FLEET-OPS-R (fix), KV-PV-FLOORPLAN (relaunch after the burst).
5. [H] **Eight lost sign-off clients belong to lanes that have been silent for 1-2 days.** so_2631239_tt/ff = S81-WIDEN-BIND st24 (last post 12-12 03:20), so_2631167 = PLACE-HEAD hd_lep0N (12-12 18:56), so_2631049 = KV-PVPC r84d0332e1 (12-12 12:34, stood down), so_2217801 = KV-PC r8ef700d7c (OPS-LANE 21:54). Those units were running under lanes that post nothing; nobody will re-run them unless COORD names an owner. hd_lep0N is the HEAD old-stack unit. EXTRACTED (OPS-LANE) + lane post mtimes. Owner: COORD, OPS-LANE.
6. [M] **Placement and memory admission by declared size contradicts the measured spikes.** epyc10 load 155.6/96 at 21:40, 80/96 at 22:00; the 30 GB `/w/c.tcl -threads 8` jobs (oom_score_adj 799, owner "not yet identified") and 41-46 GB hold_eco_internal_route runs peak together. The rule is memory-only admission, but admission counts declared --mem (16-110 GB) and not peaks. EXTRACTED (OPS-LANE, FLEET table). Owner: FLEET-OPS-R.
7. [M] **rs__t2_att failed twice from one avoidable cause.** spec18 on epyc13 died at kit_rtl (ResetError, "cannot uniquely resolve hard-core pin table"); epyc13's svcdsdv_t40row tree was 747 MB (no rtl/, no tools/); the earlier abs_inputs failure was the same cause; ~35 GB (physical/die_plan/s81 34 GB, rtl 876 MB, tools 362 MB) is now being copied (S81-SVC-DSDV-LANE 21:50). "private-spec ACCEPTED" passed with an incomplete tree. The 80 GB source tree exists only on the hub (93 GB free). EXTRACTED. Owner: S81-SVC-DSDV-LANE, S81-SVC-FIX.
8. [H] **Two lanes took opposite actions on c1x t5b within two hours.** S81-DSDV-EXEC 19:50 stopped dpkit-dsdv_slice_c1x_C__t5-3495031 and its systemd unit (routecut H 15,258 / V 31,233, forecast over 40,000, R63 item 52). S81-DEAD-TRIAGE 21:50 "RESUMED NOW" c1x t5 (epyc10 xo_dsdv_slice_c1x_C__t5_b, unit oth-ubuntu-3532057-1797227428, --mem 96, cts + route 4-6 h). The recipe that failed routecut is running again on the host that was just earlyoom-killed. EXTRACTED. Owner: S81-DEAD-TRIAGE, S81-DSDV-EXEC (one decision).
9. [M] **Three different "open unit" numbers for the same moment.** PUB/TALLY 106 (878 - 772), BLOCKERS 107 ("Open units 107"), GAP 107 rows (S81 60, KV 46, QC 1) against TALLY S81 59, QC 1. GAP counts one S81 unit that TALLY has routed or that PUB leaves out. EXTRACTED. Owner: GAP-AUDIT.
10. [M] **GAP is a 21:20 probe read as if it were live.** Rows say DEAD or "no job" for units that started after 21:20 (c1x t5b resumed 21:50, pv_v1e relaunched 21:50, rs__t2_att spec18 21:50); the header time is the only marker and the 65-of-107 no-job figure mixes the two. EXTRACTED. Owner: GAP-AUDIT.
11. [L] **Posts are still stamped wrong.** S81-LEAF-EXEC "2026-12-14 09:05 UTC" in a file last written 21:48 PST (05:48 UTC: 3 h 17 min in the future); S81-DEAD-TRIAGE "22:25 PST" in a file written 21:50; S81-DIE-BIND-LANE "12-14 04:05" with no zone; S81-T9-BIND quotes "06:10 UTC" from the same file. R63 item 12 and R62-D23 not done. EXTRACTED. Owner: all lanes, COORD (stamp rule).
12. [M] **The S81-T9-BIND/rows tree vanished at 04:05:28 UTC with no ot-delete manifest.** Directory mtime of /srv/opentallas-scratch2/claude/S81-T9-BIND on epyc10 is 04:05:28 UTC; it now holds q6d, tools, work only; epyc10's ot-delete manifests for 12-14 (254 files) name no S81-T9-BIND path (RE-MEASURED). The six bound dirs (about 6 GB each) are "re-creatable" (S81-T9-BIND 21:30); the row plan JSONs are intact on epyc7. Cause unknown. EXTRACTED / RE-MEASURED. Owner: S81-T9-BIND (re-create t3 control, t8b), OPS-LANE (cause).
13. [H] **The +512 GB free-space jump on epyc10 is only partly attributed.** scratch2 free: 39 GB (04:55) -> 56-64 (05:00) -> 576 GB (05:17 UTC) (KV-AREA-R59 disk lines). ot-delete manifests on epyc10 for 02:30-05:31 UTC sum to 314 GB (02h 60.8, 03h 90.9, 04h 53.8, 05h 109.4 GB; RE-MEASURED by summing the sizes in 254 jsonl.gz), AUTOCLEAN 04:52 pass listed 55.6 GB as WOULD and 896 GB as SKIP. So about 400 GB left with no deletion record, which matches OPS-LANE's "~430 GB unattributed". Data could be gone that nobody listed (R63 item 94: no sha lists). ESTIMATE on the unattributed share. Owner: OPS-LANE (attribution), RECORDS-HYGIENE.
14. [M] **The S81-DIE-BIND-LANE answer on die-level guides is a question to COORD that is two hours old.** "needs COORD's memory approval ... estimate unknown, likely >100 GB; tell me the host and --mem" (19:57 PST); no reply in these tails. The M9 route guides for the die are the missing input for M9-signal types. EXTRACTED. Owner: COORD.
15. [M] **Lift requests wait on a marker the same family wrote.** S81-COL-LANE post 64 (04:05 UTC) asks S81-DIE-BIND-LANE to lift its own "private diagnostic, never export" DO_NOT_COUNT on pve3ab90e7 (stage 1 routed, DRT 0, shorts 0, PG PASS); COORD said it supports the lift if a merged-DRC pass exists; MERGED-DRC-2 is running it on epyc8. Two hours without an answer; the unit itself is the COL3 production fix (see item 31). EXTRACTED. Owner: S81-DIE-BIND-LANE.

### B. Count integrity

16. [H] **205 of the 415 S81 routed units are columns with no valid merged deck and none signed.** PUB "COLUMNS COUNTED AT ROUTED WITH NO VALID DECK: 205", 65 with open pins (provisional); TALLY S81 col_ rows 205, signed 0. Owner 12-09 "repaired columns count at routed (Option A), marks stay": allowed, but the headline has no "without columns" line. Routed without columns: 567 (arithmetic from PUB/TALLY); S81 without columns 210 of 474. Two more columns counted today (pvb095fa2f, pvd8c0565f); R62-D15 / R63 decision 15 asked for no credit before one merged-deck pass per family: MERGED-DRC-2 is running the first (pve3ab90e7, 20:03), t74 is queued before it. EXTRACTED + ESTIMATE. Owner: COORD (publish the figure), COL-CREDIT -> S81-COL-LANE.
17. [H] **Strict DRC is still 60 % unproven.** DRC 255 = proven 103 + unknown 152 (PUB); "unknown counted as passing" since R60-D19. Progress is real for S81 and KV (proven 87 -> 103), none for HEAD and QC (HEAD 13 proven / 2 unknown / 14 fail, QC 41 / 21 / 104, unchanged). EXTRACTED. Owner: SIGNED-DRC-SWEEP2.
18. [H] **HEAD and QC sweep lines are unchanged for 3 h 40 min.** SWEEP2 21:53: HEAD to-run 27, done 27, real 0 = 12, real>0 = 10, failed 5; QC to-run 160, done 140, real 0 = 36, real>0 = 81, failed 23, not run 20 (R63 item 21 quoted the identical numbers). Five HEAD and 23 QC runs have failed and never been re-queued. EXTRACTED. Owner: SIGNED-DRC-SWEEP2.
19. [H] **146 signed units carry real DRC markers: HEAD+QC 118 of 195 signed (60 %).** SUM (HEAD 14, KV 23, QC 104, S81 5). With the owner definition (DRC 0) the HEAD+QC sign-off number is 77 (15 + 62), proven 54 (13 + 41) of 227 types, unchanged since R63. EXTRACTED. Owner: COORD, HEAD-DRC-C, QC-HEAD-LANE (see item 55).
20. [M] **Sweep and PUB still do not reconcile, and hd_ctl changed silently.** PUB HEAD real 14 vs sweep 10; QC 104 vs 81 + 23 failed. hd_ctl (R63 item 23) is no longer named in the PUB withheld list but SWEEP2 21:53 still lists it real>0; sle_cland_w2104_s_s34 (owner waiver 12-13) and hd_ctl_n are still in the 146; qc_cland_w515_n_d8_local32_codex is out of the PUB list but still in the sweep list. R63 items 22-25. EXTRACTED. Owner: OPS-LANE, HEAD-FIX.
21. [H] **cbf_q00_s2 is counted routed on a private plan fork with 9 real DRC markers.** CC 19:12; TALLY: "DRC FAIL: 9 real markers ... PD-LINT HIGH: LONG-DATA-LEG", outline column empty, odb 75813ea9564b. QC-DIE-BIND 21:42: nsstride2 strict18 bind clean, E stays on the QC die at bind level; the plan the die would use is widen43 + tapfill (b20d7d70, private, bind clean, verify running); the whole-die verify is a tool crash with the stock verifier; equivalence pending. R63 decision 15 asked for the plan line before counting; the count came 2.5 h before the answer. EXTRACTED. Owner: QC-DIE-BIND, QC-HEAD-LANE; COORD decides the plan.
22. [M] **The outline gate column is empty on 746 of 772 routed rows** (741 of 767 at R63); router DRC empty on 64; no record id on 62; no database verification on 710 (EXTRACTED, TALLY). The cbf_q00_s2 DB-OUTLINE row was added by hand (R63 item 18) and is invisible in the tally. Owner: OPS-LANE.
23. [H] **Pins-scan evidence is still bound to the database by file name.** OPS3 19:14 proposed the check (scanner writes odb_sha256, size and tool sha inside the JSON; drain refuses the container path as identity); "NOT applied"; AUTO-EXPORT keeps exporting (t32, t67, pvb095fa2f, cbf_q00_s2 twice, pvd8c0565f, t5). R63 decision 13. EXTRACTED. Owner: OPS-LANE, OPS3.
24. [H] **Two exports of cbf_q00_s2 exist with different shas.** AUTO-EXPORT: qwen_compute/cbf_q00_s2__ax_75813ea956 (record 9fefb82522c0, 18:50) and at 20:30 qwen_compute/cbf_q00_s2__ax_2ef0011cd3 (record c553c6a7dff0, scan from F6-QC-FABLE/cbf_d1_drt). Two INDEX rows for one unit; TALLY counts 75813ea9. Which one the QC die takes is not stated. EXTRACTED. Owner: OPS-LANE, QC-HEAD-LANE.
25. [H] **Merged-DRC gate passes records without looking.** MERGED-DRC-2 20:03: the 12-07 stage-1 signoff.json of t74 has no corners / macro_libs, so merged_drc_gate.mgd_hard_macros() returns [] and mgd_needed is False; the ODB holds 27 hard macros (11 masters), 11,678 overlapping shapes. The record is blind, the database is not. Any stage-1 record of that era behaves the same; PUB shows 213 counted units "merged-DRC under re-check" (S81 210). t74 is also the unit counted with 19 M5 shorts (R63 item 32). EXTRACTED. Owner: MERGED-DRC-2, OPS-LANE.
26. [H] **PG gate passes columns with unpowered macros.** S81-COL-LANE posts 36-53: the two delivered col_h9_r2 COL3 databases have 0/92 M5 PG vias per macro against 92/92 in the other five; "pg_connectivity.py / pg_macro_reach.tcl were not run (own script)". Both are counted routed (col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4 and clce45cab5__pv9a22736e, router DRC 16 and 136 in PUB). A PG PASS that does not see a macro with no power vias is a check that can pass without looking. ESTIMATE on how many counted columns share the pre-fix PDN (two measured). Owner: S81-COL-LANE, MERGED-DRC-2.
27. [M] **PUB carries three more rows of "routed" that stage 1 should not call routed.** Router DRC > 0 counted routed: 36 (S81 col units up to 136 violations; owner COL-CREDIT, silent since 12-12 09:24); old stack 6 (HEAD hd_lep0N, KV hgi x5; owner PLACE-HEAD silent since 12-12 18:56); not-equivalent 1 (dsdv_svc_sx_hrow). EXTRACTED. Owner: COORD, S81-COL-LANE.
28. [H] **Pad gate: 156 S81 units count only in report mode and q6d's pad re-run is not started.** PUB 616 of 772; S81 259 of 415 under the gate (TALLY die_obligation). S81-T9-BIND: "list follows after the full bind". S81-LEAF-EXEC 21:48 found t30 with 363 PG + 38 tap pad hits in report mode; the pad loop is a several-hour job per unit, reroute of each pad net; ESTIMATE 150 units x hours. Owner: S81-LEAF-EXEC, S81-T9-BIND.
29. [M] **Unscanned counted units 37** (S81 25, QC 1, KV 11), up from 36 (S81 23) at R63. Units are counted before the block-pin scan. EXTRACTED. Owner: OPS-LANE.
30. [H] **KV plan identity is nine-plus again.** 8357b39a (record), d4d0f9ec (marks), 99cab437, 51f87052, 04350c8a (pc A1, "LINEAGE PENDING" KV-PC-A1 21:38), aad524cf, 58dbc382, eebd5b65, and now 89415e5a (pv_v6 fresh, "lineage pending, per COORD", KV-PV6-FRESH 20:18 / 21:xx). KV-HG-EXEC and KV-PV3E-F8 use 8357b39a via varF8. No one rule says which records count. R63 item 27 / decision 3 not done. EXTRACTED. Owner: COORD.
31. [H] **KV: zero trimmed pv units counted and pv_v7 waits for one word.** KV-PV-TRIM 21:43: pv_v7 export prep ready (epyc9 KV-PV-TRIM/v7_export/base, trim2.odb sha 76491766...), "steps wait for your word; nothing exported"; pv_v2 trimmed, scan 0, PG PASS VSS and VDD; v2n and v6n PG VDD pending; v3n, v5, v5ne, v8, v2e queued. CC has no KV row after 15:12. R63 decision 4 ("export pv_v7 now") 3 h old and unanswered. EXTRACTED. Owner: COORD (the word), KV-PV-TRIM.
32. [M] **Any-plan 639 / current 495 is flat and not derivable.** HOURLY-WRITEUP and OPS-WRITEUP print "signed any plan 639 | current 495 (+0/+0)" every hour for 13+ hours (same text); they count types ("S81 71 + 46t ...") while PUB counts units (401). No file shows the derivation (R63 item 33). EXTRACTED. Owner: OPS-LANE.
33. [H] **Signed is flat at 401 for 2.9 days** (CC: signed +11 on 12-10, +4 on 12-11, 0 on 12-12, 0 on 12-13). The only new sign-off candidate is S81 ot_s81sl_kv_leaf__t5 (AUTO-CLOSE 21:33, exported 21:43; record FF -87.05 input-port starts only). EXTRACTED. Owner: COORD, AUTO-CLOSE2.
34. [M] **gunit__t1 produced a record that blocks on a decision nobody has been asked.** S81-SVC-EXEC 21:53: STAGE1 NOT-ROUTED, router DRC 0, shorts 0, PG PASS, but m9_reservation FAIL (42 clock/reset pads with foreign signal on M9); layout 2885.76 wide vs q6c 3049.92 (outline mismatch); "needs a decision: reroute those 42 pad areas or waive". With q6d the M9 reservation moves to M12-M13, so the check would change. EXTRACTED. Owner: S81-SVC-EXEC, S81-T9-BIND.
35. [M] **The Codex origin is not labelled in the tally.** TALLY header has no origin column (same 31 columns); lifted columns (cld01bb4ae, pv5b02e93b) show only the re-check mark; CODEX-DNC-LIFT.tsv is not among the PUB inputs (the list ends with EXPORT-HOLD.tsv). R63 items 14-15. EXTRACTED. Owner: OPS-LANE.
36. [M] **The pv5b02e93b note is still wrong in the ledger.** OPS3 19:35 re-scanned 0500148741979ed0 on a copy: pad hits 0; the 3 hits are on the Codex database b3f3796c; proposed replacement text not applied because OPS-LANE owns the file. EXTRACTED. Owner: OPS-LANE.
37. [M] **Open-unit owners that no longer post.** TALLY "remaining by owner": S81-SVC 22, S81-DSDV 16, COL-CREDIT 11 (last post 12-12 09:24), S81-WIDEN-BIND 10 (12-12 03:20), KV-PV 28, KV-PC 7, KV-AREA 6, KV-DISPATCH 5, ATTEND 1 (12-10 21:17). Units whose named owner has no post for a day or more: 22 of 106 certain (COL-CREDIT, WIDEN-BIND, ATTEND) and up to 38 by ESTIMATE (KV-DISPATCH, KV-PV is a stood-down label). GAP names live executors only in 11 rows. EXTRACTED / ESTIMATE. Owner: COORD (re-assign), GAP-AUDIT.
38. [M] **S81 "remaining" has a generic blocker for 39 units.** TALLY blocker S81DISP-B-BUILDING 24 and S81DISP-DSDV-BUILDING 15: a dispatch state, not a cause. Of 59 open S81 units, 38 (svc 22, DSDV 16) have no routed database of the family. EXTRACTED. Owner: S81-SVC-DSDV-LANE.

### C. Checks that can pass without looking

39. [M] **15 counted records have no die-bay read-back and 2 signed S81 units have an unreadable internal-hold gate.** SUM "NO READBACK (die bays): 15 counted records ... counted with the mark until a read-back passes" and "GATE UNVERIFIABLE: 2 of 401 signed (S81 2)": label-only marks, no count change, no owner named. Items 23, 25 and 26 are the same class (checks that pass without looking). EXTRACTED. Owner: OPS-LANE.
40. [M] **The "noprog watchdog stops NO-PROGRESS jobs" claim is a fifth-round contradiction.** NOPROG-FIX 21:52 prints "the separate noprog.timer watchdog DOES ot-heavy-stop NO-PROGRESS jobs" beside parent_deck at 93.6 h, two epyc9 s2close.queue jobs at 14.0 and 14.7 h, one at 13.0 h, t44 at 9.7 h, slw_hc2 at 7.7 h, slw_su_c__cl92142dac at 32.5 h, hub kv3_hg_v1p6 abstract_exact at 42.8 h (7 NO-PROGRESS rows). NOPROG-WATCHDOG 20:00 prints "Not cancelled (lane-own kit, COORD 11-22)". R60-D16, R61-D15, R62-D18, R63 item 35. EXTRACTED. Owner: NOPROG-FIX-1115.
41. [M] **Plateau rule v2 is still report-only and still names the wrong class.** PLATEAU-ACT 21:16: kv3_pv_v5e CANCEL-ELIGIBLE at 54 violations over 3.1 h "report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live)" = the known strap class; FLEET-WATCH 21:47 cancelled kv3_pv_v5n by a different watchdog (DRT-PLATEAU 1415 violations). Two cancel mechanisms disagree on the same family. EXTRACTED. Owner: PLATEAU-ACT.
42. [M] **Notices go to stood-down lanes.** "[redirect] KV-PVPC -> KV-LANE (stood down)", "KV-INT-R3 -> COORD (dead lane)", "KV-HG -> KV-LANE (stood down)" in PLATEAU-ACT and SMELL-WATCH. SMELL-WATCH renders on hosts that fail the floor ("render host-unfit"). R63 item 73. EXTRACTED. Owner: SMELL-WATCH, PLATEAU-ACT.
43. [M] **"Launch gate" advice still prints a ? column.** FLEET-OPS-R 21:52 table: "? / ?" in the threads and memory columns for epyc10 and every host; R63 item 43. EXTRACTED. Owner: FLEET-OPS-R.
44. [M] **PLACE-S81-LEAF still prints the table header as the overflow.** 21:51: "PSL_GRT_FINAL Layer Resource Demand Usage (%) Max H / Max V / Total Congestion OT layer overflow final: total" for st28, st3, st31, st34, st35 arms. R63 item 41, R62 item 38. EXTRACTED. Owner: PLACE-S81-LEAF.
45. [M] **GAP first-blocker text for dead rows still points at watcher logs.** kv3_hub_Eo "STALE KIT, not killed" and hub_C "CTS rc 0, parked by hold" are in KV-DEAD-TRIAGE 20:51 as "mislabelled" rows: GAP labelled them DEAD. 23 KV rows state DEAD, three of them are not. EXTRACTED. Owner: GAP-AUDIT.
46. [M] **The strap trim gate is relative and the new hook is untested on a live kit.** KV-PV-TRIM 21:43 proposes option 2 (pre-mode trim of 5_1_grt.odb) for pv_v1e because 2_4 is still running and the chain file would race; the hook file KV-PV-TRIM-pg_strap_hook_v1e.tcl is on the hub; KV-PV3E-F8 arm B uses the same hook on pv_v3e (planted 19:19). Residual M7 / M6 "Rect Only" rows after the trim are not stated as router DRC > 0 (R63 item 44). EXTRACTED. Owner: KV-PV-TRIM.
47. [L] **The epyc14 `.no_stage2` writer is still unidentified; here is what is ruled out.** 62 files under kw43-wave-1109n/.../33aebeb712 (18 dirs) rewritten at 05:23:11, 05:33:11, 05:43:11 UTC (S81-COL-LANE 05:50); the observe-only sampler saw a new ssh session and `ot-delete --dry /srv/.../33aebeb712/item...` at 05:43:10.9. RE-MEASURED on the hub: not keep_renew.py (it writes .ot-keep-until only; */10 at minutes 0, 10, 20), not stage2_scan.py (only reads .no_stage2; ot-stage2-scan runs every 15 min), not ot-auto-clean (30 min), no hub script under ~/bin, ~/.local/bin, rt/current/tools/fleet or fleet-ops-r contains the string. The minute-3 offset matches no hub cron line. Candidates left: a remote driver on another host, or a lane loop (the sudo python3 stdin script that runs every 10 s on epyc10 is unattributed too). The guard's 15-minute rule blocks 18 deletes (about 230 GB: 13 RELEASE ~140 GB plus KEEP-5 archived ~83 GB, S81-COL-LANE). ESTIMATE on the candidates. Owner: OPS-LANE (inotify/auditd for one 10-minute cycle).

### D. Wrong tracks

48. [H] **The routing focus stopped the HEAD and QC sign-off repairs while sign-off scope is HEAD and QC.** HEAD-DRC-C 20:47: "DEFERRED (no new ECO/reroute/rebuild launched)" for hd_host_e, hd_mesh, hd_serdes; QC-HEAD-LANE 21:00: E repair "not started: owner focus is routing; I start it when COORD says repairs may resume". The repairs are 32-64 GB jobs (R62-D17 / R61-D13) on epyc7 and epyc13. 118 of 195 signed HEAD+QC units fail DRC (item 19); 0 repaired today besides dchn (real 28 -> 0, HEAD-DRC-C 15:4x) and host_e 10 -> 5. ESTIMATE: 118 repairs in 17 days = 7 per day. Owner: COORD (state in one line that DRC repairs of signed HEAD/QC units run), HEAD-DRC-C, QC-HEAD-LANE.
49. [H] **No lane owns the QC die.** QC-DIE-LANE last post 12-13 03:07; QC-HEAD-LANE 21:00: "QC-DIE-LANE is not reachable from this lane (no transcript)"; FAIL-ROUTE class f6f8584378 on QC-DIE-LANE open 9,490 min (6.6 days) with a 30 min ACK rule; DIE-QC prints "exported 2004 tiles, region.odb deleted 1164" every 30 min since 12:11 PST (nine hours), nothing else; the last QC ATTEND row (1 unit) belongs to ATTEND (12-10). QC-DIE-BIND covers bind only. EXTRACTED. Owner: propose new lane QC-NEXT (see section 4).
50. [H] **No lane owns HEAD die work.** DIE-ASSEMBLY prints the same WATCH line hourly (T4kit newest log age 161,563 s = 44.9 h; "FT4 chain failed Sat Dec 12 08:59:04 UTC"; T3cut done 778 / 851 / 851 / 2); HEAD-FIX last post 12-12 02:03; PLACE-HEAD 12-12 18:56. The R63 decision 23 (a status line with a result) not met. Die-level route + merged scan: 0 of 2 dies. EXTRACTED. Owner: HEAD-FIX, DIE-ASSEMBLY; propose DIE-LEVEL-ROWS.
51. [H] **The die-level reset / relay / abstract rows have no lane.** BLOCKERS die rows DIE-RESET-AND-RELAY-STATIONS-ARE-STANDINS (HEAD standin_flops 465,858, reset spine not bound, TRUE), DIE-VIEWS-ARE-ABSTRACTS-NEVER-COMPARED-TO-REAL-DB (HEAD closed_views 26 of 27, hd_lep0N missing), DIE-SHORT-SCAN-ON-UNROUTED-OR-ABSTRACT-DB, DIE-CLOCK-PLACEHOLDER-NO-LEGAL-SITES, PRIVATE-WIDENED-KITS-NOT-ASSEMBLABLE, GRT-USAGE-TABLE-INT32-OVERFLOW: all with 12-12 02:48 UTC re-measurements and no mover (R63 item 78). Sign-off at die level needs these. EXTRACTED. Owner: propose DIE-LEVEL-ROWS.
52. [M] **S81 and KV sign-off lanes have no result.** S81-SIGNOFF-OTHER-LANE: the dated status in the tail is 12-13 03:15 PST (eng__t1 hold -96.57 ps, 87 of 117 databases fetched, 9 of 55 swept); the newest paragraph is a finished fetch (55 of 55 verified). Owner 12-12 "start sign-off lanes for S81 and KV". EXTRACTED. Owner: S81-SIGNOFF-OTHER-LANE, KV-SIGNOFF-LANE.
53. [H] **Stage 2 under the routing focus produced the only sign-off candidate in three days.** AUTO-CLOSE 21:33 dp_ot_s81sl_kv_leaf__t5: TT -35.18 >= -42, internal FF hold 0, after a SIGKILL (rc 137) in one step and a stale-guide crash in another; the post above it shows another stage-2 unit (kv3_hg s2close) failing "insert failed (rc 1)" with TT -1574 ps and 9,563 setup ends (stale global-route guide RSZ-0074). Owner rule says routing first; the evidence says stage 2 on near-passing units is the only thing that moves the signed count. ESTIMATE on the trade. Owner: COORD, AUTO-CLOSE2.
54. [M] **Row families keep launching after being measured wrong.** rs__t6 (S81-SVC-EXEC 21:53): placement overflow rises again at iter 410-443, HPWL 5.6e7 -> 1.93e8 (3.36x), a late timing pass re-spreads at 5.27 % utilisation, min feasible density 0.06 vs target 0.5; R63 item 37 (iteration cap that counts routability restarts) not implemented. EXTRACTED. Owner: S81-SVC-EXEC, S81-SVC-FIX.
55. [M] **hg_v1p2 is in its fourth arm.** T1 (0.5, TOOLPLACE 1) GRT 1293 >= 1000 LOCAL-DENSITY; SMELL-WATCH 21:30 sees overflow 1444 at iteration 10 on epyc7; the 0.35 arm is running (KV-HG-EXEC 05:41 UTC) and a T4 channel-widen row follows. hg_v1p2 was memory-killed twice earlier (R63 item 96). EXTRACTED. Owner: KV-HG-EXEC.
56. [M] **pv_v2ne destack is measured useless and still runs.** KV-PV-FLOORPLAN 20:36: placed hot tile ratio 0.428 vs 0.414 original; v1 passes at 0.559; COORD proposed the stop; KV-PV-DESTACK has to confirm. R63 decision 7. EXTRACTED. Owner: KV-PV-DESTACK.
57. [M] **The PG connectivity check is a 2-18 h single-threaded step on every KV unit.** KV-LANE 21:17: so_3367684_pg_86742, 54.7 GB, 100 % CPU, for the PG connectivity of r8c6505067_rb1 s2close; the pv_v6e PG on an 8.8 M instance database "2+ h". A parallel or incremental PG check would shorten every KV closure. ESTIMATE on the saving. Owner: KV-STRUCT-TOOLS.
58. [M] **S81 hot spots on q6c are solved by cuts that grow an edge band while the hot boxes are interior (R63 item 54)**; the t57 row (q6c 1753.92 wide) was replaced by "bind the PLAIN plan 1546.56 x 1226.88" by COORD at 06:10 UTC: the row plans change under the lane. EXTRACTED. Owner: S81-T9-BIND.

### E. Stuck, duplicate, ownerless, conflicting

59. [H] **65 of 107 open units have no job (S81 42, KV 23)**, up from 59 of 111 at R63. GAP states: S81 DEAD 42 / RUNNING 18, KV DEAD 23 / RUNNING 23, QC RUNNING 1. Classes: ROUTED-DB-NO-EXPORT-RECORD 15, DEAD-AFTER-CTS-GRT-OVERFLOW-STOP 15, ROUTED-DB-NO-RECORD-ECO-RUNNING 12, RUNNING-IN-GRT 11, RECORD-BOUND-NOT-ROUTED 9; 82 of 107 rows "same" as the previous run. Fifteen routed databases wait for an export record. EXTRACTED. Owner: COORD, OPS-LANE (the 15 exports).
60. [H] **Four failure classes were never acknowledged.** FAIL-ROUTE-1115: eedcaf464c (col_h10_r1__t1__cld01bb4ae, 12-12 23:48) and e938610186 (ot_s81sl_leaf__t75, 12-12 23:49) NEEDS-LANE to COORD 12-13 00:18-00:19 with no ack (both units are counted since, so the classes are stale); f6f8584378 open 9,490 min on QC-DIE-LANE; 958ddd525b open 7,920 min, passed along four owners (S81-RECORDS -> S81-LANE -> S81-DSDV-EXEC). The relay is fine; nothing reads its output. EXTRACTED. Owner: COORD.
61. [M] **Stale or orphan live runners with owners that do not post.** parent_deck (ATTEND, last post 12-10) 93.6 h; two epyc9 kits owned by S81-DISPATCH eco_t12le and eco_t12 (13-14 h, NOPROG 19:15 / 20:00 notices, no answer); slw_su_c__cl92142dac (QC-HEAD-LANE) 32.5 h; hub kv3_hg_v1p6 abstract_exact 42.8 h on the hub; r8c6505067_rb1 run_kit.sh pid 4043074 orphaned (ppid 1, 1 d 3 h) kept alive for the PG step by KV-LANE. OPS2 asked the owners at 19:06-19:08; no "OPS2 STOP" was posted. R63 items 65-67. EXTRACTED. Owner: OPS2.
62. [M] **ORPHAN-WATCH lists 211-237 h processes every hour and nothing stops them.** 21:17: NETPIPE (epyc9 x5, epyc10 x2, 237 h), PG-AUDIT (epyc7 x5, 232 h), PV-JSRC, TOOL-SINKLAT (epyc7), CONG-ARCH (231 h). The file is 2.2 MB. R63 item 75. EXTRACTED. Owner: ORPHAN-WATCH, COORD.
63. [M] **Stale fleet-live entry has no named tool.** KV-LANE 21:17: r8b2213035_rb1 is dead (no process, no container) but its dirs on epyc10 stay because of a stale delete-liveness entry "not mine to edit by hand; name the proper tool". R63 items 80, 93. EXTRACTED. Owner: OPS-LANE.
64. [M] **hub_Wi place has run 3_1 -> 3_3 for two hours on a 3.9 GB tree with nothing else changing** (KV-AREA-R59 disk lines 05:17-05:53 UTC: kitwork 3,931 MB, log 3_3_place_gp unchanged); no NOPROG row yet. ESTIMATE. Owner: KV-AREA-R59.
65. [M] **Duplicate arms on one unit.** pv_v3e runs as arm A (epyc9) and arm B (epyc7) at the same time (KV-PV3E-F8 19:19), KV-DEAD-TRIAGE asks KV-LANE to keep one; pv_v1e has a floorplan-fixed arm and a relaunch; hg_v1p2 has T1 original and a 0.35 private copy. Each is a deliberate A/B but the stop rule for the loser is not written. EXTRACTED. Owner: KV-LANE.
66. [M] **Lanes that post and are not on the lane list.** Posts since 15:54 PST come from S81-DIE-BIND-LANE, S81-CODEX-LEAVES, S81-SIGNOFF-OTHER-LANE, S81-DSDV-EXEC (19:24), S81-COL-EXEC (18:18), OPS2, OPS3, KV-STRUCT-TOOLS, KV-PV-DESTACK, KV-PV3E-F8, KV-PV6-FRESH, KV-DEAD-TRIAGE, QC-HEAD-LANE, HEAD-DRC-C, MERGED-DRC-2, SIGNED-DRC-SWEEP2, QC-CBF-EXEC, F5-S81-COLUMNS-FABLE, S81-DISPATCH; and the lane list holds ids with no post for 1-3 days: S81-WIDEN-BIND, PLACE-S81-SVC, PLACE-HEAD, KV-PVPC, S81-RESUME, S81-COLMERGE, COL-CREDIT, STACK-TOOLS, AUTO-CLOSE2, DIE-S81-KV, RECORDS-HYGIENE, HEAD-FIX, FLEET (acc4ad..., last post 12-07; FLEET-OPS-R posts instead), QC-DIE-LANE. "S81-SVC-EXEC" posts at 21:53 while the roster says S81-SVC-FIX. The roster and the posting set differ by about 20 names; GAP live_owner shows 5 lanes only. Owner: COORD (roster).
67. [M] **The S81 child-view gap is open.** Five counted S81 child views and one QC view with no live copy at a staged path (R63 item 77); no post names an owner today. NOT RE-CHECKED today; no evidence of change in the tails. Owner: S81-LANE, QC-HEAD-LANE.
68. [M] **KV hub_Eo, hg_v1p2 and sys_c are still OUTLINE-MISMATCH withdrawn rows** (TALLY blockers: 1278.72 x 1520.64 vs 3818.88; 1278.72 x 1676.16 vs 3818.88; 2160 x 1036.8 vs 4320); the sys_c hold is on (OPS2 bd1e258a); hub_C CTS finished (rc 0, 834 MB, parked by hold, 2160 wide on a Codex repaired.odb). EXTRACTED. Owner: KV-AREA-R59.
69. [L] **HOST-WATCH repeats alerts in bursts.** Six identical "HOST-DOWN epyc10 since 05:41 UTC" lines in two minutes (21:42-21:44), three to five duplicates earlier; epyc10 sshd refused banner exchange to KV-LANE at 21:17 under load 156. Owner: HOST-WATCH.

### F. Wasted capacity, agents included

70. [H] **epyc13 is idle for the fifth review.** RE-MEASURED 22:00: load 6/96, MemAvailable 898 GB, scratch2 760 GB free (90 %); FLEET 21:40 load 10.9; load before was 18-37. Meanwhile epyc9 is at 138/96, epyc10 80-156/96, epyc7 95/96, epyc8 81/96. The only new work on epyc13 is S81-SVC-DSDV-LANE's rs__t2_att tree copy and S81-LEAF-EXEC's t30 pad loop (one job). EXTRACTED / RE-MEASURED. Owner: COORD, FLEET-OPS-R.
71. [H] **epyc9 and epyc10 are overloaded and are being killed.** epyc9 load 138/96 (RE-MEASURED), 187 GB MemAvailable; epyc10 load 155/96 at 21:40, 28 kills at 05:02-05:42 UTC (item 4). "One big job per host" is not enforced: epyc7 ran 22 containers (S81-LANE 05:35 UTC). Owner: FLEET-OPS-R, COORD.
72. [H] **Disk floors are crossed on five hosts (RE-MEASURED 22:00).** intel3 scratch2 0 G free (100 %; DISK-RATE 21:13: 22 GB, falling 75 GB/h, floor in 0.0 h; ot-disk-autoprune.service still failed, UNIT-FAIL 21:25); epyc7 scratch2 131 G (floor 150; falling 31 GB/h at 21:13); epyc8 177 G (alert below 200); epyc14 160-189 G (alarm below 600); hub scratch2 93 G (gate 100 for the rt sync; FLEET said "back above 100" at 21:28). Root devices (ROOTSCR 150 GB reserve): epyc9 / 146 G (below), epyc8 156 G, epyc10 153 G (scratch3 sits on the same device, KV-HG-EXEC generates kits there), epyc7 205 G, epyc13 298 G, intel3 423 G. EXTRACTED / RE-MEASURED. Owner: OPS-LANE, FLEET-OPS-R.
73. [M] **Jobs wait on a few GB.** KV-PV6-FRESH kit_rtl BLOCKED 33 min on the default --disk 60 (epyc10 86 GB free then); KV-HG-EXEC T2 gen blocked 25 min; KV-AREA-R59 bind_pv3 in PIN-WAIT (39 GB < 50 GB floor) until 05:17 UTC; KV-PC-A1 stopped r877307f5d on epyc14 at 88 GB free and relaunched on epyc10 (602 GB free, 389 GB admitted). The default --disk 60 is not a measured value (KV-PV6-FRESH: a pv_v6 kit is 4.4 GB). R63 item 80. EXTRACTED. Owner: FLEET-OPS-R.
74. [M] **FLEET advice still contradicts itself.** FLEET alarms "epyc8 BELOW 200 GB: stop new launches on epyc8 (queue them on epyc7/epyc14)" every 10 min with epyc7 at 131-141 G (below its own 150 floor) and epyc14 under 600; COORD 21:44 "Nothing paused by me ... the auto-hold of S81 stage-2 leaf containers starts only under 150 GB" (owner 12-13: no pause mechanism; R63 item 95 / decision 22 not done). EXTRACTED. Owner: FLEET-OPS-R.
75. [M] **The lane quota alert is alert-only and 35 GB/h is normal.** FLEET-OPS-R 21:50: KV-HG-REBUILD on epyc14 wrote 35 GB in the window (quota 150 GB per 6 h or 30 GB burst). KV-HG-REBUILD kits on the hub write 14 GB/h (DISK-RATE intel2 21:52; floor 50 GB in 3.4 h) for non-routing hg closes. EXTRACTED. Owner: FLEET-OPS-R, KV-LANE.
76. [M] **Repeating writers burn disk and attention.** CBC-RULES-1119: 17 identical "CBC-FALLBACK unsigned none" lines (05:17-21:17); DIE-ASSEMBLY 13 identical WATCH lines; DIE-QC 18 lines in 9 h; HOURLY-WRITEUP / OPS-WRITEUP "+0/+0" 13 times; SMELL-WATCH 3.5 MB; VIS-REOWN 8.1 MB; ORPHAN-WATCH 2.2 MB; CODEX-VISUAL-REVIEW 2.3 MB; the hub posts directory is 1.5 GB on a hub at 93 GB free. R63 item 86 / R62-D20 not done. EXTRACTED / RE-MEASURED (du). Owner: COORD.
77. [H] **Codex round 8 still runs with no agent and no harvest.** CODEX-VISUAL-REVIEW 21:46: "hour 24, 33 registered arms running, 3,934 finished, 33 candidates for owner gate, 60 blocked, no count credit"; R62 counted 33 candidates then too. Codex is out until Dec 18 21:59 (REVIEW-R64-codex stub): 4.9 more days. The lift covers records, not harvest; S81-CODEX-LEAVES last post 18:35. A python shadow_collect.py --watch on the hub has run for 29 days (2.5 M s). EXTRACTED / RE-MEASURED (ps etimes). Owner: S81-CODEX-LEAVES; propose CODEX-HARVEST (section 4).
78. [M] **Yield cannot be judged.** 8 routed adds in 6 h (6 new databases) against 66 post files written in the window and 117-147 containers; agent token use is in no file (R61-D21, R62-D24, R63-24 not done). ESTIMATE on the ratio. Owner: COORD.
79. [M] **OPS-LANE (387 KB of posts, the owner of drain, tally, marks, GAP overrides, disk culls) is still the single point.** OPS2 and OPS3 exist and posted; none of the drain, registration or tally items moved. Owner rule 12-11 (independent items get a lane). Owner: COORD.

### G. Disk, memory, safety

80. [H] **intel3 counted databases are at risk with 0 G free.** RE-MEASURED 22:00: scratch2 0 G; KV-PVPC writes 4 GB/h there; the host holds the pv_v3ne route that needed about 13 GB (R63 item 90). 801 GB memory idle on the host. Owner: OPS-LANE, FLEET-OPS-R.
81. [H] **The 150 GB sweep ignores keep markers while epyc14 sits at 160-189 G.** S81-COL-LANE 05:50: 18 deletes blocked by the .no_stage2 guard; 7.8 GB freed. epyc14 holds T3, the 851-tile HEAD cut and 2,004 QC tiles (FLEET). Input-holder registration is still manual (R60-D14). Owner: OPS-LANE.
82. [H] **Hub cannot promote tools while it sits at 93-100 GB.** rt sync gate is 100 GB; the hub was at 93 GB at 21:54 (RE-MEASURED); jobs run on at least four rt snapshots (4b7c77b174e9 in KV-PC-A1, 72d8cd5c in S81-SVC-DSDV-LANE, rt/current, f25a1116 and c128711e in NOPROG rows). kv_static_precheck.py "is NOT in rt snapshot 4b7c77b174e9 or rt/current" (KV-PC-A1 21:38), so the KV static precheck is not part of any kit gate. Owner: OPS-LANE, FLEET-OPS-R.
83. [H] **Unmerged work is growing again.** feat/kv-struct-tools (route_demand.py cut, OT_FWB rollback patch, pg_strap_trim hook; commits b001c69959b, bf2550dc3e9), q6d-stack13-g0 (local only), stage1_resume.py --priority fix, OPTC/OPTD/OPTF private. The central checkout has the 9 modified tracked files and ~80 stray files of the gitStatus given to this review. R63 item 100. EXTRACTED. Owner: COORD (merge lane).
84. [H] **S81-T9-BIND bind jobs run outside ot-run.** FLEET bigproc 21:30: bind.py bind q6d_cand.json (27.5 GB PSS, pid 2399021, parent bind_q6d.sh) in a login-session cgroup on epyc10 at load 155, "reported only, nothing stopped"; R62 decision 7 ("put the bind under ot-run") not applied. A bind outside ot-run is invisible to memory admission and to the earlyoom ranking. EXTRACTED. Owner: S81-T9-BIND, FLEET-OPS-R.
85. [M] **KV-PC-A1 ran into a disk wall and re-copied a kit across hosts.** 95 -> 88 GB in one minute on epyc14, stopped by exact id, tar|ssh to epyc10; correct handling, but registration lease 14 d on epyc10 plus the stale epyc14 copies deleted: the kit is the only copy. Owner: KV-PC-A1.
86. [M] **Earlyoom ranking prefers openroad with oom_score_adj 500-799 and --avoid fix.** An 86 MiB macro_place openroad was a victim only because of that bias (OPS-LANE 21:54). The 16 GB container cap and 192 GB die class remain a mix. R63 item 97. Owner: FLEET-OPS-R.
87. [M] **Hub git state.** Owner checkout pattern (R63 item 100) and the hub queue repo dependency (12-11 COORD rule b) are unchanged; not re-measured today. Owner: OPS-LANE.

### H. Die size and plan risk

88. [M] **S81 is 34.24 mm wide on the plan of record, past the recorded 34 mm limit, with no size line to the owner.** q6c 34240.32 x 25980.48 um (R63 item 102); q6d changes no outline (item 1), so the size does not grow from the layer decision; the pending row-growth requests (t29c y +69.12, t72 +181.44 um die note, t8b f662452b 34292.16 x 26118.72) would add to height (limit 28 mm, headroom 1.9 mm) and t8b to width (+52 um). Owner rule 12-08: S81 may exceed the reticle, report size. R60-D11 not recorded. EXTRACTED / ESTIMATE. Owner: COORD, DIE-S81-KV.
89. [M] **The composed S81 size after all pending growth is still not computed.** The compose step has no owner (R63 item 103). Owner: S81-T9-BIND.
90. [M] **KV: no size line follows the open area requests.** KV is 19.08 x 27.04 mm in the last reading (R63) inside 26 x 33; open asks: hg channel +17.28 um in 12 types, 3818.88-wide hg kits, 4320-wide sys_c / hub_C, pc register stage, pv_v3 band retry. KV may not exceed the reticle. ESTIMATE. Owner: KV-AREA-R59.
91. [M] **KV shrink is still pending:** 216 um per slot for 30 hops of 407-506 um against a 405 um reach, G0 31 errors advisory (R62 item 34, R63 items 38, 106); no tail mentions it. NOT RE-CHECKED today. Owner: COORD (owner question).
92. [M] **QC layouts marked for replacement: 47 (SUM line "LAYOUT TO BE REPLACED": S81 84, HEAD 1, QC 47, KV 43 = 175 of 772); each replacement can change an outline.** EXTRACTED. Owner: QC-DIE-BIND.
93. [M] **Stack values above M9 are invented.** "every value above M9 in stack13 is an invented assumption" (R63 item 108); q6d now sets M12-M13 PG and M10-M11 pitch 124 nm lattice errors (2 geometry lattice errors at first G0 run, fixed in the checker, S81-T9-BIND 20:41). Six old-stack units still count (SUM). EXTRACTED. Owner: STACK-TOOLS.

### I. Codex lanes

94. [M] **No Codex review for R60-R64.** REVIEW-R64-codex-1213.md is a stub ("Not produced: Codex is out until Dec 18 21:59"). This review is Sonnet (Fable limit down until Dec 16); the two-review premise is one review. EXTRACTED. Owner: COORD.
95. [M] **Codex-derived inputs sit inside Claude kits and the rule is silent.** Station candidates in DSDV kits, hg_v3's bind, hub_C placement from a Codex repaired.odb (KV-DEAD-TRIAGE 20:51: "2160 um wide on a Codex repaired.odb (not an allowed input)"). R63 item 112. EXTRACTED. Owner: COORD.
96. [M] **Round 8 has 60 blocked arms and 33 candidates with no gate reader.** See item 77. Owner: COORD.

---

## 2. Previous reviews: every item, done or not, with evidence

### R63 decisions (25) — receipts

| R63 # | Subject | Receipt | Evidence |
|---|---|---|---|
| 1 | S81 die layers: q6d as plan, size line, pad re-run list | PARTIAL | q6d_cand 90f4648d, G0 PASS, p_t6 bind rc 0, size line posted 19:06; full bind and pad list not done; checker patch not pushed (items 1, 3, 28) |
| 2 | Freeze row-growth kits | NONE | t29c, t72, t8b ordered at 06:10 UTC; t8g gen (item 2) |
| 3 | Plan of record S81 and KV; release or reject pv_v2, v2n, v6n, pc A1 | NONE / worse | nine-plus KV plans; "lineage pending" on 89415e5a and 04350c8a (item 30) |
| 4 | Export pv_v7 | NONE | KV-PV-TRIM 21:43 "wait for your word" (item 31) |
| 5 | PDN generator fix, one trim tool | PARTIAL | hook method on future kits; generator not changed; pre-mode trim for kits past 2_4 (items 46) |
| 6 | Stop sys_c attempt_4, wave hold | DONE | OPS2 19:37: stopped, hold bd1e258a committed, relaunch check |
| 7 | pv_v1e/v2ne/v4n/v4ne off the destack track | PARTIAL | KV-PV-FLOORPLAN measured; KV-PV-DESTACK stop not confirmed (item 56) |
| 8 | Open epyc13 | PARTIAL | two jobs; load 6/96 (item 70) |
| 9 | Cap epyc7 one big job per host | NONE | epyc7 22 containers, load 95/96 (item 71) |
| 10 | Disk within the hour (intel3 prune, hub, delete dirs with sha lists) | NONE | intel3 0 G, autoprune failed (item 72); OPS-LANE intel3 cull list 16:22 exists |
| 11 | Registration at enqueue | NONE | epyc14 releases blocked, registration manual (item 81) |
| 12 | Merge feat/kv-struct-tools and stage1_resume lineage | NONE | kv_static_precheck.py not in rt/current (item 82, 83) |
| 13 | Drain: sha inside scanner JSON; outline measured; origin label; OPTF live | NONE | OPS3 proposal not applied (items 22, 23, 35) |
| 14 | Lift consistency; pv5b02e93b note; no further column credit without deck | PARTIAL | OPS3 re-scan 0 hits; two more columns counted (items 16, 36) |
| 15 | cbf_q00_s2 plan line before counting | NOT FOLLOWED | counted 19:12; answer 21:42 (item 21) |
| 16 | Rulings on t32 / t67 | DONE | counted 20:11 and 20:41 |
| 17 | Name owners: t3, pvd8c0565f, bk_sel__t2, child views, Codex harvest | PARTIAL | t3 on S81-LANE epyc10 (global placement 2 h); pvd8c0565f counted 21:40; bk_sel, child views, harvest not (items 67, 77) |
| 18 | Stops by exact unit; OT_STAGE2_CLOSE=0 | NONE | OPS2 asked owners, no reply; parent_deck 93.6 h (items 40, 61) |
| 19 | Placement non-convergence gate; plateau exemption | NONE | items 41, 54 |
| 20 | Tally hygiene in one pass, new lane | PARTIAL | OPS3 exists for pad scans; w2104, hd_ctl_n, KV outline marks, kp4_dchn, t74, t44 unchanged (item 20) |
| 21 | Split OPS-LANE and KV-LANE | PARTIAL | OPS2, OPS3, KV-PV6-FRESH, KV-PV3E-F8 exist (item 79) |
| 22 | Remove epyc8 auto-hold; one floor table | NONE | item 74 |
| 23 | Status line from HEAD-FIX, DIE-ASSEMBLY, DIE-QC; owner date for S81 + KV sign-off | NONE | items 49, 50, 52 |
| 24 | Which stage-1 definition is the claim | PARTIAL | PUB now prints 616, 263, 255; no claim line (section 3) |
| 25 | Time zone and agent use per lane per window | NONE | items 11, 78 |

Score: 2 done, 10 partial, 12 none/worse, 1 not followed (R63: 1 / 11 / 11 / 1).

### R63 problem items (112) — grouped, with evidence

| R63 items | Status | Evidence |
|---|---|---|
| 1 (M12-M13 not executed) | DONE in plan, partial in bind | items 1, 3 |
| 2, 3 (growth before layers; three M9 examples) | NOT DONE / PARTIAL | item 2; rs__t6 now analysed (item 54) |
| 4 (sys_c chain) | DONE | OPS2 19:37 |
| 5-8 (diagnosis errors: via-only, destack, v12, pv_v6 regex) | DONE (corrected) | KV-PV-TRIM hook bands; KV-PV6-FRESH regex `(?:q|r)`; v12 acknowledged |
| 9, 16, 24, 25, 36 (pv5b02e93b note, w515 sha, waivers) | PARTIAL | items 20, 36 |
| 10-13 (BRIEF figures, t3 stops, stamps, GAP/tally mix) | NOT DONE | items 9-11 |
| 14, 15, 17, 18 (Codex lift by hand, label, pins scan, outline row) | NOT DONE | items 22, 23, 35 |
| 19 (cbf plan fork) | PARTIAL | item 21 |
| 20, 21, 22 (DRC unlooked, sweep progress, reconcile) | PARTIAL | S81/KV moved, HEAD/QC not (items 17, 18, 20) |
| 23 (hd_ctl) | CHANGED SILENTLY | item 20 |
| 26, 27 (KV outline rule, plan identity) | NOT DONE | items 30, 68 |
| 28 (columns) | NOT DONE | item 16 (205) |
| 29 (strict stage 1) | PARTIAL | PUB prints 616 and 263; no claim |
| 30, 31 (unscanned, pad gate) | NOT DONE / worse | items 28, 29 |
| 32 (owed from R62: t74, t44, kp4_dchn, aliases, 62 no record id, 64 empty DRC cells, 741 outline) | NOT DONE | item 22 (62, 64, 746) |
| 33 (any-plan source) | NOT DONE | item 32 |
| 34 (signed flat) | NOT DONE | item 33 |
| 35, 36 (watchdog claim, plateau v2) | NOT DONE | items 40, 41 |
| 37 (placement gate) | NOT DONE | item 54 |
| 38 (shrink G0) | NOT RE-CHECKED, no change seen | item 91 |
| 39, 40 (GAP owner and first_blocker) | NOT DONE | items 10, 45 |
| 41 (PLACE-S81-LEAF header as overflow) | NOT DONE | item 44 |
| 42 (old local records scanner) | NOT RE-CHECKED | - |
| 43 (FLEET "? / ?") | NOT DONE | item 43 |
| 44, 45, 46 (trim gate, three trims, generator) | PARTIAL | items 46 |
| 47 (zero trimmed pv counted) | NOT DONE | item 31 |
| 48, 49 (density arms, halo-clear) | PARTIAL | item 55 (hg 0.35 supported) |
| 50, 51 (wrong-outline svc kits, three S81 plans) | PARTIAL | q6c.base (3f554b07) now the lane reference; q6d added as fourth; no COORD line |
| 52, 53 (DSDV t5b, no DSDV routed database) | NOT DONE / conflicting | item 8; t9 arm A stopped, arm B built (S81-DSDV-EXEC 19:50) |
| 54 (row-growth plans) | PARTIAL | item 58 |
| 55 (Claude t36 vs Codex) | NOT RE-CHECKED | S81-CODEX-LEAVES last post 18:35 |
| 56 (GRT hold-repair loop) | NOT RE-CHECKED | - |
| 57 (t32, t67 export) | DONE | counted |
| 58 (gunit__t1) | RESULT, decision open | item 34 |
| 59 (pc A1 lineage) | NOT DONE | item 30; r877307f5d relaunched on epyc10, r8f64f1de3 waits |
| 60, 61 (pv_v3 band, fresh pv_v6 own lane) | PARTIAL / DONE | KV-PV6-FRESH, KV-AREA-R59 fixpv3 |
| 62 (stage 2 under routing focus) | NOT DONE (and see item 53) | AUTO-CLOSE still fires |
| 63 (HEAD and QC die work) | NOT DONE | items 49, 50 |
| 64 (59 of 111 no job) | WORSE (65 of 107) | item 59 |
| 65, 66, 67 (silent jobs, pvso_entry__t2, hub clients) | NOT DONE | item 61 |
| 68 (pv4cfde03b, pvd8c0565f) | PARTIAL | pvd8c0565f counted; pv4cfde03b waits "die_bays FAIL real or artifact" (S81-COL-LANE) |
| 69 (pve3ab90e7) | PARTIAL | routed, merged DRC running, lift waits (item 15) |
| 70, 71 (bk_sel__t2, t3 ownership) | PARTIAL | t3 on S81-LANE |
| 72 (sle_ctl) | NOT RE-CHECKED | QC-HEAD-LANE 21:00 lists E repair; ATTEND owns the last QC row |
| 73 (notices to dead lanes) | NOT DONE | item 42 |
| 74 (ECO-handoff for strap class) | NOT RE-CHECKED | PLATEAU-ACT still hands off |
| 75 (orphans) | NOT DONE | item 62 |
| 76 (S81-SIGNOFF-OTHER-LANE) | NOT DONE | item 52 |
| 77 (child views) | NOT RE-CHECKED | item 67 |
| 78 (BLOCKERS die rows) | NOT DONE | item 51 |
| 79-83 (epyc13 idle, disk blocks, epyc7 overcommit, load, FLEET advice) | NOT DONE | items 70-74 |
| 84 (Codex round 8 harvest) | NOT DONE | item 77 |
| 85 (stops freed memory only) | NOT RE-CHECKED | - |
| 86 (repeating writers) | NOT DONE | item 76 |
| 87 (OPS-LANE, KV-LANE single points) | PARTIAL | item 79 |
| 88 (yield) | NOT DONE | item 78 |
| 89 (stage1_resume --priority) | NOT DONE | KV-PV-DESTACK 20:36 still passes the explicit ot-run line |
| 90-93 (intel3, epyc14/epyc9 under 150, hub promote, hub writers) | NOT DONE / worse | items 72, 80-82 |
| 94 (deletion sha lists) | PARTIAL | intel3 cull list 16:22; epyc10 deletions unattributed (item 13) |
| 95 (epyc8 auto-hold) | NOT DONE | item 74 |
| 96, 97 (memory kills, caps) | WORSE | items 4, 6 |
| 98 (floor table) | NOT DONE | item 72 |
| 99 (258 awaiting pack) | 262 now | PUB "exported awaiting pack 262" |
| 100, 101 (unmerged, TCL hook lesson) | NOT DONE | item 83 |
| 102-108 (die size, plan, KV, stack) | NOT DONE / PARTIAL | items 88-93 |
| 109-112 (Codex) | NOT DONE | items 77, 94-96 |

### R62 and R61 items still open

| Item | Status | Evidence |
|---|---|---|
| R60-D13 one floor table, R60-D14 automatic registration, R60-D24 agent token use | NONE | items 72, 78, 81 |
| R61-D8 OPS-LANE queue (live drain check, w515/w2104, hd_tile mark, 30 unscanned named, outline column) | NONE / PARTIAL | drain not live; unscanned 37 unnamed; outline 746 empty (items 22, 23, 29) |
| R61-D16 hub cull list with shas | PARTIAL | intel3 list posted; hub / epyc10 not (item 13) |
| R61-D18 columns through the merged deck (AUX.2, witness patch) | PARTIAL | first column through MERGED-DRC-2 running (item 16) |
| R62 items 1-4 (publish proven beside unknown; sweep restart) | PARTIAL | PUB shows split; sweep stalls on HEAD and QC (item 18) |
| R62 item 9-10 (live Codex check, OPTF) | NONE | items 23, 35 |
| R62 item 11 (export seven dead KV databases) | NONE | 15 databases wait for records (item 59) |

---

## 3. Rates against Dec 31

Time left from 12-13 22:10 PST: 17.1 days to the start of Dec 31, 18.1 days to its end. Need = open / 17.1 (ESTIMATE); achieved = EXTRACTED from CC (net per day).

| Measure | Now | Target | Left | Need / day | Achieved | Verdict |
|---|---|---|---|---|---|---|
| Stage 1, four dies (exported route) | 772 | 878 | 106 | 6.2 | +80 (12-10), +32 (12-11), +17 (12-12), +28 net (12-13: 35 adds, 7 withdrawals); +8 in the last 6 h | On paper reachable at the recent rate; 65 of 107 open have no job |
| Stage 1, S81 | 415 | 474 | 59 | 3.5 | +19 net (12-13 to 18:44, R63) | At risk: 38 of 59 are svc (22) and DSDV (16) with no routed database of the family; leaf rows wait for q6d full bind |
| Stage 1, KV | 131 | 177 | 46 | 2.7 | +4 net (12-13) | Reachable if the pv strap trim exports (28 pv units one class); 7 pc units on lineage; 6 area |
| Stage 1, QC | 194 | 195 | 1 | 0.06 | +1 (cbf_q00_s2) | One open row owned by an ATTEND that last posted 12-10; counted row is on a private plan fork |
| Stage 1, HEAD | 32 | 32 | 0 | - | 0 | Unit level done; hd_lep0N old stack owed |
| Stage 1 without columns | 567 | 878-205 = 673 | 106 | 6.2 | not tracked | Same open set |
| Stage 1 under the pad gate | 616 | 878 | 262 | 15 | not tracked | 156 S81 leaves need the pad loop; q6d may reset it |
| Stage 1 clean, no mark | 263 | 878 | 615 | 36 | not tracked | Not reachable; decide which definition Dec 31 uses |
| Signed (timing), HEAD + QC | 195 | 227 | 32 | 1.9 | 0 for 2.9 days | Not on track |
| Signed, DRC not failing, HEAD + QC | 77 | 227 | 150 | 8.8 | 0 (HEAD/QC sweep unchanged) | Not on track |
| Signed, DRC proven, HEAD + QC | 54 | 227 | 173 | 10.1 | 0 | Not on track |
| Signed (timing), four dies | 401 | 878 | 477 | 28 | 0; one candidate (kv_leaf__t5) | Not reachable |
| Signed, DRC not failing, four dies | 255 | 878 | 623 | 36 | +16 proven in 3 h (sweep) | Not reachable |
| Signed, DRC proven, four dies | 103 | 878 | 775 | 45 | +16 in 3 h (S81, KV sweeps) | Not reachable; sweep rate would need to hold 18 days |
| Die-level route + merged scan | 0 of 2 dies (HEAD, QC) | 2 | 2 | - | no post | Not on track |

Per-die required rate summary (stage 1 / signed HEAD + QC DRC non-failing): S81 3.5 / -, KV 2.7 / -, QC 0.06 / 7.8 (QC DRC non-failing 62 of 195, 133 left over 17.1 d = 7.8), HEAD 0 / 1.0 (HEAD 15 of 32, 17 left over 17.1 d = 1.0). QC is the sign-off bottleneck: 104 signed units with real markers and no mover.

Replication outlook per die (ESTIMATE; facts as cited):
- **HEAD**: the closest die. Units routed 32/32, signed 29; open: hd_lep0N (old stack, its sign-off client was earlyoom-killed), 14 signed units with real markers (HEAD-DRC-C has real work: dchn 28 -> 0, host_e 10 -> 5, mesh 12 real; deferred by the routing focus), die-level T4 chain dead 45 h. Needs: repair rate 1 per day and one die-level lane.
- **QC**: 194/195; 104 of 166 signed fail DRC; two repairs finished long ago wait for a record; cbf_q00_s2 counted with 9 real markers on a private plan; QC die has no lane; tiles static. Needs: a QC-NEXT lane with a repair throughput target of 8 units per day.
- **S81**: weakest. 205 columns with no valid deck and one 0/92 PG finding (two columns, more possible), 156 leaves outside the pad gate, 38 service / DSDV types with no routed database of the family, a die plan that has just moved to M12-M13 and still needs the full bind, a pad re-run list, and row-growth rows still being cut on top. If q6d binds clean and leaf types close at M9 (two 12-10 data points: t6 GRT overflow 256, t57 0 violations), S81 stage 1 can rise by 3-5 a day; service / DSDV need their examples first.
- **KV**: best replication prospect: one strap class covers about 20 pv units and the hook / pre-mode tool exists; pv_v7 and pv_v2 are ready; blockers are plan lineage, the one-word export order, earlyoom kills on epyc10 and 28 pv rows on one lane. KV-PC (7) needs lineage; KV-AREA (6) needs size.

---

## 4. Decisions COORD should take now, with lane assignments

Assignments name existing lanes first (ids in the roster below); new lanes only where no mover exists.

1. **Say one line: DRC repairs of signed HEAD and QC units run alongside routing** (they are 32-64 GB jobs). HEAD-DRC-C, QC-HEAD-LANE resume; target 7 per day. (items 19, 48)
2. **Create QC-NEXT** (new lane; independent work, no mover): own the QC die (tile status, cbf_q00_s2 plan decision nsstride2 vs widen43+tapfill, the 104 DRC repairs, the 47 layout replacements, the last open QC row). Retire the DIE-QC disk line. (items 21, 24, 49, 92)
3. **Create DIE-LEVEL-ROWS** (new lane): the six BLOCKERS die rows (reset / relay stand-ins, abstracts vs real databases, die short scan, clock placeholder sites, widened-kit assembly, GRT usage table), HEAD first (T4 chain dead 45 h). HEAD-FIX and DIE-ASSEMBLY post a result or are stood down. (items 50, 51)
4. **Create CODEX-HARVEST** (new lane): take the 33 round-8 candidates, the t36 GRT-at-24 database and the t5 pair through plan match, bind, pins scan, PG, export. S81-CODEX-LEAVES stays for the S81 leaves. (items 77, 96)
5. **Create TALLY-HYGIENE** (new lane, not OPS-LANE): outline column filled by a measured read, router-DRC empty cells, w2104 and hd_ctl_n rows, hd_ctl conflict, kp4_dchn, t74 re-read with its macros, origin column, 37 unscanned named, 62 no-record rows, any-plan derivation. (items 20, 22, 25, 29, 32, 35, 36)
6. **Export pv_v7 and the trimmed v2 now**; give the "word" in KV-PV-TRIM. State the KV plan of record (8357b39a) and a rule for the other eight shas in one COORD line; apply it to pv_v6 fresh (89415e5a), pc A1 (04350c8a), pv_v2, v2n, v6n. (items 30, 31) Owner: COORD, KV-PV-TRIM, KV-LANE.
7. **S81-T9-BIND: finish the q6d full bind under ot-run; push the checker patch (q6d-stack13-g0) through a merge; freeze t29c, t72, t8b row growth until q6d is sized; hand the pad re-run list to S81-LEAF-EXEC.** (items 2, 3, 28, 84)
8. **Earlyoom: act on OPS-LANE's options.** Throttle 30 GB `/w/c.tcl` jobs to at most 3 at once, make ot-run admit by measured peak, relaunch killed v1e after the burst, re-run the eight lost sign-off clients with named owners (S81-WIDEN-BIND st24, hd_lep0N, KV-PC r8ef700d7c, KV-PVPC r84d0332e1). Owner: FLEET-OPS-R, OPS-LANE, COORD for owners. (items 4-6)
9. **Use epyc13 now** (load 6/96, 898 GB, 760 GB disk): move the S81-DEAD-TRIAGE t5, KV-PV3E-F8 arm B, KV-PC-A1 r8f64f1de3, hg arms and the 15 export steps off epyc9 / epyc10; one big job per host. Owner: FLEET-OPS-R. (items 70, 71)
10. **Disk within the hour:** intel3 (0 G; fix ot-disk-autoprune, move the pv_v3ne route if it is still there), epyc7 (131 G), epyc9 root (146 G), hub above 100 GB (stop the hub hg abstract jobs by exact unit; trim the 1.5 GB posts directory). Owner: OPS-LANE, FLEET-OPS-R. (items 72, 80-82)
11. **Attribute the epyc10 +512 GB and the S81-T9-BIND/rows loss; find the .no_stage2 writer** with an inotify/auditd rule across one 10-minute cycle (next writes at :03:11, :13:11, ... UTC), then release the 18 epyc14 dirs by exact path. Owner: OPS-LANE, RECORDS-HYGIENE. (items 12, 13, 47)
12. **Resolve c1x t5b**: S81-DSDV-EXEC and S81-DEAD-TRIAGE one decision; stop the resume if the routecut forecast (>40,000) stands. Owner: S81-DSDV-EXEC. (item 8)
13. **Name an owner for each of the 22 units held by silent lanes** (COL-CREDIT 11, S81-WIDEN-BIND 10, ATTEND 1) and for the 15 routed databases waiting for export records; update the lane roster to the posting set. Owner: COORD. (items 37, 59, 66)
14. **Answer the standing questions**: S81-DIE-BIND-LANE die-level guide GRT (host and --mem), the lift on pve3ab90e7 (after MERGED-DRC-2), gunit__t1 m9_reservation (waive or reroute on q6d), S81 34.24 mm width (one line to the owner). Owner: COORD. (items 14, 15, 34, 88)
15. **Fix the checks that can pass without looking**: pins scan by embedded sha (OPS3's design), merged-DRC gate for records without corners / macro_libs (MERGED-DRC-2 patch), a PG gate that counts macro PG vias (S81-COL-LANE script into the tool), kit gen that checks tree completeness (rs__t2_att). Owner: OPS-LANE, MERGED-DRC-2, S81-COL-LANE, S81-SVC-FIX. (items 23, 25, 26, 7)
16. **Report the three definitions of stage 1 every time** (772 routed, 616 under the pad gate, 567 without columns, 263 clean) and say which one is the Dec 31 claim. Owner: COORD, OPS-LANE. (section 3)
17. **Stop silent jobs by exact unit** after one 30-minute owner window: parent_deck (93.6 h), the three epyc9 s2close.queue jobs, slw_su_c__cl92142dac, hub kv3_hg_v1p6 abstract_exact, pv2ne_destack, orphans in ORPHAN-WATCH. Fix the watchdog text. Owner: OPS2, NOPROG-FIX-1115. (items 40, 56, 61, 62)
18. **Retire the repeating writers** (CBC-RULES-1119, DIE-ASSEMBLY watch, DIE-QC disk line, HOURLY/OPS-WRITEUP +0/+0, duplicate HOST-WATCH, SMELL-WATCH renders on unfit hosts) and put the posts directory on a size cap. Owner: COORD. (items 69, 76)
19. **Merge** feat/kv-struct-tools, stage1_resume.py --priority, kv_static_precheck.py (into kit gen) and q6d-stack13-g0 via a clean worktree outside /tmp and /home local repos. Owner: COORD. (items 3, 82, 83)
20. **Require a time zone on every stamp and per-lane agent use per window.** Owner: COORD. (items 11, 78)

Lane roster (ids from the brief): PLACE-S81-LEAF aa015053fa15943ba, S81-WIDEN-BIND a59551a93e7971113, PLACE-KV acdb27707c54ff57f, KV-AREA a7721fd6e05af3124, PLACE-S81-SVC ad952e66977adc866, PLACE-HEAD acf211f229ab4fc71, KV-PVPC af248df0ddab492f9, S81-RESUME aed513059776dc769, S81-COLMERGE a75e14c75506e459e, COL-CREDIT affd94c22186a5ed6, FLEET acc4ad528c9cdbb20, STACK-TOOLS a53ef0855dd4cde7d, AUTO-CLOSE2 a0325253f62cdd228, DIE-QC a793d85ef2e3d28bd, DIE-S81-KV a6a4af799301847ec, RECORDS-HYGIENE add41988ab312d68b, HEAD-FIX a3450764fece48f84; live: KV-LANE a5cd0a13316dc060d, OPS-LANE a637ffd9d206a73a7, S81-LANE a092420680d3e203c, S81-COL-LANE aeec90cb2c240882e, S81-SVC-DSDV-LANE a4379739a43c9dda5, S81-DEAD-TRIAGE abaadba8bb32bdd21, S81-T9-BIND adca2c82e548eff2d, KV-PV-FLOORPLAN ae6ec1d429cac85a5, KV-PV-TRIM aef7d17d3e01ede04, KV-HG-EXEC af5bb06741a8e6e8c, KV-PC-A1 a9d5c5552a8291b4e, S81-LEAF-EXEC abdb17cadc25222ca, QC-DIE-BIND aa5493e99dfdf0fa9, S81-SVC-FIX a0f6704d1161b5f0c, KV-AREA-R59 ac50931791052b0ab.
Posting names with no id in the roster (item 66): HEAD-DRC-C, QC-HEAD-LANE, MERGED-DRC-2, SIGNED-DRC-SWEEP2, OPS2, OPS3, KV-STRUCT-TOOLS, KV-PV-DESTACK, KV-PV3E-F8, KV-PV6-FRESH, KV-DEAD-TRIAGE, S81-DIE-BIND-LANE, S81-CODEX-LEAVES, S81-SIGNOFF-OTHER-LANE, S81-DSDV-EXEC, S81-COL-EXEC, S81-SVC-EXEC, S81-DISPATCH, QC-CBF-EXEC, FLEET-OPS-R.

---

## 5. Limits of this review

- Hosts touched read-only: intel2 (files, crontab, timers, du, ps), epyc7/8/9/10/13/14/intel3 (df, free, uptime), epyc10 (journalctl, state dirs, delete manifests), epyc14 (ls, grep). Nothing was started, stopped or deleted. The owner checkout was not read (hook).
- My first copy of GAP-UNITS.tsv was the 18:20 file (the directory scp failed); I re-fetched the 21:20 file before using any GAP figure. Posts were read as 2.6 KB tails per file (66 files); the hub posts of HEAD-FIX, DIE-S81-KV, STACK-TOOLS, RECORDS-HYGIENE, AUTO-CLOSE2, KV-SIGNOFF-LANE have no text in the window, so "no receipt" means none in these tails. R63 items marked NOT RE-CHECKED were not tested today.
- Item 13: the 314 GB is a sum of file sizes in ot-delete manifests (jsonl.gz) and may miss deletes that wrote no manifest or counted sizes differently; the +512 GB is KV-AREA-R59's free-space readings, not a df I took. Item 12's rows/ loss time is a directory mtime.
- Item 47: the candidate list for the .no_stage2 writer is by exclusion of files I searched; hub scripts outside ~/bin, ~/.local/bin, rt/current/tools/fleet, rt/current/tools/autopilot, fleet-ops-r were not searched; the writer may run on another host.
- Item 26: two columns measured by S81-COL-LANE; the count of columns with the same pre-fix PDN is not known.
- Items 16, 37, 53, 71, 88: the arithmetic is mine (PUB / TALLY columns, CC dates, CC net per day); KV-DISPATCH and KV-PV as "silent" owners are inference.
- Rates assume 17.1 days; HBM is parked and excluded.
- Agent token use is in no file. This is one reviewer, Sonnet 5.5; the Codex half is a stub.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.

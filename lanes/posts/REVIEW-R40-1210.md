# REVIEW-R40 2026-12-10 ~16:00 PST (Fable-model read-only review; Codex R40 in REVIEW-R40-codex-1210.md). Condensed by COORD. Assignments sent 16:10 PST: A (checks that pass without looking: 1-18) SIGN-HQ/AUTO-CLOSE2/RECORDS-HYGIENE/TOOL-CHECKS/DIE-ASSEMBLY; B HEAD (19-27) DIE-ASSEMBLY/HEAD-FIX/PLACE-HEAD/HEAD-CTL; C QC (28-33) new lane QC-TILES + QC-GLUE/QC-TOOLS; D S81 (34-39); E KV (40-45) KV-PVPC/KV-AREA-HUB/PLACE-KV; F fleet (46-54) FLEET/RECORDS-HYGIENE.

# REVIEW-R40 (Fable-model, read-only) · 2026-12-10 ~16:00 PST

Basis: bundle rev40/hub only, no host read. EXTRACTED = read or recomputed from a bundle table/post; SAYS = a lane or COORD claim I could not cross-check in the bundle; ESTIMATE = my projection.
Headline (EXTRACTED, PUBLISHED-COUNT run 1210154102): signed 386 / routed 687 (S81 355, HEAD 32, QC 192, KV 108); clean routed no mark 311 (was 312 at R39 while routed rose 4); open 191 (+12 old-stack).
Rates (EXTRACTED, STAGE1-SERIES): routed 679 (11:41) -> 687 (15:41) = +8 in 4 h, all S81; QC, KV, HEAD +0. Signed 386 flat since 12-09 20:05 (19.6 h). KV routed 108 flat since 12-09 03:05 (36.6 h).
Need to Dec 31 (21.3 days): routed 191/21.3 = 9.0 units/day (9.5 with old-stack); S81 119 -> 5.6/day against 48/day observed (records backlog: 60 open units already have a final db); KV 69 -> 3.2/day against 0; HEAD+QC unsigned 47 -> 2.2/day against 0.
24 h projection (ESTIMATE): routed 700-715 (S81 only), signed 386-388, KV 108-111. Dies routed 0 of 4, dies signed off 0 of 2: unchanged.
R39 items (59): DONE 5 7 8 9 11 13 26 28 42 48 (10). PARTIAL 1 2 3 6 10 21 22 38 45 46 47 53 57 58 (14). NOT DONE 4 12 14 15 16 17 18 19 20 23 24 25 27 29 30 31 32 33 34 35 36 37 39 40 41 43 44 49 50 51 52 54 55 56 59 (35).

Format: problem | evidence | owner lane | next action.

## A. Checks that pass without looking
1. hd_serdes 7853 is SIGNED with "DRC 0" while two lanes measured 4 real markers on it | SIGN-HQ 14:26 "REAL 4 ... DRC 0 not met"; SIGN-HQ 15:27 "SIGNED; DRC 0 BOUND-RECEIPT (labelled statement receipt)"; HEAD-FIX screens 3 (EXTRACTED) | SIGN-HQ | Withdraw "DRC 0" until unit oth-ubuntu-3427889 (real iter-0 report) ends; the owner accepted the PG repair, not a waiver of the 4 markers.
2. Same record: face_guard / latch_swap "PASS recorded for a41b, not re-run"; clock, antenna, merged_gds_drc, io_hold_parent NOT RUN; drv FAIL | SIGN-HQ 15:27 (EXTRACTED) | SIGN-HQ, AUTO-CLOSE2 | A record with 4 NOT RUN + 2 inherited + 1 FAIL is "signed with marks", not swap-ready: print them as a column.
3. DIE-ASSEMBLY contradicts itself on serdes within 2 minutes | 15:28 "T3 ... SIX swapped types: hd_serdes 7853"; 15:30 table "hd_serdes ... NO under the count rule until the 4 real are waived/fixed" (EXTRACTED) | DIE-ASSEMBLY | State the rule T3 used; if serdes stays in, the die result carries the mark by name.
4. "808 spots re-sited" has no measurement behind it | Owner decision 12-09 says "808 spots re-sited"; HEAD-FIX: strict spot 808 of 1,321 FAIL; DIE-ASSEMBLY legalizer "0 hits / 0 re-sites"; DIE-ASSEMBLY 12-09 19:26 "0 not free of 1,320" (EXTRACTED) | HEAD-FIX, DIE-ASSEMBLY | The 808 exist only under the strict rule: publish the list, the 360 strap-only and what the other 448 are.
5. Strict spot check and legalizer disagree in both directions, so neither is a gate | wshim_rx 2876: strict 0/199 PASS, legalizer 37 hits / 37 re-sited; serdes: strict 808 FAIL, legalizer 0; turn_b: strict FAIL 1/77 (M7 wire on clk_t4), T2 line "0 re-sites" (EXTRACTED) | HEAD-FIX (list), DIE-ASSEMBLY (legalizer) | One spot list sha and one rule in both tools; print expected / inspected / hits.
6. Swap-ready criteria were relaxed between 14:00 and 15:30 without a rule line | 14:00 "only types signed + spot/classifier/bay clean"; 15:30 "legalizer finds a free bay within 150 um"; turn_a went in with classifier real 1 "= mark", mesh_e with strict FAIL 1/55 (EXTRACTED) | DIE-ASSEMBLY, SIGN-HQ | Write the criteria once in SIGN-HQ; list each waived criterion per type.
7. Legalizer test is declared vacuous for every type with no candidate | DIE-ASSEMBLY 15:30 "legalizer test vacuous (tree built on their maps)" (EXTRACTED); "0 of 1,821" is SAYS (COORD brief, not in bundle) | DIE-ASSEMBLY, TOOL-CHECKS | 0 hits against the map the tree was built from is NOT TESTED.
8. Two more "DRC 0" by receipt | hd_mesh_e 19b4 "BOUND-RECEIPT, incremental route of a copy, no route checkpoint"; HEAD-FIX kit inventory "DRC no_binding" on 13 of 16 kits (EXTRACTED) | AUTO-CLOSE2 | Fresh check_drc + classifier on the exact signed db before export.
9. Hold PASS sits beside a negative FF line and the parent check never ran | mesh_e "internal 0; 5 port ends worst -128.08"; serdes boundary -51.94; hd_ctl_e -131.62; io_hold_parent NOT RUN (EXTRACTED) | SIGN-HQ, DIE-ASSEMBLY | Label "signed, parent hold owed"; no HEAD die run discharges it yet.
10. The 69-row SIGNOFF -> EVIDENCE flip has no per-row scan numbers | STAGE1-COUNTED-SIGNOFF-BASIS: 69 rows db_verified PASS, record empty, gate_check blank on 69; BLOCKERS "0 after the 69 flip" (EXTRACTED) | FLEET, RECORDS-HYGIENE | Add per-row shorts, pins expected / inspected, PG, powered macros; else the flip is a sha fetch.
11. Tally says all 687 are EVIDENCE ("short scan 0") while 102 have no pin-aware scan | STAGE1-SUMMARY: evidence 687, "585 scanned, 102 scan pending" (EXTRACTED) | RECORDS-HYGIENE | Proven stage 1 is at most 585; print it beside 687.
12. Pin gate was loosened to pass | TOOL-CHECKS: exact equality "would have failed all four" (1132/1172, 2186/2349, 260/293), promoted rule fails only if fewer pins are read; "NOT run: QC and S81 unit" (EXTRACTED) | TOOL-CHECKS | Complete pins.json (clock/reset/control), keep equality, run on one QC and one S81 db.
13. "router-DRC>0 cleared 68" is not progress | MARKS-TO-CLEAR-PROGRESS: baseline 97 at 13:41, now 29, fix route "ECO"; R39 had 28, and no 68 ECOs exist in any post; summary row "dsdv_eng_rr_h1 count [no owner]" has a word where the number belongs (EXTRACTED); source said to be archived signoff.json (SAYS, COORD brief) | RECORDS-HYGIENE | Re-baseline at 28-29; read router DRC from the route report of the counted db; fix the parser.
14. Marks otherwise flat or growing 2 h into the owner order | merged-deck 162 -> 164, layout-to-replace 147 -> 148, die-obligation 46 -> 54, open pins 65, PRL 37, no-read-back 14, old-stack 12, slot 12, not-equivalent 4 (EXTRACTED) | RECORDS-HYGIENE (table), owning lanes | Name a job id per class; 6 classes say "check-only" yet none moved.
15. Nine QC "signed" units: resolved by records reasoning, not by a run | SIGN-HQ 13:43: 7 of 9 merged DRC PASS in a separate table; archived record says NOT RUN; overlays unrecoverable; the one fresh STA was on a different db; caveat posted 14:26 and retracted 14:27 (EXTRACTED) | SIGN-HQ, QC-TOOLS | Tally row must cite both shas; sle_sc_v1 basis move to 1c4c still pending; cbn_q11__cl5cc92dfe is 1.5 ps over the gate.
16. Signed records with PG FAIL | Not locatable in the bundle (SAYS, COORD brief); nearest: sle_sc_v1 records have "no PG-connectivity field" (SIGN-HQ 13:45) | SIGN-HQ | Publish the list; a signed record with PG FAIL or no PG field must carry a mark.
17. Pre-release reviews pass on numbers without the picture, or skip the scripted change | KV-PVPC "picture not read" for 3 of 5; KV-AREA-HUB hub_Wo round 2 "no scripted change"; QC-PLACE "no PNG" (EXTRACTED) | KV-PVPC, KV-AREA-HUB | Owner rule 12-09: review -> scripted change -> review.
18. M10-M11 exception register is boilerplate | 12 unit rows share one reason and no failed physical fix; 7 QC tile rows; "the 114 QC tiles ... no source table I could find" (EXTRACTED) | STACK-TOOLS, DIE-QC | Per row: fix tried and result; otherwise it is reroute debt.

## B. HEAD (sign-off die)
19. Three kit restarts in 2 h: T1 stopped 37 min in, T2 47 min in, T3 started 15:28 | DIE-ASSEMBLY 14:41, 15:28 (EXTRACTED); ~84 min of a 200 GB unit discarded; chain end moved to 22:00-23:00 (ESTIMATE by lane) | DIE-ASSEMBLY | Freeze T3; later sign-offs go to a dated T4.
20. T3 is still a stand-in die | hd_lep0N stand-in; hd_tile af7d (609 of ~870 tiles, 1,129 of 3,729 spots blocked) unchanged (EXTRACTED) | DIE-ASSEMBLY, HEAD-FIX | The hd_tile swap re-cuts 70% of the die: plan around it.
21. hd_tile now has five databases and no release path | af7d, 50cde, 2caf, d6badc (FF -178.59 on 2,855 ends, 4 real EOL), b89c81794768 "best ECO" in the swap table (EXTRACTED) | HEAD-FIX, AUTO-CLOSE2 | Explain b89c; post the hold-plan unit id.
22. hd_lep0N: v10 "never started or lost"; v7 route no progress 20.3 h (86 violations) still running; v8 route ~7.5 h more; 6 to 13 no-site cells | HEAD-LEP0N 13:45, NOPROG 15:30, DIE-ASSEMBLY (EXTRACTED) | PLACE-HEAD, HEAD-LEP0N | Stop v7 (120 GB); the 6 extra sites are unchecked for wire/PG.
23. hd_ctl has two arms and a broken handoff | HEAD-CTL: arm A private kit on epyc14; arm B db 898f5d00 "SendMessage to STACK-TOOLS / AUTO-CLOSE2 failed: not reachable by name"; hold -89 on 5,634 ends untouched; close1 still routing the -179 db on epyc9 (EXTRACTED) | HEAD-CTL, STACK-TOOLS, AUTO-CLOSE2 | Relay the handoff; stop close1; arm B +505 ps is a placement ESTIMATE.
24. 12 HEAD types are "NOT IN SWAP (no surviving kit / no clean signed db)" with no job | DIE-ASSEMBLY 14:00 table; hd_spn 414/436 spots failing (EXTRACTED) | HEAD-FIX | Rebuild launch today or a written keep-the-mark decision per type.
25. hd_spn_wshim_tx closer failed (kit has no constraint.sdc) while two short scans of its db run; two hd_spn_end closer containers | AUTO-CLOSE2 runs-state; epyc9 so_*_short_14298ca872 x2, prd-s2eco-dp_hd_spn_end x2 (EXTRACTED) | HEAD-FIX, AUTO-CLOSE2 | Supply the SDC; keep one of each.
26. lep_west: TT -80.99, FF -268.38, 15 DRC; hd_lep0N_w -58 / -129: die-bound db still unnamed | DIE-S1-OTHERS 06:43; HEAD-LEP0N 13:45 (EXTRACTED) | HEAD-FIX | Name it.
27. New HEAD sign-offs replace already-counted types, so signed HEAD stays 27 | SIGN-HQ "do not count twice" (EXTRACTED) | SIGN-HQ | Report "roster types signed and swap-clean: N of 28" (today 2-6) as the HEAD metric.

## C. QC (sign-off die)
28. DIE-QC silent 8 h: only disk lines; "exported 1237 tiles" unchanged since 03:37; tile count still 1,904 of 2,194 from the morning | DIE-QC tail (EXTRACTED) | DIE-QC | Restart or replace the agent.
29. Sliver fix moved to QC-GLUE with no post; QC-TOOLS post 0 bytes | file list (EXTRACTED); QC-GLUE started (SAYS) | QC-GLUE, QC-TOOLS | First post: generator diff, tiles to re-cut, the 142 M1/M2 slivers.
30. Seam merge rc137 not rerun; no QC seam has ever merged | no post (EXTRACTED absence) | DIE-QC, FLEET | Banded merge with a memory request.
31. 4 NOT-EQUIVALENT units are a stale-RTL build still counted, no rebuild launched | SIGN-HQ item (4) (EXTRACTED) | QC-TOOLS | Launch 4 rebuilds; 14 siblings are "UNPROVEN-suspect".
32. 39 keepout units (3,515 PG-site hits), "tile coordinates not mapped"; cl622 no post | SIGN-HQ; no AUTO-CLOSE2 line (EXTRACTED) | DIE-QC, AUTO-CLOSE2 | Unchanged since R39.
33. 42 counted child views have no live copy (alert repeated 13:17) | QC-PUB (EXTRACTED) | RECORDS-HYGIENE | Includes 12+ KV cores that PV/hub kits bind.

## D. S81
34. Court-plan fix exists on paper only | WIDEN-BIND withdrawal: "planner rc=0 is not a bind or route"; t29 example not launched (EXTRACTED) | PLACE-S81-LEAF, S81-WIDEN-BIND | Launch t29 bind + early GRT now.
35. S81 rate is a records backlog | GAP-UNITS done_stage final 60; BLOCKERS routed-db-no-record 42 (S81) (EXTRACTED) | COL-CREDIT | Drained in ~1.5 days (ESTIMATE), then the real build rate; 124 of 192 open units DEAD.
36. 164 counted columns without a valid deck, 65 with open pins: both grew or flat | STAGE1-SUMMARY (EXTRACTED) | COL-CREDIT, S81-COLMERGE | No post from either lane in the bundle.
37. svc 23 open, no example routed; S81 die never globally routed; 14 no-read-back flat; owner question on the bay mark open | STAGE1-SUMMARY, BLOCKERS (EXTRACTED) | PLACE-S81-SVC, DIE-S81-KV | Unchanged since R39.
38. Stage-2 on S81 leaves still takes cores on the most loaded host | epyc9 prd-s2eco leaf__t37 710% CPU, 48 GB (EXTRACTED) | AUTO-CLOSE2 | Move it off the HEAD closers' host.
39. Die-size risk | S81 33.90 x 26.53 of 34 x 28: 0.10 mm width left; growth withdrawn for 15 rows (EXTRACTED); t33, t8 reach FAIL and t60 (overflow 12,860) can reopen it (ESTIMATE) | DIE-S81-KV | Post the size line after each outline change.

## E. KV
40. varF plan-lineage error: 7 PV kits built, reviewed, paused, cancelled | KV-AREA-HUB 15:25 "plan 83af... built from 9c35..., not 3916"; KV-PVPC cancelled; earlier post said "binds them ... G0 0, PRE 0" from a view summary (EXTRACTED) | KV-AREA-HUB, KV-PVPC | A bind PASS on the wrong parent plan passed without looking: views print the parent plan sha, kits refuse on mismatch.
41. 11 PC rebuilds run on a third lineage, confirmed by relay only | KV-PVPC: REFLOOR sha 04350c8ab401, "not the 3916 / varV / varM lineage"; "I did not read the bind report"; KV-AREA "not verified that the kit plan was built from REFLOOR gate4" (EXTRACTED) | KV-PVPC, KV-AREA | One scoped bind against the die plan before 11 x 64 GB routes finish.
42. PV example failed again: v12e_pv2 route ended with 54 violations, NOT SIGNED, kit_plan.json missing | PLACE-KV 15:22 (EXTRACTED) | PLACE-KV | 31 PV units wait on this; same placement smell on all 5 siblings.
43. KV-PVPC stamps are wrong by hours | posts dated "12-10 22:20 PST" to "12-11 02:10 PST" in a file last written 15:32 PST (EXTRACTED) | KV-PVPC | Use `date`.
44. KV-HG 0 bytes; no hg view in 36 h; 11 old-stack hgi counted; KV-DISPATCH (13 units) and KV-PC lanes without agents; KV-AREA narratives with no stage-1 row | file list, GAP-UNITS live_owner (EXTRACTED) | KV-HG, KV-AREA, RECORDS-HYGIENE | Unchanged since R39.
45. KV die 11.84 x 27.04 mm has no bound outline; die proto stopped as wrong lineage | KV-AREA-HUB 15:25 (EXTRACTED); size (SAYS, brief) | KV-AREA, DIE-S81-KV | Inside 26 x 33, unproven until one die GRT on real views.

## F. Fleet, capacity, safety, agents
46. All HEAD closers sit on epyc9 at load 177 on 96 cores while three hosts idle | FLEET-epyc9: 9 prd-s2eco HEAD units; FAIRSHARE: epyc9 182/192 thr + 17 paused (240 GB) + 13 paused by others; epyc13 59/192, epyc14 75/192, localhost 35/224 (EXTRACTED) | FLEET, AUTO-CLOSE2 | Move 4-5 closers; the sign-off die is being time-sliced.
47. Fleet use 961 of ~1,600 threads (60%) with 124 units DEAD | FAIRSHARE sum (EXTRACTED) | FLEET | Launches, not capacity.
48. 34 of 83 epyc9 scopes idle >= 3 h, 28 frozen; kw43-wave scopes idle 44-50 h; S81-INT-R3 scope 207 h old | FLEET-epyc9 (EXTRACTED) | FLEET | Stop by exact id after owner check; ATTEND orphans 12 h.
49. epyc14 sweep deleted keep-marked QC dirs | SAYS (COORD brief); consistent with R39 item 54 and S81-RESUME "39 of 78 kit dirs GONE" | FLEET | Disable the epyc14 sweep until fixed: T3 lives there.
50. Disk and hosts | epyc14 85-89% and scratch2 85% (SAYS, brief); DIE-QC: epyc14 free 813-876 GB, swings +/-100 GB/h (EXTRACTED); epyc13 NVMe throttle unanswered; intel3 HOST-DOWN flag at 14:13 while running 26 jobs (EXTRACTED, false alarm) | FLEET | Floor alarm on epyc14; fix the intel3 probe.
51. Agent waste | NOPROG repeats notices to dead lanes (ATTEND, S81-ALLFIX-INT); DIE-QC disk line every 30 min for 12 h; HOST-WATCH prints 10+ duplicate DOWN lines per event; S81-RESUME no action since 01:00 (EXTRACTED) | RECORDS-HYGIENE, FLEET | Retire or merge.
52. Lanes with no post in the bundle: PLACE-S81-LEAF, PLACE-S81-SVC, S81-COLMERGE, COL-CREDIT, DIE-S81-KV, KV-HG, QC-TOOLS, QC-GLUE, STACK-TOOLS, FLEET, AUTO-CLOSE2 (tables only) | file list (EXTRACTED) | each lane | Not auditable.
53. Records | BLOCKERS still carries rows owned by HEAD-BLOCK, ATTEND, S81-COLUMNS, and "343-454 of 630 containers paused"; GAP 192 vs tally 191; MILESTONES ends 12-06; UNIT-FAIL: 2 failed hub units layers2-hdctlb / hdtile, no owner (EXTRACTED) | RECORDS-HYGIENE, DIE-ASSEMBLY, FLEET | Clean up.
54. Codex lanes | KV-AREA Codex narratives carry no unit rows; hd_tile d6badc is Codex's and is HEAD's chosen db with no owner for its hold plan; Codex roster names still differ (EXTRACTED) | KV-AREA, HEAD-FIX | Codex results enter through DIE-BOUND rows only.

## Verdict
1. Dec 31 as defined (four dies routed, HEAD and QC signed off): under 5% (ESTIMATE), unchanged.
2. HEAD: stand-in candidate with 6 swaps routed 12-11 evening if T3 is left alone; real roster (hd_tile, lep0N, hd_ctl) Dec 17-21; die sign-off about 25%.
3. QC: unit count fine (192/195), die work stalled 8 h; die routed Dec 16-19 if the glue fix lands this week; sign-off about 25%.
4. S81: 430-450 of 474 units by Dec 31; die routed about 10% (svc, columns without decks, no die GRT).
5. KV: 108 flat 36.6 h and today's PV work was on a wrong plan; ends near 110-130 of 177; die routed under 5%.
6. Worst new pattern: sign-off by receipt (serdes DRC statement, inherited guards, NOT RUN checks) feeding a die kit minutes later.
7. Second: two spot rules that disagree both ways; swap-ready means whichever passed.
8. Count derivation is single-writer and stable, but "687 EVIDENCE" overstates: 585 pin-scanned, 69 flipped without scan rows, mark progress is a baseline artifact.
9. Capacity is not the limit (60% used); placement of HEAD closers on one overloaded host and three kit restarts are.
10. Ask the owner: waive or fix the 4 serdes markers; die-bay mark by Dec 31; epyc13 hardware; which spot rule is the HEAD gate.

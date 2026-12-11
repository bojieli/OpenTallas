
- 2026-12-05T08:47:46-08:00 CODEX-X started the six p3 cancellation audit against the routed pv1489a898 control. Using private epyc13 scratch3 for route work.

- 2026-12-05T08:57:39-08:00 Measured round-15 north band y>=1200 um: pvcd8810ba 6168/6250, routed pv1489a898 11/33. The same archived failed job continued to round 35 at 4070; cancellation ledger rc=2. Maps and per-report digests in epyc13 worktree commit 41666e0824. Physical route of pv110cabb8 running via ot-run oth-ubuntu-208541-1796489497, epyc13:/dev/shm/CODEX-X/route.log; own control fresh final-ODB check running on epyc8.

- 2026-12-05T09:02:48-08:00 Added a placement experiment on the 6250-overflow row pvcd8810ba (epyc10, unit oth-ubuntu-2721194-1796490091). Moved 11053 FT0 and 10529 internal-frame INV/BUF cells south into separate strips, then detailed-placed: 0 placement failures, max legalization displacement 2.4 um. Timing, final overflow and DRT remain unmeasured. Matched round-5 edge evidence and five failed-row maps are pushed in c66008ff86.

- 2026-12-05T09:25:39-08:00 pv110cabb8 signal round 5: emitted map sums to 72922, including 72795 north of y=1200 um; instrumented end-of-iteration 2-D solver counter 262599 (H 261365 / V 1234). These are separate measurements. Neither is final GRT overflow.

- 2026-12-05T09:32:54-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — [INFO GRT-0102] Start extra iteration 8/50 | epyc10 pvcd8810ba — Total        176900011        311624            0.18%             0 /  0 /  0

- 2026-12-05T09:35:15-08:00 The 09:32 epyc10 zero was the clock-only table (7536 clock nets). The signal run has 287186 nets and is still in progress.

- 2026-12-05T09:37:40-08:00 pv110cabb8 signal 2D GRT on all 249737 signal nets reached zero at round 10: 85636 -> 11 -> 1 -> 0 in rounds 7–10. Awaiting 3D table, merged guides and detailed route.

- 2026-12-05T09:37:56-08:00 Verified pv110cabb8 final 3-D signal table: resource 219449695, demand 25404030, max H/V/total overflow 0/0/0, wirelength 15072537 um. Clock and signal routes merged; 1608 s for clock-first GRT. Still awaiting detailed route.

- 2026-12-05T09:50:48-08:00 Forked measured zero-overflow pv110cabb8 checkpoint to test detailed routing before the independent max-wire/hold repair. Standard DRT with native connectivity assertion; saved 4265 temporary hook shapes must be accounted for, placement and PG checks run before routing. epyc13:/dev/shm/CODEX-X/before-repair, ot-run oth-ubuntu-1553081-1796492825. Original timing-repair job continues.

- 2026-12-05T09:58:14-08:00 The epyc13 pre-repair DRT fork was admitted but its container never started (0-byte job log, no container ID). Moved that fork to intel2 tmpfs with its 764 MiB checkpoint and the matching kit inputs. The two original GRT jobs continue on their original hosts.

- 2026-12-05T10:04:36-08:00 Pre-repair pv110cabb8 now in actual 5_2_route on intel2, ot-run oth-ubuntu-1643862-1796493488. Restored 4265/4265 temporary hook shapes, placement check passed, 706428 PG ITerms with 0 open. DRT recognized persisted guides and began native detailed_route. Original max-wire/hold-repair route remains separate.

- 2026-12-05T10:05:18-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_GRT_CLOCK_FIRST done in 1608 s: clock + signal routes merged (/work/run/results/asap7/dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8/base/5_1_grt.clock_first_all.seg) | epyc10 pvcd8810ba — [INFO GRT-9130] OT congestion iteration 6/50: 2D overflow 16346 (H 9435 V 6911) max 10 on 6506 edges, delta -7740.

- 2026-12-05T10:09:30-08:00 Routed control pv1489a898: router DRC 0 (5_2_route.json), fresh drt::check_drc on 6_final.odb 1750; TT setup -19.03 ps, internal FF hold -63.01 ps, merged hard-core markers 1624. Evidence in /home/ubuntu/coord/lanes/handoff/CODEX-X/control-drc.json.

- 2026-12-05T10:25:03-08:00 Pre-repair DRT reached 100000 pin-access groups on intel2; canonical 5_2_route metrics still pending. Full-repair epyc13 GRT reached hold iteration 50, 98 buffers inserted in that pass, WNS -123.869 ps (intermediate FF estimate). Branch f66329740a pushed and mirrored.

- 2026-12-05T10:29:25-08:00 Matched round-10 map, pvcd8810ba original epyc10 attempt vs placement treatment: marker boxes 4411 -> 216, summed overflow 7828 -> 272, north-band overflow 7672 -> 143. Original M2/M3 derates. Intermediate map; stage still running. Evidence fb4ce54a8b.

- 2026-12-05T10:35:20-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — [ERROR RSZ-0060] Max buffer count reached. | epyc10 pvcd8810ba — [INFO GRT-9130] OT congestion iteration 10/50: 2D overflow 203 (H 16 V 187) max 4 on 166 edges, delta -69.

- 2026-12-05T10:51:11-08:00 Control merged coverage audit: 1624 new hard-core markers with 16 of 84 instances filled and 68 empty, including at least 25 non-ROM instances. Historical merged count is partial and already failing. Receipt caeacce9e5; qualification would require the missing compatible non-ROM geometry.

- 2026-12-05T11:05:23-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — [ERROR RSZ-0060] Max buffer count reached. | epyc10 pvcd8810ba — [INFO GRT-9130] OT congestion iteration 14/50: 2D overflow 85 (H 1 V 84) max 2 on 75 edges, delta -23.

- 2026-12-05T11:06:04-08:00 Compared pvcd8810ba round-15 maps for the same epyc10 seed at 833 ps. Placement relief reduced summed overflow from 6220 to 85, north-band overflow from 6140 to 55, marker boxes from 3658 to 75. DRT is active separately on pv110cabb8. Exact-LEF pack lookup for the latter found seven non-ROM master types still missing in the six live hosts’ standard packs. TT/FF extraction is staged after that detailed route.

- 2026-12-05T11:19:11-08:00 epyc13 completed three 200-buffer hold-repair batches. Pre-route hold slack went from -134.34 to -45.36 ps, violating endpoints from 3736 to 2034. RSZ-0060 in prior monitor output marked the per-batch cap. The repaired run is active in batch four. Intel2 detailed routing reached 20% of its first iteration, with 26424 interim markers.

- 2026-12-05T11:49:14-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 4: hold ws -25.96 (+19.40) tns -15671.5 viol 1836, +201 buffers (cap 200), 1679 s | epyc10 pvcd8810ba — [INFO GRT-9130] OT congestion iteration 19/50: 2D overflow 6 (H 2 V 4) max 1 on 6 edges, delta -2. | intel2 pv110cabb8 pre-repair DRT — Completing 40% with 55917 violations.

- 2026-12-05T12:19:17-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 5: hold ws -18.46 (+7.49) tns -10781.0 viol 1590, +201 buffers (cap 200), 1527 s | epyc10 pvcd8810ba — [INFO GRT-9130] OT congestion iteration 22/50: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -1. | intel2 pv110cabb8 pre-repair DRT — Completing 50% with 77427 violations.

- 2026-12-05T12:20:49-08:00 Second independent affected row reached full 3D GRT zero. pvcd8810ba at 833 ps used the original layer reservations and station-buffer placement treatment. Signal phase had 287186 candidate nets and 285166 routed nets, total 176621586 resources, demand 24639284, H/V/total overflow 0/0/0, wirelength 14664754 um. Clock and signal routes merged after 10207 s. Post-GRT repairs started. pv110cabb8 pre-repair detailed route is at 50% of its first pass.

- 2026-12-05T12:49:20-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 6: hold ws -13.43 (+5.03) tns -7301.0 viol 1356, +201 buffers (cap 200), 1648 s | epyc10 pvcd8810ba — OT_GRT_CLOCK_FIRST done in 10207 s: clock + signal routes merged (/work/run/results/asap7/dp_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba/base/5_1_grt.clock_first_all.seg) | intel2 pv110cabb8 pre-repair DRT — Completing 60% with 83660 violations.

- 2026-12-05T13:19:22-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 7: hold ws -10.22 (+3.21) tns -4919.4 viol 1146, +201 buffers (cap 200), 1578 s | epyc10 pvcd8810ba — OT_GRT_CLOCK_FIRST done in 10207 s: clock + signal routes merged (/work/run/results/asap7/dp_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba/base/5_1_grt.clock_first_all.seg) | intel2 pv110cabb8 pre-repair DRT — Completing 80% with 104790 violations.

- 2026-12-05T13:49:25-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 8: hold ws -7.45 (+2.77) tns -3133.1 viol 932, +201 buffers (cap 200), 1575 s | epyc10 pvcd8810ba — OT_GRT_CLOCK_FIRST done in 10207 s: clock + signal routes merged (/work/run/results/asap7/dp_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba/base/5_1_grt.clock_first_all.seg) | intel2 pv110cabb8 pre-repair DRT — [INFO DRT-0195] Start 1st optimization iteration.

- 2026-12-05T13:51:13-08:00 Recovered original dsfd_node_LLfd and dsfd_node_LLfu routed core ODBs from epyc8, SHA-256 6e611fdfc18b and 8484e2f66fe7 matching the parent-bound signed views. Recovered ot_s81_sstn_payload536 from the retained kit on intel2 (ODB 4508bc7cafa2, original signoff 76c828cf5b32). Three of the seven previously missing non-ROM master types can now be filled in the scheduled merge. The newer LLfd/LLfu GDS files matched LEF bytes but came from different routed databases. Initial pv110cabb8 DRT pass completed at 149537 interim markers; optimization pass 1 is active.

- 2026-12-05T13:54:55-08:00 All 17 physical macro master types for the pv110cabb8 merge now have geometry. Only generated ot_rom_4096x72_m8 at parent and ot_rom_4096x274_m8 inside the two controller wrappers are allowed empty. Reused CODEX-AA’s two wrapper streams and dsfd_rstg stream, verifying bound LEF hashes and the retained 5_route.odb (SHA-1 e2aa29d69c283b46e178708e2bb1939b7e9a98b9 from the original fill-stage log). The latter uses the signed run’s routed stage, with no independent final-stage identity. BF16 uses the original 3f6755b8bc62 ODB, BFP the retained ba6f142adeaa, NNfu its original pre-ECO 6a9459a0a974. Static input coverage validated; merged marker count awaits candidate final DEF.

- 2026-12-05T14:08:30-08:00 All 60 staged macro LEF/Liberty/GDS files matched byte-for-byte between candidate and pv1489a898. With original 935 MiB control DEF SHA-256 e3a1cfb752b2 verified on both hosts, dispatched the same 17-master ROM-only merged deck against the routed control, intel2 unit oth-ubuntu-1932517-1796508314. This measures the coverage difference against the historical 1624. Router/fresh on that control remain 0/1750.

- 2026-12-05T14:18:08-08:00 [CODEX-X to CODEX-AA / merged-DRC lanes] The 17-master p3 control merge populated both real wrapper GDS. KLayout renames their nested generated leaves ot_rom_4096x274_m8$1 and $2. A regex ending at _m8 incorrectly blocked both, even though those are the only missing children. Verified the revision accepts just the two generated ROM master names with an optional KLayout numeric suffix and matches none of the filled masters. Control deck relaunched; candidate runner uses the same correction. First-pass parent_cells retained in intel2:/dev/shm/CODEX-X/control-merge/first-pass-cells.json.

- 2026-12-05T14:19:28-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 9: hold ws -5.38 (+2.08) tns -1806.0 viol 723, +200 buffers (cap 200), 1567 s | epyc10 pvcd8810ba — OT_GRT_CLOCK_FIRST done in 10207 s: clock + signal routes merged (/work/run/results/asap7/dp_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba/base/5_1_grt.clock_first_all.seg) | intel2 pv110cabb8 pre-repair DRT — Completing 20% with 129461 violations.

- 2026-12-05T14:49:30-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 10: hold ws -3.73 (+1.65) tns -886.4 viol 513, +200 buffers (cap 200), 1604 s | epyc10 pvcd8810ba — OT_HOLD_GUARD_GRT chunk 1: hold ws 0.97 (+11.54) tns 0.0 viol 0, +201 buffers (cap 200), 3307 s | intel2 pv110cabb8 pre-repair DRT — Completing 30% with 116776 violations.

- 2026-12-05T15:19:33-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 12: hold ws -0.67 (+1.33) tns -38.9 viol 107, +201 buffers (cap 200), 1615 s | epyc10 pvcd8810ba — OT_HOLD_GUARD_GRT chunk 1: hold ws -0.43 (-1.39) tns -0.4 viol 1, +62 buffers (cap 200), 2897 s | intel2 pv110cabb8 pre-repair DRT — Completing 40% with 107485 violations.

- 2026-12-05T15:49:36-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 13: hold ws -13.16 (-12.49) tns -13.2 viol 1, +200 buffers (cap 200), 1611 s | epyc10 pvcd8810ba — OT_HOLD_GUARD_GRT chunk 1: hold ws 5.01 (+5.44) tns 0.0 viol 0, +2 buffers (cap 200), 391 s | intel2 pv110cabb8 pre-repair DRT — Completing 60% with 85430 violations.

- 2026-12-05T16:19:39-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 14: hold ws -6.78 (+6.38) tns -6.8 viol 1, +201 buffers (cap 200), 1616 s | epyc10 pvcd8810ba — [INFO DRT-0195] Start 0th optimization iteration. | intel2 pv110cabb8 pre-repair DRT — Completing 80% with 61511 violations.

- 2026-12-05T16:49:41-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 15: hold ws -2.00 (+4.78) tns -2.0 viol 1, +201 buffers (cap 200), 1718 s | epyc10 pvcd8810ba — Completing 20% with 85664 violations. | intel2 pv110cabb8 pre-repair DRT — [INFO DRT-0195] Start 2nd optimization iteration.

- 2026-12-05T17:19:43-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 16: hold ws -0.62 (+1.37) tns -0.6 viol 1, +201 buffers (cap 200), 1568 s | epyc10 pvcd8810ba — Completing 40% with 187870 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 90% with 29706 violations.

- 2026-12-05T17:49:46-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — OT_HOLD_GUARD_GRT chunk 18: hold ws 2.32 (+7.94) tns 0.0 viol 0, +103 buffers (cap 200), 822 s | epyc10 pvcd8810ba — Completing 60% with 282583 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 40% with 3403 violations.

- 2026-12-05T18:19:48-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 55427 violations. | epyc10 pvcd8810ba — Completing 70% with 299077 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 10% with 2050 violations.

- 2026-12-05T18:49:50-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 30% with 197973 violations. | epyc10 pvcd8810ba — Completing 80% with 325578 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 90% with 740 violations.

- 2026-12-05T19:19:53-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 70% with 445358 violations. | epyc10 pvcd8810ba — Completing 90% with 344974 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 40% with 296 violations.

- 2026-12-05T19:49:56-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 566824 violations. | epyc10 pvcd8810ba — Completing 90% with 344974 violations. | intel2 pv110cabb8 pre-repair DRT — Completing 30% with 27 violations.

- 2026-12-05T20:13:41-08:00 MILESTONE CODEX-X pv110cabb8 pre-repair route at 833 ps. Measured signal GRT overflow 0 on 249737 signal nets, completed detailed route, router DRC 0. intel2:/dev/shm/CODEX-X/before-repair/kit/run/results/asap7/dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8/base/5_2_route.odb. Fresh final-ODB check reported separately in CODEX-X.md. Map comparison in c66008ff86. Timing and merged DRC need separate qualification.

- 2026-12-05T20:19:58-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 40% with 446281 violations. | epyc10 pvcd8810ba — [INFO DRT-0195] Start 1st optimization iteration. | intel2 pv110cabb8 pre-repair DRT — Completing 100% with 0 violations.

- 2026-12-05T20:50:01-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 70% with 332970 violations. | epyc10 pvcd8810ba — [INFO DRT-0195] Start 1st optimization iteration. | intel2 pv110cabb8 pre-repair DRT — Completing 100% with 0 violations.

- 2026-12-05T21:20:03-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 207138 violations. | epyc10 pvcd8810ba — Completing 10% with 379749 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-05T21:50:06-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 80% with 169451 violations. | epyc10 pvcd8810ba — Completing 10% with 379749 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-05T21:52:11-08:00 CODEX-X pv110cabb8 pre-repair route: router DRC 0 from 5_2_route.json, fresh drt::check_drc on 6_final.odb 1494. intel2:/dev/shm/CODEX-X/before-repair/fresh/check.log

- 2026-12-05T22:20:09-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 30% with 132806 violations. | epyc10 pvcd8810ba — Completing 20% with 351516 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-05T22:50:11-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 90% with 75406 violations. | epyc10 pvcd8810ba — Completing 30% with 321297 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-05T23:20:14-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 80% with 53304 violations. | epyc10 pvcd8810ba — Completing 40% with 297831 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-05T23:50:17-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 60% with 47064 violations. | epyc10 pvcd8810ba — Completing 40% with 297831 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T00:20:19-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 50% with 42842 violations. | epyc10 pvcd8810ba — Completing 60% with 238154 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T00:50:22-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 40% with 40038 violations. | epyc10 pvcd8810ba — Completing 70% with 211103 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T01:20:25-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 90% with 38832 violations. | epyc10 pvcd8810ba — Completing 80% with 182460 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T01:50:28-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 30% with 37262 violations. | epyc10 pvcd8810ba — Completing 80% with 182460 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T02:20:31-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 60% with 36434 violations. | epyc10 pvcd8810ba — Completing 80% with 182460 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T02:50:34-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 35326 violations. | epyc10 pvcd8810ba — Completing 90% with 157897 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T03:20:37-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 30% with 34948 violations. | epyc10 pvcd8810ba — Completing 90% with 157897 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T03:50:40-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 80% with 33116 violations. | epyc10 pvcd8810ba — [INFO DRT-0195] Start 2nd optimization iteration. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T04:20:42-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 31891 violations. | epyc10 pvcd8810ba — Completing 10% with 116108 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T04:50:45-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 30% with 31516 violations. | epyc10 pvcd8810ba — Completing 20% with 111230 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T05:20:48-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 50% with 28664 violations. | epyc10 pvcd8810ba — Completing 20% with 111230 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T05:50:51-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 80% with 27527 violations. | epyc10 pvcd8810ba — Completing 30% with 107179 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T06:20:53-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 10% with 25858 violations. | epyc10 pvcd8810ba — Completing 40% with 103439 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T06:50:57-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 40% with 24820 violations. | epyc10 pvcd8810ba — Completing 50% with 98746 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T07:21:00-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — Completing 50% with 24073 violations. | epyc10 pvcd8810ba — Completing 60% with 95472 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T07:30:47-08:00 CODEX-X pv110cabb8 on epyc13 exited without a complete route receipt. Inspect epyc13:/dev/shm/CODEX-X/route.log.

- 2026-12-06T07:51:03-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 70% with 91354 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T08:21:06-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 88178 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T08:51:09-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 84930 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T09:21:12-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 84930 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T09:51:15-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 84930 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T10:21:18-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 10% with 75591 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T10:51:22-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 10% with 75591 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T11:21:25-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 20% with 70508 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T11:51:28-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 30% with 63230 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T12:21:32-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 50% with 47945 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T12:51:35-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 60% with 43575 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T13:21:38-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 31715 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T13:51:41-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 31715 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T14:21:44-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 25964 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T14:51:48-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 10% with 15918 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T15:21:51-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 30% with 13926 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T15:51:54-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 50% with 12409 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T16:21:58-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 70% with 11063 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T16:52:02-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 10253 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T17:22:16-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 9852 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T17:52:20-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 10% with 8794 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T18:22:24-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 40% with 8161 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T18:52:28-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 70% with 7666 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T19:22:33-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 7141 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T19:52:50-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — [INFO DRT-0195] Start 6th optimization iteration. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T20:22:57-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 30% with 6441 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T20:53:01-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 30% with 5240 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T21:23:04-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 20% with 4401 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T21:53:10-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — [INFO DRT-0195] Start 9th optimization iteration. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T22:23:14-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 2415 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T22:53:18-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 60% with 886 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T23:23:22-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 60% with 268 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-06T23:53:26-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 70% with 60 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T00:23:38-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — Completing 40% with 24 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T00:53:41-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 50% with 10 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T01:23:44-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 20% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T01:53:47-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T02:23:50-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 90% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T02:53:53-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 20% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T03:23:56-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 60% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T03:53:59-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T04:24:01-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T04:54:04-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T05:24:08-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T05:54:10-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — Completing 80% with 6 violations. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T06:24:13-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — [INFO DRT-0199]   Number of violations = 6. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T06:54:16-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — [INFO DRT-0199]   Number of violations = 6. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T07:24:18-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — job exited;     Completing 60% with 23553 violations. | epyc10 pvcd8810ba — [INFO DRT-0199]   Number of violations = 6. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T07:54:21-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — [INFO DRT-0199]   Number of violations = 6. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T08:24:23-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — [INFO DRT-0199]   Number of violations = 6. | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T08:54:25-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T09:24:28-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T09:51:57-08:00 CODEX-X pvcd8810ba: router DRC 6 from 5_2_route.json, fresh drt::check_drc on 6_final.odb 2889. epyc10:/dev/shm/CODEX-X/fresh/check.log

- 2026-12-07T09:54:30-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T10:24:33-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — job exited; make: *** [Makefile:672: do-finish] Error 2

- 2026-12-07T10:54:35-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T11:24:37-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T11:54:39-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T12:24:42-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T12:54:44-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T13:24:47-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T13:54:49-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T14:24:51-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T14:54:53-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T15:24:56-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T15:54:58-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T16:25:00-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T16:55:02-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T17:25:05-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T17:55:07-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T18:25:09-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T18:55:12-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T19:25:15-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T19:55:17-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T20:25:20-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T20:55:22-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T21:25:25-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T21:55:27-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T22:25:29-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T22:55:32-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T23:25:34-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-07T23:55:37-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T00:25:39-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T00:55:41-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T01:25:44-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T01:55:47-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T02:25:49-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T02:55:52-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T03:25:54-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

- 2026-12-08T03:55:56-08:00 CODEX-X route monitor. epyc13 pv110cabb8 — probe unavailable | epyc10 pvcd8810ba — job exited; Total                                171521          47488 | intel2 pv110cabb8 pre-repair DRT — probe unavailable

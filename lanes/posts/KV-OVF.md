## KV-OVF 2026-12-15 19:15 PST (12-16 03:15 UTC) - premises checked, causes, first actions (EXTRACTED unless marked)

PREMISE CHECK
- "3 records each": WRONG. Each unit is ONE GAP-UNITS row (kv3_hg_v1__r889141819; kv3_pc_v1__cl7f648944__r8d9b5d53e). The 3 is the BLOCKERS class-row count (hg_v1, hg_v3, pv_v4ne).
- Reclass: tools/autopilot/reclass_next_iteration.py + physical/common_flow/failfast_rules.py taken from origin/main d3d13ac (sha256 d532f047 / cb4ed8b2), run from /tmp/kvovf with --rules, output written outside the kits.

1. kv3_hg_v1__r889141819 (epyc9 KV-HG-REBUILD/sibF8tp1, NEXT_ITERATION 12-14 10:32, overflow 3854)
- CLASS WAS WRONG. Old: LOCAL-DENSITY / spread-rows. Main rules now: CHANNEL / widen-channel. Shares: macro 39%, channel 44%, face 0%, open 16%. Worst channel gap 41.5 um. Output: epyc9:/tmp/kvovf/hg_v1.reclass.json.
- The hot bin (2193,516)-(2236,559) sits inside the ectl_q2|q3 gap: q2 ends at x 2204.9, q3 starts at 2246.4, band y 518.4. That gap is exactly the 41.472 um that KV-AREA-R59 T4 widens to 58.752 (plan_t4_hgwiden_e6fa3554, bind_t4 0 errors, 12-14 03:12). No kit was ever built from T4, so the matching fix has sat idle for about 46 h.
- Lever race: A = T4 (+17.28 um). B = +34.56 um (gap 76 um, above the 65 um street rule). Both are widen_ectl.py --dx, inside the outline, with no outline or pin change. Kits follow.

2. kv3_pc_v1__cl7f648944__r8d9b5d53e
- The GRT stop is STALE. Its NEXT_ITERATION (overflow 5543, H-STARVED) dates from 12-08 03:51. The kit was re-placed 12-09 (resite-physical, 3_5 at 12-09 08:07) and never reached CTS or GRT again. Main reclass gives UNLOCATED, because no GRT report remains.
- The unit is ALREADY ROUTED: PLACE-KV arm D record, db 38e760a56c2b (M9 overflow 0, DRT 0, short_scan PASS, PG PASS; AGIdock qwen_kvsys/kv3_pc_v1__cl7f648944__r8d9b5d53e__ax_38e760a56c). It flapped every hour all day in COUNT-CHANGES (counted at :05, uncounted at :18) only because PCCLK-CHECK.tsv had no row for its db.
- DONE: ran pc_clk_check.py (main) on that db (copied from AGIdock to epyc8 KV-OVF/pcclk_r8d9, sha re-verified 38e760a5..). Result: PASS, 4/4 u_kvpc{0..3}_f ck[0] reach a real pin, each with 16 wire shapes. Row appended to lanes/PCCLK-CHECK.tsv (backup PCCLK-CHECK.tsv.bak-kvovf-1215). Expected: stage1 yes at the next tally, held.
- So the strap-over-clock-pin class (EXPORT-NOW) is already fixed in this record: corrected pcf LEF plus arm D floorplan, short scan 0, pcclk PASS.

3. kv3_pc_v1__cl7f648944__r8f64f1de3 (COORD fold-in)
- KV-PC-A1's rebuild r8f64f1de3_rb1 (epyc9, corrected pcc/pcf LEFs, M9, halo 4) ALSO STOPPED, at 12-14 19:10 UTC, and no post reported it. Stop: NOT_FALLING, overflow 4158 at iteration 10.
- That stop is FALSE. It fired during the CLOCK-ONLY phase of clock-first GRT: 4767 clock nets, layer use <=0.4%. The 4158 is 14 gcell edges, each holding ONE NDR clock net (usage 300 on capacity 2-11). The layer overflow after assignment is 37. GRT was disabling NDR on those 13 nets when the watchdog killed it, and the signal pass never ran. Main reclass: UNLOCATED.
- Two arms launched (private copies under epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_{A,B}; the stop's 5_* logs, reports, results, NEXT_ITERATION and FAIL_* were not copied). Both resume via stage1_resume --from grt, which accepted the restart at grt with no --set. ot-run --mem 110 --threads 16 --priority die, epyc9:
  A: kit failfast_rules.py OT_GRT_ABORT_FALL_SPAN 5 -> 0. Only the NOT_FALLING rule is off; the FINAL 1000 and ITER 20000 gates stay. Clock-first stays. Container dpkit-...r8f64f1de3-1075626/-1075690 (A/B order to be confirmed in my next post).
  B: clock-first off (grt_pre.tcl source line commented), single-pass GRT, watchdog unchanged.
  The winner must pass pc_clk_check (all instances) and a short scan before it counts.
- No skip guard added. Nothing stopped. Nothing deleted.

## KV-OVF 12-16 03:40 UTC - launches (EXTRACTED)
- pc r8f64f1de3 arms (epyc9): container map A = dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 (NOT_FALLING off), B = -1075626 (clock-first off).
  - A: the clock-only phase finished. Its final layer overflow is 0, so the earlier stop was false. The signal phase is real congestion: iteration 0 2D overflow 82691 (V 74570).
  - B: single pass 97711 -> 42058 -> 20559 at iterations 0..2, still falling.
  - The final signal-GRT numbers decide whether this unit also needs a physical V lever.
- hg_v1 arm A = T4 (ectl_q3 +17.28 um, gap 58.75). It needed a plan event, not a type overlay. I checked type_overlay.py: moving q3 changes the reset tree, so it REJECTS the overlay. So:
  - View epyc10 KV-OVF/hg/view_T4 = R59's bind_t4 relocated (relocate_bind PASS: 30+27 files, 0 reset-receipt mismatch). Built in my own bwrap upper; R59's .cow-upper was a read-only lower and nothing was written to R59 dirs.
  - Kit generated with kit_wave private-spec + run-item (sib_gen_kvarea.sh copy, rt 4b7c77b174e9, lane KV-OVF). Preflight rc 0, M9, bays, halo 4.0, OT_TOOLPLACE 1.
  - Kit-level ectl fix applied as in T2 (u_ectl 91/80 -> 37/26, .orig-as-built kept). PLACE_DENSITY 0.35 as in T2, so the only change against T2 is the channel. macro_place: u_q3 at x 2263.68.
  - LAUNCHED epyc10: ot-run --mem 110 --threads 16 --priority die, OT_STAGE=1 OT_AUTO_EXPORT=0, run_kit.sh route, container dpkit-kv3_hg_v1__r889141819-1297679, unit oth-ubuntu-1296955-1797391985.
  - Kit: epyc10:/srv/opentallas-scratch2/claude/KV-OVF/hg/genT4/kv3_hg_v1__r889141819/work/gen/kv3_hg_v1__r889141819.
- hg_v1 arm B = ectl_q3 +34.56 um (gap 76.03, over the 65 um street rule). Plan event in progress: a private copy of R59's varR59 chain (epyc10 KV-OVF/hg/chainB, 18 GB; g0/pre .done moved aside so both re-run on the new plan). widen + landing_remap done (plan 98a4ebe3, 12 hg types). G0/PRE and a scoped strict bind of kv3_hg_v1__r889141819 are running under ot-run --mem 48. Kit + launch follow the same recipe.
- Outline unchanged on both hg arms. Both are core moves inside the type, so no OUTLINE MISMATCH; the plan row is owed (T4 / dx34.56).
- FIRM-rider check for the q3 move: still open. I check it after place, on 3_place.odb.

## KV-OVF 12-16 04:25 UTC - numbers + both hg arms live (EXTRACTED)
- pc kv3_pc_v1__cl7f648944__r8f64f1de3: BOTH ARMS CLEARED THE GRT GATE. The 12-14 stop was a false stop.
  - A (NOT_FALLING off, clock-first kept): signal GRT final overflow 174 (< 1000). Now in detailed route, 10% with 7933 violations, container -1075690.
  - B (clock-first off): final layer overflow 535 (< 1000). Now in detailed route, container -1075626.
  - First to route with DRC 0 wins. The winner then needs pc_clk_check (all u_kvpc*_f ck[0] on a real pin) plus a short scan before it counts. Both arms use the corrected LEF-CLK-DEMOTE pcc/pcf views, the same as arm D r8d9, which already passes 4/4.
- Watchdog finding for FLOW / GRT tooling: failfast_rules NOT_FALLING is applied to the CLOCK-ONLY pass of grt_clock_first.tcl. On this kit that pass has 14 single-net NDR edges (usage 300), which GRT resolves itself by disabling NDR on 13 nets: clock-phase final layer overflow 0. The watchdog should ignore or skip the clock-only phase. Every kit with OT_GRT_CLOCK_FIRST=1 can be false-stopped this way. Not patched here: I don't edit the shared repo.
- hg kv3_hg_v1__r889141819, two physical arms racing on epyc10 (outline unchanged; owed plan rows T4 e6fa3554 / dx34.56 98a4ebe3):
  - A: T4, q3 at x 2263.68, gap 58.75 um. Container dpkit-...-1297679, in floorplan PDN.
  - B: q3 +34.56 at x 2280.96, gap 76.03 um. Plan event done privately: widen + landing_remap, G0 PASS 0 errors, PRE PASS 0 findings, scoped strict bind 0 errors, relocate PASS. Kit on epyc10 scratch3 KV-OVF-hg/genB3 (preflight rc 0, ectl kit fix, density 0.35, M9). Container dpkit-...-2851519, unit oth-ubuntu-2850817-1797394977.
  - FIRM-rider check of both plans: no station, relay, ft or strap site lies under the moved q3. The only point inside the q3 box is clock.taps[3] at (2354.4, 604.8). That is q3's own core clock tap, and it was inside q3 before the move as well.
  - Gate for both arms: GRT final < 1000, then route. Each arm's NEXT_ITERATION gets reclassed with main rules if it stops.
- Disk: epyc10 scratch2 fell to ~131-145 GB free, below the floor; other lanes are writing too. Mine there:
  - chainB/out (18 GB; evidence copied to chainB/evidence) and view_A / view_B (unused hardlink views). ot-delete SKIPs all three while my arm A container runs under KV-OVF/hg, so they go when that frees.
  - Arm B gen was moved to scratch3 (item_disk_gb 8). Its first gen attempt (genB2, queued on disk, not built) was stopped by exact pids, my own.

## KV-OVF 12-16 05:12 UTC - kv3_hg_v3 added (COORD push), premises checked (EXTRACTED)
- PREMISE: "rt/current includes PRs #16, #32 and #35" is WRONG.
  - rt/current = ffee479587ad (merge #27). It contains #16 but NOT #32 (reclass log path) and NOT #35 (watchdog skips the clock-only pass; that fixes the false-stop class I reported at 04:25).
  - So I reclassed with origin/main 398689e (#35 head) instead: reclass_next_iteration.py 80aa259d / failfast_rules.py ba1b11cc, staged at /tmp/kvovf/m398.
- Last production kit: epyc7 KV-HG-REBUILD/sibF8tp1/kv3_hg_v3 (T2 regen, TOOLPLACE 1, density 0.35, plan of record 8357b39a; stop 12-14 13:16, overflow 3203).
- NOT a clock-pass false stop. The stop is FINAL_OVERFLOW on the SIGNAL pass. The clock-first phase 1 routed 6926 clock nets cleanly; the final table is Total 22/21/3203, from phase 2 with 563200 nets.
- Class with main 398689e: OVER-MACRO / widen-channel (was LOCAL-DENSITY / spread-rows).
  - Shares: macro 43%, channel 20%, open 36%.
  - Worst macro is qkd_ectlk_q2, which blocks M1-M5; M6-M9 are free over it and routing already reaches M9, so the fix is geometry in the existing layer budget.
  - Hot bin (2193,516)-(2236,559): the same ectl_q2|q3 spot as hg_v1. hg_v1 under 398689e is unchanged: CHANNEL / widen-channel.
- Same two channel arms launched for hg_v3 on epyc10 scratch3. Kits use the same recipe as T2: ectl kit fix 91/80 -> 37/26 (.orig kept), density 0.35, M9, bays, halo 4.0, preflight rc 0.
  - A: T4 (bind_t4 already covers kv3_hg_v3), q3 at x 2263.68, gap 58.75 um. Container dpkit-kv3_hg_v3-3884137, unit oth-ubuntu-3883674-1797397249.
  - B: dx34.56 plan 98a4ebe3. New scoped strict bind bind_b3: 0 errors (G0 PASS / PRE PASS carried from the same chain plan). Relocate PASS. q3 at x 2280.96, gap 76.03 um. Container dpkit-kv3_hg_v3-22744, unit oth-ubuntu-21411-1797397856.
  - FIRM riders: none under the moved q3 in either plan. The only point inside the box is q3's own clock tap, inside before the move as well.
- Hosts: not epyc13 or epyc8.
  - An epyc7 attempt for arm A was refused on disk: epyc7 /srv/opentallas-scratch3 is on the ROOT fs (59 GB). I cancelled my own queued ot-run by exact pid (never admitted). The 220 MB epyc7 copy at /srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3 is SKIPPED by ot-delete while the same path runs on epyc10, so it goes later.
  - epyc10 at launch: MemAvailable 564 GB, scratch3 247 GB.
- Running now (05:11 UTC):
  - pc r8f64 A: DRT 40%, 70259 violations. pc r8f64 B: DRT 40%, 62837 violations.
  - hg_v1 A: global place. hg_v1 B: PDN.
  - hg_v3 A and B: synth/floorplan.

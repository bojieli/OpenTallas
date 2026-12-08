# STAGE1-SPEED: where stage-1 time goes, and the fast profile (2026-12-07 17:50 PST)

Source: every ORFS log ending since 00:00 PST today on intel2, epyc7/8/9/10/13/14 (per-command "Took N seconds" lines; "Elapsed time"), failed attempts included. Scripts + raw data: ~/coord/lanes/evidence/STAGE1-SPEED/.

## 1. Median wall hours per stage (runs that finished that stage today)
| family | synth | floorplan | place | CTS | GRT | detail route | finish |
|---|---|---|---|---|---|---|---|
| S81 column | 0.04 (162) | 0.17 (162) | 0.43 (152) | 1.05 (125) | 0.57 (78) | 4.75 (53) | 0.14 (51) |
| S81 leaf | 0.06 (101) | 0.10 (100) | 2.57 (104) | 1.68 (74) | 1.23 (27) | 4.83 (9) | 0.21 (8) |
| S81 dsdv | 0.27 (36) | 0.23 (36) | 2.08 (36) | 4.09 (18) | 1.10 (5) | 4.16 (4) | 0.25 (3) |
| S81 serdes | 0.44 (8) | 0.44 (8) | 1.50 (8) | 1.77 (7) | 1.19 (2) | 4.48 (2) | 1.03 (2) |
| S81 spine | 0.12 (5) | 0.07 (5) | 0.15 (6) | 0.26 (13) | 0.16 (9) | 1.31 (9) | 0.08 (9) |
| KV PC | 0.17 (35) | 1.61 (34) | 3.51 (27) | 5.15 (2) | 3.93 (2) | 6.87 (1) | 0.31 (1) |
| KV PV | 0.13 (2) | 0.99 (2) | 1.76 (4) | 5.47 (2) | 0.08 (6) | - | - |
| KV hg | 0.02 (14) | 0.36 (12) | 0.63 (18) | 1.50 (13) | 0.57 (18) | 3.80 (7) | 0.26 (7) |
| KV hub | 0.08 (1) | 0.82 (1) | 2.90 (1) | 7.77 (1) | - | - | - |
| QC | 0.15 (34) | 0.19 (31) | 1.12 (34) | 3.78 (23) | 1.53 (21) | 6.16 (15) | 0.34 (16) |
| HEAD | 0.05 (2) | 0.11 (1) | 0.30 (2) | 1.61 (1) | 2.09 (1) | 5.69 (1) | 0.14 (1) |

Many builds never reach route: KV PC 35 synthesised / 1 routed; S81 leaf 101 / 9; dsdv 36 / 4.

## 2. Sub-steps, all families, build-hours today (median per run)
detailed_route 543 (4.6 h) | global_placement 319+72 (0.36) | cts_post.tcl = clock balancing 290 (0.75) | pre_cts.tcl = tap/reset assignment 238 (0.44) | pin_access 138 (0.36) | global_route 87 (0.23) | detailed_placement 56 (fixed a130b9d3b62) | floorplan repair_timing 40 | post_pdn PG checks 35.
cts_post median / max h: KV PV 6.3 (1 run), hub 5.4 (1), dsdv 2.9/5.8, QC 2.6/6.8, KV PC 1.5/1.9, HEAD 1.4, hg 1.2/2.7, serdes 1.1/2.1, leaf 0.8/2.7, column 0.46/4.1, spine 0.09. GRT-RC tap pre-pass (4_2): column 0.58/3.5, serdes 1.3.
Timing-driven global placement: S81 leaf 2.1/7.2 h (86 runs); other families 0.17-0.62 median.
KV PC floorplan: PG macro-reach check median 751 s, max 4958 s (31 runs); post_pdn up to 1127 s.

## 3. Queue and after-route latency
- Queue: 8 ot-run jobs measurable today, launch -> first step median 1-6 min, one KV hub 112 min. At 17:35 one waiter each on epyc7 / epyc8, oldest 4.5 h / 4.3 h (ot-run --status). Wave-internal queue time not measured.
- Load at 17:35: load1 141-265 on 96-112 cores per host (ot-run --status): every wall time above is inflated by this (FLEET).
- Route end -> 6_report: median 12 min (38). Route end -> stage-1 record: median 76 min, max 189 (31). Record -> export: median 16 min, max 58 (23).
- Cause of the 76 min: exact-abstract view built before the record: 6_report -> abstract_exact end median 57 min columns (9), 55 hg (7), 41 QC (8). Runners generated since FLEET's 12-07 change already record early.
- One stage1.log (col_h9_r2 pv2833ee2b, epyc9) says "AUTO_EXPORT not queued: Read-only file system" for the export spool; the timer exported it later. (AUTO-EXPORT owner.)

## 4. The switch: tools/autopilot/stage1_fast.py (main 6a3848fbf8a)
Already off in stage 1 since 12-06 (unchanged): hold/setup repair, timing stops, LEC, merged DRC, layout render.
Now also removed (guards act only inside a stage-1 build, env OT_S1; stage 2 gets the full code; kit_resume ignores the guards):
| removed | stage-1 saving | cost in stage 2 |
|---|---|---|
| clock balancing: subtree / tap / fwd-clock / rck + GRT-RC pre-pass (NOT on columns/spines) | the cts_post and 4_2 hours above | unbalanced tree: more FF hold. Fix by post-route pads (stage1_resume --stage 2) or re-run CTS + re-route (--mode cts, a second ~4-6 h route) |
| reset-tree timing edit (rst_tree, inside pre_cts) | part of pre_cts; share not measured | reset recovery legs; multicycle is allowed there |
| cell census, post-CTS report, tap insertion report, fwd-clock slew stop | minutes; not measured | none |
| second PG macro-reach check (after placement) | 3-7 min median, up to 57 | none (floorplan check and stage-1 record remain) |
| abstract_exact before the record (old runners only) | ~40-57 min per route | run `stage1_fast.py abstract KIT` (or from the export) before die planning uses the view; the blanket LEF blocks all M4/M5 |
KEPT: clock/reset tap assignment, leaf_affinity (cheap hold), rst_removal, pre-GRT repair hook, PG connect and floorplan PG checks, all routing steps.
CORRECTED 18:00 (SIGN-S81): the column pre-GRT FF hold step works and is cheap. Their hook (column only, OT_S1, appended to tapbal_grt.tcl; planned pads OT_PREGRT_HOLD_PAD=all) measured 262 s, cross-tap violators 4,684 -> 66. The 16-minute no-result I cited was their first standalone run in the default "rr" pad mode (repair_timing -hold), which they killed. This profile does not remove their step: columns keep the tap pass, and since main 39091d47df5 --balance skip cannot drop it on a column. Their standalone runner block stays skipped (so it cannot run twice).
Opt-in, not applied (changes placement, routability effect unmeasured): non-timing-driven placement for a leaf not yet at place:
  stage1_resume.py KIT --from place --set GPL_TIMING_DRIVEN=0 --launch

## 5. How each lane applies it
P=/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/stage1_fast.py   (use once rt/current has 6a3848fbf8a; until then /srv/opentallas-scratch2/claude/STAGE1-SPEED/wt/tools/autopilot/stage1_fast.py on intel2, or pipe it: ssh HOST 'python3 -I - host --apply --match X' < stage1_fast.py)
- Running private kits: `python3 -I $P host` (dry list), then `python3 -I $P host --apply --match <your lane dir>`. One kit: `python3 -I $P apply KIT`. Nothing is stopped or restarted; only steps not yet reached are affected.
- Keep balancing for a kit: --balance keep. Force skip: --balance skip. Undo: `python3 -I $P off KIT`.
- New builds: runners generated from main now call it by themselves (OT_S1_FAST=0 turns it off); stage1_resume.py calls it too.
- A build already INSIDE cts_post: the remaining balance files not yet read are skipped. If it has sat there for hours, `stage1_resume.py KIT --from cts` is the owner's call (pre_cts is paid again). Never restart a route.
DONE 17:46: applied to the 185 running wave builds (kit-wave / ot-jobs dirs) on all 7 hosts. Private lane kits NOT touched (owners apply).

- 2026-12-07 17:55 PST: verification on all 7 hosts: 11 skip lines in live place/CTS/GRT logs, 0 hook errors, 0 FAIL_POSTCTS on profiled kits. HEAD-BLOCK and S81-SVC report applying it to their own builds. rt/current is still 740f2c295e66 (does not carry stage1_fast.py yet): until it does, pipe the tool as in section 5, and runners generated from main skip the call (the file test).
- 2026-12-07 18:00 PST: rt/current = 6a3848fbf8a (carries stage1_fast.py; section 5 path works, new runners call it). Checked the 17:46 apply: on column/spine kits no balance file was skipped (reports / census only).

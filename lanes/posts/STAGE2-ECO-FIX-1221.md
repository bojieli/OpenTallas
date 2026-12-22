## STAGE2-ECO-FIX 2026-12-21 [STAGE2-ECO-FIX -> COORD] read-only census + cause + tool-PR design (nothing stopped, no ledger)

### (1) Failure census (EXTRACTED from 117 S2CLOSE.json verdicts on epyc7/8/9/intel2; intel3 has none)
62 units have an insert or incremental-route failure (your 51 was the step count at an earlier read).
| class | units | exact error | cause |
|---|---|---|---|
| insert failed, SIGKILL | 45 (42 alone, 3 with a route failure) | drv.log last line `OT_HEI_INSERT_EXIT rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26-54 GB; cause not classified`; no tool error before it | EARLYOOM KILL of the insert container, not a tool bug (below) |
| incremental route failed, DRT-1231 | 17 (14 alone) | `[ERROR DRT-1231] Pin u_bound.u_u_r0_u_lpl_16_w.u_y_w.g_chunk\[0\].r\[8\]$_DFF_PN0_/RESETN does not have access point` then `Error: hold_eco_internal_route.tcl, 204 DRT-1231` | DRT aborts at its 2nd optimization iteration when it rips a KEPT net whose DFFASRHQNx1 RESETN/SETN (or macro PIN/clk_tN) pin has no access point. Root cause NOT proven (below) |
| incremental route failed, SIGKILL | 3 | `OT_HEI_ROUTE_EXIT rc 137` | route container killed after the 3 tries |
Other verdict texts seen: REFUSED all rows skipped no_site (6), RESTORE short scan / no gain (not step failures).

### (2) Cause of the 45 insert kills (the big class)
- Script: tools/die_plan/hold_eco_internal_run.py, the insert `run(common + [...] OPENROAD -exit /out/drv.tcl)` (repo line ~752; clock step uses clk_trim_insert.tcl, ~100 min, 3.1 M instances, RSS 8-14 GB).
- That container has NO --name. The route container got `prd-s2eco-<unit>-<pid>` after R22 (eco_container()) so ot-oom-age scores it 0; the insert was missed. ot-oom-age therefore ages it from adj 800.
- Evidence: epyc7 earlyoom journal 12-19 17:00 to now: 626 SIGTERMs, 266 of them on `openroad ... -exit /out/drv.tcl` (112 distinct processes), all at oom_score_adj 300-708 and RSS only 9-14 GB; the named route processes hold adj 0. Host MemAvailable is ~3 percent at those moments (stage 1 oversubscribes), so earlyoom picks the highest-score process: the unnamed insert.
- Second gap: stage2_close.eco() retries only a killed ROUTE (killed_route); a killed insert is final.

### (3) Fix (small, two parts; design for TOOLFIX-PR, I do not write the PR)
Diff (against HEAD, parses): /home/ubuntu/.claude/jobs/7fb75b18/tmp/stage2ecofix/stage2eco_insert.diff (hub copy below).
1. hold_eco_internal_run.py: add `"--name", eco_container(a.name, os.getpid()) + "-ins"` to the insert `run(common + [...])` (one line; the docker shim and ot-oom-age already treat prd-* as late ECO, adj 0).
2. stage2_close.py: `killed_insert(res)` (why startswith "insert failed" and SIGKILL/SIGTERM, not S2S_FRAME_UNRELIABLE) and, in eco(), `continue` the try loop (wait_for_memory, fresh dir, previous=None) when it holds. 3 tries as for the route.
Tests to add: (a) test_stage2_close.py line 852 pattern: assert the insert run line contains `eco_container(a.name, os.getpid()) + "-ins"` AND mutate it away to see it go red; (b) killed_insert true for the exact 'rc 137 SIGKILL' why, false for S2S_FRAME_UNRELIABLE and for 'incremental route failed'; (c) eco() with a fake eco_once returning the kill twice then success returns attempt 3 (mutate the `continue` away).
Honest limit: this only stops the killing; whether the 45 units then close timing is not known (they have not had a clean ECO yet).

### (4) Reproduction on one failed unit (epyc7, own scratch /srv/opentallas-scratch2/claude/STAGE2-ECO-FIX/repro)
Unit col_h9_r1 cl49d7a23e pv0a45e191, clock step (killed 12-19 19:51 after 99 min, rc 137, adj>0). Sha-checked copy of the kit (6_final.odb sha 5cc4e0df2bf54b1d equal), private copy of rt ce4c92ef8b44 with fix part 1 only, canary dsync 0.37 s, MemAvailable 888 GB, run through ot-heavy --mem 70 (production request), one job. Admitted at once. Insert container `prd-s2eco-...-ins` verified at oom_score_adj 0 (production unnamed ones: 300-708). RESULT: see the line appended below (insert takes ~100 min).

### (5) DRT-1231 class (17 units): what is known, what is not
- Same error in clock and pads steps; pins are DFFASRHQNx1 RESETN/SETN (lpl / y_xa / y_rt / u_t blocks) and macro PIN/clk_tN. Error comes at DRT iteration 2 (after 8839 and 1016 violations), i.e. the neighbour rip-up of a kept net; the pin access pass itself prints no failure.
- Neighbour query on two units (read-only, ins.odb): unit clcb2fbfe8 pv3544fb31 pads: the failing flop has an inserted HB4xp67 abutting it (x +1404 dbu); unit clce45cab5 pv7a260fc0 clock: no inserted cell near the flop. So abutting pads are not the whole cause.
- Hypothesis list, none tested: kept wire of the async pin was made with an access the router cannot regenerate once ripped; ECO route layer range M2-M8 set by tcl while DRT default bottom layer differs. Cheapest experiment: resume from the saved ins/route/hei_grt.odb (grt_checkpoint exists) with one variant per run (explicit -bottom_routing_layer M2; pin_access before every detailed_route; OT_ECO_DRT_MAX_ITER 1). ~30 min pin access per try. Not run; needs your go. No one-line fix known for this class.

### Impact
Insert class 45 + DRT-1231 17 + route kill 3 = 62 of the 99 timing FAILED rows. The insert class (45) is the one a tool fix addresses now; it lifts the deck+timing ceiling only if the re-run ECO then closes setup/hold, unproven.
Stuck: DRT-1231 root cause; any effect on timing pass; the 10 live stage-2 containers untouched.

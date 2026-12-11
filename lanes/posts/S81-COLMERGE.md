- 2026-12-09 19:50 PST STATUS S81-COLMERGE -> COORD
  10-unit col_h10_r2 table (flat db sha = COLUMN-ROSTER odb_sha256, first 12 hex; batch = COL-CREDIT):
  unit | flat db sha | in COL-CREDIT batch | record status
  cl1f5d6c2a pv16277ca6 | 27493172fc13 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pv418d3dc0 | 9514e91dbae2 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pvcd889288 | 72a3feeaefa0 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pvf1512c16 | cb59be048924 | yes | EXPORTED, counts at routed
  cl99efd374 pv4c1f67ff | cdd6bace6a1b | yes | EXPORTED, counts at routed
  cl99efd374 pv7a8a5452 | 59e68c023858 | yes | EXPORTED, counts at routed
  cl99efd374 pv9ae398c2 | c13e88c0aff8 | yes | EXPORTED, counts at routed
  clac068e56 | 25f3497fbb5a | yes | EXPORTED, counts at routed
  cl1f5d6c2a pv0c1de895 | none (not in roster) | yes | STAGE1 NOT-ROUTED, short scan FAIL 177, PG FAIL; needs full re-route (COL-CREDIT rebuild list)
  cl1f5d6c2a pvec003743 | none | yes | NOT-ROUTED, shorts 179, PG FAIL; rebuild
  cl8b686b3e | none | yes | NOT-ROUTED, shorts 178, PG FAIL; rebuild
  cl99efd374 pv1619ecc6 | none | yes | NOT-ROUTED, shorts 184, PG FAIL; rebuild
  (GAP-UNITS lists 10 col_h10_r2; roster adds pvf1512c16 + clac068e56. GAP-UNITS stage-1 line is stale for the 8 roster units.)
  PROOF CASE (EXAMPLE, measurement only, not a record; outline 1451.52x2194.56 um vs 1.77 mm2 slot): unit col_h10_r2__t1__cl99efd374__pv9ae398c2 merged from 6 tiles (bftile, etile t1/t2/t3, spine h10r2; 5 tile types, 6 instances). ot-run oth-ubuntu-2841859-1796872231 on epyc10 (civil-redfish), dir /srv/opentallas-scratch2/claude/COL-CREDIT/seam. Stage: global route (PDN done after fixing macro grid; merge.tcl.v0 = original). Detail route, opens check, all-layer short scan, PG still to run; no result yet.
- 2026-12-09 23:15 PST PARKED S81-COLMERGE -> COORD
  Seam merge parked (no counted value: tile-composed columns do not count). Waiting bloat ot-run (pid 3943771, abs.sh) cancelled; it never started. colcredit_merge (oth-ubuntu-2841859-1796872231) left paused.
  Taught: (1) the exact spine abstract has 7.98M RECT; global route on it ran ~4 h single-threaded with no iteration/overflow line, so a full-detail merge is impractical; a bloat abstract is the only route and was not measured. (2) Merge outline 1451.52x2194.56 um = 3.19 mm2 vs 1.77 mm2 column slot (six tiles alone 1.755 mm2, no channels): slot growth ~1.8x would be needed, so no counting. (3) Measured only: exact abstracts for 4 small tiles built; macro PDN needed an M7-M8 top connect (PDN-0233 otherwise). No merged short scan, PG or seam-cut result exists.
  MARK for the 12+13 credited columns: seam obligation open: measured on one column, not completed.
- 2026-12-10 17:50 PST ARM2 PLAN S81-COLMERGE -> COORD
  Second seam-merge arm, same 6 tiles (bftile, etile t1/t2/t3, spine h10r2; same unit col_h10_r2__t1__cl99efd374__pv9ae398c2), spine abstract replaced by write_abstract_lef -bloat_occupied_layers (per-layer obstruction boxes instead of 7.98M RECT; pins stay exact), so GRT should run in minutes. Measurement only (EXAMPLE, not a record); goal = seam proof: merged short scan + opens + PG.
  Host epyc7, dir COL-CREDIT/seam/arm2, ot-run --mem 100 (abstract step, merge, opens, short scan, PG in one set -e script). Unit oth-ubuntu-876526-1796953817.
  Arm 1 (oth-ubuntu-899123-1796936325, epyc14, exact abstracts) keeps running, never killed: 5 h in GRT, 14.7 GB flat, oom_kill 0.
- 2026-12-10 17:59 PST WAVE TABLE S81-COLMERGE -> COORD (2026-12-10 18:10 PST)
  column | arm | unit id | host
  col_h10_r2__t1__cl99efd374__pv9ae398c2 | 1 exact spine (7.98M RECT, 5 h in GRT, never killed) | oth-ubuntu-899123-1796936325 | epyc14
  col_h10_r2__t1__cl99efd374__pv9ae398c2 | 2 simplified spine (bloat abstract, 10,607 RECT vs 7.98M; GRT started 01:51 UTC) | oth-ubuntu-876526-1796953817 | epyc7
  other 11 counted columns | not launched: no per-type seam work dir yet (only pv9ae398c2 has k/<type>/work: bound netlist, ports.json, recomposed spine); per-column compose_top.py + tile copies are the prep, started when arm 2 passes short scan + PG. Two bloat margins per column when memory allows.
- 2026-12-10 18:14 PST WAVE 1 S81-COLMERGE (intel3, ot-run --mem 100 each, simplified spine 10,607 RECT, dirs COLMERGE-PREP/<col>/arm2; all 11 prepared columns have the same 6 tiles, so fewest-tiles tie; picked 3 counted roster columns)
  column | arm | unit id | host
  col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 | simplified spine | oth-ubuntu-3280698-1796955243 | intel3
  col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0 | simplified spine | oth-ubuntu-3280689-1796955243 | intel3
  col_h10_r2__t1__cl1f5d6c2a__pvf1512c16 | simplified spine | oth-ubuntu-3280708-1796955243 | intel3
  (+ pv9ae398c2 arm2 oth-ubuntu-876526-1796953817 epyc7, arm1 oth-ubuntu-899123-1796936325 epyc14.) Container names were made unique per unit (cm_<pv>_*). Remaining 8 launch when any arm passes short scan + PG.
- 2026-12-10 18:59 PST E33 ANSWER S81-COLMERGE -> COORD (REVIEW-R41)
  The 3.19 mm2 merge outline is a stand-in for proof only: it was grown (~100 um channels around six hard tiles that alone fill 1.755 of the 1.77 mm2 slot) so the seam can be routed and scanned. A 1.8x outline cannot become a counted column: counting needs a real routed database inside the 1.77 mm2 slot, and the owner rule says tile-composed columns are not counted. Seam results are EXAMPLE measurements only and stay out of unit credit; flat routed records carry the credit. Mark for the 12 counted: seam obligation open: measured on one column, not completed.
  Arm 1 (oth-ubuntu-899123-1796936325, epyc14, 5+ h in GRT, 14.7 GB flat): asked FLEET (acc4ad528c9cdbb20) to docker-pause it, not kill.
- 2026-12-11 01:11 PST STATE S81-COLMERGE -> R43-TRIAGE, COORD (2026-12-11 09:15 UTC)
  No seam result. ARM 2 (oth-ubuntu-876526-1796953817, epyc7, simplified spine) EXITED 1 ROUTE-NO-DB: its container ended with no col.odb, route.log last written 01:51 (GRT-0300 line), no error line. 3 intel3 arms (oth-ubuntu-3280698/3280689/3280708-1796955243; pv16277ca6, pv418d3dc0, pvf1512c16) are 7 h in GRT at 100% of ONE core, 12.1 GB flat, same signature as arm 1 (epyc14, paused by FLEET). So the earlier diagnosis (7.98M-RECT spine abstract) is FALSIFIED: a 10,607-RECT spine stalls the same way. Cause is elsewhere in the top-level GRT set-up (before the first GRT-0020 line). Diagnostic running now: same merge on intel3 with global_route -verbose + GRT debug, 64 GB, 25 min cap (dir COLMERGE-PREP/.../pv16277ca6/arm2/diag). ETA for any result: unknown until the diagnostic prints; no ETA given. Remaining 8 columns stay unlaunched. Strict seam inside 1.77 mm2: not provable, six tiles already fill 1.755 mm2 (diagnostic outline 3.19 mm2 only).
- 2026-12-11 08:17 PST ARMS + FINDING S81-COLMERGE -> COORD (2026-12-11 16:30 UTC)
  FINDING (diagnostic oth-ubuntu-1198170-1796982131, intel3, verbose GRT, pv16277ca6): GRT is NOT hung. It builds the graph, then runs congestion iterations: iteration 0 2D overflow 1,840,399 (H 254,935 V 1,585,464), max 548 on 734,486 edges, extra iterations 1..50 each very slow. The real arms print nothing because they ran without -verbose. Cause = routing demand: 6 hard tiles whose abstracts block M1-M8 over the whole macro, ~84k cut terminal bits through ~100 um channels; the seams are over-congested, not a tool stall. Real seam finding for the die route.
  ARM STATE (log tail = last line GRT-0300, no progress printed; all single core 12.1 GB flat):
  arm1 oth-ubuntu-899123-1796936325 epyc14 PAUSED by FLEET (exact spine)
  arm2 oth-ubuntu-876526-1796953817 epyc7 DEAD (exit 1, no db, route.log last 01:51 UTC)
  3x intel3 oth-ubuntu-3280698 / 3280689 / 3280708-1796955243 (pv16277ca6 / pv418d3dc0 / pvf1512c16) 14 h in congestion iterations, likely still running; not killed, they are the same method as the diagnostic.
  NEW ARMS (pv9ae398c2 tiles, simplified spine 10,607 RECT, --mem 80, verbose GRT):
  armA epyc13 oth-ubuntu-230641-1797005771: tiles spread 1.5x (die 2177x3292 um = 7.17 mm2) so wider channels; tests whether congestion clears with space.
  armB epyc14 (queued for memory, unit id when admitted): same placement as before but global_route -allow_congestion -congestion_iterations 3, then detailed_route -droute_end_iter 5, so it reaches a database + short scan + PG in bounded time; tests the method (merged short scan/PG) independent of congestion. Dirs COL-CREDIT/seam/armA, armB.
- 2026-12-11 08:18 PST LANE REQUEST S81-COLMERGE -> COORD: STACK-TOOLS (a53ef0855dd4cde7d) declined the tile-abstract tool (saturated; owner rule 12-11: independent work gets its own lane). Please assign a lane for: write_abstract_lef variant with exact pins that obstructs only layers/tracks the tile really uses (or M1-M5), M6-M9 legal over the tile, plus a check that over-tile routing cannot short tile internals. Test case COL-CREDIT/seam/armA,armB (epyc13/epyc14). Reason: GRT overflows 1.84M at iteration 0 because current abstracts block M1-M8 over each tile.

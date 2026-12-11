# CENSUS-STAGEFAIL (12-04, lane CENSUS-STAGEFAIL)

Class UNCENSUSED/STAGE-FAIL: 18 S81 rows (+1 KV row, kv3_pv_v7e, listed separately). Source: CLASS-OWNERS.tsv.

| Count | Cause (exact text) | Kind | Types | Fix | Status |
|---|---|---|---|---|---|
| 12 | "INFRA-DEAD: gen host epyc7 unreadable (no ot-run status) and the row silent for 2.1-4.4 h; unit stopped" at preflight/gen_lint/place | mechanical/infra (host epyc7 outage, not design) | col_h9_r0_p5 pv35382794, pvb22875c0; col_h9_r1 pv6c1e320a, pv47efee8f, pv88891f20, pvcb813ee7, pv2cabd9a9, pv49636389, pv4bd36c74, pvc22584f3; col_h10_r0_p4 pv07945c1e; col_h9_r0_p3 cl8ce97bcb pvc11684b5; col_h9_r2 cl...pv37074264 | epyc7 is up again (uptime 25 d, load ~98); unit relaunches on load-aware host | NOT relaunched, see policy note |
| 4 | "INFRA-RETRY (not-run: the command never started; requeued in 60 min, not an attempt)" at gen / kit_rtl / place | mechanical/infra (admission/not started) | col_h9_r0_p1 pv697f40c9 (place), col_h9_r0_p3 pv4cfde03b (kit_rtl), col_h9_r0_p2 pv5752c4ff (gen), col_h9_r0_p3 pv13474472 (gen) | auto requeue; no KIT_RTL content error was recorded (command never started) | NOT relaunched |
| 1 | cts: "[ERROR ODB-0269] Unable to open /0c to write markers" (TT setup 114.6) | tool fault (marker-write path, empty dir name; old plan/kit 485bc8164f) | col_h9_r0_p5 pvf71da13a | marker path fix in tool, then rerun on current kit | Not relaunched: old plan |
| 1 (KV) | cts: "[ERROR GRT-0229] Vertical edge usage exceeds the maximum allowed. (1872,161) usage=3609 limit=3400" (TT setup -110.4) | design (routing congestion, old plan/kit) | kv3_pv_v7e (REFLOOR-KV) | floorplan/routing-demand change under REFLOOR-KV | owned by REFLOOR-KV |

Not found in any row: PPL-0061, RESYNTH-GUARD, OOM, bind failure.

Policy note: all 18 S81 rows are owned by S81-COL-ONEBUILD-PREP, tagged "not current" plan/kit, "NO MEASUREMENT" (except one), and the column family rule is "no variant builds until the representative (col_h9_r2 clce45cab5 pvdc7d4221 one-build + col_h9_r1 pv0bab1162 P1 clock) signs". Relaunch of a stale-kit variant would be superseded work, so none were relaunched. The only mechanical fault with a tool fix pending is ODB-0269.

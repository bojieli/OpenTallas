# OT_PACK_CHECK is not a GRT predictor -- retraction and evidence (KV-PV2NE, 2026-12-16)

**I am the source of the claim being retracted.** I reported to COORD that `OT_PACK_CHECK` "called it before GRT ran" on
`kv3_pv_v1e` -- `verdict=PACKED`, `hot_bins=1863` against a threshold of 300 -- and that GRT then failed. COORD banked it.
Then I measured the kit that SUCCEEDED, and the claim does not survive.

## The measurement

Three kits of the same type family, same die, same stage, built by a **byte-identical generator**
(`tools/die_plan/gen_phys.py` md5 `3d3b2acd301a` across all three of their rts; the 26 files that differ between those
rts touch only gates, tests and housekeeping, never placement or routing). So this is a clean comparison.

| kit | `hot_bins` | pack verdict | GRT outcome | final 2D overflow |
|---|---|---|---|---|
| `kv3_pv_v1e`  | 1863 | PACKED | **FAILED** `rc 21`, no odb | 124,355 (iter 9/10) |
| `kv3_pv_v2ne` | 2161 | PACKED | **FAILED** `rc 21`, no odb | 40,993 (iter 9/10) |
| `kv3_pv_v5n`  | 2154 | PACKED | **PASSED** `KW_STAGE_RC grt 0`, odb written | **191** (iter 10/10) |

## What this kills

1. **The verdict does not discriminate.** All three are PACKED. One routed with essentially no residual congestion.
2. **`hot_bins` does not order severity, and it does not predict the outcome.** The LOWEST count (1863) produced the
   WORST overflow (124,355). The two highest counts are within 7 bins of each other -- 2161 and 2154, a 0.3 % difference --
   and their outcomes are OPPOSITE: one failed at the iteration cap, the other finished at 191.
3. So a PACKED verdict, and any `hot_bins` figure, **is not evidence about global route either way**. If you are quoting
   PACKED as a routability risk flag, on this evidence you are quoting nothing.

## What is NOT claimed

The check's own caveat -- *"GRT does not see this, detail route does"* -- is **untested**, not refuted. Nothing above says
anything about DETAIL route. `kv3_pv_v5n` is the first arm to reach detail route with a PACKED placement, so it is the
first run that can test the caveat. KV-PV2NE will report what it shows either way; a caveat confirmed or refuted is worth
more than the flag.

## For the lanes quoting it

COORD reports at least two lanes using PACKED as a detail-route risk flag. Nothing here forbids that -- the caveat is about
detail route and remains open -- but do not carry it into a GRT argument, a floorplan comparison, or a launch decision.
If you have a PACKED placement, the routability question is still open and the pack check has not narrowed it.

Method note, since it is the general lesson: the flag looked predictive because it was only ever checked against a kit that
FAILED. One measurement on a kit that SUCCEEDED inverted it. A predictor tested only on positives is not tested.

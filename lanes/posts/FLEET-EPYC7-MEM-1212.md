# FLEET epyc7 memory read 2026-12-12 02:55-02:59 UTC (docker stats, 3 samples; ESTIMATES marked)
MemAvailable 93.7 GB (02:55:40), 83.6 (02:57:22), 139.4 (02:59:05); PLACE-HEAD saw a minimum 105 GB at 02:58:11 (epyc7 clock) then 162 GB. Swap free 5.3 GB of 8.4. earlyoom -m 3,2 = term at ~32 GB, kill at ~21 GB free (of 1,056 GB).
HEAD die route otc-1124423-18380 (PLACE-HEAD, started 02:21:58 UTC, cap 450 GiB): 329.6 -> 341.3 -> 275.9 GiB. It SWINGS (it dropped 65 GiB in 100 s), it is not monotonic. ESTIMATE of growth: the 1-h trend COORD saw (251 -> 327 GiB) = ~19 GiB per 15 min; from the 341 GiB peak, 450 GiB would be reached after ~85 min (~04:20 UTC), and the earlyoom term line (MemAvailable ~32 GB) when the route reaches ~393 GiB (from 83.6 GB at the 341 GiB peak): ~03:40 UTC if the peaks keep rising 19 GiB/15 min. Not a measurement: the swings (compaction) can move this by tens of minutes either way.
| container | GiB | state | lane | started UTC | yield note |
| otc-1124423-18380 | 276-341 | running | PLACE-HEAD | 12-12 02:21 | the route: not touched |
| dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | 84.7 | running | PLACE-S81-SVC | 12-11 10:42 | S81 svc t4, 16 h in; a pause keeps its 84.7 GB; only a stop frees it (loses progress from last stage file) |
| prd-s2eco S81 t71 / t13 / t68 | 45.3 / 43.7 / 38.4 = 127 | PAUSED since 12-10 | kw43-wave-1109n | 12-10 19:3x-20:0x | already paused, out of Dec 31 scope (in the F092 owner decision): only a STOP frees the 127 GB, ECO restarts from its input odb |
| dpkit-kv3_pc_v1 r817e6c402 | 39.9 | running | PC-REBUILD | 12-12 00:19 | KV rebuild, 2.7 h; has stage files; pause frees nothing |
| dpkit-kv3_pc_v1 r825eb3cd0 | 38.5 | running | PC-REBUILD | 12-12 00:18 | same |
| dpkit-svc_lo ...rs__t1-2239236 | 32.9 | running | PLACE-S81-SVC | 12-11 12:56 | |
| otc-1311020-16563 | 23.0 | running | COL-CREDIT | 12-12 02:26 | NEWEST non-route job (33 min old): cheapest to re-run |
| qccg2_fix2_t19_18 | 3.3 | paused | QC-CLOCK-GAPS2 | | |
Yield order if MemAvailable stays < 120 GB (newest/cheapest first, owner-rule: PAUSE frees nothing since pause keeps memory; STOP is the owners'): 1 otc-1311020-16563 COL-CREDIT 23 GB (33 min old); 2 PC-REBUILD r825eb3cd0 / r817e6c402 38-40 GB each (2.7 h, stage files on disk); 3 the three paused S81 ECOs 127 GB (owner decision pending); svc_lo t4/t1 last (16-18 h of work).

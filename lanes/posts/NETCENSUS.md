# NETCENSUS-ALL static census of register insertion (tools/netpipe) and congestion/DRC tools on the 462 unclosed non-HBM types

Lane NETCENSUS-ALL, 2026-12-05 12:28 PST. Rows: ~/coord/lanes/CLASS-OWNERS.tsv (HBM 105 parked, not censused): S81 354, KV 83, QC 24, HEAD 1 = 462. TSV: ~/coord/lanes/NETCENSUS.tsv. No builds, no CTS/route, inserter-only runs through ot-run (unpinned per type to the host that holds its database), outputs under <scratch2>/NETCENSUS/out/<type>/ on each host.

## Method and PREDICTED vs MEASURED
- MEASURED: failing setup slack comes from the CLASS-OWNERS record (cause_full / measured_progress; worst TT setup or cts_setup below -42 ps) and, for iter runs, from the type's own CTS/GRT/final database (column meas_frame_wns / meas_frame_nfail, re-timed by netpipe in its report frame).
- PREDICTED: tools/netpipe main a5eb1499f4c run on the type's newest placed database (3_place.odb), mode iter (NP_REPORT = the type's CTS/GRT/final DB) when such a DB exists, else mode post. Output = flops the tool would insert, added area, placed-frame WNS/failing endpoints before/after (placed frame, ideal clocks, placement RC). Placed-frame and measured CTS/GRT frame differ (clock latency, routing RC, latch-start paths), so predicted after-WNS is indicative, not a sign-off claim. Nothing was routed; no equivalence proof.
- Candidate set for the tool run = types with a measured setup number below -42 ps AND a placed database on the fleet. Types failing only on DRC/congestion/hold/defect or with no failing number were not run (the tool has nothing to cut) and are classified from the record.
- Databases: scanned every fleet host (epyc2/7/8/9/10/13, intel1) for 3_place/4_1_cts/4_cts/5_1_grt.odb and matched by exact type name; 344 of 462 types have a placed DB.
- Categories: ADDRESSABLE-PREDICTED = tool inserts flops and predicted placed-frame WNS >= -42 ps; PARTIAL-PREDICTED = inserts flops, still < -42 ps (residue listed: LATCH-START/LATCH-END/LOOP/PORT-IN/CLK-LATENCY are not cuttable); TOOL-NO-CUT = tool ran, 0 flops (nothing cuttable or placed frame passes); TOOL-ERROR/NOT-FINISHED = see note; SETUP-FAIL-NO-DATABASE = setup failing, no database; CANNOT-* = failure class the tool does not address.

## Aggregate by die x category (types)

| category | S81 | KV | QC | HEAD | total |
|---|---|---|---|---|---|
| ADDRESSABLE-PREDICTED | 5 | 0 | 1 | 0 | 6 |
| PARTIAL-PREDICTED | 26 | 37 | 0 | 0 | 63 |
| TOOL-NO-CUT | 16 | 0 | 3 | 0 | 19 |
| TOOL-ERROR | 3 | 0 | 1 | 0 | 4 |
| NOT-FINISHED | 2 | 1 | 0 | 0 | 3 |
| SETUP-FAIL-NO-DATABASE | 17 | 4 | 0 | 0 | 21 |
| CANNOT-CONGESTION | 13 | 4 | 2 | 1 | 20 |
| CANNOT-DRC | 49 | 2 | 1 | 0 | 52 |
| CANNOT-HOLD | 12 | 0 | 1 | 0 | 13 |
| CANNOT-FUNCTIONAL-DEFECT | 9 | 1 | 1 | 0 | 11 |
| SETUP-CLASS-NO-MEASURED-FAIL | 9 | 7 | 3 | 0 | 19 |
| NO-FAILING-MEASUREMENT | 193 | 27 | 11 | 0 | 231 |
| TOTAL | 354 | 83 | 24 | 1 | 462 |

## Tool-run types: flops, area, predicted gain (PREDICTED) vs measured failing slack (MEASURED)

| die | tool-run types | could address (flops>0) | predicted closed (>= -42) | flops (sum) | area um2 (sum) | median measured WNS ps | median pred WNS before -> after ps | endpoints<-42 before -> after (sum) |
|---|---|---|---|---|---|---|---|---|
| S81 | 47 | 31 | 5 | 417217 | 179952 | -218.8 | -223.8 -> -223.8 | 149243 -> 136924 |
| KV | 37 | 37 | 0 | 184608 | 70832 | -239.3 | -283.6 -> -260.1 | 107156 -> 83379 |
| QC | 4 | 1 | 1 | 515 | 182 | -96.5 | -60.5 -> -60.5 | 4962 -> 4962 |
| ALL | 88 | 69 | 6 | 602340 | 250966 | -215.8 | -251.7 -> -231.1 | 261361 -> 225265 |

## By CLASS-OWNERS class (die, class: types, tool-run, could-address, predicted-closed, cannot-address)

| die | class | types | tool-run | flops>0 | predicted closed | CANNOT (congestion/DRC/hold/defect) | setup fail no DB | no failing measurement / other |
|---|---|---|---|---|---|---|---|---|
| HEAD | HEAD-EAST-SPLIT | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| KV | WAITS-FAMILY-ROUTE | 75 | 37 | 36 | 0 | 5 | 4 | 29 |
| KV | UNCENSUSED/STOPPED | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| KV | KV-SYSC-ABI-CALENDAR | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| KV | KV-K2-ROUTABILITY | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| KV | UNCENSUSED/DRC | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| KV | UNCENSUSED/UNKNOWN | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| KV | UNCENSUSED/STAGE-FAIL | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| KV | UNCENSUSED/ROUTE-NOT-LAUNCHED | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| QC | QC-PG-UNPOWERED | 12 | 3 | 0 | 0 | 3 | 0 | 6 |
| QC | QC-SL-NEARMISS | 3 | 2 | 1 | 1 | 1 | 0 | 0 |
| QC | QC-SU_C-SEAT | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| QC | QC-GLUE-PERIOD | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| QC | QC-SL-ST_A-CORNER | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| QC | QC-SL-STATION-STRIP | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| QC | QC-SL-FE-KNEE-CONG | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| QC | QC-COLL-STRUCT | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| QC | QC-SLECTL-HC-STATION | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| S81 | WAITS-FAMILY-ROUTE | 54 | 5 | 0 | 0 | 40 | 1 | 8 |
| S81 | UNCENSUSED/STOPPED | 48 | 0 | 0 | 0 | 0 | 1 | 47 |
| S81 | UNCENSUSED/RUNNING | 46 | 4 | 0 | 0 | 0 | 0 | 42 |
| S81 | S81-LEAF-INHERENT-HICHAIN | 29 | 7 | 6 | 2 | 9 | 0 | 13 |
| S81 | S81-LEAF-WAITS-REP | 28 | 12 | 7 | 3 | 8 | 0 | 8 |
| S81 | UNCENSUSED/DRC | 21 | 0 | 0 | 0 | 21 | 0 | 0 |
| S81 | UNCENSUSED/STAGE-FAIL | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| S81 | UNCENSUSED/HELD | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| S81 | S81-SVC-REACH | 16 | 8 | 7 | 0 | 0 | 7 | 1 |
| S81 | UNCENSUSED/NEVER-LAUNCHED | 13 | 0 | 0 | 0 | 0 | 0 | 13 |
| S81 | UNCENSUSED/NOT-LAUNCHED | 12 | 0 | 0 | 0 | 0 | 0 | 12 |
| S81 | S81-DSDV-D1-XSRAM | 7 | 3 | 2 | 0 | 0 | 2 | 2 |
| S81 | UNCENSUSED/SETUP | 6 | 4 | 3 | 0 | 0 | 0 | 2 |
| S81 | S81-C5-LPL-LANDING | 3 | 2 | 1 | 0 | 0 | 0 | 1 |
| S81 | S81-C-LNLAND-CKPIN | 3 | 1 | 0 | 0 | 0 | 1 | 1 |
| S81 | S81-DSDV-D3-XFIN-OUTREG | 3 | 0 | 0 | 0 | 0 | 1 | 2 |
| S81 | UNCENSUSED/ROUTE-NOT-LAUNCHED | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| S81 | S81-D-SVC-MACRONAME | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| S81 | S81-C6-CHN-BOUNDARY | 2 | 1 | 1 | 0 | 1 | 0 | 0 |
| S81 | S81-LEAF-REP | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| S81 | UNCENSUSED/QUEUED | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| S81 | S81-H-SERDES-CONG | 2 | 2 | 2 | 0 | 0 | 0 | 0 |
| S81 | S81-DSDV-D2-RINGSTOP | 2 | 0 | 0 | 0 | 0 | 1 | 1 |
| S81 | S81-DSDV-D5-OLD-XG | 2 | 0 | 0 | 0 | 0 | 1 | 1 |
| S81 | S81-COL-ONEBUILD-PREP | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| S81 | UNCENSUSED/HOLD | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| S81 | S81-DSDV-D7-LEPRX | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| S81 | S81-H-ENG-CONG | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| S81 | S81-LEAF-RINGHOP-HOLDPAD | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| S81 | S81-H-BKSEL-CONG | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| S81 | S81-LEAF-FEEDTHRU-CONG | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| S81 | S81-C8-GUNIT | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| S81 | UNCENSUSED/OVERFLOW | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| S81 | S81-DSDV-D4-LANDSEAT | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| S81 | S81-DSDV-RINGSTOP-FENCE | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

## Predicted-closed types (flops>0, placed-frame WNS after >= -42 ps)

| die | type | measured setup WNS | measured-frame WNS (re-timed) | pred WNS before -> after | flops | area um2 |
|---|---|---|---|---|---|---|
| S81 | ot_s81sl_leaf__t31 | -92.0 | -103.6 | -22.8 -> -23.3 | 1214 | 424.876 |
| S81 | ot_s81sl_leaf__t26 | -84.8 | -162.4 | 34.0 -> 33.0 | 128 | 44.79 |
| S81 | ot_s81sl_leaf__t10 | -140.0 | -98.5 | -109.4 -> -24.8 | 257 | 89.929 |
| S81 | ot_s81sl_leaf__t50 | -167.3 | -71.3 | 47.2 -> 45.2 | 684 | 239.535 |
| S81 | ot_s81sl_leaf__t36 | -267.5 | -240.8 | -195.0 -> -22.0 | 1 | 0.35 |
| QC | slw_su_l1__clcc9d0155 | -55.4 | -120.0 | 16.6 -> 16.6 | 515 | 181.973 |

Full per-type table (all 462 rows, incl. residue classes and notes): ~/coord/lanes/NETCENSUS.tsv

## Gain split on tool-run types (PREDICTED, placed frame)

| die | tool-run | 0 flops | flops, placed frame already >= -42 before | flops, moved from < -42 to >= -42 | flops, still < -42: WNS better by > 5 ps | within 5 ps | worse by > 5 ps |
|---|---|---|---|---|---|---|---|
| S81 | 47 | 16 | 3 | 2 | 9 | 11 | 6 |
| KV | 37 | 0 | 0 | 0 | 20 | 8 | 9 |
| QC | 4 | 3 | 1 | 0 | 0 | 0 | 0 |
| ALL | 88 | 19 | 4 | 2 | 29 | 19 | 15 |

## Not finished / errors

- S81 col_h9_r1__t1__cl49d7a23e__pv36da905c NOT-FINISHED rc=None: no result file [epyc9]
- S81 gunit__t1 TOOL-ERROR rc=1: 807 invalid command name "NULL" netpipe: OpenROAD failed rc=1 (see /srv/opentallas-scratch2/NETCENSUS/out/gunit__t1/iter/loop.log) [epyc9]
- S81 ot_s81sl_leaf__t57 TOOL-ERROR rc=1: allas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/18a2688b741/items/ot_s81sl_leaf__t57/gen/ot_s81sl_leaf__t57/config.mk' [epyc2 (host terminated 12-05)]
- S81 dsdv_slice_c1x_C__t5 TOOL-ERROR rc=1: no result file [epyc2 (host terminated 12-05)]
- S81 svc_lo_dsdv_svc_rs_w__t1 NOT-FINISHED: stopped by this lane after more than 16 h without a result [epyc8]
- QC cbn_q11__cl49ae4555 TOOL-ERROR rc=1: esults base under /srv/opentallas-scratch3/claude/ot-jobs/cbn_q11__cl49ae4555-route-dear-crayfish-2242556-1796388116/work, found 0 [epyc2 (host terminated 12-05)]
- KV kv3_pc_v1__cl4ea58a5c__r8afe1e027 NOT-FINISHED rc=None: no result file [intel1 (host terminated 12-05)]

## Caveats
- Predicted after-WNS is the inserter-only placed frame; the real loop's keep-only-on-gain accept test was not run.
- Placed-frame ideal-clock numbers hide latch-start and clock-latency failures.
- Jobs went through ot-run with --hosts set to the host holding each database.
- PHYSLOOP/AUTOLOOP congestion and DRC tools were not run (they need a live route session); CANNOT-* classes have no register-insertion lever.
- epyc2 and intel1 are terminated; results collected from them earlier are retained in the TSV.

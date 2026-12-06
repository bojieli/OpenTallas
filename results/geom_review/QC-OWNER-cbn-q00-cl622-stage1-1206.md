# QC OWNER cl622 Stage 1 detailed-route review

**ISSUES-ACCEPT for one Stage 1 detailed route.** I inspected the floorplan, density, and GRT congestion plots of the recovered E7 checkpoint for `cbn_q00__cl622f65d2`. The checkpoint is `5_1_grt.odb`, 990,227,669 bytes, native SHA-1 prefix `c156b5d0815ca51ccb42`. Its CTS is the previously reviewed retained implementation.

The 1,235.52 × 2,566.08 µm outline carries four large NK macros and five small hard landings. The four large macros leave a 172.80 µm vertical center corridor and 60.48 µm cross corridor. Density stays below 0.488 at the 64 × 64 sample resolution. The cross corridor is clear in the GRT plot. Repeated congestion occurs on the west NK perimeter and near lower-right pin access, including above-macro signal tracks. The native report contains 341 marker boxes, total overflow 347, and at most four tracks of overflow on one edge. The broad corridors and localized markers support a detailed-route measurement from this exact global route.

The run routed 4,919 clock nets with zero clock overflow and 281,417 signal nets with no antenna violations. PG checks bound 800,322 terms with zero opens. Detailed routing, short scanning and final PG connectivity remain pending.

The exact render and native reports are on E7 in `/srv/opentallas-scratch2/claude/QC-OWNER/cbn_q00__cl622f65d2-final-grt-review-1206`. Continue from this GRT ODB under Stage 1 and retain the prior CTS and GRT evidence.

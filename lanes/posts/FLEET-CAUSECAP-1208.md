# FLEET: CAUSE-CAP and failed-gate rows by cause and owner (2026-12-08 10:58 PST)

No retry key was added: no held cause has a fix on rt/current that a relaunch would use, and most rows already hold a routed database.

## Held by CAUSE-CAP: 42 rows

| rows | not yet stage 1 | die | cause class | owner lane | fix on rt/current | action |
|---|---|---|---|---|---|---|
| 33 | 33 | s81 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no for the wave chain (fixed now: signoff_chain passes SIGNOFF_DOCKER=docker, push in progress) | record the existing routed database again; do not relaunch |
| 2 | 0 | qwen_compute | superseded plan block | QC-INT-R3 | unit already stage 1 | none |
| 2 | 2 | s81 | unclassified at src_manifest | COL-CREDIT | no | read the log, classify |
| 1 | 0 | qwen_compute | kit not self-contained | QC-INT-R3 | unit already stage 1 | none |
| 1 | 1 | qwen_compute | post-CTS hold stop | ATTEND | no | hold fix by owner |
| 1 | 1 | s81 | STA not run | COL-CREDIT | no | record the database |
| 1 | 1 | s81 | GRT overflow | COL-CREDIT | no | physical fix by family lane |
| 1 | 1 | s81 | stopped from outside | S81-WIDEN-BIND | infra, no code fix | re-queue if still wanted |

## Failed queue gate: 96 rows

| rows | not yet stage 1 | die | cause class | owner lane | fix on rt/current | action |
|---|---|---|---|---|---|---|
| 37 | 37 | s81 | TIMING (stage 2) | COL-CREDIT | not a stage-1 blocker | record the existing routed database; timing is stage 2 |
| 36 | 36 | s81 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no for the wave chain (fixed now: signoff_chain passes SIGNOFF_DOCKER=docker, push in progress) | record the existing routed database again; do not relaunch |
| 6 | 0 | s81 | SCAN-TOOL (sudo in sealed job) | COORD | no for the wave chain (fixed now: signoff_chain passes SIGNOFF_DOCKER=docker, push in progress) | record the existing routed database again; do not relaunch |
| 2 | 0 | qwen_compute | kit dir missing | QC-INT-R3 | no | relaunch only if still wanted |
| 2 | 2 | s81 | GRT overflow | S81-SVC | no | physical fix by family lane |
| 2 | 2 | s81 | GRT overflow | S81-WIDEN-BIND | no | physical fix by family lane |
| 2 | 2 | s81 | DRT no path | COL-CREDIT | no | physical fix by family lane |
| 2 | 2 | s81 | router DRC > 0 | COL-CREDIT | no | repair or physical fix; stage 1 may record with router DRC noted |
| 1 | 0 | s81 | stopped from outside | COORD | infra, no code fix | re-queue if still wanted |
| 1 | 1 | qwen_compute | kit dir missing | ATTEND | no | relaunch only if still wanted |
| 1 | 0 | s81 | TIMING (stage 2) | COORD | not a stage-1 blocker | record the existing routed database; timing is stage 2 |
| 1 | 0 | qwen_compute | DRT no path | QC-INT-R3 | no | physical fix by family lane |
| 1 | 0 | s81 | GRT overflow | COORD | no | physical fix by family lane |
| 1 | 1 | s81 | STA not run | COL-CREDIT | no | record the database |
| 1 | 1 | s81 | GRT overflow | COL-CREDIT | no | physical fix by family lane |

## Rows

| kind | die | unit@attempt | cause class | owner | stage 1 | last failure |
|---|---|---|---|---|---|---|
| CAUSE-CAP | qwen_compute | slw_st_a_v1__clfc5867a6__pvdf8e5ca4@12 | kit not self-contained | QC-INT-R3 | yes | KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/tl-qcstav2/rk/sta_cland_ |
| CAUSE-CAP | qwen_compute | slw_su_c__cl19bb38ef@19 | post-CTS hold stop | ATTEND | no | post-cts-hold: FAIL_POSTCTS FAIL_POSTCTS FF structural hold gate: OT_HOLD_GATE FAIL FF wns_ps -344.28 endpoints 5643 (true negative slack):  |
| CAUSE-CAP | qwen_compute | sle_st_a_v1__cl989804f6__cl18eece69@13 | superseded plan block | QC-INT-R3 | yes | wave no longer wants it: qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69@13 row efdb36e864@13 CANCELLED class SUPERSEDED: queue job 7cb5ef3 |
| CAUSE-CAP | qwen_compute | slw_st_a_v1__clb036e152@8 | superseded plan block | QC-INT-R3 | yes | wave no longer wants it: qwen_compute/slw_st_a_v1__clb036e152@8 row efdb36e864@8 CANCELLED class SUPERSEDED: queue job 3519b410fac3 on a sup |
| CAUSE-CAP | s81 | col_h9_r2__t1__cl87f3ff59@12 | GRT overflow | COL-CREDIT | no | grt-overflow: drc 0 GRT-0116] Global routing finished with congestion. Check the congestion regions in the DRC Viewer. |
| CAUSE-CAP | s81 | col_h9_r0_p4__t1__cl8ef405e8__pv70731479@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r1__t1__cl49d7a23e__pv152ea348@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r1__t1__cl49d7a23e__pv2f96c04f@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r1__t1__clf32cde8d__pvee46d7b8@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__cl774acf45__pvea45273b@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clb8d86cd5__pv8d57997d@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clb8d86cd5__pvb2cd22a7@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clb8d86cd5__pvf0595d0f@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clb8d86cd5__pvf1445dce@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clc9ad8f7e__pvf079625b@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv06a1adf6@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv14626557@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv22267ca0@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv2833ee2b@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv37074264@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv40e9fb5a@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv4754d912@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv4937edd4@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv7a260fc0@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv7c30fd4e@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv843b0fff@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv8b5a5980@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pv9cc104a8@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pva119e808@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvaa9a1324@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvb11188eb@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvb6ec679e@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvc6132d1e@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvcd1d9f5f@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvf57acd2b@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvf9c773d5@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvfb42a1ad@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r2__t1__clce45cab5__pvfd79e8b6@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| CAUSE-CAP | s81 | col_h9_r1__t1__cl49d7a23e__pv9a5bd576@4 | STA not run | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN |
| CAUSE-CAP | s81 | ot_s81sl_leaf__t14@11 | stopped from outside | S81-WIDEN-BIND | no | cancelled: ot-run: interrupted (signal 15 from pid 2876737 (python3 /home/ubuntu/.local/bin/ot-run --cancel /srv/opentallas-scratch2/claude/ |
| CAUSE-CAP | s81 | col_h9_r2__t1__cl774acf45__pve3ab90e7@2 | unclassified at src_manifest | COL-CREDIT | no | unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbd |
| CAUSE-CAP | s81 | col_h9_r2__t1__clb8d86cd5__pv6a2b031b@2 | unclassified at src_manifest | COL-CREDIT | no | unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbd |
| GATE-FAIL | qwen_compute | cbn_q00__cl622f65d2@7 | DRT no path | QC-INT-R3 | yes | drt-nopath: drc 0 DRT-NOPATH net u_bound.w_u_t_0_0_n_y\[360\]: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net u_bound.w_u_t_ |
| GATE-FAIL | qwen_compute | cbn_q00__cld7bf7197@4 | kit dir missing | QC-INT-R3 | yes | queue row rejected: kit dir missing |
| GATE-FAIL | qwen_compute | slw_fe_v2__cle312294d@2 | kit dir missing | QC-INT-R3 | yes | queue row rejected: kit dir missing |
| GATE-FAIL | qwen_compute | slw_su_c__cl19bb38ef@4 | kit dir missing | ATTEND | no | queue row rejected: kit dir missing |
| GATE-FAIL | s81 | col_h9_r0_p2__t1__cl9f71e63d__pva4376595@4 | DRT no path | COL-CREDIT | no | drt-nopath: drc 0 DRT-NOPATH net u_bound.u_y_xd_u_r0_u_s3_q6_0_0.r\[0\]\[42\]: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of ne |
| GATE-FAIL | s81 | col_h9_r1__t1__clf32cde8d__pv387d6579@5 | DRT no path | COL-CREDIT | no | drt-nopath: drc 0 DRT-NOPATH net net92921: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net net92921 in worker of routeBox ( 8 |
| GATE-FAIL | s81 | bk_sel__t2@3 | GRT overflow | S81-SVC | no | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=bk_sel__t2 rule=FINAL_OVERFLOW overflow=2239 hot=(2322,387)-(23 |
| GATE-FAIL | s81 | col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5@7 | GRT overflow | COL-CREDIT | no | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5 rule=NOT_FALLING overf |
| GATE-FAIL | s81 | gunit__t1@1 | GRT overflow | S81-SVC | no | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=gunit__t1 rule=FINAL_OVERFLOW overflow=5922 hot=(430,860)-(473, |
| GATE-FAIL | s81 | ot_s81sl_leaf__t1@5 | GRT overflow | COORD | yes | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t1 rule=FINAL_OVERFLOW overflow=7668 hot=(817,86 |
| GATE-FAIL | s81 | ot_s81sl_leaf__t14@4 | GRT overflow | S81-WIDEN-BIND | no | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t14 rule=FINAL_OVERFLOW overflow=11363 hot=(215, |
| GATE-FAIL | s81 | ot_s81sl_leaf__t28@4 | GRT overflow | S81-WIDEN-BIND | no | grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t28 rule=FINAL_OVERFLOW overflow=2822 hot=(516,4 |
| GATE-FAIL | s81 | col_h10_r1__t1__cl95b37463__pvf724da2a@1 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed: drc 1 drc: FAIL 1; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r0_p4__t1__cl8ef405e8__pv70731479@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv152ea348@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv2f96c04f@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r1__t1__clf32cde8d__pv3b9ba75c@6 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r1__t1__clf32cde8d__pvee46d7b8@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__cl774acf45__pvea45273b@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__cl87f3ff59@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clb8d86cd5__pv8d57997d@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clb8d86cd5__pvb2cd22a7@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clb8d86cd5__pvf0595d0f@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clb8d86cd5__pvf1445dce@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clc9ad8f7e__pvf079625b@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv06a1adf6@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv14626557@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv22267ca0@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv2833ee2b@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv37074264@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv40e9fb5a@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv4754d912@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv4937edd4@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv7a260fc0@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv7c30fd4e@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv843b0fff@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv8b5a5980@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv9cc104a8@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv9e92407b@6 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pva119e808@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvaa9a1324@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvb11188eb@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvb6ec679e@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvc6132d1e@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvcd1d9f5f@4 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvf57acd2b@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvf9c773d5@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvfb42a1ad@5 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvfd79e8b6@3 | SCAN-TOOL (sudo in sealed job) | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | dsdv_slice_lepe_mu_LP__t2@5 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed: drc 16 drc: FAIL 16; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | dsdv_slice_lepe_nh_mus_LP__t1@4 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed: drc 4 drc: FAIL 4; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | dsdv_slice_lepw_mu_LP__t2@5 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed-not-signed: drc 16 drc: FAIL 16; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | ot_s81sl_leaf__t15@7 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | ot_s81sl_leaf__t27@6 | SCAN-TOOL (sudo in sealed job) | COORD | yes | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1)) |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv9a5bd576@4 | STA not run | COL-CREDIT | no | routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN |
| GATE-FAIL | s81 | col_h10_r2__t1__cl1f5d6c2a__pv16277ca6@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 94.22 FF -104.0 ps hold_ff: FAIL WNS -104.00 ps < 0 |
| GATE-FAIL | s81 | col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 77.21 FF -107.61 ps hold_ff: FAIL WNS -107.61 ps < 0 |
| GATE-FAIL | s81 | col_h10_r2__t1__cl1f5d6c2a__pvcd889288@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 70.0 FF -189.75 ps hold_ff: FAIL WNS -189.75 ps < 0 |
| GATE-FAIL | s81 | col_h10_r2__t1__cl99efd374__pv4c1f67ff@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 83.93 FF -152.78 ps hold_ff: FAIL WNS -152.78 ps < 0 |
| GATE-FAIL | s81 | col_h10_r2__t1__cl99efd374__pv7a8a5452@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 104.77 FF -103.16 ps hold_ff: FAIL WNS -103.16 ps < 0 |
| GATE-FAIL | s81 | col_h10_r2__t1__clac068e56@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 56.93 FF -140.99 ps hold_ff: FAIL WNS -140.99 ps < 0 |
| GATE-FAIL | s81 | col_h9_r0_p1__t1__pvb49c16c8@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -91.11 FF -168.55 ps setup_tt: FAIL WNS -91.11 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -168.55 ps < 0 |
| GATE-FAIL | s81 | col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -398.81 FF -222.84 ps setup_tt: FAIL WNS -398.81 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -222.84 ps < 0 |
| GATE-FAIL | s81 | col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 54.77 FF -63.56 ps hold_ff: FAIL WNS -53.87 ps < 0 |
| GATE-FAIL | s81 | col_h9_r0_p5__t1__pv35382794@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -145.27 FF -119.36 ps setup_tt: FAIL WNS -145.27 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -119.36 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv0bab1162@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -4.11 FF -107.76 ps hold_ff: FAIL WNS -107.76 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv11c696bc@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: drc 1 drc: FAIL 1; hold_ff: FAIL WNS -111.56 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv11dcdcd2@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -12.52 FF -108.63 ps hold_ff: FAIL WNS -108.63 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv15cef3f7@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -29.09 FF -116.18 ps hold_ff: FAIL WNS -116.18 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv1c15776f@2 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 21.18 FF -82.73 ps hold_ff: FAIL WNS -82.73 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv2cabd9a9@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -22.45 FF -118.52 ps hold_ff: FAIL WNS -118.52 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -7.01 FF -112.51 ps hold_ff: FAIL WNS -112.51 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv3a0a8b60@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -11.35 FF -81.3 ps hold_ff: FAIL WNS -81.30 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv4108910d@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -4.11 FF -107.76 ps hold_ff: FAIL WNS -107.76 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv461b5256@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -32.36 FF -116.54 ps hold_ff: FAIL WNS -116.54 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed  |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv49f0ba38@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -4.11 FF -107.76 ps hold_ff: FAIL WNS -107.76 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv4ef1b59c@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -3.25 FF -109.74 ps hold_ff: FAIL WNS -109.74 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv534ef85e@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 16.46 FF -120.71 ps hold_ff: FAIL WNS -120.71 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed d |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv5bdf9f51@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -50.99 FF -117.19 ps setup_tt: FAIL WNS -50.99 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -117.19 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -3.25 FF -109.74 ps hold_ff: FAIL WNS -109.74 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv87d52780@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 19.41 FF -90.43 ps hold_ff: FAIL WNS -90.43 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed dat |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pv8aaf8508@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -29.09 FF -116.18 ps hold_ff: FAIL WNS -116.18 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pvadb6c679@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT -7.01 FF -112.51 ps hold_ff: FAIL WNS -112.51 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed d |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pvc22584f3@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 16.46 FF -120.71 ps hold_ff: FAIL WNS -120.71 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed d |
| GATE-FAIL | s81 | col_h9_r1__t1__clf32cde8d__pv48cfde67@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 39.17 FF -101.4 ps hold_ff: FAIL WNS -101.40 ps < 0; short_scan: FAIL (8 different-net metal overlaps in the routed da |
| GATE-FAIL | s81 | col_h9_r2__t1__clb8d86cd5__pv982ec12c@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 45.16 FF -109.35 ps hold_ff: FAIL WNS -109.35 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv09b9967e@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 1.97 FF -115.2 ps hold_ff: FAIL WNS -115.20 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv31e47bd5@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 66.57 FF -121.43 ps hold_ff: FAIL WNS -121.43 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv6827937d@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 70.51 FF -101.61 ps hold_ff: FAIL WNS -101.61 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvb3258867@3 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 45.0 FF -109.99 ps hold_ff: FAIL WNS -109.99 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvd2454d1a@4 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 43.0 FF -122.11 ps hold_ff: FAIL WNS -122.11 ps < 0 |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pvdc7d4221@5 | TIMING (stage 2) | COL-CREDIT | no | routed-not-signed: TT 63.94 FF -108.85 ps hold_ff: FAIL WNS -108.85 ps < 0 |
| GATE-FAIL | s81 | eng__t1@3 | TIMING (stage 2) | COORD | yes | routed-not-signed: TT -173.36 FF -154.97 ps setup_tt: FAIL WNS -173.36 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -97.87 ps < 0 |
| GATE-FAIL | s81 | col_h9_r1__t1__cl49d7a23e__pvadbd1880@4 | router DRC > 0 | COL-CREDIT | no | routed: drc 1 drc: FAIL 1; setup_tt: NOT RUN; hold_ff: NOT RUN |
| GATE-FAIL | s81 | col_h9_r2__t1__clce45cab5__pv9a22736e@6 | router DRC > 0 | COL-CREDIT | no | routed-not-signed: drc 92 drc: FAIL 92; setup_tt: NOT RUN; hold_ff: NOT RUN |
| GATE-FAIL | s81 | seqhost__t1@2 | stopped from outside | COORD | yes | queue row rejected: exit 137, no OOM line in the run logs: stopped from outside |

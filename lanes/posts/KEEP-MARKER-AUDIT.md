# KEEP-MARKER-AUDIT (DISK-EPYC10 lane, COORD 12-16, for the PR #37 decision). Read-only: no marker changed, nothing deleted

Scope: every unexpired `.ot-keep-until` under /srv/opentallas-scratch2/claude on epyc7 (loved-redfish, 712 markers: 20 lane, 622 entry, 70 deep) and epyc10 (civil-redfish, 623: 22 lane, 562 entry, 39 deep). Measured 05:3x-06:0x UTC 12-16 with `/tmp/keep_audit.py`.
Full per-marker table: `KEEP-MARKER-AUDIT.tsv` next to this post (host, class, level, path, size_gb, newest_write_h, renewer, counted units and sha state, records, expiry, reason, marker text).

## Method
- **live**: the guard's own `live_usage_refusal()`, i.e. a process cwd, open file or command line, a container mount, or the fleet live list naming the dir or something above it.
- **newest write**: the newest mtime of any file at any depth (one walk per marker, ionice).
- **counted**: every `6_final.odb` whose design name (dp_/hc_<unit>) is a counted unit in counted_dbs.txt is sha256-hashed. The result is checked against counted_dbs.txt and exported_records.txt (the archive index). "counted-exported" means the sha is in the export index. **The AGIdock copy itself was NOT verified**; check it before letting a counted tree expire.
- **records**: the count of record.json, signoff.json and *.signoff.json files in the tree.
- **renewer**: "keep_renew" when the marker carries `[renewed by FLEET keep_renew]`. That is the hub cron (`keep_renew_all.sh --apply`, every 10 min, all hosts), which since DISK-RECLAIM-R2 12-15 only renews an entry with a file written in the last 24 h (RECENT_H=24), and auto-marks new lane-root entries for CRIT lanes. "lane" means the lane wrote the marker itself.
- **Classes**:
  - (a) KEEP: live, or written <24 h, or holds a counted DB not proven exported.
  - (b) LET EXPIRE: idle >=24 h, not live, no unexported counted DB, and it holds records or exported counted DBs (results recorded).
  - (c) OWNER/PURPOSE UNKNOWN: idle >=24 h, not live, no records. Most carry only the fleet auto marker ("new lane-root entry < 24 h"), so nothing says what they are for.
- GB totals count each tree once: a marker nested under another marker of the same class is not added again.

## Totals
| host | (a) keep | (b) let expire | (c) owner unknown |
|---|---|---|---|
| epyc10 | 400 markers, 6622 GB | **21 markers, 168.9 GB** | 202 markers, 254.9 GB |
| epyc7 | 506 markers, 5619 GB | **31 markers, 474.4 GB** | 175 markers, 695.5 GB |
| **total** | 12.2 TB | **643.3 GB** | 950.4 GB |

## Notes for the PR #37 decision
1. **Nearly everything is renewed by keep_renew, not by lanes.** Renewer counts: epyc10 (a) 290 keep_renew / 110 lane, (b) 20 / 1, (c) 194 / 8. epyc7 (a) 415 / 91, (b) 31 / 0, (c) 175 / 0. Under the 24 h rule, keep_renew stops renewing an idle entry, so (b) and (c) markers lapse by themselves within <=47 h of their last write (see the expiry column). They hold space only until then, unless something writes into the tree again.
2. **DIE-S1-OTHERS/e7sb (1043 GB, epyc7) and QC-CLOCK-GAPS2/a1 (416 GB, epyc7) are (a): both are LIVE** (a running process or container uses them; a1 was written 2.6 h ago). Their size is not reclaimable by letting markers lapse.
3. **Counted DBs in (b):** epyc7 PC-REBUILD rb1 kits r825eb3cd0 (86.5 GB), r8b2213035 (20.9 GB) and r8422a4b86 (18.3 GB) hold counted 6_final.odb whose sha IS in the export index. Verify the AGIdock copy before they expire. The counted rb1 kits on epyc10 (r87bd89c1f, r8c6505067) and several epyc7 rb1 kits are (a) live.
4. **(c) is the larger pool, 950 GB**, and needs a lane answer before anyone treats it as disposable: idle trees with no records whose markers were auto-created. Biggest: epyc7 DIE-S1-OTHERS/head13s 163 GB, QC-CLOCK-GAPS2/gb 130 GB, band_r18_19_e7 85 GB.
5. If PR #37 makes a marker hold its whole tree against every cleaner, then the fleet auto marker on every new lane-root entry (CRIT lanes) plus renew-on-write means any tree written in the last day is held whole. With that rule the 24 h lapse is the only release path left; nothing else frees these trees.

### (b) finished/terminal, recorded or exported: candidates to let expire

| host | level | path | GB | idle h | renewer | counted | records | expires (UTC) | why |
|---|---|---|---|---|---|---|---|---|---|
| epyc7 | entry | S81-SVC/hrow-gather-g2g-1208 | 156.9 | 39.5 | keep_renew |  | 1179 | 12-16 13:00 | idle 40h, 1179 records |
| epyc7 | lane | epyc8-moved-1210 | 103.6 | 33.9 | keep_renew |  | 1220 | 12-16 18:40 | idle 34h, 1220 records |
| epyc7 | entry | epyc8-moved-1210/KV-AREA | 103.6 | 33.9 | keep_renew |  | 1220 | 12-16 18:40 | idle 34h, 1220 records |
| epyc10 | entry | REDESIGN-SVC/row1 | 93.9 | 25.3 | keep_renew |  | 1179 | 12-17 03:20 | idle 25h, 1179 records |
| epyc7 | entry | PC-REBUILD/kv3_pc_v1__cl7f648944__r825eb3cd0_rb1 | 86.5 | 27.7 | keep_renew | kv3_pc_v1__cl7f648944__r825eb3cd0 [counted-exported,not-counted-sha] | 10 | 12-17 00:50 | idle 28h, 10 records, counted exported |
| epyc7 | entry | PLACE-KV/hgi | 21.7 | 40.2 | keep_renew | kv3_hgi_v1__cl141fc26e,kv3_hgi_v1__cl42b [not-counted-sha] | 14 | 12-16 12:20 | idle 40h, 14 records |
| epyc7 | entry | PC-REBUILD/kv3_pc_v1__cl7f648944__r8b2213035_rb1 | 20.9 | 33.4 | keep_renew | kv3_pc_v1__cl7f648944__r8b2213035 [counted-exported] | 4 | 12-16 19:10 | idle 33h, 4 records, counted exported |
| epyc10 | entry | CODEX-S81-WALL-1212/t22 | 19.8 | 25.3 | keep_renew |  | 3 | 12-17 03:20 | idle 25h, 3 records |
| epyc7 | entry | S81-SERDES-1207/serdes__t14_stg | 18.6 | 40.2 | keep_renew | serdes__t14 [not-counted-sha] | 5 | 12-16 12:20 | idle 40h, 5 records |
| epyc7 | entry | PC-REBUILD/kv3_pc_v1__cl7f648944__r8422a4b86_rb1 | 18.3 | 33.4 | keep_renew | kv3_pc_v1__cl7f648944__r8422a4b86 [counted-exported] | 4 | 12-16 19:10 | idle 33h, 4 records, counted exported |
| epyc10 | entry | CODEX-VISUAL-1212/r3 | 16.0 | 24.1 | keep_renew |  | 1 | 12-17 04:30 | idle 24h, 1 records |
| epyc7 | lane | S81-RECORDS | 15.3 | 30.9 | keep_renew | col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba [not-counted-sha] | 2 | 12-16 21:40 | idle 31h, 2 records |
| epyc10 | entry | FLOW-OPS-R2/tmp | 8.3 | 24.1 | keep_renew |  | 19 | 12-17 04:30 | idle 24h, 19 records |
| epyc7 | entry | RECORD-BOOKING2/pv4593e8e5 | 6.7 | 27.7 | keep_renew | col_h9_r1__t1__cl49d7a23e__pv4593e8e5 [not-counted-sha] | 2 | 12-17 00:50 | idle 28h, 2 records |
| epyc10 | deep | SIGN-QC-HEAD/cbf-q01-f3f45-selected-1210/kit | 6.0 | -0.2 | lane | cbf_q01_s2 [counted-exported] | 1 | 12-17 05:51 | idle -0h, 1 records, counted exported |
| epyc10 | entry | S81-SERDES/t15_lpl_pair_1201 | 5.7 | 25.3 | keep_renew |  | 2 | 12-17 03:20 | idle 25h, 2 records |
| epyc10 | entry | S81-LEAF-ERR/t69armA | 4.6 | 25.3 | keep_renew |  | 1 | 12-17 03:20 | idle 25h, 1 records |
| epyc7 | entry | TOKEN-PAIR/recover_1210 | 4.0 | 38.7 | keep_renew |  | 66 | 12-16 13:50 | idle 39h, 66 records |
| epyc10 | entry | S81-SERDES/t16_narrow_1201 | 3.9 | 25.3 | keep_renew |  | 2 | 12-17 03:20 | idle 25h, 2 records |
| epyc7 | entry | S81-DSDV-EXEC/t9b | 3.8 | 26.0 | keep_renew |  | 2 | 12-17 02:30 | idle 26h, 2 records |
| epyc10 | entry | LAYERS2/replay5700 | 2.7 | 25.3 | keep_renew |  | 171 | 12-17 03:20 | idle 25h, 171 records |
| epyc7 | entry | S81-DSDV-EXEC/mus | 2.7 | 25.7 | keep_renew |  | 1 | 12-17 01:20 | idle 26h, 1 records |
| epyc7 | entry | S81-DSDV-EXEC/t9fix | 2.6 | 27.5 | keep_renew |  | 1 | 12-17 01:00 | idle 28h, 1 records |
| epyc7 | entry | SIGN-HQ-DRC/hdctl_arma | 2.6 | 41.0 | keep_renew |  | 4 | 12-16 11:30 | idle 41h, 4 records |
| epyc10 | lane | HDTILE-REBUILD | 2.0 | 39.3 | keep_renew | hd_tile [not-counted-sha] | 3 | 12-16 13:00 | idle 39h, 3 records |
| epyc10 | entry | HDTILE-REBUILD/v1 | 2.0 | 39.3 | keep_renew | hd_tile [not-counted-sha] | 3 | 12-16 13:20 | idle 39h, 3 records |
| epyc10 | entry | HEAD-LEP0N/v8h-padfix-1210 | 2.0 | 33.8 | keep_renew |  | 5 | 12-16 18:50 | idle 34h, 5 records |
| epyc7 | entry | QC-KEEPOUT/sle_fe_v1__cl1cbb7497 | 1.9 | 42.2 | keep_renew |  | 2 | 12-16 10:20 | idle 42h, 2 records |
| epyc7 | entry | AUTO-CLOSE/lep_r5_stage | 1.3 | 40.2 | keep_renew |  | 4 | 12-16 12:20 | idle 40h, 4 records |
| epyc7 | entry | SWEEP-FIX/elemA_cv | 1.3 | 33.7 | keep_renew |  | 3 | 12-16 17:50 | idle 34h, 3 records |
| epyc10 | entry | SIGN-HQ-DRC/hdctl_arma | 1.2 | 40.5 | keep_renew |  | 3 | 12-16 12:10 | idle 40h, 3 records |
| epyc7 | entry | QC-KEEPOUT/slw_hc1__cl3449ea95 | 1.2 | 42.2 | keep_renew |  | 2 | 12-16 10:20 | idle 42h, 2 records |
| epyc7 | entry | QC-SWEEP-FIX/sta_cland_w515_s_s10 | 0.7 | 27.3 | keep_renew | sta_cland_w515_s_s10 [not-counted-sha] | 13 | 12-16 18:10 | idle 27h, 13 records |
| epyc7 | entry | QC-SWEEP-FIX/sle_cland_w517_n_s10_2 | 0.6 | 27.3 | keep_renew |  | 11 | 12-16 18:10 | idle 27h, 11 records |
| epyc7 | entry | QC-SWEEP-FIX/sle_cland_w517_n_200 | 0.6 | 27.3 | keep_renew |  | 11 | 12-16 18:10 | idle 27h, 11 records |
| epyc7 | entry | QC-SWEEP-FIX/sle_cland_w515_s_201 | 0.6 | 27.3 | keep_renew |  | 12 | 12-16 18:10 | idle 27h, 12 records |
| epyc7 | entry | HEAD-FIX/hd_tile | 0.6 | 33.9 | keep_renew |  | 1 | 12-16 18:40 | idle 34h, 1 records |
| epyc10 | entry | KV-PVPC/sibF7 | 0.5 | 29.5 | keep_renew |  | 6 | 12-16 23:10 | idle 30h, 6 records |
| epyc7 | entry | QC-SWEEP-FIX/sle_cland_w457_e_s9 | 0.5 | 27.3 | keep_renew |  | 9 | 12-16 18:10 | idle 27h, 9 records |
| epyc7 | entry | HEAD-FIX/hd_host_e | 0.5 | 27.4 | keep_renew |  | 1 | 12-16 18:40 | idle 27h, 1 records |

### (c) owner or purpose unknown: no records, idle, only a fleet auto marker or bare lane text

| host | level | path | GB | idle h | renewer | counted | records | expires (UTC) | why |
|---|---|---|---|---|---|---|---|---|---|
| epyc7 | entry | DIE-S1-OTHERS/head13s | 163.4 | 40.4 | keep_renew |  | 0 | 12-16 12:10 | idle 40h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | QC-CLOCK-GAPS2/gb | 130.1 | 33.5 | keep_renew |  | 0 | 12-16 19:00 | idle 34h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc7 | entry | QC-CLOCK-GAPS2/band_r18_19_e7 | 85.1 | 32.2 | keep_renew |  | 0 | 12-16 20:20 | idle 32h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc10 | entry | S10-SVC/svchi-probe-1202 | 37.6 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | DIE-S1-OTHERS/cnt | 31.5 | 40.4 | keep_renew |  | 0 | 12-16 12:10 | idle 40h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | BLK-S81-LPADRST/combined_1130 | 30.6 | 24.1 | keep_renew |  | 0 | 12-17 04:30 | idle 24h, NO records; only fleet auto/renew marker text |
| epyc7 | lane | epyc14-moved-1210 | 22.8 | 36.2 | keep_renew |  | 0 | 12-16 16:20 | idle 36h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | epyc14-moved-1210/DIE-S1-OTHERS | 22.8 | 36.2 | keep_renew |  | 0 | 12-16 16:20 | idle 36h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | T3-SEAM/sub_n12737_orig | 19.3 | 27.5 | keep_renew |  | 0 | 12-17 01:00 | idle 28h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc10 | entry | S10-SVC/svchi-reseat-1202 | 18.5 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | T3-SEAM/sub_n15627_orig | 17.6 | 27.5 | keep_renew |  | 0 | 12-17 01:00 | idle 28h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc7 | entry | T3-SEAM/sub_n15627_patched_v2 | 17.6 | 26.2 | keep_renew |  | 0 | 12-17 02:20 | idle 26h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc7 | entry | T3-SEAM/sub_n15627_patched | 17.6 | 27.5 | keep_renew |  | 0 | 12-17 01:00 | idle 28h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc7 | entry | T3-SEAM/sub3_n12737 | 17.0 | 27.5 | keep_renew |  | 0 | 12-17 01:00 | idle 28h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc10 | entry | LEAF-REG/t42_a4_1206 | 15.6 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | LEAF-REG/t54_cl501e5681_1206 | 15.6 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | S81-GRT-OVERFLOW/m52d | 13.4 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | T3-SEAM/ck_copy | 12.4 | 27.5 | keep_renew |  | 0 | 12-17 01:00 | idle 28h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc7 | entry | S81-SERDES-1207/serdes__t2_pad_recover_1210 | 11.8 | 38.7 | keep_renew |  | 0 | 12-16 13:50 | idle 39h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | S81-SVC/pcpipe6-g2g-1208 | 11.6 | 39.5 | keep_renew |  | 0 | 12-16 13:00 | idle 40h, NO records; only fleet auto/renew marker text |
| epyc7 | lane | DIE-S81-KV | 9.8 | 35.5 | keep_renew |  | 0 | 12-16 17:00 | idle 36h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | DIE-QC/foldchk | 9.0 | 29.7 | keep_renew |  | 0 | 12-16 22:50 | idle 30h, NO records; lane marker text: [FLEET keep_renew: new lane-ro |
| epyc10 | entry | LEAF-VP2/rep | 8.1 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | ARMD-PUBLISH/gate_r2 | 8.0 | 24.1 | keep_renew |  | 0 | 12-17 04:30 | idle 24h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | SVC-SCHED/ADOPT | 8.0 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | BLK-S81-LPADRST/v2_1201 | 7.8 | 24.1 | keep_renew |  | 0 | 12-17 04:30 | idle 24h, NO records; only fleet auto/renew marker text |
| epyc7 | entry | S81-SERDES-1207/serdes__t12_pad_recover_1210 | 7.8 | 38.7 | keep_renew |  | 0 | 12-16 13:50 | idle 39h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | LEAF-FTSTRIP/gate_t60 | 7.6 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | LEAF-FTSTRIP/gate_t60b | 7.6 | 25.3 | keep_renew |  | 0 | 12-17 03:20 | idle 25h, NO records; only fleet auto/renew marker text |
| epyc10 | entry | S10-SVC/svchi-fanout-pad-1201 | 7.5 | 26.3 | keep_renew |  | 0 | 12-17 02:20 | idle 26h, NO records; only fleet auto/renew marker text |

### (a) keep (largest 25): live use, write <24h, or a counted DB not verified exported

| host | level | path | GB | idle h | renewer | counted | records | expires (UTC) | why |
|---|---|---|---|---|---|---|---|---|---|
| epyc10 | entry | S81-INT-R3/formG | 1416.6 | -0.0 | keep_renew |  | 17685 | 12-17 07:10 | live: a running process or container uses it |
| epyc7 | entry | DIE-S1-OTHERS/e7sb | 1043.2 | 40.4 | keep_renew |  | 0 | 12-16 12:10 | live: a running process or container uses it |
| epyc10 | entry | CODEX-VISUAL-1212/r8 | 718.8 | 6.8 | keep_renew | col_h10_r2__t1__cl99efd374__pv1619ecc6 [not-counted-sha] | 5139 | 12-17 21:50 | live: a running process or container uses it |
| epyc10 | entry | S81-WIDEN-BIND/b2 | 679.9 | 39.5 | keep_renew | ot_s81sl_leaf__t16,ot_s81sl_leaf__t17,ot [counted-exported,not-counted-sha] | 87 | 12-16 13:10 | live: a running process or container uses it |
| epyc10 | entry | AUTO-CLOSE/snap | 631.8 | -0.3 | keep_renew | cbf_q00__cl1b5a6458,cbn_q01__clab6e67f2, [counted-exported,not-counted-sha] | 111 | 12-16 12:20 | live: a running process or container uses it |
| epyc10 | entry | KV-AREA/hgiland | 566.8 | -0.2 | keep_renew |  | 6380 | 12-16 12:10 | live: a running process or container uses it |
| epyc7 | entry | QC-CLOCK-GAPS2/a1 | 416.0 | 2.6 | keep_renew |  | 0 | 12-16 17:00 | live: a running process or container uses it |
| epyc7 | entry | KV-PVPC/sibF8hub | 400.7 | 6.2 | keep_renew | kv3_pv_v6e,kv3_pv_v8e,kv3_pve [counted-exported,not-counted-sha] | 53 | 12-17 05:40 | live: a running process or container uses it |
| epyc10 | entry | KV-OVF/hg | 395.0 | -0.1 | lane |  | 6387 | 12-17 09:10 | live: a running process or container uses it |
| epyc7 | entry | COL-CREDIT/cfg7 | 318.8 | 21.5 | keep_renew | col_h10_r1__t1__cl95b37463__pv69c7e9a6,c [counted-exported,not-counted-sha] | 120 | 12-17 07:00 | live: a running process or container uses it |
| epyc10 | entry | COL-CREDIT/cfg7 | 248.6 | 21.6 | keep_renew | col_h10_r1__t1__cl95b37463__pv74ebbc00,c [counted-exported,not-counted-sha] | 132 | 12-17 07:00 | live: a running process or container uses it |
| epyc7 | entry | KV-PVPC/sibF8e7 | 153.5 | 2.0 | keep_renew | kv3_pv_v12e [not-counted-sha] | 81 | 12-17 05:40 | live: a running process or container uses it |
| epyc7 | entry | tok-verify-2/recovery1116 | 148.7 | 16.2 | keep_renew |  | 2360 | 12-17 12:20 | written 16.2h ago |
| epyc10 | lane | PC-REBUILD | 146.3 | 27.6 | keep_renew | kv3_pc_v1__cl7f648944__r87bd89c1f,kv3_pc [counted-exported,not-counted-sha] | 16 | 12-17 01:00 | live: a running process or container uses it |
| epyc7 | entry | DIE-S1-OTHERS/t3sb | 138.4 | 16.7 | keep_renew |  | 0 | 12-17 11:50 | written 16.7h ago |
| epyc7 | entry | AUTO-CLOSE/snap | 135.3 | -0.0 | keep_renew | col_h9_r0_p1__t1__pv8c197f8e,col_h9_r2__ [counted-exported,not-counted-sha] | 34 | 12-16 12:20 | live: a running process or container uses it |
| epyc10 | entry | KV-PVPC/rb | 133.8 | 16.1 | keep_renew | kv3_pc_v1__cl4ea58a5c__r84d0332e1,kv3_pc [counted-exported,not-counted-sha] | 53 | 12-17 12:30 | live: a running process or container uses it |
| epyc7 | entry | CODEX-VISUAL-1212/drive | 123.7 | 21.4 | keep_renew | col_h10_r1__t1__cl95b37463__pv1a6ec9c2,c [counted-exported,not-counted-sha] | 13 | 12-17 07:10 | live: a running process or container uses it |
| epyc7 | entry | PC-REBUILD/kv3_pc__cl5a95b461__r85c02c25c_rb1 | 122.1 | 9.5 | keep_renew | kv3_pc__cl5a95b461__r85c02c25c [counted-exported,not-counted-sha] | 18 | 12-17 19:00 | live: a running process or container uses it |
| epyc7 | entry | PC-REBUILD/kv3_pc_v1__cl7f648944__r817e6c402_rb1 | 115.5 | 27.7 | keep_renew | kv3_pc_v1__cl7f648944__r817e6c402 [counted-exported,not-counted-sha] | 12 | 12-17 00:50 | live: a running process or container uses it |
| epyc10 | entry | S81-LANE/q6c | 113.4 | 16.8 | keep_renew |  | 1180 | 12-17 07:10 | live: a running process or container uses it |
| epyc10 | entry | MERGED-DRC-2/mdrc10 | 102.6 | 0.1 | keep_renew |  | 80 | 12-18 01:40 | live: a running process or container uses it |
| epyc7 | entry | KV-HG/sib_cur_d35 | 99.3 | 5.3 | keep_renew | kv3_hg_v1p2 [counted-exported] | 14 | 12-17 04:50 | live: a running process or container uses it |
| epyc7 | entry | KV-PVPC/rb | 97.1 | 16.2 | keep_renew | kv3_pc_v1__cl4ea58a5c__r828e1c2a5,kv3_pc [counted-exported,not-counted-sha] | 55 | 12-17 12:20 | written 16.2h ago |
| epyc7 | entry | S10-SVC/svchi-role-1202 | 96.7 | 16.2 | keep_renew |  | 1179 | 12-17 12:20 | written 16.2h ago |

## epyc14 (exact-sole), added 12-16 about 09:30 UTC
203 unexpired markers (17 lane, 184 entry, 2 deep). Full table: `KEEP-MARKER-AUDIT-epyc14.tsv`.
| class | markers | GB (nested once) |
|---|---|---|
| (a) keep | 147 | 7322.6 |
| (b) let expire | 7 | 30.2 (QC-HEAD-LANE 2/11G, CODEX-VISUAL-1212 2/9G, KV-PV-DESTACK 1/8G, AUTO-CLOSE 1/1G, KV-PVPC 1/0G) |
| (c) owner unknown | 49 | 77.6 |
Renewer: (b) 7/7 and (c) 49/49 keep_renew; (a) 139 keep_renew / 8 lane.

## (b) release results (COORD 12-16, two keep_renew pauses)
- epyc7: 13 entries released (the fleet auto marker removed, then ot-delete with all guards on): 121G -> 322G. 14 SKIPPED as COUNTED DB (full sha of every 6_final.odb; AGIdock copy not verifiable): the 3 PC-REBUILD rb1 kits, QC-SWEEP-FIX cland x7, QC-KEEPOUT x2, HEAD-FIX/hd_host_e, SWEEP-FIX/elemA_cv, SIGN-HQ-DRC/hdctl_arma. 2 lane-level markers were not handled. epyc8-moved-1210/KV-AREA (103.6G, holds hgiland/c5land/varQ) was excluded on COORD's instruction.
- epyc10: 16 entries released (12 in pause 1, 4 in pause 2): 131G -> 169G, then 111G -> 129G. SKIPPED: SIGN-QC-HEAD/cbf-q01-f3f45-selected-1210/kit (COUNTED cbf_q01_s2) and SIGN-HQ-DRC/hdctl_arma (COUNTED hd_ctl), which the audit's name match had missed; LAYERS2/replay5700 (held until the delete_manifest FIFO fix: 12 named pipes inside hang the manifest step).
- Lesson: removing a marker bumps the entry dir mtime, and keep_renew then re-marks it as a "new lane-root entry < 24 h" within 10 min, before the guard's 15-min recent-write window opens. A release needs keep_renew paused for about 35 min.
- The audit's "counted" column is a lower bound (name-matched only). The release step hashes every 6_final.odb.

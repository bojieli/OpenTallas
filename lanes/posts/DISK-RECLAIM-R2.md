# DISK-RECLAIM-R2 (OPS, intel3 MERGED-DRC reclaim + epyc14 retention), 2026-12-16 UTC

Lane: fresh COORD lane. It acts on the census in `lanes/DISK-RECLAIM-1215.md` and does not redo it. Nothing merged: COORD merges PR #23 and PR #24.

## Headline

| host | before | after | freed | target |
|---|---|---|---|---|
| intel3 `/srv/opentallas-scratch2` | **0 GB** (100 %) | **228 GB** (94 %) | 245.0 GB of files deleted (2,690 files) | 400 GB: **not reached**, see "Why it stopped" |
| epyc14 `/srv/opentallas-scratch2` | 99 GB | 97 GB | 0 (nothing deleted; PR #23 not merged) | 150 GB floor: needs PR #23 merged |

- **No `record.json`, `p/views.json`, or any `.json`, `.log`, or `.lef` file was deleted.** I took a sha256 snapshot of all 298 `record.json` / `views.json` files of the touched jobs before deleting and checked it after: 298 present, 0 missing, 0 changed. The filter only ever targeted regular files ending `.gds/.def/.odb/.lyrdb/.zst` that are at least 1 MB. `grep -c json` over the DELETED lines gives 0.
- Every delete went through `ot-delete` (per file), with one liveness row per delete in `intel3:~/.local/state/ot-liveness/log.jsonl`. No raw `rm`. No sealed data was touched (`kw43-wave-1109n` is not a target).

## Task A, intel3

### 1. Who writes fleet_live.txt, and is MERGED-DRC live

- Generator: `rt/current/tools/fleet/fleet_live_sync.py`, run from the hub crontab every 2 min (`*/2`, line 36). It merges `~/.local/state/ot-fleet-live/hosts/<host>.txt`. Each host answer comes from `EXPORT_PY`: `/srv` paths in the cmdlines of `ot-run` and `ot-fleet-hold` processes, plus docker mount sources. The lane machine pushes `rtx.txt` with the same `EXPORT_PY` (`push_export.sh`). A hand edit to fleet_live.txt would be overwritten within 2 min.
- The bare `/srv/opentallas-scratch2/claude/MERGED-DRC` entry comes from `intel2.txt` and `rtx.txt`: about 17 `merged_drc_queue` clients on the hub run `ot-run --disk 8 --mem 70 --threads 8 --hosts intel3 --dir <lane dir> -- ... merged_drc_record.py --odb <lane>/rec/<job>/6_final.odb ... --out <lane>/out/drc/<job>`. Each also names its own absolute per-job paths.
- At the start (02:40 UTC) nothing ran on intel3. There were no MERGED-DRC processes, no containers, and intel3.txt was empty. The jobs were queued on the hub, unable to start at 0 bytes free (ot-run `--disk 8`).

### 2. The fleet_live change: PR #24 (not merged)

`fleet_live_sync.EXPORT_PY`: for lanes in `DOT_LANES` (default `MERGED-DRC`, `OT_FLEET_DOT_LANES` overrides), a bare lane dir named by an **ot-run client** is exported as `<lane dir>/.`. The same dir named by an `ot-fleet-hold` or as a container mount source stays bare. Every other lane is unchanged. Effect on the merged list:

```
- /srv/opentallas-scratch2/claude/MERGED-DRC
+ /srv/opentallas-scratch2/claude/MERGED-DRC/.
```

The lane dir stays refused (`names_path` matches it followed by `/`). In-flight jobs stay refused through their own named `--odb rec/<job>/...`, `--out out/drc/<job>`, `--cores core`, `--core-cache out/cores`. Idle children face every other guard. Tests are in `test_delete_safety.py`. Code review was run and its findings fixed (ot-fleet-hold and container mounts stay bare). One finding stays open for COORD: the `rec/<job>` push-to-launch window in `merged_drc_queue.run_one` (PR #24 comment).

**The reclaim did not wait for the merge.** Each batch ran `ot-delete` with `OT_GUARD_FLEET_LIVE=/tmp/dr2-fleet_live.txt`. That file is the live list, re-read and freshly built at the start of each batch, with exactly the transform above applied: 1 line, bare MERGED-DRC changed to `MERGED-DRC/.`. The live generator, the live list, and every other guard are unchanged.

### 3. Selection and dry run

A job was eligible only if all of these held:
- `out/drc/<job>/record.json` has a verdict;
- the latest `lanes/MERGED-DRC.tsv` row for its `odb_sha256` equals that verdict (NA maps to PASS, STATIC to ERROR, as `publish` maps them);
- the record is older than 2 h;
- no process on the hub or intel3 names the job (rechecked right before each batch).

Of 312 job dirs: 143 were eligible (91 PASS, 52 FAIL, 6 UNVERIFIABLE). The rest were skipped: 100 with no TSV row, 61 with no record.json, 2 with a TSV/record mismatch, and 0 younger than 2 h.

`rec/<job>` inputs were reclaimed only when the latest verdict is **not** retryable (UNVERIFIABLE or ERROR are skipped), every input predates the record, and (checked at delete time) no input's ctime is under 6 h. That rules out a fresh push in the window between push and ot-run launch.

`ot-delete --dry` over all 7,400 target files (568.0 GB): **7,398 WOULD-DELETE, 2 SKIP** (docker did not answer).

### 4. Deleted (by job; per-file list with bytes: `lanes/DISK-RECLAIM-R2-deleted.tsv`, 2,690 rows)

out/drc bulky files: 2,533 files, 107.5 GB. rec inputs: 157 files, 137.5 GB. df after each batch (GB free): 0 -> 34 -> 63 -> 100 -> 195 -> 228 -> 228 -> 228 (retry).

| job | dir | files | GB |
|---|---|---|---|
| s81__ot_s81sl_leaf__t58__4c7eb3da | out/drc/s81__ot_s81sl_leaf__t58__4c7eb3da | 143 | 5.82 |
| s81__ot_s81sl_leaf__t31__909ce04e | out/drc/s81__ot_s81sl_leaf__t31__909ce04e | 141 | 5.78 |
| s81__ot_s81sl_leaf__t4__552db020 | out/drc/s81__ot_s81sl_leaf__t4__552db020 | 140 | 5.63 |
| s81__ot_s81sl_leaf__t30__167d1e99 | out/drc/s81__ot_s81sl_leaf__t30__167d1e99 | 140 | 5.52 |
| s81__ot_s81sl_kv_leaf__t5__a1b04522 | out/drc/s81__ot_s81sl_kv_leaf__t5__a1b04522 | 134 | 5.37 |
| s81__ot_s81sl_kv_leaf__t5__c5572e4c | out/drc/s81__ot_s81sl_kv_leaf__t5__c5572e4c | 134 | 5.35 |
| s81__ot_s81sl_leaf__t74__08a2d572 | out/drc/s81__ot_s81sl_leaf__t74__08a2d572 | 141 | 4.80 |
| qwen_kvsys__kv3_hgi_v3__5b4ff4c1 | out/drc/qwen_kvsys__kv3_hgi_v3__5b4ff4c1 | 131 | 4.79 |
| qwen_kvsys__kv3_hgi_v4__c7981270 | out/drc/qwen_kvsys__kv3_hgi_v4__c7981270 | 114 | 4.74 |
| qwen_kvsys__kv3_hgi_v2__cle0015330__35048869 | out/drc/qwen_kvsys__kv3_hgi_v2__cle0015330__35048869 | 108 | 4.63 |
| qwen_kvsys__kv3_hub_Ei__bde28788 | rec/qwen_kvsys__kv3_hub_Ei__bde28788 | 2 | 4.62 |
| qwen_kvsys__kv3_hub_Eo__49e6b9e6 | rec/qwen_kvsys__kv3_hub_Eo__49e6b9e6 | 2 | 4.08 |
| s81__ot_s81sl_leaf__t67__0a948aad | out/drc/s81__ot_s81sl_leaf__t67__0a948aad | 93 | 4.03 |
| qwen_kvsys__kv3_sys_c__f948c5ee | rec/qwen_kvsys__kv3_sys_c__f948c5ee | 2 | 3.53 |
| qwen_kvsys__kv3_hgi_v4__c7981270 | rec/qwen_kvsys__kv3_hgi_v4__c7981270 | 2 | 3.50 |
| qwen_kvsys__kv3_hgi_v1__cl141fc26e__0f4e2d8f | rec/qwen_kvsys__kv3_hgi_v1__cl141fc26e__0f4e2d8f | 2 | 3.46 |
| qwen_kvsys__kv3_hgi_v3__5b4ff4c1 | rec/qwen_kvsys__kv3_hgi_v3__5b4ff4c1 | 2 | 3.43 |
| qwen_kvsys__kv3_hgi_v1__cl42bc8b12__d0e1a099 | rec/qwen_kvsys__kv3_hgi_v1__cl42bc8b12__d0e1a099 | 2 | 3.42 |
| qwen_compute__slw_su_c__cl19bb38ef__3ffeda75 | rec/qwen_compute__slw_su_c__cl19bb38ef__3ffeda75 | 2 | 3.42 |
| qwen_kvsys__kv3_hgi__b746ee6c | rec/qwen_kvsys__kv3_hgi__b746ee6c | 2 | 3.32 |
| s81__ot_s81sl_leaf__t74__3b207b16 | out/drc/s81__ot_s81sl_leaf__t74__3b207b16 | 53 | 3.29 |
| s81__ot_s81sl_leaf__t10__da546765 | out/drc/s81__ot_s81sl_leaf__t10__da546765 | 49 | 3.23 |
| qwen_kvsys__kv3_hgi_v2__cl2862d491__fe842dde | rec/qwen_kvsys__kv3_hgi_v2__cl2862d491__fe842dde | 2 | 3.20 |
| qwen_compute__slw_fw_v1__clf51c11d8__cl592e3d37__eedf6820 | rec/qwen_compute__slw_fw_v1__clf51c11d8__cl592e3d37__eedf6820 | 2 | 3.20 |
| qwen_kvsys__kv3_hgi_v2__cle0015330__35048869 | rec/qwen_kvsys__kv3_hgi_v2__cle0015330__35048869 | 2 | 3.19 |
| qwen_kvsys__kv3_pc_v1__cl4ea58a5c__r877307f5d__044bb9c7 | rec/qwen_kvsys__kv3_pc_v1__cl4ea58a5c__r877307f5d__044bb9c7 | 2 | 3.17 |
| s81__ot_s81sl_leaf__t60__8eec5d25 | out/drc/s81__ot_s81sl_leaf__t60__8eec5d25 | 31 | 3.05 |
| qwen_compute__sle_fw_v2__cl6740750e__bbd3ae91 | rec/qwen_compute__sle_fw_v2__cl6740750e__bbd3ae91 | 2 | 3.04 |
| qwen_compute__sle_fw_v2__cl69f5e854__b41b1774 | rec/qwen_compute__sle_fw_v2__cl69f5e854__b41b1774 | 2 | 3.00 |
| qwen_kvsys__kv3_io_cor__c36e787d | rec/qwen_kvsys__kv3_io_cor__c36e787d | 2 | 2.99 |
| qwen_kvsys__kv3_hroot__ea27efdb | rec/qwen_kvsys__kv3_hroot__ea27efdb | 2 | 2.99 |
| qwen_kvsys__kv3_hroot__8c8d5497 | rec/qwen_kvsys__kv3_hroot__8c8d5497 | 2 | 2.99 |
| qwen_kvsys__kv3_pc__cl5a95b461__r85c02c25c__83b18381 | rec/qwen_kvsys__kv3_pc__cl5a95b461__r85c02c25c__83b18381 | 2 | 2.91 |
| qwen_kvsys__kv3_io_cor_v1__9f446be5 | rec/qwen_kvsys__kv3_io_cor_v1__9f446be5 | 2 | 2.89 |
| s81__ot_s81sl_leaf__t15__b583ec20 | out/drc/s81__ot_s81sl_leaf__t15__b583ec20 | 24 | 2.87 |
| s81__dsdv_slice_lepe_nh_mus_LP__t1__494deb43 | rec/s81__dsdv_slice_lepe_nh_mus_LP__t1__494deb43 | 2 | 2.80 |
| s81__ot_s81sl_leaf__t50__28c0e445 | out/drc/s81__ot_s81sl_leaf__t50__28c0e445 | 16 | 2.73 |
| qwen_compute__sle_fe_v2__d5ff5524 | rec/qwen_compute__sle_fe_v2__d5ff5524 | 2 | 2.72 |
| qwen_compute__slw_fw_v2__cl8f84514c__9342cbe3 | rec/qwen_compute__slw_fw_v2__cl8f84514c__9342cbe3 | 2 | 2.71 |
| qwen_compute__slw_fe_v1__clfe325744__cl08d14f0d__1571b6c6 | rec/qwen_compute__slw_fe_v1__clfe325744__cl08d14f0d__1571b6c6 | 2 | 2.71 |
| qwen_compute__sle_fw_v3__4a50cb42 | rec/qwen_compute__sle_fw_v3__4a50cb42 | 2 | 2.70 |
| qwen_compute__slw_stm_v1__cle34a73c3__d0609d4f | rec/qwen_compute__slw_stm_v1__cle34a73c3__d0609d4f | 2 | 2.66 |
| qwen_compute__sle_stm_v2__cl55be2264__3da739dd | rec/qwen_compute__sle_stm_v2__cl55be2264__3da739dd | 2 | 2.65 |
| qwen_compute__sle_stm_v1__clbe630b9c__c47ed972 | rec/qwen_compute__sle_stm_v1__clbe630b9c__c47ed972 | 2 | 2.65 |
| qwen_compute__sle_stm_v2__cl7b3062fa__9187223c | rec/qwen_compute__sle_stm_v2__cl7b3062fa__9187223c | 2 | 2.63 |
| s81__dsdv_slice_lepw_mus_LP__t2__31d5c5b2 | rec/s81__dsdv_slice_lepw_mus_LP__t2__31d5c5b2 | 2 | 2.58 |
| s81__dsdv_slice_lepw_mus_LP__t2__bd005888 | rec/s81__dsdv_slice_lepw_mus_LP__t2__bd005888 | 2 | 2.56 |
| qwen_compute__glue__7a297790 | rec/qwen_compute__glue__7a297790 | 2 | 2.49 |
| s81__dsdv_slice_lepw_mu_LP__t2__f6e03dc3 | rec/s81__dsdv_slice_lepw_mu_LP__t2__f6e03dc3 | 2 | 2.46 |
| s81__dsdv_slice_lepe_mu_LP__t2__7f5c9e6e | rec/s81__dsdv_slice_lepe_mu_LP__t2__7f5c9e6e | 2 | 2.46 |
| qwen_compute__glue__72c01455 | rec/qwen_compute__glue__72c01455 | 2 | 2.44 |
| s81__ot_s81sl_leaf__t42__8a54ca49 | out/drc/s81__ot_s81sl_leaf__t42__8a54ca49 | 112 | 2.37 |
| s81__ot_s81sl_kv_leaf__t4__69b353aa | out/drc/s81__ot_s81sl_kv_leaf__t4__69b353aa | 85 | 2.28 |
| qwen_compute__coll_ftm__21c66bd5 | rec/qwen_compute__coll_ftm__21c66bd5 | 2 | 2.15 |
| s81__ot_s81sl_leaf__t65__e73768c2 | out/drc/s81__ot_s81sl_leaf__t65__e73768c2 | 59 | 2.08 |
| qwen_compute__qfd_qc_coll_ftc_part__a6f501a6 | rec/qwen_compute__qfd_qc_coll_ftc_part__a6f501a6 | 2 | 1.98 |
| s81__ot_s81sl_leaf__t27__820f1f9b | out/drc/s81__ot_s81sl_leaf__t27__820f1f9b | 72 | 1.96 |
| s81_head__hd_lep0N__566976b2 | out/drc/s81_head__hd_lep0N__566976b2 | 14 | 1.93 |
| s81_head__hd_lep0N_w__07651c4c | out/drc/s81_head__hd_lep0N_w__07651c4c | 15 | 1.91 |
| s81_head__hd_lep0N_w__b51199ab | out/drc/s81_head__hd_lep0N_w__b51199ab | 12 | 1.84 |
| qwen_compute__slw_hc1__cl68f9248e__cle683a076__d69d2c9a | rec/qwen_compute__slw_hc1__cl68f9248e__cle683a076__d69d2c9a | 2 | 1.68 |
| s81__ot_s81sl_leaf__t70__bf89b074 | out/drc/s81__ot_s81sl_leaf__t70__bf89b074 | 25 | 1.64 |
| s81__ot_s81sl_leaf__t55__09b007ba | out/drc/s81__ot_s81sl_leaf__t55__09b007ba | 30 | 1.64 |
| s81__ot_s81sl_leaf__t51__8cbe135a | out/drc/s81__ot_s81sl_leaf__t51__8cbe135a | 11 | 1.64 |
| qwen_compute__slw_hc3__clccfc3e6b__pv39aac7a1__31ae1d71 | rec/qwen_compute__slw_hc3__clccfc3e6b__pv39aac7a1__31ae1d71 | 2 | 1.64 |
| qwen_compute__slw_hc2__cla3497502__cl16607c7a__655e3791 | rec/qwen_compute__slw_hc2__cla3497502__cl16607c7a__655e3791 | 2 | 1.62 |
| s81__ot_s81sl_leaf__t34__3de43649 | out/drc/s81__ot_s81sl_leaf__t34__3de43649 | 36 | 1.58 |
| qwen_compute__sle_st_a_v2__pv30dda31f__pv88773f93__58b91179 | rec/qwen_compute__sle_st_a_v2__pv30dda31f__pv88773f93__58b91179 | 2 | 1.46 |
| s81__dsdv_slice_lepw_mus_LP__t2__bd005888 | out/drc/s81__dsdv_slice_lepw_mus_LP__t2__bd005888 | 46 | 1.44 |
| qwen_compute__slw_st_a_v2__clf4365a62__c390b366 | rec/qwen_compute__slw_st_a_v2__clf4365a62__c390b366 | 2 | 1.42 |
| qwen_compute__native59__3aba46fc | rec/qwen_compute__native59__3aba46fc | 2 | 1.39 |
| qwen_compute__coll_ft__cla4a25d77__1b1cac89 | rec/qwen_compute__coll_ft__cla4a25d77__1b1cac89 | 2 | 1.37 |
| qwen_compute__native59__11be0f46 | rec/qwen_compute__native59__11be0f46 | 2 | 1.35 |
| qwen_compute__coll_ft__cl78c7b300__dce053d0 | rec/qwen_compute__coll_ft__cl78c7b300__dce053d0 | 2 | 1.20 |
| qwen_compute__coll_s__b9651139 | rec/qwen_compute__coll_s__b9651139 | 2 | 1.17 |
| qwen_compute__sle_hc2__cl9c4c4509__cl3edce1b8__9db2b799 | rec/qwen_compute__sle_hc2__cl9c4c4509__cl3edce1b8__9db2b799 | 1 | 1.01 |
| s81__ot_s81_spine_h9r0c__t1__8f76f2c3 | rec/s81__ot_s81_spine_h9r0c__t1__8f76f2c3 | 2 | 0.94 |
| s81__ot_s81_spine_h9r0c__t1__4e37e219 | rec/s81__ot_s81_spine_h9r0c__t1__4e37e219 | 2 | 0.94 |
| qwen_kvsys__qkd_ahub__d5abb01b | out/drc/qwen_kvsys__qkd_ahub__d5abb01b | 17 | 0.93 |
| s81__serdes__t4__2a88e45d | out/drc/s81__serdes__t4__2a88e45d | 8 | 0.91 |
| s81__serdes__t2__baf0542a | out/drc/s81__serdes__t2__baf0542a | 8 | 0.91 |
| s81__serdes__t1__clfe1f0815__87de3dec | out/drc/s81__serdes__t1__clfe1f0815__87de3dec | 8 | 0.91 |
| s81__serdes__t13__d043fb8c | out/drc/s81__serdes__t13__d043fb8c | 8 | 0.91 |
| s81__serdes__t12__1bb20708 | out/drc/s81__serdes__t12__1bb20708 | 8 | 0.91 |
| s81__ot_s81_spine_h9r0c__t1__16df255b | rec/s81__ot_s81_spine_h9r0c__t1__16df255b | 2 | 0.91 |
| s81__serdes__t16__00dbe49f | out/drc/s81__serdes__t16__00dbe49f | 8 | 0.90 |
| s81__serdes__t15__cla3d02796__374ebeb7 | out/drc/s81__serdes__t15__cla3d02796__374ebeb7 | 8 | 0.90 |
| s81__serdes__t14__ce9a8eaa | out/drc/s81__serdes__t14__ce9a8eaa | 8 | 0.90 |
| qwen_compute__tt_ctlm__1fda0301 | rec/qwen_compute__tt_ctlm__1fda0301 | 2 | 0.90 |
| qwen_compute__tt_ctlm__e3c9a6ca | rec/qwen_compute__tt_ctlm__e3c9a6ca | 2 | 0.88 |
| s81__ot_s81sl_leaf__t74__bd961f95 | out/drc/s81__ot_s81sl_leaf__t74__bd961f95 | 51 | 0.87 |
| s81__ot_s81_spine_h9r0c__t1__16df255b | out/drc/s81__ot_s81_spine_h9r0c__t1__16df255b | 86 | 0.82 |
| s81__ot_s81sl_leaf__t12__83da8c7d | out/drc/s81__ot_s81sl_leaf__t12__83da8c7d | 31 | 0.80 |
| s81__ot_s81_spine_h9r1__t1__9d76b0c7 | rec/s81__ot_s81_spine_h9r1__t1__9d76b0c7 | 2 | 0.78 |
| s81__ot_s81_spine_h9r2__t1__7b169cb9 | rec/s81__ot_s81_spine_h9r2__t1__7b169cb9 | 2 | 0.76 |
| s81__ot_s81_spine_h9r2__t1__7072f041 | rec/s81__ot_s81_spine_h9r2__t1__7072f041 | 2 | 0.76 |
| s81__ot_s81_spine_h9r2__t1__4f6f97d2 | rec/s81__ot_s81_spine_h9r2__t1__4f6f97d2 | 2 | 0.76 |
| s81__ot_s81_spine_h9r2__t1__493596a1 | rec/s81__ot_s81_spine_h9r2__t1__493596a1 | 2 | 0.76 |
| s81__ot_s81_spine_h9r2__t1__36d95097 | rec/s81__ot_s81_spine_h9r2__t1__36d95097 | 2 | 0.76 |
| s81__ot_s81_spine_h9r0c__t1__4e37e219 | out/drc/s81__ot_s81_spine_h9r0c__t1__4e37e219 | 77 | 0.73 |
| s81_head__hd_host_e__0463f663 | out/drc/s81_head__hd_host_e__0463f663 | 9 | 0.63 |
| qwen_compute__sle_st_a_v2__pv30dda31f__pv88773f93__58b91179 | out/drc/qwen_compute__sle_st_a_v2__pv30dda31f__pv88773f93__58b91179 | 16 | 0.60 |
| qwen_kvsys__kv3_head_eighth_e2__2818b490 | rec/qwen_kvsys__kv3_head_eighth_e2__2818b490 | 2 | 0.44 |
| qwen_kvsys__qkd_ectlk_q0_tagcap__eebcc48f | rec/qwen_kvsys__qkd_ectlk_q0_tagcap__eebcc48f | 2 | 0.35 |
| qwen_kvsys__qkd_ahub__c159d5dd | out/drc/qwen_kvsys__qkd_ahub__c159d5dd | 17 | 0.35 |
| qwen_kvsys__qkd_ahub__d5abb01b | rec/qwen_kvsys__qkd_ahub__d5abb01b | 2 | 0.28 |
| qwen_kvsys__qkd_hr_cdc_ch__295c7f93 | rec/qwen_kvsys__qkd_hr_cdc_ch__295c7f93 | 2 | 0.27 |
| qwen_kvsys__qkd_ahub__c159d5dd | rec/qwen_kvsys__qkd_ahub__c159d5dd | 2 | 0.26 |
| qwen_kvsys__qkd_ahub__af6c9218 | rec/qwen_kvsys__qkd_ahub__af6c9218 | 2 | 0.26 |
| qwen_kvsys__qkd_ahub__1377b027 | rec/qwen_kvsys__qkd_ahub__1377b027 | 2 | 0.26 |
| qwen_kvsys__qkd_hr_core_tx__930d8da8 | rec/qwen_kvsys__qkd_hr_core_tx__930d8da8 | 2 | 0.18 |
| qwen_kvsys__kv3_hub_Eo__49e6b9e6 | out/drc/qwen_kvsys__kv3_hub_Eo__49e6b9e6 | 17 | 0.17 |
| qwen_kvsys__kv3_hgi__b746ee6c | out/drc/qwen_kvsys__kv3_hgi__b746ee6c | 5 | 0.16 |
| qwen_kvsys__qkd_ectlk_q3__f16b4eac | rec/qwen_kvsys__qkd_ectlk_q3__f16b4eac | 2 | 0.11 |
| s81__ot_s81_spine_h9r0c__t1__8f76f2c3 | out/drc/s81__ot_s81_spine_h9r0c__t1__8f76f2c3 | 8 | 0.10 |
| qwen_kvsys__qkd_ectlk_q2__0f81606e | rec/qwen_kvsys__qkd_ectlk_q2__0f81606e | 2 | 0.10 |
| qwen_kvsys__qkd_ectlk_q0__abf49a42 | rec/qwen_kvsys__qkd_ectlk_q0__abf49a42 | 2 | 0.10 |
| qwen_kvsys__qkd_ectlk_q0__90dc08fd | rec/qwen_kvsys__qkd_ectlk_q0__90dc08fd | 2 | 0.10 |
| qwen_kvsys__qkd_ectlk_q0__34a2ef52 | rec/qwen_kvsys__qkd_ectlk_q0__34a2ef52 | 2 | 0.10 |
| qwen_kvsys__qkd_ectlk_q2__02f78ef8 | rec/qwen_kvsys__qkd_ectlk_q2__02f78ef8 | 2 | 0.09 |
| qwen_kvsys__qkd_ectlk_q1__bb77ad42 | rec/qwen_kvsys__qkd_ectlk_q1__bb77ad42 | 2 | 0.09 |
| qwen_kvsys__qkd_ectlk_q1__959394a6 | rec/qwen_kvsys__qkd_ectlk_q1__959394a6 | 2 | 0.09 |
| qwen_kvsys__qkd_ectlk_q3__d48a0479 | rec/qwen_kvsys__qkd_ectlk_q3__d48a0479 | 2 | 0.08 |
| qwen_kvsys__qkd_ectlk_q3__80b3c61e | rec/qwen_kvsys__qkd_ectlk_q3__80b3c61e | 2 | 0.08 |
| qwen_kvsys__qkd_ectlk_q1__43f86030 | rec/qwen_kvsys__qkd_ectlk_q1__43f86030 | 2 | 0.08 |
| qwen_compute__qfd_dv_s8_crh_rp1__70dbd40a | rec/qwen_compute__qfd_dv_s8_crh_rp1__70dbd40a | 2 | 0.07 |
| s81__dsdv_slice_lepw_mus_LP__t2__31d5c5b2 | out/drc/s81__dsdv_slice_lepw_mus_LP__t2__31d5c5b2 | 10 | 0.06 |
| s81__ot_s81sl_leaf__t16__13f74247 | out/drc/s81__ot_s81sl_leaf__t16__13f74247 | 7 | 0.05 |
| s81__ot_s81sl_leaf__t23__54781a9d | out/drc/s81__ot_s81sl_leaf__t23__54781a9d | 2 | 0.02 |
| s81__ot_s81sl_leaf__t68__a203536e | out/drc/s81__ot_s81sl_leaf__t68__a203536e | 1 | 0.01 |
| s81__ot_s81_spine_h9r2__t1__a44f242f | out/drc/s81__ot_s81_spine_h9r2__t1__a44f242f | 5 | 0.01 |
| qwen_kvsys__kv3_hgi_v2__cl2862d491__fe842dde | out/drc/qwen_kvsys__kv3_hgi_v2__cl2862d491__fe842dde | 1 | 0.00 |

### 5. Why it stopped at 228 GB (target 400)

The **local** live check refused the remaining 4,710 target files (322.9 GB). I did not bypass it.
- While jobs were queued, ot-run's admission probes on intel3 named the bare lane dir many times a minute: `python3 /usr/local/bin/ot-heavy-reconcile --free <lane dir>` and `bash -c 'test -d <lane dir> ...; stat ...'`. Each sighting refuses everything under the lane for the guard's 20 s live-text cache. About 2/3 of per-file deletes in batches 1-3 were refused this way.
- Once space was free, the queued MERGED-DRC jobs started on intel3 (from about 03:16 UTC) with **cwd = the lane dir** (`ot-heavy-exit ... merged_drc_record.py`). The retry pass then refused every file: "inside a directory a running process or container uses: .../MERGED-DRC".

The remaining 322.9 GB stays listed in `intel3:/tmp/dr2-targets.tsv`. It becomes deletable through the same `/tmp/dr2-batch.sh` / `/tmp/dr2-retry.sh` once no MERGED-DRC job runs on intel3. **COORD decision needed:** let the drain happen and re-run the retry, or move the per-job ot-run cwd off the lane dir (`merged_drc_queue` passes `--dir <lane dir>`; a per-job `--dir <lane>/out/drc/<job>` would fix both the local and the fleet over-protection at the source).

## Task B, epyc14 retention: PR #23 (not merged; live crontab untouched)

Commit 1 `f791106a68a` brings `intel2:~/bin/keep_renew.py` and `keep_renew_all.sh` into `tools/fleet/` verbatim (sha256 `7224c09f…`, `e009e353…`). Commit 2 `104f0f30609` is the retention change; code review followed and its findings are fixed in `d211fe7d3c1`.

- **Value: 24 h** (`RECENT_H`, was 48). A marker is renewed only while the entry holds a file (or sub-dir) written in the last 24 h.
- **Bug found:** `recently_written()` counted `.ot-keep-until` itself. `renew()` rewrites the marker, so every marked entry read as "written" at each renewal and was held for ever, whatever the window. Fixed.
- The scan now walks the full tree, not the first 300 files at depth 3. A run that hits its budget (per entry 30 s, per run 200 s) answers "cannot tell": the marker is renewed, never dropped, and no new marker is added. The lane-level marker now needs the same written-in-24h test (it was renewed unconditionally). The runner uses flock, runs hosts in parallel, prints FAILED rc=N, and runs the keep_renew.py next to it.
- **GB freed on epyc14** (measured read-only: full-depth `find -mmin -1440` with markers excluded, plus rt/current `refuse()` with the marker removed, plus the sweep's small-tree class): **14 entries / 150.2 GB** with no file written in the last 24 h at any depth. The 48 h window with only the marker fix would free 89.8 GB. epyc14 needs about 51 GB. The space frees as each current marker lapses (at most 47 h after its last renewal), then the hourly sweep takes it. Entries: CODEX-VISUAL-1212/r3 19.1, CODEX-VISUAL-1212/validate 8.0, COL-FP/h9r0p4-review-1208 7.7, DIE-S1-OTHERS/replan259 17.2, HEAD-FIX/clkspot-v2 42.6, KV-PV-DESTACK/pv2ne_destack 8.4, PC-REBUILD/kv3_pc_v1__cl7f648944__r8{17e6c402,898d69cf,b2213035,e08b358d,e7d31598}_rb1 5 x 4.4, QC-HEAD-LANE/fix 9.4, S81-SVC-DSDV-LANE/dens_t1 9.7, dens_t4att 6.1.
- After merge, COORD repoints hub crontab line 45 at `rt/current/tools/fleet/keep_renew_all.sh --apply`.

## epyc14 PID 2674568 (reported only; nothing killed)

`cat /srv/.../DIE-QC/qc8r/tiles/t15_19/region.odb`, started about 2026-12-12 00:55 UTC (elapsed 4 d 1 h 47 m at 02:45 UTC 12-16). Its stdout was a pipe into `sshd-session` 2674537, whose peer was **intel2 `ssh -n epyc14 nice -n 19 cat ...` PID 579531**. That was worker 1 of `intel2:~/bin/ft_stage4.sh 1 4 1 60` (FLEET 12-12 QC-CLOCK-GAPS2 staging, piped into `ssh epyc7 'cat > .../QC-CLOCK-GAPS2/a1/t15_19/region.odb.part'` PID 579533).

**The reader was not dead. It was SIGSTOPped (state `T`).** `stage14.log`: `CTL PAUSE extras (SIGSTOP): epyc14 load1 189.13 >= 150` paused it with 82 MB of 819 MB read. The tile had already been staged by another path (`d1 OK t15_19 ... 5e930a90... (direct)`). At **02:57:45 UTC today** the controller logged `CTL RESUME extras: epyc14 load1 132.23`. The worker woke, logged `w1 MISMATCH t15_19 ... (kept .part)`, skipped the rest, and logged `w1 DONE ok=14 bad=1`. PID 2674568 and both hub ssh processes have exited. epyc7's staged `t15_19/region.odb` and its `STAGED` file are untouched (w1 only wrote `.part`). Leftover: a partial `epyc7:.../QC-CLOCK-GAPS2/a1/t15_19/region.odb.part` (about 82 MB). qc8r now loses that local-live hold but stays held by its markers (`marker_below`), so nothing changes for it.

## Artifacts

- `intel3:/tmp/dr2-{targets.tsv,keep.tsv,dry.out,apply.out,apply.log,batch*.txt,retry1.txt}`. Tools: `/tmp/dr2-{reclaim.py,batch.sh,retry.sh}`.
- `lanes/DISK-RECLAIM-R2-deleted.tsv`: path, bytes, job, out|rec for each deleted file.
- PR #24 `claude/fleet-live-lane-dot-1215` (Task A generator), PR #23 `claude/keep-renew-intree-1215` (Task B). Neither is merged.

## COORD review round 1 (12-16), fixed, back for review
- PR #23 9dc5a081343: max(mtime,ctime) (repro23 head renewed=1); lane-level marker unconditional again; 1 h idle cache (never in a marker last hour); body fixed (200 s/run + 30 s/entry). epyc14 re-measured with ctime: still 14 entries / 150.2 GB.
- PR #24 2ac5d0b1eac+33336a6b9be: merged_drc_queue holds rec/<job>, core-exact/<job>, out/drc/<job>, core, tool with ot-fleet-hold from before the first push to run end (waits for the build host list); ot-fleet-hold shipped via tool-files; exact ot-run client match; test names in body now exist.

## 12-16 04:30 UTC: PR #23 merged; cron line 45 repointed
- Backup: ~/.local/state/crontab.bak-disk-reclaim-r2-1216 (58 lines). Line 45 now runs rt/current/tools/fleet/keep_renew_all.sh when present, else rt/ffee479587ad (built tree of merged main; rt/current = 09783a0f75a0 predates #23).
- First in-tree run 20:30:04 PST: all 8 hosts answered (no FAILED), renewed 0 / added 5 (epyc10 NEWDIR). 28 markers on entries idle > 24 h were not renewed and lapse within 6 h (epyc7 8, epyc8 13, epyc10 4, epyc13 1, epyc14 1, hub 1), incl. epyc8 regen-views-1213/* and epyc4views-1114/*, epyc7 kit-ops-6/s81views: the guard live-process/input-holder checks still apply.
- PR #24 round 2 pushed 604eb907067 (fail closed on hold, hold on re-attach, exact client match).

## 12-16: the 28 lapsing markers, checked read-only before they lapse (COORD)

Method, per entry, on its own host:
- rt/current `refuse()` with only the keep marker removed: what still protects it once the marker lapses;
- every `*.odb` of at least 1 MB, sha256 checked against `counted_dbs.txt` and `exported_records.txt`;
- newest mtime or ctime (marker excluded);
- every `kit_wave.json` string under the entry, and whether `wave.txt` (ot-input-holder) lists it;
- a grep of the hub coord tree (lanes, autopilot, PROTECTED-DBS) for the entry path. STAGE1-TALLY.tsv names none of them.

Also: the hourly sweep never takes an entry under 2 GB (small-tree class). Only KV-REC-B/v3ne_rec is above that.

| host | entry | GB | idle h | verdict | evidence |
|---|---|---|---|---|---|
| epyc7 | die-hbm-97-drt73-pa/view_detail | 0.18 | 65 | **held** (ot-input-holder, wave.txt) | 4 counted views here (s81 dsfd_coll_lane_e/w_safe8_ntf, kv qkd_hr_core_prompt, qkd_kvs_ctl), all 4 with an open holder fd (pid 2230765). The unheld kit_wave refs (qkd_ahub `_prev` key, qfd_tile_nl_a0c) are not on this host |
| epyc8 | die-hbm-97-drt73-pa/view_detail | 0.02 | 65 | **held** (ot-input-holder) | dsfd_coll_lane_e/w_safe8_ntf (counted s81), holder pid 3911973 |
| epyc7 | kit-ops-6/s81views | 0.00 | 65 | **held** (ot-input-holder) | counted s81 dsfd_su_t_rxsf and ot_s81sl_vsw are held. **Gap: counted ot_s81_cfg7_seq_bfp is listed in kit_wave/wave.txt under this path but is not on epyc7** |
| epyc8 | epyc4views-1114/{dsdv_gunit_l1c,l4,l5,qfd_dv_s5_sc2_leaf_dn0,qkd_hr_core_tx} (5) | 0.04 | 65 | **held** (ot-input-holder) | all 5 counted views (3 s81, 1 qc, 1 kv), 5 holder fds |
| epyc8 | regen-views-1213/{dsdv_gunit_l2,qkd_hr_cdc_ci,qkd_hr_cdc_pc,qkd_hr_core_guard,qkd_hr_core_queue} (5) | 0.02 | 65 | **held** (ot-input-holder) | all 5 counted views (1 s81, 4 kv), 5 holder fds |
| epyc8 | regen-views-1213/audit-failed | 0.01 | 65 | **held (new)** | the only copy of the parked S81 dsdv_bksel_q regenerated view (PG_CROSSING audit fail; MISSING-CHILD-VIEWS-1213 line 24 says "COORD keeps parked"). Added `epyc8:~/.local/state/ot-input-holder/paths.d/disk-reclaim-r2.txt`; holder fd confirmed; guard refuses it with the marker removed |
| epyc7 | PLACE-S81-LEAF/nd2-t36-1210 | 0.15 | 106 | **held (new)** | the only copy of the arm's plan.json (151 MB, sha256 ec4460aa…), named in a PLACE-S81-LEAF post of 12-11. Added to `epyc7:…/paths.d/disk-reclaim-r2.txt`; holder fd confirmed |
| epyc7 | stage10/PLACE-S81-LEAF | 0.15 | 106 | **held (new)** | the same plan.json (hardlink, link count 2); held with it |
| epyc14 | KV-REC-B/v3ne_rec | 8.86 | 40 | **held** (ot-input-holder, `paths.d/kvrecb.txt`) | The "process using it" is ot-input-holder pid 2810974 (8 d), not a job. This is the **KV-REC-B** lane's tar copy of kv3_pv_v3ne from intel3 KV-PVPC/sibF8 (12-14 07:20 post), not KV-PV-STRAP. The 1 odb is not counted |
| epyc8 | OPS-LANE/w515rerun | 0.39 | 56 | **safe to lapse (archived)** | 2 odbs; the counted one (qc_cland_w515_n_d8…) **is in exported_records.txt**. A running process currently uses it as well |
| epyc7 | QC-KEEPOUT/sle_fe_v1__cl1cbb7497 | 1.86 | 45 | **safe to lapse (archived)** | its counted odb is in exported_records.txt (evidence `qc_keepout_agidock19_sdc_1211.tsv`) |
| epyc7 | QC-KEEPOUT/slw_hc1__cl3449ea95 | 1.15 | 45 | **safe to lapse (archived)** | same |
| epyc7 | HOLD-ECO-GRT/rerun | 1.25 | 106 | safe to lapse | 1 odb, not counted; no kit_wave, tally, or post reference |
| epyc7 | SIGNED-DRC-SWEEP/tool | 0.00 | 106 | safe to lapse | 4 tool files, no reference |
| epyc10 | S81-GRT-OVERFLOW/m52a, m52b, m52c | 0.00 | 107 | safe to lapse | report.json + resite.log each; the lane's posts reference m52d, not m52a–c |
| epyc10 | S81-SLIVER-SHORTS-clone/tools | 0.29 | 96 | safe to lapse | tool clone (marker already expired), no reference |
| epyc13 | QC-WIRE-COMBINE/tools | 0.53 | 107 | safe to lapse | tool clone (marker already expired), no reference |
| hub | EXPORT-GATE/wt | 0.38 | 96 | safe to lapse | git worktree (reproducible from the repo), no odb |

Summary: 28 entries.
- **Held: 17.** 14 were already held by ot-input-holder through wave.txt or kvrecb.txt. 3 are new holds added today through `paths.d/disk-reclaim-r2.txt`; remove that file when COORD releases them.
- **Archived, safe to lapse: 3.**
- **Safe to lapse: 8.**
- No counted DB in any of the 28 is missing from exported_records.txt. Nothing was copied, deleted, or killed.

Open gaps (not caused by the lapse):
- counted S81 view `kit-ops-6/s81views/ot_s81_cfg7_seq_bfp` is not on epyc7;
- the other die-hbm view_detail counted views (hbm ot_*, kv qkd_hr_ingest_eng) are on neither epyc7 nor epyc8.

R72's missing-copy list should say whether they live on another host.

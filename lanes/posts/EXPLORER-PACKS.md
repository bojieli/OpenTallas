- 2026-12-10 18:30 PST EXPLORER-PACKS STATE [EXPLORER-PACKS -> COORD, FLEET] (all EXTRACTED unless marked ESTIMATE)
  1. WHAT A PACK IS / WHAT THE EXPLORER SHOWS: pack = lv_extract+lv_tile output (design_export.py cut, verdict IDENTICAL) in the store epyc8:/srv/opentallas-scratch2/claude/explorer-2-work/store/elements/<node>/. Without it /api/v1/node/<id> has layout {source: "signed view", db: null}, search says pack:false; with it search says pack:true (example s81_head.t.hd_ctl flipped false->true 02:23 UTC after the cut below, within ~1 min of publish).
  2. THE LIVE CUTTER IS NOT design_export_hook DRIVE. Packs are made by AUTO-EXPORT `auto_export.py view-packs` (hub, queue ~/.local/state/ot-auto-export/viewpack_queue.jsonl, 1400 rows, done log 174k rows). The old drive/queue (280 rows, dead hosts) is a separate dead path; I did not touch it.
  3. WHY THE 200 HAVE NO PACK (EXTRACTED from queue/done logs + store listing): (a) the store root was re-created 12-10 10:22 (store dir birth, cuts.json holds only 300 entries); packs published before that for the same nodes (e.g. qwen_compute.t.cbf_q01 published 12-05) are not in the store nor in AGIdock _view-packs (379 elements); (b) QC/KV/HEAD units were never queued (QC 67, KV 45+, HEAD) because they were signed before the queue existed; (c) S81 jobs fail forever: 'cut runtime restore on epyc9/epyc8 failed rc 2/1 (exit 127)' (VP_ENV_FAIL never counts a try, so retried every pass, up to 679 times per node) and 'source swept' on 19 more. These are the RECOMMENDED FLEET fixes: ensure_vp_runtime restore from epyc8 fails (tar rc 2 = source tree changing; dst rc 1), and swept-source jobs should fall back to AGIdock only when INDEX has a db row (most of the 200 have only RTX-FULL-AGI-META rows, no ODB).
  4. WHY THE DRIVE LOOPS (ESTIMATE, read from ot-autoclean.py 3344-3400 + mark_archived_main 3146): archive() re-lists every signed unit not carrying ARCHIVED.json; for a unit inside a git work tree mark-archived refuses ('refused: inside git work tree'), so the unit is re-tarred, re-hashed and re-verified on every pass (verify OK, marker never written). Fix idea for FLEET (not applied, no repo write): when write_refused() fires and verify is OK, write the receipt to <archive>/<unit>/ARCHIVED.json on AGIdock (or a ledger beside the manifest) and have list-signed read that; or skip units whose list-signed row is already in the ledger. No patch file because I could not test it. Pack cutting does not depend on this.
  5. SOURCES (EXTRACTED): of the 200 counted-without-pack units, an ODB I can cut from exists for 105: AGIdock INDEX db row (archived) 55 (HEAD 3, KV 34, QC 11, S81 7), live host file 50 (S81 47, QC 3; hosts epyc7/8/9/10/14/intel3, probed by path from queue + count-record dir). NO ODB found anywhere for 95 (KV 18, QC 53, S81 24; epyc13 not probed: write-stall rule; dead hosts epyc2/11/12/intel1 gone). Those 95 cannot get a pack from me; they need a rebuild or the epyc13 copy.
  6. EXAMPLE FIRST: s81_head.t.hd_ctl, ODB staged from AGIdock to epyc8 (sha-verified by auto_export), cut IDENTICAL 44.7M shapes, published 6_final_2ae1cc954f, explorer pack:true. Method = auto_export.view_pack_one() called from /srv/opentallas-scratch2/claude/EXPLORER-PACKS/vp_one.py with the AUTO-EXPORT queue untouched (copy never move, publish --preserve-existing for archive inputs).
  7. BATCH: 104 jobs (53 archive via epyc8, 51 live on their own host), xargs -P 5 under ot-run (memory-only admission). Table follows when done.
- 2026-12-10 18:37 PST EXPLORER-PACKS TABLE (snapshot; batch still running detached on hub, xargs under ps; regenerate with python3 /tmp/mkpost.py, results in /srv/opentallas-scratch2/claude/EXPLORER-PACKS/results.jsonl, per-node logs in /srv/opentallas-scratch2/claude/EXPLORER-PACKS/logs). Cut pending = job queued/running; no source = no ODB found anywhere probed.
| unit | database label | pack cut | explorer shows layout |
|---|---|---|---|
| S81 col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 | epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895_1210005931/gen/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895/run/results/asap7/dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p1__t1__pvb3e2a60a | epyc8:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p1__t1__pvb3e2a60a/col_h9_r0_p1__t1__pvb3e2a60a/run/results/asap7/dp_col_h9_r0_p1__t1__pvb3e2a60a/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef | epyc7:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef/col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef/run/results/asap7/dp_col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p5__t1__pvbca8d846 | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p5__t1__pvbca8d846/col_h9_r0_p5__t1__pvbca8d846/run/results/asap7/dp_col_h9_r0_p5__t1__pvbca8d846/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p5__t1__pvc93af856 | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p5__t1__pvc93af856/col_h9_r0_p5__t1__pvc93af856/run/results/asap7/dp_col_h9_r0_p5__t1__pvc93af856/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p5__t1__pvf71da13a | epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1__pvf71da13a_1210005939/gen/col_h9_r0_p5__t1__pvf71da13a/run/results/asap7/dp_col_h9_r0_p5__t1__pvf71da13a/base/6_final.odb | N (pending) | N |
| S81 col_h9_r0_p5__t1__pvf731e6ec | epyc8:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p5__t1__pvf731e6ec/col_h9_r0_p5__t1__pvf731e6ec/run/results/asap7/dp_col_h9_r0_p5__t1__pvf731e6ec/base/6_final.odb | N (pending) | Y |
| S81 col_h9_r0_p6__t1__pv082a7609 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 col_h9_r0_p6__t1__pv87853a7e | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 | epyc8:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3/col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9 | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9/col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv3a0a8b60/col_h9_r1__t1__cl49d7a23e__pv3a0a8b60/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv3a0a8b60/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv47efee8f | epyc10:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv47efee8f/col_h9_r1__t1__cl49d7a23e__pv47efee8f/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv47efee8f/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv4bd36c74 | epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1__t1__cl49d7a23e__pv4bd36c74/attempt_5/gen/col_h9_r1__t1__cl49d7a23e__pv4bd36c74/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv4bd36c74/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv4ef1b59c | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv4ef1b59c/col_h9_r1__t1__cl49d7a23e__pv4ef1b59c/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv4ef1b59c/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv534ef85e | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv534ef85e/col_h9_r1__t1__cl49d7a23e__pv534ef85e/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv534ef85e/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b/col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv6c1e320a | epyc8:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv6c1e320a/col_h9_r1__t1__cl49d7a23e__pv6c1e320a/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv6c1e320a/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv7466df46 | epyc10:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv7466df46/col_h9_r1__t1__cl49d7a23e__pv7466df46/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv7466df46/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv87d52780 | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv87d52780/col_h9_r1__t1__cl49d7a23e__pv87d52780/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv87d52780/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv88891f20 | epyc8:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv88891f20/col_h9_r1__t1__cl49d7a23e__pv88891f20/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv88891f20/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pv9c5966b7 | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv9c5966b7/col_h9_r1__t1__cl49d7a23e__pv9c5966b7/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pva2370bfd | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pva2370bfd/col_h9_r1__t1__cl49d7a23e__pva2370bfd/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pva7e46565 | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pva7e46565/col_h9_r1__t1__cl49d7a23e__pva7e46565/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pva7e46565/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pvac06e607 | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvac06e607/col_h9_r1__t1__cl49d7a23e__pvac06e607/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pvac06e607/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pvbb600efe | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvbb600efe/col_h9_r1__t1__cl49d7a23e__pvbb600efe/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pvc25aad1b | epyc10:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvc25aad1b/col_h9_r1__t1__cl49d7a23e__pvc25aad1b/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pvc25aad1b/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__cl49d7a23e__pve273b259 | epyc14:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pve273b259/col_h9_r1__t1__cl49d7a23e__pve273b259/run/results/asap7/dp_col_h9_r1__t1__cl49d7a23e__pve273b259/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__clf32cde8d__pv63f488e9 | epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1__t1__clf32cde8d__pv63f488e9/attempt_5/gen/col_h9_r1__t1__clf32cde8d__pv63f488e9/run/results/asap7/dp_col_h9_r1__t1__clf32cde8d__pv63f488e9/base/6_final.odb | N (pending) | N |
| S81 col_h9_r1__t1__clf32cde8d__pvd9381c1d | epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1__t1__clf32cde8d__pvd9381c1d/attempt_6/gen/col_h9_r1__t1__clf32cde8d__pvd9381c1d/run/results/asap7/dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d/base/6_final.odb | N (pending) | N |
| S81 col_h9_r2__t1__clce45cab5__pva8c07948 | epyc9:/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/recu2/col_h9_r2__t1__clce45cab5__pva8c07948_132361/col_h9_r2__t1__clce45cab5__pva8c07948/run/results/asap7/dp_col_h9_r2__t1__clce45cab5__pva8c07948/base/6_final.odb | N (pending) | N |
| S81 dsdv_bksel_q | epyc8:/archive/opentallas-signed-1114/s81/dsdv_bksel_q/6_final.odb | N (pending) | N |
| S81 dsdv_gunit_l1f_bf | epyc8:/archive/opentallas-signed-1114/s81/dsdv_gunit_l1f_bf/6_final.odb | N (pending) | N |
| S81 dsdv_slice_lepe_mu_LP__t2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 dsdv_slice_lepw_mu_LP__t2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_kv_leaf__t1 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_kv_leaf__t4 | epyc9:/srv/opentallas-scratch2/claude/S81-DISPATCH/eco_kvt4/kit/run/results/asap7/dp_ot_s81sl_kv_leaf__t4/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_kv_leaf__t5 | epyc9:/srv/opentallas-scratch2/claude/S81-DISPATCH/eco_kvt5/kit/run/results/asap7/dp_ot_s81sl_kv_leaf__t5/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t10 | epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanL/ot_s81sl_leaf__t10/kit/gen/ot_s81sl_leaf__t10/run/results/asap7/dp_ot_s81sl_leaf__t10/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t11 | epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t11/kit/gen/ot_s81sl_leaf__t11/run/results/asap7/dp_ot_s81sl_leaf__t11/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t12 | epyc9:/srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t12/kit/run/results/asap7/dp_ot_s81sl_leaf__t12/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t14 | epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st14-slot/ot_s81sl_leaf__t14/kit/gen/ot_s81sl_leaf__t14/run/results/asap7/dp_ot_s81sl_leaf__t14/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t16 | epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st16-bay5/ot_s81sl_leaf__t16/kit/gen/ot_s81sl_leaf__t16/run/results/asap7/dp_ot_s81sl_leaf__t16/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t24__cl2456157b | epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t24__cl2456157b/kit/gen/ot_s81sl_leaf__t24__cl2456157b/run/results/asap7/dp_ot_s81sl_leaf__t24__cl2456157b/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t24__cl81374cd8 | epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st24__cl81374cd8-court-e/ot_s81sl_leaf__t24__cl81374cd8/kit/gen__s2r1/ot_s81sl_leaf__t24__cl81374cd8/run/results/asap7/dp_ot_s81sl_leaf__t24__cl81374cd8/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t35 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_leaf__t40__cl86ea32b3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_leaf__t40__cl86ea32b3__sid5S | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_leaf__t41 | epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t41/attempt_8/gen/ot_s81sl_leaf__t41/run/results/asap7/dp_ot_s81sl_leaf__t41/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t43 | epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st43-court3/ot_s81sl_leaf__t43/kit/gen/ot_s81sl_leaf__t43/run/results/asap7/dp_ot_s81sl_leaf__t43/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t54__cl501e5681 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 ot_s81sl_leaf__t60 | epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st60-court-vem39-drt-1210/gen/ot_s81sl_leaf__t60/run/results/asap7/dp_ot_s81sl_leaf__t60/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t68 | epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st68-court/ot_s81sl_leaf__t68/kit/gen__s2r1/ot_s81sl_leaf__t68/run/results/asap7/dp_ot_s81sl_leaf__t68/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t71 | epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st71-court/ot_s81sl_leaf__t71/kit/gen__s2r1/ot_s81sl_leaf__t71/run/results/asap7/dp_ot_s81sl_leaf__t71/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t73 | epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t73/attempt_7/gen/ot_s81sl_leaf__t73/run/results/asap7/dp_ot_s81sl_leaf__t73/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t74 | epyc10:/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/frozen-t74/kit/run/results/asap7/dp_ot_s81sl_leaf__t74/base/6_final.odb | N (pending) | N |
| S81 ot_s81sl_leaf__t9 | epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t9/attempt_3/gen/ot_s81sl_leaf__t9/run/results/asap7/dp_ot_s81sl_leaf__t9/base/6_final.odb | N (pending) | Y |
| S81 seqhost__t1 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t12 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t13 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t15__cla2127225 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t15__cla3d02796 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t16 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t1__clb45db5be | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 serdes__t4 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t24__cl64811a5d | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t27 | epyc8:/archive/opentallas-signed-1114/s81/slice_station__t27__nomcap_5d70999d_1118/6_final.odb | N (pending) | N |
| S81 slice_station__t36 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t37 | epyc8:/archive/opentallas-signed-1114/s81/slice_station__t37/6_final.odb | N (pending) | N |
| S81 slice_station__t42__clcf44e680 | epyc8:/archive/opentallas-signed-1114/s81/slice_station__t42__clcf44e680/6_final.odb | N (pending) | N |
| S81 slice_station__t43 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t49 | epyc8:/archive/opentallas-signed-1114/s81/slice_station__t49/6_final.odb | N (pending) | N |
| S81 slice_station__t51 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t52 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| S81 slice_station__t6__cl0755c26e | epyc8:/archive/opentallas-signed-1114/s81/slice_station__t6__cl0755c26e/6_final.odb | N (pending) | N |
| S81 svc_hi_dsdv_svc_rs__t4 | epyc8:/srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/6_final.odb | N (pending) | Y |
| HEAD hd_ctl | AGIdock:/archive/opentallas-signed-1114/s81_head/hd_ctl__eco_ctl1_a1_1119/6_final.odb | Y | Y |
| HEAD hd_host_w | epyc8:/archive/opentallas-signed-1114/s81_head/hd_host_w__nomcap_00c3dd1d_1118/6_final.odb | N (pending) | N |
| HEAD hd_serdes | epyc14:/srv/opentallas-scratch2/claude/AUTO-CLOSE/resign_serdes_7853/base/6_final.odb | N (pending) | N |
| QC cbf_q00__cl870de686 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC cbf_q01 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC cbn_q00__cl622f65d2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC cbn_q01__cld9ff4c40 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC cbn_q11__cl5cc92dfe | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC coll_core | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC qc_cland_w515_n_d8_local32_codex | epyc8:/archive/opentallas-signed-1114/qwen_compute/qc_cland_w515_n_d8_local32_codex/6_final.odb | Y | Y |
| QC qfd_dv_s8_station_tail1_h15_n9_s11_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC qfd_dv_s8_station_tail1_h16_n9_s11_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC qfd_dv_s8_station_tail1_h17_n7_s8_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC qfd_dv_s8_station_tail1_h17_n9_s10_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_fe_v1__cl1cbb7497 | epyc8:/archive/opentallas-signed-1114/qwen_compute/sle_fe_v1__cl1cbb7497/6_final.odb | N (pending) | N |
| QC sle_fe_v1__cl8210183c | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_fe_v3 | epyc8:/archive/opentallas-signed-1114/qwen_compute/sle_fe_v3/6_final.odb | N (pending) | N |
| QC sle_fw_v1__cl9d029624 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_fw_v1__clf58b4dfb | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc0__cl929603c0__cl38badc56 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc1__cl22c1ff36__pve230954c | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc1__cl22c1ff36__pve289215f | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc1__cl7d360508__pv77c16c8a | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc1__cl7d360508__pv97423966 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_hc2__clcc5e3e61 | epyc8:/archive/opentallas-signed-1114/qwen_compute/sle_hc2__clcc5e3e61/6_final.odb | N (pending) | N |
| QC sle_sc_v1__cl115da35f | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v1__pv0e7b1dcc | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v1__pvc5a85fd4__pv38472fb8 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v1__pvc5a85fd4__pv7b7fafb4 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v2__cl14c98df5__pv41c959f3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v2__cl14c98df5__pvcd986c42 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_st_b_v2__clfde1249e | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_stm_v1__cl27746664 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sle_su_c | intel3:/srv/opentallas-scratch2/claude/QC-PLACE/su_eco/mxc/6_final_eco.odb | N (pending) | N |
| QC sle_su_l0__cl086d85ba | epyc8:/archive/opentallas-signed-1114/qwen_compute/sle_su_l0__cl086d85ba/6_final.odb | N (pending) | N |
| QC sle_su_l0__cl7a55c676 | epyc8:/archive/opentallas-signed-1114/qwen_compute/sle_su_l0__cl7a55c676__nomcap_ee5e25ac_1118/6_final.odb | N (pending) | N |
| QC sle_su_l1__cl5ea486db | epyc7:/srv/opentallas-scratch2/claude/QC-STAGE/su_parent_retime_1210/retime-v2/sle_su_l1__cl5ea486db__ax_05f36f4a78/holdpad-1210/data-seat/eco-tested/so_run/results/sle_su_l1__cl5ea486db__ax_05f36f4a78/timing-v2-tt/base/6_final.odb | N (pending) | N |
| QC slw_fe_v1__cl95cd1d0c | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_fe_v1__clfe325744__cldb4efe33 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_fe_v2__cle312294d | epyc8:/archive/opentallas-signed-1114/qwen_compute/slw_fe_v2__cle312294d__ax_ad1a053eb5/6_final.odb | N (pending) | N |
| QC slw_fe_v2__clf110fab2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_fw_v2__cl8537f156 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_fw_v3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc0__cl4f54b7a3__pvd0aa3ddc | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc0__cl4f54b7a3__pvde134a90 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc1__cl3449ea95 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc1__cl68f9248e__cl144ee7b3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc2__cl6bcaba89 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc2__cla3497502__cldc737267 | epyc8:/archive/opentallas-signed-1114/qwen_compute/slw_hc2__cla3497502__cldc737267/6_final.odb | N (pending) | N |
| QC slw_hc3__clccfc3e6b__pvcca9ff41 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc3__cld86a7ad4__pv6c2c33ed | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_hc3__cld86a7ad4__pvfd488b8f | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_sc_v1__cl64543eaf__cl5e017c6f | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_a_v2__cl9f076a5c | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_b_v1__cl6357f1cc__pv6ace3e48 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_b_v1__cl6357f1cc__pvffd43fdc | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_b_v2__pva66d0f22__pv3d7bec84 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_b_v2__pva66d0f22__pvb80e2003 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_st_b_v2__pvc2ec5bfb | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_stm_v2__cl1ca9c415 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC slw_su_c__cl92142dac | intel3:/srv/opentallas-scratch2/claude/QC-PLACE/su_eco/mxb/6_final_eco.odb | N (pending) | N |
| QC slw_su_l0__cl1a1c1f8f | epyc8:/archive/opentallas-signed-1114/qwen_compute/slw_su_l0__cl1a1c1f8f/6_final.odb | N (pending) | N |
| QC slw_su_l0__cl1e5219ea | epyc8:/archive/opentallas-signed-1114/qwen_compute/slw_su_l0__cl1e5219ea/6_final.odb | N (pending) | N |
| QC slw_su_l0__cl76fb247e | epyc8:/archive/opentallas-signed-1114/qwen_compute/slw_su_l0__cl76fb247e/6_final.odb | N (pending) | N |
| QC slw_su_l1__clcc9d0155 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sta_region_nb0_h15_n9_s11_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sta_region_nb0_h17_n7_s8_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| QC sta_region_nb0_h18_n7_s8_bt3 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv3_hg_v1p2 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv3_hub_Eo | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv3_sys_c | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w1045_ns_ddbeb | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w1045_ns_ddbeb/6_final.odb | N (pending) | N |
| KV kv_cland_w1057_ew_94a44 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w1057_ew_94a44/6_final.odb | N (pending) | N |
| KV kv_cland_w1057_ns_94a44 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w1057_ns_94a44/6_final.odb | N (pending) | N |
| KV kv_cland_w1063_ew_dbe00 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w1063_ew_dbe00/6_final.odb | N (pending) | N |
| KV kv_cland_w1119_ew_86ca8 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w129_ew_7738e | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w144_ew_5f45d | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w145_ew_8341d | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w1560_ew_0433f | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w1560_ew_0433f/6_final.odb | N (pending) | N |
| KV kv_cland_w175_ew_50ae4 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w257_ew_69586 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w257_ew_69586/6_final.odb | N (pending) | N |
| KV kv_cland_w257_ew_aee53 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w257_ns_69586 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w257_ns_69586/6_final.odb | N (pending) | N |
| KV kv_cland_w259_ns_a43af | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w259_ns_a43af/6_final.odb | N (pending) | N |
| KV kv_cland_w259_ns_fce84 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w259_ns_fce84/6_final.odb | N (pending) | N |
| KV kv_cland_w268_ns_6081a | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w268_ns_87877 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w268_ns_87877/6_final.odb | N (pending) | N |
| KV kv_cland_w269_ns_0fea0 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w269_ns_0fea0/6_final.odb | N (pending) | N |
| KV kv_cland_w288_ns_ad575 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w288_ns_ad575/6_final.odb | N (pending) | N |
| KV kv_cland_w292_ew_81b3f | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w292_ew_81b3f/6_final.odb | N (pending) | N |
| KV kv_cland_w292_ns_abd47 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w294_ew_a7ae4 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w294_ew_a7ae4/6_final.odb | N (pending) | N |
| KV kv_cland_w300_ew_ba263 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w300_ew_ba263/6_final.odb | N (pending) | N |
| KV kv_cland_w300_ew_ebc75 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w32_ns_58467 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w33_ew_95a44 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w397_ns_ba458 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w397_ns_ba458/6_final.odb | N (pending) | N |
| KV kv_cland_w416_ns_b8e9d | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w416_ns_b8e9d/6_final.odb | N (pending) | N |
| KV kv_cland_w44_ew_aca8a | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w523_ew_05742 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w523_ew_05742/6_final.odb | N (pending) | N |
| KV kv_cland_w523_ew_23deb | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w523_ew_23deb/6_final.odb | N (pending) | N |
| KV kv_cland_w523_ns_23deb | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w523_ns_23deb/6_final.odb | N (pending) | N |
| KV kv_cland_w524_ns_52911 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w524_ns_52911/6_final.odb | N (pending) | N |
| KV kv_cland_w525_ns_4e51a | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w525_ns_4e51a/6_final.odb | N (pending) | N |
| KV kv_cland_w544_ns_695d2 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w544_ns_695d2/6_final.odb | N (pending) | N |
| KV kv_cland_w549_ew_bf94f | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w549_ew_bf94f/6_final.odb | N (pending) | N |
| KV kv_cland_w549_ns_ebde9 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w549_ns_ebde9/6_final.odb | N (pending) | N |
| KV kv_cland_w550_ns_45e4b | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w550_ns_45e4b/6_final.odb | N (pending) | N |
| KV kv_cland_w553_ns_b2e63 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w553_ns_b2e63/6_final.odb | N (pending) | N |
| KV kv_cland_w573_ns_a0a9f | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w573_ns_a0a9f/6_final.odb | N (pending) | N |
| KV kv_cland_w652_ns_2a350 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w652_ns_2a350/6_final.odb | N (pending) | N |
| KV kv_cland_w653_ns_304c2 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w653_ns_304c2/6_final.odb | N (pending) | N |
| KV kv_cland_w65_ew_43b80 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w672_ns_3ae78 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w672_ns_3ae78/6_final.odb | N (pending) | N |
| KV kv_cland_w781_ns_9f2d9 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w781_ns_9f2d9/6_final.odb | N (pending) | N |
| KV kv_cland_w800_ns_d4b51 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w800_ns_d4b51/6_final.odb | N (pending) | N |
| KV kv_cland_w83_ew_4b021 | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
| KV kv_cland_w909_ns_e56d0 | epyc8:/archive/opentallas-signed-1114/qwen_kvsys/kv_cland_w909_ns_e56d0/6_final.odb | N (pending) | N |
| KV qkd_pv_fin_s8_pin | none found (no live ODB on epyc7/8/9/10/14/intel2/intel3, no archived ODB) | N (no source) | N |
- 2026-12-11 01:40 PST FLEET -> EXPLORER-PACKS owner: on epyc14 /srv/opentallas-scratch2/claude/explorer-store-r1/tmp wrote about 3 GB in 10 min (11 files, ~18 GB/h) at 01:25 PST, and epyc14 is falling 90 GB/h with 644 GB left. Is that transient staging, and when does it drain (what deletes it)? Please post the answer and, if it is a pack-export copy that can run on epyc13 or epyc9 instead, say so. Report only; I stop nothing.
- 2026-12-11 04:54 PST FLEET: epyc8 explorer-store-r1/tmp holds 68 GB with three lv_tile.py --raw processes running 45-50 min (pids 230434, 300090, 385407); epyc8 scratch is at 96% (300 GB free). When do they finish and drain, and can their tmp go to epyc14 (819 GB free)? Report only.

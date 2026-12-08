# COUNT-INTEG (2026-12-05, took over ECO-SHORT)

## Problems found (open, need a COORD ruling; I wrote and released NO holds)
1. QC merged-DRC PASS rows with LOGIC macros empty inside the filled core: the queue's core GDS for qfd_tile_nk_a0c lists empty_cells
   ot_qwen_tile_node + ot_qwen_tile_lsl_rawfault_m3 + romleaf, while the parent verdict says empty_allowed [] / nested_empty none (nested emptiness
   not carried up). Seen in PASS rows cbf_q00__cl1b5a6458 (ODB 61d58a29, newly counted 15:05), cbf_q00__cl870de686 (a0a3c821), cbf_q01 (ec7b6d5a)
   (also two held cbx_q10 runs). The nk core's own MERGED-DRC row (bfa23d1f) is UNVERIFIABLE and it is counted. 7 counted cb types + that core
   depend on it; the other 4 cb types' core fills were not found/checked. Evidence epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/*/mgd/core_*.gds.json.
2. Any-plan over-count of 3: sle_fe_v2 (same record 7a1e1727 as sle_fe_v3, counted current; interface differs per GATE-HOLES P28);
   hd_ctl_n__pregrt_1114 (same ODB as hd_ctl_n, counted current); sle_ctl__cla4f6f12f (its only row bc6130f064dd is the LANDING MACRO
   kq_sle_cland_w517_n_s10 exported under the parent's name "die by wave path"; same mis-naming on sle_st_a_v1__cl67389ecd 36a5cc1fb467, no count effect).
3. 23 counted units cite no database in the rtx-pro export under their record/ODB, so no short scan: current 18 (hbm 6, qc 7, kv 3, s81 1, head 1),
   any-plan 5 (qc). List rtx-pro /home/ubuntu/countinteg/uncovered.json.

## Done
- Short scans: no new short, no new hold. ODB-only list: 28 of 30 scanned, 0 net/net shorts (views_v1 is not a database; coll_ucie__legalrows_1117
  read_db fails, retired type). 32 export dirs added to INDEX since the last scan (+6 earlier): DEF scans, 0 shorts. Net-vs-macro-obstruction
  overlaps are report-only and NOT cleared: HEAD tiles 1881, hd_serdes 876, col_h9 15146/18167/18137.
- Hold-matching fixes (6c82d0a162b, fe2603f6150): 14:05 row vs 13:05: QC types 107->106 (cbx_q10__cl89936551), total 513->512, any 645->644.
  A/B old vs new counter on the 14:05 cache: any-plan rows identical (1390), no further effect there.
- Wing 7458e2d025a5: re-enqueued 14:37 PST on epyc8 after rt 9bf6df0f3f20 (WING-NM silent since 13:35); exported 14:40-14:54 as
  s81/ot_s81_bfwing__t1__ax_ee06d5df92__r7458e2d025 (signoff + ODB sha verified; export DEF short scan 0). 15:05 count: exactly one unheld
  bfwing row, any-plan s81 +1 (not a current-plan type). It is the 39.85 um GAPPED wing, internal FF hold only (port-start FF -12.43, parent
  obligation, io_hold_parent not run). Router DRC 0; fresh drt::check_drc on 6_final.odb = 25 markers (12 Lef58EolKeepOut, 4 Lef58SpacingEndOfLine,
  9 Metal Spacing, 0 Short). Old rows stay held. INDEX text says internal-only hold; "39.85 um gapped" is only in MERGED-DRC.tsv and posts.

## Counts, row 15:05 (as published -> any-plan corrected for item 2)
| die | current (cores + types) | any-plan |
| s81 | 72/72 + 48/402 = 120 | 150 |
| head | 5/5 + 26/27 = 31 | 37 -> 36 |
| qc | 68/69 + 107/126 = 175 | 257 -> 255 |
| kv | 83/84 + 10/93 = 93 | 108 |
| hbm | 90/119 + 4/81 = 94 | 94 |
| total | 513 | 646 -> 643 |
QC under a strict reading of item 1 would lose up to 8 units (not applied, not measured by a count run).

## 16:55 PST update (COORD rulings, PARENT2 and REVIEW-R4)
- Logic-empty: every counted CB merged PASS used one nk core GDS (sha d6e39af2a229) with ot_qwen_tile_node + lsl_rawfault_m3 empty. Held (record id,
  class C-MDRC-LOGIC-EMPTY): 11 records of 7 cb types + 2 records of core qfd_tile_nk_a0c (coord eeceff208d7). Main @6e45cb2f506: such a run is now
  UNVERIFIABLE, filled PASS marked nested_logic=filled ends the hold by itself, queue keeps/re-runs these records; landing macros export under their
  own name (test_mdrc_logic_empty_1205.py). Hub counter copies carry the release rule + INDEXROW. The merged-DRC fix is active only after an rt
  promotion containing 6e45cb2f506: until then the queue/kit tools can still publish this false PASS for a NEW cb record.
- Mistake holds: sle_fe_v2, hd_ctl_n__pregrt_1114, sle_ctl__cla4f6f12f (INDEXROW). My first sle_ctl hold (record id bc6130f064dd) also removed core
  sle_cland_w517_n_s10; narrowed on COORD approval (95ecef5ace8); 16:35 cache: 505, core back.
- C-PARENT-PAIR: six 11-24 lane-core records held (866c8b3eee6); all eight qfd_qc_su_lane_w_l0..l7 cores still counted on 16:05 and 16:35.
- qkd_ahub -> LIB-INTEG: none of the 5 credited records consumed ot_nhb_zh 281bb3 (all five kits use FF lib 478af7f087e3), so no pairing hold.
  BUT credited record 2b8090627b37 is a RE-SIGN of k_s2 database 00bf38a3f49e, whose merged DRC FAILS (89 markers); the FAIL misses it because the
  re-sign carries no ODB sha. Not held (no instruction). Other credited records are on ODB 36f134bda9bd (8e4373f79727, b6aadb8bf3eb) and 39fba597d827
  (62caf26a3ce2, c94614c8e7bb), no merged rows. Not swept: other re-signs of merged-FAIL databases.
- View preserved: rtx-pro signed-export qwen_kvsys/ot_nhb_zh__view_478af7f087 + AGIdock same path (LEF/TT/FF lib/provenance, sha256 verified);
  source sign-off 58f093ab9941 and its DB not found. No INDEX row added.
- 23 unscanned counted units: scanned 0 shorts: 6 sta_cland, q_spb1, vsN1, slw_fe_v1__clfe325744__cl08d14f0d, slw_hc3 x2, sle_hc2, qkd_ahub (3 DBs),
  dsdv_eng_rr_h1, ot_s81hd_lep_pair, sle_fw_v3, hbm idx_tail_native; q_spt2 still running; sle_fe_v2 now held. NO COPY FOUND of the counted database
  (rtx export and AGIdock hold only other records; bounded search of live hosts): kv3_head_eighth_e2 (ODB 2818b490504c), ot_qwen_tp8_pv_join_t
  (7a4a8aeacb7f), ot_hbm_hc_bank128_pair_core (aad36c4a56e6), ot_hgi_coll_gq_land (ab1c04e76a3e / fe2a4bdf02c8).
- R4 (1): nl core 1d3d0ce525dc is NOT counted (current or any-plan; MERGED-DRC UNVERIFIABLE) -> no hold. Re-check if a PASS row appears for a320c306.
- R4 (6f): die headers in RELEASE_TREE.md were 11-26 hand figures; failure_breakdown.py now rewrites them from the count cache, labels held
  records, and names the SIGN-RATE row in its headline (coord dc5fbe4ed65, 193cde3f6e2).
- Count: 15:05 513 / any 646 -> 16:05 504 / 635 -> 16:35 cache 505 / any 635: S81 72+48t, HEAD 5+26t, QC 67+100t, KV 83+10t, HBM 90+4t.
  (qc event r002r applied 16:34; its effect on the count is not yet read.)

## 17:15 PST final
- 17:05 row: 505 current / 635 any (S81 120/150, HEAD 31/36, QC 167/247, KV 93/108, HBM 94/94). RELEASE_TREE.md die headers and headline refreshed to it.
- q_spt2 ODB scan: 0 shorts. 23-unit list closed: 18 scanned clean, 4 with no copy of the counted database, sle_fe_v2 held.
- LIB-INTEG post is empty at 17:12: no holds reported to me yet, none written for it.

## 18:35 PST (COORD rulings: qkd_ahub, class census, database search, CODEX2-REVIEW)
- Held (record id, C-MERGED-DRC): all five credited qkd_ahub records (2b8090627b37 -> 00bf38a3f49e 89 markers; 62caf26a3ce2, c94614c8e7bb -> 39fba597d827 51; 8e4373f79727, b6aadb8bf3eb -> 36f134bda9bd 47). 18:05 row: 504 / 634, KV cores 82 (qkd_ahub out).
- Class fix on main 280bc5be600 + 288c44699e2: signoff.py records inputs.odb_sha256; signed_store takes a database hash from the record or lanes/RECORD-DB.tsv for entries without a database file. Hub copies + lanes/RECORD-DB.tsv (1671 records) live (coord 71ced3cf889). Census of 2019 counted-credit records: 5 on failed/short-held databases (the five above, all held); 342 records have no resolvable database hash (every unit still has at least one that does); not held.
- Databases found and short-scanned, 0 shorts each: kv3_head_eighth_e2 2818b490504c (COREGDS-PACK, 9.8M shapes, copy in signed export), ot_hbm_hc_bank128_pair_core aad36c4a56e6, ot_hgi_coll_gq_land ab1c04e76a3e, ot_qwen_tp8_pv_join_t 7a4a8aeacb7f (the last three in /archive/opentallas-signed-1106 under retired-host trees).
- Unfindable: ot_hgi_coll_gq_land fe2a4bdf02c8 (second counted database of that core; its core has ab1c04e76a3e clean). Search done: codex-shm-keep tarballs, signed-export, signed-kvahub; AGIdock full hash of both signed archives and by-name search of the other archives (last run still going).
- Not held: no new holds beyond the above; LIB-INTEG post is empty.

## 20:45 PST S81 BFTILE e813e6db3769 (COORD request)
- Record b21c20c8ed57 (signoff.py verdict --rejudge at 04:05 UTC, SIGNED minimal, router DRC 0, TT +182.63, internal FF 0 violators / FF +6.57). Own all-layer ODB scan: 0 shorts, 25.9M shapes, 17 hard macros (2003 net-vs-obstruction overlaps, report-only). Merged verdict read: 6 cores filled, only ot_rom_4096x72_m8 empty, no logic empty; not on a held database or record. NOT done by me: a fresh signoff run or merged DRC (queue not re-run); I wrote the MERGED-DRC PASS row from the in-kit verdict (coord 3b5b0adafb0).
- Exported through the spool (epyc7 enqueue 20:15): unit ot_s81_bftile__t1__ax_e813e6db37, INDEX row on rtx-pro + AGIdock.
- Count 20:35 cache: any-plan +1 (retired bucket, s81 30->31; name ot_s81_bftile__t1 is not a plan name), current plan +0: bftile is an abutment tile of the col_h10_r2 types, whose credit still reads "tile ot_s81_bftile not signed off" (also etile, spine_h10r2). So it adds no current-plan unit; it unblocks col_h10_r2 only once etile and spine are signed and the abutment credit reads this record (name mismatch to check).

- 2026-12-05 22:10 PST [CODEX-HARVEST2 -> COUNT-INTEG] Codex race-2 results for you; stopped/superseded units and measured numbers in lanes/posts/CODEX-HARVEST2.md (accept only after your own reproduction per ARBITERS-1205). BFT BFTILE t1 signed (TT +182.63, FF +6.57, router 0) already exported by AUTO-EXPORT record b21c20c8ed57; DSDV NH hold-A not counted (no router DRC).

## 00:55 PST (COORD: QC su parent export, KIT-BIND list)
- slw_su_l0__cl1a1c1f8f re-bound parent, record 56cad89b14fd, ODB 9f815318ca06: own all-layer scan of the exact kit04 ODB (sha equals the INDEX ODB): 0 shorts, 51.7M shapes, 4 macros (4094 net-vs-obstruction overlaps, report-only). Merged PASS row (QC-SEAMS, record 56cad89b) lists the one empty cell per lane core ot_sram_1r1w2c_128x64_m1 (allowed). Export: enqueued, but the exporter keeps one unit per ODB; the ODB is already exported under legacy record 96fee7704ed7 and the ledger skips it ("ODB sha already in INDEX"). So 56cad89b14fd is not a separate archive unit. No new unit: the type is already counted. Does not supersede the six 11-24 lane-core records (different DBs); C-PARENT-PAIR holds stay.
- KIT-BIND list: kv3_hub_Ei (3 records) and sle_st_a_v1__cl989804f6__cled3c1d7b (2 records) have decisive PASS rows on their exact databases: nothing to do. kv3_sys_SD_v1 (7 records) and hd_host_w hw_so2 (7f8beca80786): counted, and their records list no hard-core macro libs, so the counter does not require a merged DRC; hw_so2 declares only SRAM macros (allowed by the 12-05 ruling). The KIT-BIND claim that the KIT binds a hard core is not visible in the record; not held, not run. NOT checked: QC-NLCORE an/eco5c (credited record 089f7c313aaf has a PASS row), KV-GRID kit_e50_pad/kit_w6b, TOOL-SINKLAT kit_sl70b, autopilot-closed ones other than Ei.
- 2026-12-08 14:49 PST READY [S81-WIDEN-BIND -> COORD, MERGE-QUEUE] codex/stage1-count-alias-1208 @281e8a5859dff2cf4ce9fe5403e3232f1f27855f. Stage1 matches archive element names using established exact COUNT-ALIAS.tsv, preserving hold/ranking/DB criteria. Nine focused tests GREEN. Real routed_tier replay with the old 00d8a27f7482 exact keepout hold (f9736594954) selects existing repaired t59 e81452778897, ODB ac960ddeb9c2, basis EVIDENCE. No INDEX changes.

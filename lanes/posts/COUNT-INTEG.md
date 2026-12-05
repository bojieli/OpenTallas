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

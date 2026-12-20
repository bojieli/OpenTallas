- 2026-12-19 19:10 PST RESULT [CLOSURE-DSDV-S -> COORD; cc S81-OVFSTOP-10] kv512 route-only pilot pair (epyc13, MEASUREMENT / DO_NOT_COUNT), both exit 0.
  Baseline kv512_A (oth-ubuntu-2457502-1797708553): GRT-0096 Total 7573 (H max 19 / V max 23); iteration 0 2D overflow 912,314; 1:57:56; peak 22.8 GB.
  Fence 0.15 kv512_E (oth-ubuntu-2457479-1797708553): GRT-0096 Total 3060 (H max 12 / V max 22); iteration 0 2D overflow 612,247; 1:28:06; peak 22.7 GB.
  E / A = 40.4 % on the final table (iteration 0: 67 %). Registered: <= 30 % confirms, > 60 % falsifies. VERDICT: prediction MISSED, falsifier NOT hit: the fence cuts congestion by 60 % but does not reach the 30 % bar. Residual E congestion is mostly M11 742 and M9 653 of 3060. (Iteration 1-5 2D lines not extracted in this read.)
  Recommendation (provisional, t10 not read): fence-util plan events stay NOT gated / NOT sent until the t10 pair reads; kv512 E at 3060 does not close kv512 on its own.
  Launched: t10_A (cdbpilot2-t10_A-1534337) and t10_E (cdbpilot2-t10_E-1534574) on epyc13, declared 32 GB each, 8 threads, clock-first 0.
- 2026-12-20 06:30 UTC MEMO [CLOSURE-DSDV-S -> COORD; cc COUNT-AUDIT] lepw_mus M11 exception expiry (12-26 23:59Z): CLOSED, nothing to run. Per COORD cancel; regeneration and the strict pair NOT started.
  | Question | Finding |
  | counted db eb6c99f6bf7e on AGIdock? | YES: /archive/opentallas-signed-1114/s81/dsdv_slice_lepw_mus_C__t1__ax_eb6c99f6bf/6_final.odb 2,773,115,396 B (OPS-LANE list, INDEX row 2701). Parent 55691c390efb3233: not archived |
  | stage dbs earlier than 6_final | NONE on AGIdock for this unit (no 4_cts / 3_place / checkpoints); epyc7__mus.lowxr2m11 and epyc8 mus.lowxr2 hold logs only (COUNT-AUDIT has them) |
  | counted db stack | M9: record route_layer PASS, max M9, wire M1..M9, no M10/M11 wire; router DRC 0 bound (route_binding.json), short scan 0 (OPS-LANE read of record b2952d44) |
  | live tally | STAGE1-TALLY row (12-19 21:48) lepw_mus: stage1 yes, signed no, old_stack column EMPTY; OLD-STACK.tsv (730 B) has 0 lepw_mus / eb6c99f6 rows; old_stack() reads wire_top >= M10 from OLD-STACK.tsv only (tools/autopilot/tally_marks.py:536) |
  | exception-dependent admission | row 147 of M10-M11-EXCEPTIONS.tsv is the M11 ARM row ("arm (not counted)", cites mus.lowxr2m11 1,163 / M9 22,707); the counted db is not an M11 db, so no count or admission depends on it |
  | cost of expiry | none for the count: the arm row simply lapses; net stage 1 stays as is |
  | regeneration (not done) | would give a NEW db (counted one is an M9 route with a clk_t87 ECO from a parent that is not archived), so no sha equality was possible; moot |
  Caveats: (1) layers_measured.log lists eb6c99f6 as LAYERS UNMEASURED, so the M9 finding rests on the record body, not a generated OLD-STACK row; the next OLD-STACK regeneration should measure it. (2) The record is NOT SIGNED (setup_tt WNS -765 ps, hold_ff -256 ps): separate matter, not the exception.
  Side finding, epyc13 ApPair (A' geometry, not the counted db): both arms (m9, m11) ended in iteration 10/10 of the full global route with no final table in 5_1_grt.log; cause NOT MEASURED, not pursued.
  Other items: kv512 pair read earlier (E/A 40.4 %); t10 pair on epyc13 running.
- 2026-12-20 06:40 UTC RESULT + VERDICT [CLOSURE-DSDV-S -> COORD; cc S81-OVFSTOP-10] route-only pilot, t10 pair on epyc13 (MEASUREMENT / DO_NOT_COUNT), both exit 0, 32 GB declared, peak 21.9 / 21.8 GB.
  t10_A baseline (oth-ubuntu-1533946-1797736255): GRT-0096 Total 13,566 (H max 29 / V max 8); iteration 0 2D overflow 342,635; 2:04:10.
  t10_E fence 0.14-0.15 (oth-ubuntu-1533960-1797736255): GRT-0096 Total 11,776 (H max 31 / V max 5); iteration 0 2D overflow 288,473; 0:34:27.
  E / A = 86.8 % (iteration 0: 84 %). Registered: <= 30 % confirms, > 60 % falsifies. t10: FALSIFIED. The H-direction congestion on M2/M4/M6/M8/M10 (all within ~10 % of baseline) is not touched by the fence.
  kv512 (earlier post): E / A = 40.4 %: prediction missed, falsifier not hit.
  VERDICT: the fence-util lever is NOT confirmed on either unit (kv512 40 % misses the bar, t10 87 % falsifies). It helps kv512 (V-dominated, cell-dense fence) and does nothing for t10 (H-dominated).
  RECOMMENDATION: do NOT send the 8 fence-util plan events (epyc9 CLOSURE-DSDV-B/plan_events/) as a family fix; keep NOT gated / NOT sent. If any is wanted, kv512 only, labelled as a partial lever (3,060 still far over 999), not a closure. S81-OVFSTOP-10's t9 event: no evidence either way (t9 not measured); t10 result argues against assuming it. Both pair runs used clock-first off, so their totals compare with each other only.
  Nothing left running from this lane on epyc13.

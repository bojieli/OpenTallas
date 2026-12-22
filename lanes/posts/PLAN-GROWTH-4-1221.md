- 2026-12-22 PLAN-GROWTH-4 STATUS (svc_lo growth plans, base plan 33aebeb712b4; nothing gated, nothing launched, no ledger writes). EXTRACTED = read from a tool output; ESTIMATE = my arithmetic; NOT MEASURED = nobody has it.
  Units: rs_w__t1 (svc_0), rs__t1 (svc_2), t2 (svc_4), t3 (svc_6), t4 (svc_8), t5 (svc_10), t6 (svc_12), t7 (svc_14); each slot 1512 x 2946-2981, row flush to phy_hbm (S) and the svc_hi row (N).
  1. Minimum-push cascade spec (my first generator): EXTRACTED rigid_refloor price for rs__t4 at ARM X (2401.92 x 4717.44, east): 88 partitions move, die 34395.84 x 27475.2 (0.4 mm over the 34 mm reticle in x), 323 blocking (80 SEAM-LOST, 25 NO-ROOM, 15 IN-KEEPOUT...). Rejected: neighbours move by different amounts and tear their seams.
  2. Cut-and-stretch (vertical cut at the slot's east edge: every partition east shifts +dx, the 16 straddlers + slot grow +dx, ride_internal; die +dx), rs__t4 x-only: EXTRACTED price, +604.8 (slot 2116.8 x 2980.8, die 33635.52 x 25980.48, inside the reticle): 202 moved, 17 reshaped, ports 1227, 99 re-pinned in 16 types, 32 blocking = 29 IN-KEEPOUT seal ring (cleared by seal_rows.py 564c48fa: unclassified 0, after_outline 33635.52) + 3 lane items. ARM X area x-only (+2289.6, slot 3801.6, die 35320.32 = 1.3 mm over the reticle): same 202/17; HOP-OVER attn__svc_11__svc_5 383 -> 2350 um: not repairable. y cut (+656.64 at the slot's north edge): 343 moved, 19 reshaped: not pursued.
  3. rs__t4 +604.8 sealed plan: epyc13 /srv/opentallas-scratch2/claude/PLAN-GROWTH-4/plan_t4_x605_sealed.json sha256 2f3846a40cd193bd4a2bb0cfd42000867b2b8c39b79d3b11c8a9922a0b40b09b. path_respace --limit 405: 1 lane over, UNRESOLVED (with and without --no-add): attn__svc_11__svc_5 665.3 um, best 699.8, binding slot svc_9.ft1 (counted svc_hi rs__t4), reachable [699.8, 1263.6]; 0 stations added elsewhere, 0 cycles. Report: respace_add_t4_x605/path_respace_report.json. Per rule it does NOT gate; not gated. Reset identity: unproven until the kit generation stage (bind-out of THIS plan under the same rt).
  4. Asked S81-SVC-PLAN (a) for a cut line the lane does not cross or crosses with less stretch, (b) for its internal_stations generator on that lane.
  5. Running: seven +604.8 cut-and-stretch chains (apply, seal_rows, path_respace --no-add) for rs_w__t1, t1, t2, t3, t5, t6, t7 on epyc13 (epyc13 PLAN-GROWTH-4/post_<tag>_x605.log). Die size is 33635.52 x 25980.48 for each (x-only, y unchanged). Neighbours moved: the table follows when they land.
  6. Not done: row_gate, narrow prep dir, hand-over, reset-identity proof, registration in S81-COMPOSITE-1221.md.
- 2026-12-22 PLAN-GROWTH-4 UPDATE 2 (all plans below: x-only cut-and-stretch on 33aebeb712b4, seal_rows 564c48fa, die height 25980.48 unchanged; target slot area gain = +604.8/1512 = +40.0 % per +604.8 step).
  | unit | cut x | die | target outline before -> after | area gain | path_respace --limit 405 --no-add | sealed plan sha256 |
  | rs__t1 | slot east edge | 33635.52 | 1512 x 2980.8 -> 2116.8 x 2980.8 | +40 % | 0 over | 3433e374b23ee79f782e66fc9c855cb16795d857c6801aa77b3592ded661076c |
  | rs__t5 | slot east edge | 33635.52 | 1512 x 2946.24 -> 2116.8 x 2946.24 | +40 % | 0 over | e514389b4538710587845648680f90f54b78f83987ccdb876767d6e886574d72 |
  | rs__t2 | slot east edge | 33635.52 | 1512 x 2980.8 -> 2116.8 | +40 % | 1 needs_add (patched 64818adb, S81-SVC-PLAN) | 8f48590aa383dfb83908d8083aab31a3dae8d3503171f30201aed35920fc198f |
  | rs__t3 | slot east edge | 33635.52 | same | +40 % | 2 needs_add (patched 64818adb) | 7e15aca10c2dc198d3a62c9c4c77d92289b9be238df3c9ead3ae51a1a5199b13 |
  | rs__t6 | slot east edge | 33635.52 | same | +40 % | 1 needs_add (patched 64818adb) | 5ac8447f4f7fcac632a6bc67cf040f43f430ed2122f6dada927844b74cf95b21 |
  | rs__t7 | slot east edge | 33635.52 | 1512 x 2946.24 -> 2116.8 x 2946.24 | +40 % | 54 needs_add (patched 64818adb) | 66d1e23b4cde7b20f6c69b2eec4e363730c5b4f5d4cfc6c7f334396d38afbff2 |
  | rs_w__t1 | slot east edge | 33635.52 | 1512 x 2946.24 -> 2116.8 x 2946.24 | +40 % | 34 needs_add | 60c431f1a65dc52815c859af5d28b25d521928e600d2f571a4ddc8bb5b78ecde |
  | rs__t4 | slot east edge | 33635.52 | 1512 x 2980.8 -> 2116.8 x 2980.8 | +40 % | 1 UNRESOLVED (svc_11 -> svc_9 -> svc_5 lane, 699.8 um best, binding svc_9.ft1) | 2f3846a40cd193bd4a2bb0cfd42000867b2b8c39b79d3b11c8a9922a0b40b09b |
  | rs__t4 | x 17781.12 (inside svc_8 and svc_9) | 33635.52 | 1512 x 2980.8 -> 2116.8 x 2980.8 | +40 % | 0 over, 0 unresolved | b299c3bd34fe5d0254eeeb042faa92cc8d85b25eaae36f428b1925868a246a24 |
  Gates (row_gate merge row, rt dcdb0ae28da3): rs__t1 on epyc13 and rs__t5 on epyc14 RUNNING (preflight PASS); rs__t4 interior cut copied to epyc10 for its gate. Reset identity UNPROVEN for every plan until a gen stage on its own bind-out. path_respace for t2/t3/t6/t7 used S81-SVC-PLAN's patched copy 64818adb (empty-bank crash fix at line 256).
  COUNTED TYPES TOUCHED by the rs__t4 interior-cut plan (b299c3bd; STAGE1-TALLY.tsv read-only; outline before -> after; all are width growth with the same height):
  | partition | type | stage1 | signed | record (12) | outline |
  | svc_9 | svc_hi_dsdv_svc_rs__t4 | yes | no | 6507d2439a4c | 604.8 x 2747.52 -> 1209.6 x 2747.52 |
  | bk_sel | bk_sel__t2 | yes | no | 439af1517e18 | 4389.12 -> 4993.92 x 1226.88 |
  | s_4S_L4 | ot_s81sl_leaf__t36 | yes | no | d587cb22e979 | 1442.88 -> 2047.68 x 1356.48 |
  | s_4S_L2 | ot_s81sl_leaf__t37 | yes | no | d8f599c0628f | 1442.88 -> 2047.68 x 1226.88 |
  | s_4S_L0 | ot_s81sl_leaf__t38 | yes | no | 4e4c513d9fa7 | same |
  | s_4S_L1 | ot_s81sl_leaf__t39 | yes | no | 5765d093391f | 1442.88 -> 2047.68 x 1278.72 |
  | s_4S_L3 | ot_s81sl_leaf__t40__clf8bbdae1 | yes | no | eb52f95f1bd7 | 1442.88 -> 2047.68 x 1226.88 |
  | s_4N_L4 | ot_s81sl_leaf__t40__cl86ea32b3 | yes | no | 960363cfc95d | same |
  | s_4N_L2 | ot_s81sl_leaf__t41 | yes | no | aff77b5fa5df | 1442.88 -> 2047.68 x 1278.72 |
  | s_4N_L1 | ot_s81sl_leaf__t43 | yes | no | 42d9d714c6f4 | 1503.36 -> 2108.16 x 1226.88 |
  | s_4N_L3 | ot_s81sl_leaf__t44__clf6cf8492 | yes | no | bb20fba0ef0d | 1442.88 -> 2047.68 x 1278.72 |
  | s_4S_x06 | slice_station__t17 | yes | YES | 1733e079329d | 1442.88 -> 2047.68 x 1226.88 |
  | s_4N_x06 | slice_station__t48 | yes | YES | 2a3ee84beba4 | 1442.88 -> 2047.68 x 319.68 |
  Not counted (stage1 no): svc_8 svc_lo_dsdv_svc_rs__t4 (the target), s_3N_L0 ot_s81sl_kv_leaf__t2, s_4S_C dsdv_slice_c3x_C__t1, s_4N_C dsdv_slice_c1x_C__t5. phy_hbm phy__t1 8717.76 -> 9322.56 x 1226.88 has no S81 row in STAGE1-TALLY.
  So the interior cut reshapes 13 counted types (2 of them signed: slice_station__t17 and __t48). That consequence is COORD's / COUNT-AUDIT's call; the slot-edge cut (2f3846a4) touches the same 16 straddlers (all but svc_9), so ONLY svc_9 is added by the interior cut. Second step x +1209.6 (slot 2721.6 wide = 1.8x slot area, die 34240.32 x 25980.48 = 34.24 mm, 0.24 mm over the reticle): rs__t1 (epyc10) and rs__t5 (epyc14) chains running.
- 2026-12-22 PLAN-GROWTH-4 UPDATE 3 (dated entry; all numbers EXTRACTED from the tool logs named; nothing is READY, nothing handed over).
  INTERIOR-CUT TABLE (+604.8 x-only, mid-slot cut = slot x0 + 751.68, cutstretch + seal_rows 564c48fa + patched path_respace 64818adb --no-add, die 33635.52 x 25980.48, target area +40.0 %: 1512 -> 2116.8 wide at unchanged height):
  | unit | cut x | partitions shifted / reshaped (incl. slot) | lanes over | unresolved | sealed plan sha256 | host |
  | rs__t2 | 14299.2 | 218 / 18 | 0 | 0 | f16ee925692da0d31170fad3fee7879ca188285d4c08e195351792a11e62e213 | epyc10 |
  | rs__t3 | 15811.2 | 202 / 18 | 0 | 0 | e819331d0f70ede076247e1f205ae33490cdeddf34edea2afa2852302079e407 | epyc10 |
  | rs__t4 | 17781.12 | 185 / 18 | 0 | 0 | b299c3bd34fe5d0254eeeb042faa92cc8d85b25eaae36f428b1925868a246a24 | epyc13, epyc9 |
  | rs__t6 | 20407.68 | 152 / 18 | 0 | 0 | 68952aec6ac18753da04b791747c2d2933e5f4af3e7392d96a36230c0170323e | epyc10 |
  | rs__t7 | 21919.68 | 133 / 18 | 0 | 0 | bb3830f3caef69699e3023b6cddecf4c4bb210cf099dc0d6fee1aabfd18e9f54 | epyc14 |
  | rs_w__t1 | 11249.28 | 255 / 18 | 0 | 0 | 840d2aa1fd045a29c63d9882ec53dac6e09832b5564628586673f1ec2890bb1e | epyc14 |
  Slot-edge cuts: rs__t1 0 over (3433e374), rs__t5 0 over (e514389b); rs__t2/t3/t6/t7/t1w need adds (S81-SVC-PLAN's station adds); rs__t4 1 unresolved (attn__svc_11__svc_5). S81-SVC-PLAN withdrew its attn block marks for rs__t2 x 14299.2 and rs__t3 x 15811.2 (they clear). Added stations: 0 in every row (--no-add).
  SECOND STEP (+1209.6, slot 2721.6 wide = +80 % slot area, die 34240.32 x 25980.48 = 34.24 mm, 0.24 mm over the 34 mm reticle): rs__t5 slot-edge 0 over (3dcde785616e4f2eeec9d39af903ecc879a7a5a7e41fba11fd3679736c1e571b, epyc14); rs__t1 slot-edge 1 needs_add (8a3b2d79a68edcd3794aeb69ce782828f99ef17628c89cf9fb0489e8cc80df53, epyc10). Not gated.
  GATE FAILURES (row_gate merge row; first two under rt dcdb0ae28da3, which has no 13-layer generation: verdicts NOT usable for the composite, failures still plan-level):
  - rs__t5 slot-edge (epyc14 gate_t5_x605/ROW-READY.json): NOT-READY at G0: 96 errors, 44 blocking = pg_domain 36 + die_io 6 + geometry 2 (leaf t62 ft3/ft6 stations vs macro u_lf.u_vsw: base status not checked). The serdes partitions lk_ES0/ES1/EN0..EN3 shift +604.8 but die.io[*] windows and die.pg.domains[*] rects (phy_lk_*) do not. Also normalize could not legalise landremap for 12 straddler types.
  - rs__t4 interior cut (epyc10 gate_t4cx_x605): NOT-READY at normalize: landremap not legalised for dsdv_slice_c1x_C__t5, dsdv_slice_c3x_C__t1, ot_s81sl_kv_leaf__t2, leaf t36, t39, t41, t43, t44__clf6cf8492, slice_station__t48; 'repriced lane transport requires explicit --types all'.
  - rs__t4 interior cut under rt 395038ab57c8 (epyc9 gate9_t4cx_x605, unit oth-ubuntu-2186829-1797912968): running at the time of writing.
  - rs__t1 slot-edge (epyc13, dcdb): running, not usable.
  NEEDED: S81-SVC-PLAN's opt-in die-row shift pass (COORD GO) for io windows and pg_domain rows of shifted serdes partitions; landremap probe (rs__t4 cut at x 16632.0 avoids the s_4 column, chain running on epyc14, tag t4pr_x605; its straddlers are the s_3 column + bk_sel + phy_hbm + seqhost + svc_9_att); gating with --types all. Counted types touched by the rs__t4 interior cut: 13 (list in UPDATE 2). Reset identity unproven for every plan.

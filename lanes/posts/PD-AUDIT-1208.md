# PD-AUDIT 2026-12-08: physical design audit of every block family and the four die floorplans

Owner order (verbatim, 12-08 01:55): "the narrow channels and placement problems and register movements and KV die area increase should be done immediately, because these are bad physical designs that would be spotted by any expert, regardless of whether or not it can close routing".
Method: read-only dump of one database per family (macros, connected pins by coordinate on each macro side, cell and flop density without filler/decap, script-fixed cells, IO pins, GRT congestion report where present), plotted and looked at; die plans plotted from the plan JSON. Owners received their items by message. I edit no kit and no job.
Images + number files: every host ~/tmp/pd-audit/out/<TAG>/<TAG>.png and .summary.txt (FIND lines = rule hits); die renders hub ~/coord/lanes/evidence/PD-AUDIT/{S81,KV,QC,HEAD}_die.png, .summary.txt, .types.tsv (outline per type). Local copy: coordinator scratchpad PD-AUDIT/out and PD-AUDIT/die.
Tools (all hosts ~/tmp/pd-audit/bin): dump.py, plot.py (rules R1-R9), dieplot.py, grid.py.

## 1. Die floorplans (all four)
Measured on the plans (S81 plan_s81_formG2g_trim_1207.json; KV DIE-S81-KV/bayplans/kv.json; QC plan_qc_viewtaps2.json; HEAD headbays/source_plan.json):
| die | outline um | blocks / types | covered | 20 um columns / rows >= 90% free end to end |
| S81 | 32,996 x 25,980 | 406 / 403 | 94.2% | 16 / 11 |
| KV | 11,837 x 27,043 | 175 / 93 | 99.1% | 5 / 0 |
| QC | 31,216 x 25,644 | 377 / 130 | 97.6% | 0 / 1 |
| HEAD | 17,712 x 17,738 | 359 / 27 | 89.3% | none through the 22 x 12 tile array |
CORRECTION (coordinator): the dies are abutted by decision, so "no free channel" is not a defect in itself. My first channel verdicts (S81 trunks + grid, KV seams, HEAD 6+3 cuts, QC 8+2 cuts) are withdrawn as requirements and kept only as candidate lines. Revised verdict, sent to DIE-S81-KV, KV-AREA, DIE-ASSEMBLY, DIE-QC:

PD-AUDIT REVISED die verdict (replaces my channel verdicts of this morning): through-channels are NOT required on any die on today's evidence; the defect is that in-block sites for die cells are leftover space found after routing, not a reservation.
I withdraw "no free channel" as a defect: the dies are abutted by decision and I had no measured need. My channel positions stand only as candidate locations if a measurement below fails.
What is measured (die lanes' posts, 12-07/12-08):
- Die routing demand: 14-layer die GLOBAL route overflow 0 on all four dies. No die has a detail route, so via columns through blocks are untested.
- Sites exist in every block measured so far: legal-bay fraction 0.32-0.78 (QC, 119 maps); die clock cell to nearest legal bay max 42 um (kv3_sys_c), 139 um (kv3_hg_v1p2), 58 um (S81 leaf t16), 35 um (col_h9_r2); QC native59 all within 52 um.
- The trees built so far ignored them: 154/155 die inverters collide with block metal on native59, 116/282 on kv3_sys_c; probe tiles on the old tree 288 violations / 165 shorts (QC, 6 tiles), 55 shorts in 13 tiles (HEAD, 96% die clock). Cause: die kits never passed the bay maps, not lack of room.
- Exceptions already measured: HEAD t14_12, 2 cells with no free site within 40 um; hd_lep0N reserves 550 of 623 die clock sites (73 to move).
Judgement on the reservations:
1. PRESENT as a contract only for data relays (plan relay_sites / ft_slots / internal_stations) and for hd_lep0N's clock sites. For die clock and reset repeaters nothing is reserved in any block kit: the bays are whatever the block router left free. A rebuilt block (every widened / re-floored type today) can close them without any check failing.
2. ADEQUATE in amount where measured (figures above), not yet shown for: all S81 column and svc/dsdv types, KV pv/pc/hgi/hub, HEAD tiles other than the 13 probed, and any block built with signals on M8-M9 or M10-M11 (the QC maps are valid only because 0 of 119 views have metal above M8).
3. Over-demand: ~174k die clock cells on QC against ~24.5k for a bay-bank tree (DIE-QC study); S81 234,508; KV 57,758. Fewer, banked cells is the first fix, before any area.
What I ask for instead of channels:
a. Make bays a block deliverable: each block kit takes its bay rectangles from the die plan as placement blockage + routing keep-out through its top signal layer, and the stage-1 record fails if a declared bay has block metal. Apply first to the types being rebuilt now.
b. Place the die tree only on mapped bays (QC kit3 does; S81/KV/HEAD the same) and report per die: cells with no legal bay within 20 / 60 / 150 um, and die_real_block_check result.
c. A channel is added only where (b) leaves cells without a site, or a probe-tile detail route on the bay-aware tree still shorts, or a detail-routed die seam overflows; then at the nearest candidate line I listed.
Not measured by me: any of the above numbers (all from the die lanes); S81 wing bay maps do not exist yet.

Candidate lines if a measurement fails (block boundaries read from the plans, to be checked for cut blocks by the die lane): S81 x 9020 / 24088, y ~13478 (DIE-S81-KV checked: 0 blocks cut with <= 60 um jog), wing x 4545 + mirror; KV centre pv|pve seam, y 12,165 / 13,841; HEAD x 8165 / 9547, y 8778; QC y 10178 / 15466, x 16390.

## 2. Channel rule (agreed with PD-LINT)
ONE RULE: target gap = max(15, 1.25 x need) um, need = pins inside the facing span / usable tracks per um (52 for a vertical channel between E/W faces, 33 for a horizontal channel between N/S faces). Source of record: hub evidence/PD-LINT/leaf_channel_targets.json and pd_lint.py. PD-AUDIT's flat 60 / 100 / 150 um figures are WITHDRAWN. Extra condition kept (measured: t73 and KV hg hot spots sit in 54-60 um channels full of flops): cell density inside the gap <= 50%.
Pins are counted by coordinate inside the span (PD-AUDIT dump). "have" = measured gap in the named database.
| unit (database) | channel | pins in span | have um | target um | verdict |
| leaf t7 m9fp floorplan | vs / ve_m (H) | 2,143 | 51.84 | 81.2 | open +29.4 |
| leaf t7 m9fp | vn_a / vs (V) | 857 | 54.00 | 20.6 | ok |
| leaf t7 m9fp | ve_m / ve_s (V) | 703 | 56.16 | 16.9 | ok |
| leaf t7 m9fp | vs / vsw (V) | 285 | 51.84 | 15 | ok |
| leaf t73 m12 | ve_s / vs (H) | 1,120 | 17.28 | 42.4 | open +25.1 |
| leaf t73 m12 | vs / vn_a (V) | 813 | 17.28 | 19.5 | open +2.3 |
| leaf t73 m12 | rxsb / rxsf (V) | 194 | 6.48 | 15 | open +8.5 |
| leaf t7 m12b | vs / vsw (V) | 285 | 8.64 | 15 | open +6.4 |
| leaf t7 m12b | ve_m / ve_s (V) | 713 | 21.60 | 17.1 | ok |
| leaf t7 m12b | vs / ve_m (H) | 2,087 | 47.52 | 79.1 | open +31.5 |
| svc_hi rs t6_rs spread | sx_hrow / sx_hrow (V) | 2,172 | 8.64 and 25.92 | 52.2 | open +43.6 / +26.3 |
| svc_hi rs t6_rs spread | su_smr / sx_hrow (V) | 1,151 | 8.64 | 27.7 | open +19.0 |
| svc_hi rs t6_rs spread | smd_fold2 / smr, sml_fold2 / smc (V) | 651, 647 | 8.64 | 15.6 | open +7.0 |
| svc_hi rs t6_rs spread | sx_hrow / SRAM 160x256 (V) | 656 | 10.69 | 15.8 | open +5.1 |
| serdes t14 spread | pma_rxm / pma_txm (H) | 1,091 | 11.88 | 41.3 | open +29.4 |
| serdes t14 spread | SRAM / kp4_dchn (V) | 1,031; 827 | 34.56; 37.37 | 24.8; 19.9 | ok (my SRAM move is withdrawn) |
| KV pv v12e vfix | pv_pair / cland_w523 (H) | 904 | 8.84 | 34.2 | open +25.4 |
| KV pv v12e vfix | pv_pair / cland_w1057 (H) | 1,102 | 38.89 | 41.7 | open +2.8 |
| KV pv v12e vfix | pv_pair / SRAM (V) | 410 | 48.50 | 15 | ok |
| KV hg v1p2 | head_eighth / head_eighth (H) | 1,752 | 51.84 | 66.4 | open +14.6 |
| KV hg v1p2 | cland_w1057 / head_eighth (V) | 524 | 8.20 | 15 | open +6.8 |
| KV hgi v2 (routed) | cland_w1057 / head_eighth (H) | 1,794; 1,269 | 38.00; 34.57 | 68.0; 48.1 | below target, routed anyway |
| col_h9_r2 | bf16_half / bf_col3_c (V) | 630 | 0.00 | 15.1 | open, or declare the abutment pair |
| dsdv_slice_iq_C | xrt3 / SRAM (V) | 994 | 43.09 | 23.9 | ok |
| dsdv_slice_iq_C | egg / egn (H) | 69 | 8.64 | 15 | open +6.4 |
Withdrawn with the flat rule: "vs/ve_m >= 100 um", "KV hg >= 150 um between facing head faces" (replaced by the 66.4 um target plus the <= 50% density condition), "serdes SRAMs 120 um from dchn".
Note (PD-LINT): the demand target is itself an upper bound; routed units sit up to 3x over it (8 leaves with 8.6-17 um channels routed with 0 violations at M2-M9; KV hgi v2 above).

## 3. Block families (119 representatives rendered; 118 reviewed; every image looked at)
Per-die reviews with every item, coordinates, fixes and a per-tag table (outline, macro %, utilisation, % empty, smallest defensible outline as an ESTIMATE): hub ~/coord/lanes/evidence/PD-AUDIT/review_{QC,HEAD,KV,S81}.md (53 + 19 + 38 + S81 items). In each file the section on pin-demand channels supersedes any 60 um figure written earlier in it; outline estimates for some tags still assume 60 um channels and are too large by 20-45 um per channel.
Common finding: where a block fails, the channel is usually wide enough by pin demand and fails on OCCUPANCY (flops or script-fixed banks standing on the pin faces), with 60-96% of free bins empty next to it. Layer-only rebuilds do not change this.

### S81 (owners told: S81-SVC, S81-DSDV, S81-COLUMNS, S81-BLOCKS -> LEAF-ERR / WIDEN-BIND, S81-SERDES)
- svc (worst family): hard cores tiled at 8.64 um with pin faces into the slot. svc_hi rs t4: 2,172 pins in span (target 52), 1,623 (61), 1,257 (30); overflow V 17,078. t2_att part: merge_h4 | attn_tr_x 8.64 um / 1,793 pins (43), overflow H 17,380 in the slots. svc_lo rs t4: 44 of 68 channel classes below target. t6_rs "spread" floorplan: macros unchanged. Fix: re-pitch slots to target; the widened t2_att at 100 um between cores is about twice what demand needs.
- dsdv_slice C: five finish macros in one row at 8.64 um = 940 um wall with 576-614 pins per south face; kv512_C 960 bins over 0.85; SRAM / ROM stacks as second walls with corridors at density ~1. Fix: one 60 um break in the wall, 15 um gaps, corridor density <= 0.5; no growth needed.
- leaves: t7 M9 floorplan opens every channel to 51.8-58.3 um; vs / ve_m 2,143 pins needs 81.2 (S81 reports it fixed; not re-rendered). Layer-only builds keep 6.48 / 8.64 / 17.28 um gaps. t73: 54 um channel (target 16) holding ~3,700 flops = 90% of V 14,214 overflow. SRAM 512x128 still ringed by fixed rows (WIDEN-BIND has written the plan change).
- columns: bf16_half | bf_col3_c 0.00 um / 630 pins in all 7 renders, now a declared abutment pair (PD-LINT, 80 types routed with 0 violations); rom_elem south-face flop strips at density ~1 in all 7; centre strip gaps 5.16-8.86 um against 15; r0_pN rom_elem pairs form two full-width walls.
- serdes: pma_rxm | pma_txm 11.88 um / 1,091 pins (41.3), txm north face 0.0 um from the core edge; SRAM-to-dchn gaps meet target (VISUAL-R1 S1 withdrawn).
- slice_station, eng, iqf, seqhost, phy: no defect beyond oversized outline and some packed banks.
### KV (owners told: KV, KV-AREA)
- hg: overflow H 24,440 V 22,768 in the 60.5 um channel between facing head pin faces (width target 23-25 met; ~3,250 flops on the faces; reset build has ~252k more cells than the routed one). Landing macros 8.2-8.6 um from head faces (283-524 pins, target 15); head | head horizontal 51.84 / 1,752 (66.4).
- pv: join_t 25.92 um under pair faces with 1,790 pins (67.8); landing macro 8.84 / 904 (34.2); middle band ~32 um short; top band y 1290-1516 empty.
- pc: clean (34.56 um / 597 pins meets 15). io_ft, phy clean. hgi / hub_Eo below target, routed anyway. hub_Ei: 373 bins of fixed banks at 0.85-1.0 on the edges, 84% empty.
### QC (owner told: QC; assigned to QC-PLACE and QC-STAGE)
- sle_ctl: hot spot at the SE corner of tap_bounded (S face 8.7 pins per um, loads off to the side). CORRECTION from the QC owner: the overflow H 1,198 V 1,352 in my render is from an earlier congestion report; the a100 build's final GRT log reads 0 and it is in detail route (~170k violations in iteration 0).
- slw_su_c / sle_su_c: bottom macro row is 1,141 um of macro in a 1,218 um core; overflow (H 2,803 V 10,299; H 1,123 V 5,582) in the 38-39 um end strips that also carry the IO pins. Fix: shift macro pairs 25 um inward, cap strip density.
- Routed, below target: coll_s 11.45 um / 1,654 pins (39.8), coll_n, cbn landing macros abutted at 0.00 um with 524 / 243 pins, st_a, st_b, tt_ctlm, glue. Register strings / beads in 9 families, saturated fixed banks in 7.
### HEAD (owner told: HEAD-BLOCK)
- hd_lep0N: only the old layout exists as a database (HEAD-LEP0N14): SRAM pin faces 2.42-3.46 um apart with 397 pins in span (target 15), 4,499 fixed cells in the 20 um band on the lep_pair face, 337 um band unchanged. The reported fixes and the +259.2 um growth are not in any database; re-render requested when one exists.
- hd_tile (264 instances): elemA | elemB channel 34.56 um but 78% full (3,112 flops + 3,392 fixed); elemA west pin faces 4.3 um from the core edge.
- hd_mesh twelve 7.92 um SRAM channels with 212 pins (15); hd_ctl, hd_turn_b, hd_host_e packed banks beside empty area.

## 4. VISUAL-R1-1207 items: status
Fixed in a database: leaf channels (t7 M9 floorplan only). Still present: leaf SRAM ring, leaf rxsb|rxsf and vs|vsw in non-floorplan builds, serdes pma gap, column flop strips and centre strip, PV landing gap, hg landing gaps, hd_lep0N H1 / H3. Withdrawn by pins-in-span or demand: serdes S1, PC channel, most PV landing gaps, hub_Wo, column C1 (declared abutment). Not verifiable: hub_Ei.

## 5. Limits
- NOT inspected, no placed database on any host: S81 svc pvso_entry, svc_lo rs_w, bk_sel, gunit, dsdv lepe_mu_C; KV hub_C, hub_Wi, pve. NOT rendered: dsdv_slice_c1x_C.
- About 120 hard-core / landing-macro families have no database on the hosts (signed store only) and were seen only as macros inside their parents.
- 12 routed renders were dumped before the filler fix (QC cb x4, coll_ft, coll_ftc; HEAD ctl, ctl_e, ctl_n, host_e, lep0N routed; KV ectlk): density ignored for them.
- Overflow figures come from the congestion report beside each database and can be older than the database (sle_ctl case).
- Die-level numbers are the die lanes' own; I measured only plan coverage.
- Die-lane request for a per-type fill table: the per-tag tables in the four review files.
- 2026-12-08 11:40 PST HUB-PDAUDIT2-QUESTION [KV-AREA-HUB -> PD-AUDIT2] your 3 reserved sites inside landing macros of kv3_hub_Ei (238.5,837.5; 270.9,209.0; 270.9,313.7; db tag kv3_hub_Ei.b7139d.pl) do NOT reproduce on kit plan gP1c (175 die_clock_tree sites there, 0 on a macro). Which plan (name / sha) was that hub_Ei database built from? The five kv3_hub_Wi channels and the SRAM site do reproduce on gj8e.

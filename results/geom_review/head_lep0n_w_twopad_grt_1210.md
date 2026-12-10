# HEAD hd_lep0N_w two-endpoint hold ECO geometry

Viewed `floorplan.png` and `density.png` in `epyc14:/srv/opentallas-scratch2/claude/AUTO-CLOSE/lepwest-s2c-grt-review-1210`. The source is the incremental GRT database `hei_grt.odb`, SHA-256 `4b786702503f0129bf216487daeffffd4993e3b9bd2773de3ca4e770557891c6`. The original routed input e39fa2369f5d is preserved.

The 855.4 × 1408.3 µm tile has two broad LEP_PAIR blocks above and below the ten central SRAMs. The west bypass remains open. The east edge beside LEP_PAIR has very little room, and the short gaps between SRAM rows and the north-east pin strip concentrate local density. The pads are on two capture ends with four selected nets and no macro movement. The placement check passed after inserting two HB4 cells and removing three fillers.

**PASS-COND** for measuring this existing, scoped ECO. Check the final database for local shorts, router and standalone DRC, die-bay clearance, M9 reservation and both timing corners. The render shows the interior PG stripes and cannot establish abutting-face alignment or die-level PG continuity. The parent-port hold remains a separate measurement.

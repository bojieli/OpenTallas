# W4 banked leaf pilot placement, December 6

**BAD for a new route release.** Reviewed the native E9 exact `qc_w4_banked_read_column` placement image from the 381,364,165-byte `3_place.odb`, SHA-1 prefix `e5d0482f24df613c2512`. The inherited pilot had already reached route under its original controller.

The 1,296 × 1,296 µm macro-free area is 2.06% filled with 91.41% empty grid area. The cells cluster roughly within x=0–520 and y=450–830 µm, with 91% of signal pads on the west. The 1,183.5 µm worst pin-to-register leg is `fault_i`; the worst measured output legs approach 902 µm. The placement scan has 67 legs over 405 µm and a 450 µm maximum registered leg. The 860 µm ideal-clock reach precedes CTS.

The private 544.32 × 501.12 µm placement probe gives A inputs the west edge, north data the top edge, and south data the bottom edge. It uses the same RTL and timing input. ORFS regenerated synthesis when it found an absent intermediate dependency, and the regenerated mapped bytes differ from the inherited pilot. Read its exact placement before considering further physical work.

Rendered witness is E9 `/srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-placed-native-1206/auto_geom.png`, SHA-256 `00d4533cd2a79a550c9550a03c6dcfdb5a9c1cfd6045fdbdbe14d2905586a819`.

# East HC0 r002t attempt 2, December 6 GRT

**ISSUES-ACCEPT for the existing Stage 1 continuation.** Opened the native routing congestion and density images for epyc13's 547,458,122-byte `5_1_grt.odb`, SHA-1 `ba305e0eb5c66e1813a0f8b38c68ee5b005d5f43`. The 622.08 × 717.12 µm macro-free block has a lower-central density plume, an edge band at the south and a smaller eastern pocket. The worst measured local density is 0.956 and the fanout spread is 455.4 µm.

The native GRT overlay peaks at 86.5%, with zero gcells above 90% or at 100%. The highest measured routing-demand cell is near x205.5/y282.4 µm, and the western interior and southwest edge remain visible watch points for the existing detailed-route result. The logged after-TT hold repair gives FF +37.39 ps, with TT setup +1.95 ps in the propagated GRT frame. These are native stage measurements. The detailed route has its own timing and DRC gates.

Image witness `run/layout_review/grt/{density,congestion}.png` in the exact epyc13 kit.

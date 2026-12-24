# clf4365a62: the 16 "one-sided" spacing markers (QC-KRUN-2 fork, 2026-12-24)

## Result
The second shape is NOT inside the core GDS and NOT missing from any LEF abstract.
It is a PARENT-ROUTED wire (parent_only layer clip) on the track next to the pin, in the parent's own
6_final.odb: a 24 nm-wide wire whose END lies 1 nm inside the core's pin end.
- Pin side (core, macros_only clip): pin wire ends exactly at the core edge (M4 x=600492 parent frame; M5 y=66588 for w537).
- Parent wire (parent_only clip): starts at x=600491 (M4) / y=66587 or 17182 (M5), i.e. overlaps the pin end by 1 nm,
  centre-to-centre on the adjacent track, edge gap 24 nm (< 25 nm).
- M4.S.5 / M5.S.5 (deck: space<25 nm, parallel run 0..44 nm) fires on that 1 nm run.
- All 16 pins (w1574 9, w632 4, w537 3): overlap 1 nm, gap 24 nm, every one of them. Core GDS around each marker has
  only the pin-track wires (core frame), nothing at the marker; core GDS == core odb == LEF pin. No abstract error.
- The parent odb scan of my first exact pass missed them because the wire is a normal parent route piece (end at 1 nm overlap).

Files: clf4365a62_onesided.tsv (16 pins x 2 markers, second shape bbox in parent frame, nm).

## Contrast inside the same parent (rule for the repair)
East-edge M4 pins (cores w632, w1574) vs parent wires starting within 120 nm of the core edge, adjacent track (gap 24 nm):
- overlap -49 nm (parent wire starts 49 nm AFTER the pin end): 272 cases, no marker
- overlap -37: 10, -13: 4 -> no marker
- overlap +1: 19, +11: 19 -> these are the violators (includes the 16 one-sided pins + pins with the other second shape categories)
Same-track continuation wires (gap -24 = same row): 1711 cases, not violators (same net).
RULE: a parent wire on the track adjacent to a core pin must not overlap the pin's run: x0 (M4) or y0 (M5) must be
>= pin end (core edge) + 0 and in practice kept >= 13 nm clear (tip). The router's end of line 1 nm / 11 nm inside the edge is the defect.
Repair: pull the parent wire back to start at the core edge or beyond (>= +13 nm), or shift its start past the pin end;
same-net gaps: fill; different-net: keep-out. Did NOT read counted PASS parents (rows 737/784/806): their run dirs were not available;
contrast above is inside the failing parent only. NOT MEASURED: PASS parents' same place.

Three example pins side by side (parent frame nm):
- w632 d[623]: pin [600408,565212,600492,565236]; parent wire [600491,565260,600692,565284] (x0 -1 vs pin end)
- w1574 d[1546]: pin [600408,256524,600492,256548]; parent wire [600491,256572,600692,256596]
- w537 q[470] (M5): pin [534156,66388,534180,66588]; parent wire [534108,66587,534132,66788] (y0 -1 vs pin end)

Check not run: whether the same applies in the 4 other cores of this parent. Scratch: intel3 QC-KRUN-2/fx_os (to be ot-deleted by the parent).

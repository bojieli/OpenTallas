# QC node rebuild and nk-core closure

The exact-recipe a0k10t rebuild completed on epyc8 in predecessor unit
`oth-ubuntu-2423802-1796523302`. Its routed ODB is
`98d4d8d2c8f129e2b8a3467dc3e8555ca7acd1b25c939276d14bc70f063d4213`.
The signed export is on epyc8 at
`/srv/opentallas-scratch2/claude/CODEX3-QCNODE/export/98d4d8d2c8f1`.
The routed abstract matches the historical bound LEF byte for byte, including
signal pins, supplies, outline and OBS.

At 833 ps with a propagated physical clock and routed SPEF, EXTRACTED TT
setup was +12.90 ps and standardized FF hold was +8.25 ps with zero violating
endpoints. The actual routed mean insertion over 2,058 pin flops was 251.69 ps
TT and 201.49 ps FF. The unmodified SDC's raw FF hold was −34.11 ps.
Native router DRC was zero. The separate fresh DRT check reported 233 markers
and the all-layer short scan found zero shorts across 4,025,693 shapes.
Synthesis equivalence had passed in the predecessor kit. Routed equivalence
is pending.

The historical nk baseline has a 25 °C / 0.70 V Liberty for its node child.
With the rebuilt node's 0 °C / 0.77 V FF Liberty and the other child models
unchanged, the original nk ODB `bfa23d1f3970` failed the internal hold gate.
The replay read re-extracted routed SPEF, propagated the routed clock, and
retained the original nk SDC. EXTRACTED TT setup was +8.05 ps and internal FF
hold was −26.49 ps across 308 violating endpoints. The worst port-start FF
path was −41.25 ps. This is the baseline for the core hold ECO.

The filled nk layout `07b44978f129` passed the incremental merged DRC in
epyc8 unit `oth-ubuntu-830748-1796548962` with zero new hard-core, parent
or unchecked markers. The changed node occupies one of the 19 deck windows.
The other 18 windows are disjoint from both node layouts. The parent,
rawfault and romleaf DEF digests, platform deck digest and clipping code
match the prior passing comparison. The hierarchy contains 1 filled node,
10 filled romleaf wrappers and 8 filled rawfault blocks. The generated ROM
is the only empty layout. A fresh all-window rerun and the nk hold ECO
remain in progress.

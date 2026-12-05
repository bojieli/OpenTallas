# Routed COL3 supply proof on S81 column h9 r2

At 833 ps, both COL3 instances on the unedited pvdc7d4221 final database reach parent supply terminals on all 46 VDD and all 46 VSS rails. Each instance has 228 VDD and 261 VSS via paths. The merged stream contains M5, V5 and M6 drawing geometry at all 1,956 actual V5 cuts. All 15,271 parent supply rectangles over COL3 were checked against the digest-matched child's routed nets. The audit found zero foreign contacts. The reciprocal audit found zero parent signals touching the 184 exposed supply rails. OpenROAD PSM passed VDD and VSS across all 75 macros.

The router reported 0 violations. The fresh standalone diagnostic on the same final ODB reported 1,045, with zero boxes intersecting either COL3 footprint. Both counts are recorded with their source reports.

The pinned BEOL deck compared 40 merged windows with their 40 parent-only and 40 macro-only baselines. Only raw 4096x72 and 4096x274 ROM arrays were allowed empty. The stream contains 16 populated masters, 40 populated macro instances and 35 top-level empty ROM arrays. The run retained 1,569 new markers, all in hard-core windows. The checked net witnesses resolved 1,207 same-pin landings. The **merged verdict is FAIL with 362 gating markers**. These comprise 182 M4.S.5, 120 M5.S.5, 10 V4.S.1-2-3, 3 V4.M5.AUX.2, 46 SHORT.M4 and 1 SHORT.M5. The remaining 47 SHORT markers are on the BFP sequencer and lack a digest-matched child ODB witness.

The eastern COL3 window has 36 M4.S.5 markers. The western one has 24 M4.S.5, 6 M5.S.5 and 3 V4.S.1-2-3. All 414 geometric SHORT markers on COL3 are witnessed same-pin connections. No VDD or VSS owner appeared in the 69 BEOL marker boxes. Some edge markers have an owner on only one side of the hierarchy.

The existing TT finish report measured +65.8916 ps setup. The final-SPEF FF hold check measured −54.549 ps with the golden SDC and FF core taps, and −30.826 ps with the 364.5 ps FF virtual clock from the kit contract. This column fails hold and merged DRC.

## Reproduction and scope

The source column ODB has SHA-256 0522ab7c7f3f5bdae30d51f8fb1380db92bfda280ce036dbac7fc4d2a3be6262. The parent DEF digest, core GDS digests and ROM allow-list appear in merged_inputs.json. Two candidate node streams had the wrong outline and were replaced by streams regenerated from their exact source ODBs. Five other added master streams were checked against bound pin geometry and names. These pin checks establish interface correspondence only. The record retains the individual-rectangle coverage for abstract pin stubs.

The complete run is under epyc8:/srv/opentallas-scratch2/claude/CODEX-U. The distributed comparison used unchanged clipped layouts and the pinned BEOL deck. window_sha256.json binds each layout to the report produced by KLayout. dist/compared/witnessed_verdict.json is the adjudicated result. The signed count and fresh diagnostic belong to the original seed. No RTL, geometry, SDC, clock target, routing exemptions or main-branch state were changed for this proof.

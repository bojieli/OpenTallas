# kv3_pv_v2 clock access with routed pair geometry

Eight isolated parent clock nets use their actual CTS BTerms, pair instances, tracks and blockages. The test preserves the complete VDD and VSS physical path records, their top-level terminals, and their terminals on all eight pairs. Other signal nets and cells are omitted. Each retained input net directly connects the top port to its pair clock terminal in the real parent ODB. Two pairs use each of the four placed orientations. The native router receives the exact pair LEF and the 48 parent V5 obstructions. The guard verifies all 48 existing shapes when sourced a second time.

The calibrated BEOL deck compares eight flattened 12 µm square clock windows against their parent-only and pair-only baselines. The GDS represents the signed routed child ODB. The child contains eight empty SRAM instances per pair. Their physical outlines all miss these eight windows. The ROM-only policy leaves full merged completeness unresolved for the SRAM interiors.

The work directory on epyc8 is `/srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access`. It holds the routed ODB and DEF, full reports, clipped GDS, KLayout databases and the native logs. The corresponding epyc13 directory contains the first export and route launch records. Both epyc13 units ended through the fleet stop tool after native Docker failed to create their containers. The epyc8 fallback imported the exact v2 CTS ODB from epyc13.

| epyc8 work | ot-run unit |
| --- | --- |
| Native fixture route and ODB readback | oth-ubuntu-929625-1796525711 |
| Calibrated cut-window DRC | oth-ubuntu-1071738-1796525865 |
| Independent all-layer short scan | oth-ubuntu-2104508-1796526948 |
| Unclipped DRC in a new process from saved ODB | oth-ubuntu-3784649-1796529040 |

`inputs.json` binds the CTS DEF, LEF, clock centers, orientations and both PG routing bodies. `window_compare.json` records the baseline subtraction. `parent_net_windows.json` identifies net-tagged planar parent metal by layer at each tap. The full routed ODB and DEF stay on scratch. This isolated test does not produce whole-type timing, a whole-type router sign-off record, or a milestone.

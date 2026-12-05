# CODEX-N wing geometry

S81-COL-REP's armWP reached the numerical Problem N milestone on the 39.85 µm gap wing. The 833 ps routed export has one M4 Lef58EolKeepOut at (286.223, 70.644) µm, between h_w_a[118] and h_x_a[118]. Full sign-off remains open. CODEX-N independently verified this earlier build.

|Wing|Router DRC|Fresh final OpenROAD check|New hard-core merged DRC|TT setup (ps)|Internal FF WNS (ps)|
|---|---:|---:|---:|---:|---:|
|BFWING-ROUTE a7|1|1|40|39.80|−202.14|
|S81-COL-REP armWP|1|26|0|49.01|0.00 (complete census, no violators)|

The OpenROAD diagnostic used the full die box from the final ODB. The merged counts come from the source lanes' witnessed deck verdicts. The two child ODB hashes match across vehicles. The armWP core and parent merged checks each have zero new markers and zero unchecked. Its SDC FF slack was +11.01 ps. The standard hold overlay still has port-start violations.

For armWP, the complete NETS, SPECIALNETS, VIAS and PINS sections of the 5_2_route and 6_final ODB DEF exports matched byte for byte, as did those sections in the published DEF. All 5,228 original components were identical. The final export added 37,549 filler and decap cells. The source directory is epyc8:/srv/opentallas-scratch2/claude/S81-COL-REP/armWP.

For a7, a7_shapes.md lists each pair of facing edges in µm. a7_shape_pairs.json records all touching ODB shape boxes in units of 0.25 nm. Child shapes use the local coordinate frame with the instance transformation in pose. Parent shapes and both marker edges use the die frame. a7_gds_hits.json contains the independent polygon lookup in the parent-only and macros-only GDS. At 35 nm the net46 via enclosure sets the leftmost edge and its wire segment contributes to the same polygon. The main 1 nm class is between a parent patch and a real child terminal. The two M5 cases involve metal on the neighbouring track inside col3_c. No general 1 nm rounding error in the original abstract was established.

The separate CODEX-N pre-route experiment used the a10 pad-free build and the same child ODBs. It reserved the face metal as OBS and retained pin access farther inside. The half view had 315 changed rectangles and col3_c had 1,398. Preflight rejected 754 col3_c pins because the new OBS line ends entered their pin keep-outs. This generator experiment produced no routed candidate. The source directory for the a7 measurements is epyc9:/srv/opentallas-scratch2/claude/BFWING-ROUTE/a7.

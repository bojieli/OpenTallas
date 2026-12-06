# West FE rankband exact detailed-placement recovery

Opened epyc7:/srv/opentallas-scratch2/claude/QC-SEAMS/fe-v2-rankband-dpl-1206/geom/auto_geom.png. Exact new 3_place SHA-256 4a16a6362b79984dd2a7c4048a06b376be5ac1d5f5953f6a8c7d87e317c40af3. The native DPL-only run preserved the E9 resized checkpoint f54f7e98a7eb and repeated no synthesis, floorplan or global placement.

BAD. The central spine still carries a dense standard-cell accumulation around x260–340 and y750–1030. The peak column estimate is 1.788 and one central clock tap has 6,585 sinks. The direct registered-hop scan measures 12 legs above 405 µm, including st_ei reset to TX at 600.7 µm. Wider station census includes static parent strap control nets, with worst 1,137.3 µm from the count strap to its landing ring. First re-seat the measured data/reset endpoints, move the static strap access to its local rings, and split the overloaded clock fanout by the measured sink regions.

2026-12-05T08:41:16-08:00 CODEX-N opened P7 on epyc9. Reproduced a7 verdict inventory from archived output, 36 M4.S.5 and 4 M5.S.5. Checking physical shape ownership before selecting a generator change.
2026-12-05T08:46:39-08:00
a7 shape extraction from both ODB and GDS. Twenty physical spacing pairs yielded forty deck edges. Parent and core edge origins in the common die frame. Full net shapes and transformations in epyc9:/srv/opentallas-scratch3/claude/CODEX-N/pairs.json. Seed router DRC 1, fresh final check 1 (net555, M5), TT +39.80 ps, internal FF -202.14 ps. Rebuilding the access abstract on pad-free a10 geometry.
|Layer|Instance and core net|Parent net and shape|Core edge origin (µm)|Parent edge origin (µm)|Overlap (nm)|
|---|---|---|---|---|---:|
|M4|`u_bound.u_ha w[53]`|`u_bound.h_w_a[53]` rect_patch|246.239, 45.684|246.239, 45.708|1|
|M4|`u_bound.u_ha oval[5]`|`u_bound.r_val_a[5]` rect_patch|246.239, 75.636|246.239, 75.660|1|
|M4|`u_bound.u_hb t[12]`|`u_bound.h_t_b[12]` rect_patch|246.239, 128.220|246.239, 128.196|1|
|M4|`u_bound.u_hb w[53]`|`u_bound.h_w_b[53]` rect_patch|246.239, 149.364|246.239, 149.388|1|
|M4|`u_bound.u_hb oval[5]`|`u_bound.r_val_b[5]` rect_patch|246.239, 179.316|246.239, 179.340|1|
|M4|`u_bound.u_c h_w_a[121]`|`u_bound.h_w_a[121]` rect_patch|259.308, 71.772|259.308, 71.748|1|
|M4|`u_bound.u_c r_t_a[3]`|`u_bound.r_t_a[3]` rect_patch|259.308, 81.588|259.308, 81.612|1|
|M4|`u_bound.u_c h_x_b[11]`|`u_bound.h_x_b[11]` rect_patch|259.308, 133.428|259.308, 133.452|1|
|M4|`u_bound.u_c i2x_e1[1]`|`net46` segment|467.521, 71.196|467.521, 71.172|35|
|M4|`u_bound.u_c i2x_q0[35]`|`net241` rect_patch|467.555, 75.444|467.555, 75.468|1|
|M4|`u_bound.u_c i2x_q0[36]`|`net241` rect_patch|467.555, 75.516|467.555, 75.492|1|
|M4|`u_bound.u_c i2x_q0[117]`|`net83` rect_patch|467.555, 83.316|467.555, 83.340|1|
|M4|`u_bound.u_c i2x_q0[118]`|`net83` rect_patch|467.555, 83.388|467.555, 83.364|1|
|M4|`u_bound.u_c i2x_q0[165]`|`net129` rect_patch|467.555, 87.924|467.555, 87.948|1|
|M4|`u_bound.u_c i2x_q1[198]`|`net417` rect_patch|467.555, 115.644|467.555, 115.620|1|
|M4|`u_bound.u_c so_row[98]`|`net750` rect_patch|467.555, 138.516|467.555, 138.540|1|
|M4|`u_bound.u_c so_row[99]`|`net750` rect_patch|467.555, 138.588|467.555, 138.564|1|
|M4|`u_bound.u_c so_row[102]`|`net750` rect_patch|467.555, 138.876|467.555, 138.852|1|
|M5|`u_bound.u_c i2x_q0[99]`|`net308` rect_patch|460.548, 81.521|460.572, 81.521|1|
|M5|`u_bound.u_c so_row[77]`|`net769` segment|467.460, 138.001|467.484, 138.001|22|
2026-12-05T08:50:02-08:00 MILESTONE [CODEX-N verification; first build S81-COL-REP armWP, reported 08:44 PST] Problem N numerical stop met on 39.85 um gap wing, same two core ODB hashes as a7. At 833 ps: merged hard-core DRC 0, parent 0, unchecked 0, TT +49.01 ps, complete internal FF WNS 0.00 ps (0 violators); FF SDC +11.01 ps. Router 5_2_route.json DRC 1, independent fresh 6_final.odb check 26 (diagnostic). NO full sign-off. Compared 5_2 and final ODB exports: 2982 signal nets, 2 special nets, 849 pins and 13 via definitions byte-identical, 5228 original components unchanged, 37549 ordinary filler/decap additions. Published final DEF matches extracted final routing. This is independent verification of S81-COL-REP, not a second winning build. epyc8:/dev/shm/CODEX-N/wp-verify/verify.log
CODEX-N own pre-route pin inset on a10 transferred edge metal to OBS (315 half and 1398 col3 sections); preflight rejected 754 col3 pins with an obstruction line end in their EOL keep-out. No signable generator change. Stopped at the verified TASK.md milestone.
2026-12-05T08:51:10-08:00 Evidence commit 06e1114ace on claude/codex-n-1205, results/closure/codex_n_1205. verify.py passed both source records and bijective coverage of all 40 seed deck edges. The 35 nm net46 edge is set by its M4 via enclosure; a segment also touches the edge.

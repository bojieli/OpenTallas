# East ST-A r002t attempt 5, December 6

**BAD.** Opened the native `3_place` image for current block `c1a52f2c4c67`, E8 ODB SHA-1 `d307393bdf813f80a3f514c825e7651205fe2dd9`. The 622.08 × 1,339.2 µm shape has open west area, while several diagonals run toward the stacked macro shoulders and the lower east receiver routes converge into a narrow vertical approach. Peak modeled vertical and horizontal demand are 1.752 and 1.230. Average pin proximity is sound, with p90 29.58 µm, while the worst measured pin-to-register leg is 394.75 µm.

The placed path scan reports 264 legs above 405 µm and 68 above 580 µm. The largest are the `u_r3.nb_od` bits to the first `x_fe_o` landing-output bank. The row's 190 µm planned estimate does not describe that first physical leg. Native post-place propagated setup is −46.54 ps, with a BTAB-to-`u_r3` path. Preserve this exact placement for tracing and keep new route admission held until the source-to-first-bank geometry changes.

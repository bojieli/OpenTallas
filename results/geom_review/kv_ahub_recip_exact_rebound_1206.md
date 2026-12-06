# KV aHub RECIP interface review, December 6

The candidate parent ODB is `9ed8cf7861591889a10ae688a18e59a67c12767b5b07a5c5a41bf075df63f9b5`. It comes from the exact historical k_s2 ODB `00bf38a3f49eb4edce47d73a50d87310bf1eedecd82ed7ef3c9c58b62071c2c6` and retains its older routing. The only master substitution is `u_leaf.u_recip`, whose master remains `ot_qkh_recip_leaf`. The binder compared the complete mterm/net map, location, origin, orientation and placement status before and after. The 23,662 OBS rectangles replace 22,648 shapes of the old abstract.

I viewed the exact floorplan and density images at `epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/ahub_exact_children_1206/render/`. The fixed outline is 604.8 × 440.64 µm. The four ZH macros form two columns at left with clear central channels. RECIP occupies the right side and leaves a continuous narrow eastern access channel. The north strap pins and east and south face bundles stay in position. Clock landing locations have access to the central channels. PG stripes are regular across the fixed outlines. Density is concentrated in the southern row and both ends of the ZH center channel, with no apparent density intrusion into RECIP. This geometry is ready for a private RECIP interface route.

The exact RECIP child body has the M5 conductor `x[31]` at (13.392, 215.856)–(13.416, 215.952) µm. The extra historical PORT began at y = 215.845 µm. The candidate trims it to the proven conductor and imports exact M5/M6 OBS; its own port conductor is omitted from OBS and the remaining lower endcap stays OBS. The original parent merged verdict is FAIL. The reviewed candidate needs fresh routing and a filled merged deck.

## Pin-access metadata rebuild

I viewed the regenerated floorplan and density for rebound ODB `98dc42ccbc7507e86ebb1e37253da4e61f4d4c97c343b757631325de59b84742` at `epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/ahub_exact_children_1206/rebound_pa_v2/render/`. The layout dump confirms identical outline, pins, macro locations, obstructions, PG, density and clock locations to the previously reviewed rebound. The rebuild clears 5,504 block access-point records before the old master is removed. The same RECIP interface correction is ready for the 93-net selective route.

## RECIP M5 line-end obstruction correction

PA-v2 selected 93 nets and reached the guarded DRT limit with 64 M5 EOL keepout markers. Its output verifies unchanged wires for 20,293 frozen nets. The view-alone check reproduced EOL hits beside 40 RECIP M5 pin ends. The supported correction adds 40 M5 OBS extensions and preserves all 71 signal and PG pin shapes. Its view-alone EOL check passes.

I viewed the new exact ODB `39389332288646d3506f7f416870ca5cfeb67734fe3469a07b0c425c62811b11` floorplan and density at `epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/ahub_exact_children_1206/rebound_eol_v3/render/`. The exact draft has the same outline, five macro positions, pins, PG, clocks and density as PA-v2. Changes are confined to the 40 RECIP M5 obstructions in LEF `bf1ffec13f508a552a8e99f78f180319d1bb80e482c37baa845b9a27e7db04f3`. This is ready for the private selective route.

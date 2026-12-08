# DSDV LEPW MUS LP t2 clock access repair

Viewed the rendered parent and exact signed child M5 geometry on December 8. The recurrent eight DRC markers all fall at the south edge of four clock receivers. The signed child `ot_s81_mu72_lnland_nst` brings its `ck_k` terminal south to y=0 nm, where the clock rectangle runs 60 nm laterally from both adjacent data rectangles. The data terminals end at y=84 nm.

On the private candidate, trim the clock terminal to y=192..480 nm. The parent connection still lands at local y=377 nm or above, and the child wire begins at y=400 nm. The x coordinates and all clock and data wires and vias remain unchanged. This removes the unused south tail of the terminal and provides a 108 nm vertical separation from the data terminals. The baseline contains eight original DRC markers, and a separate candidate DRC run is required to measure the repair.

- Parent baseline is the exact epyc9 `attempt_5/gen__s2r2` saved DB.
- Child input is `/archive/opentallas-signed-1114/DeepSeek_ROM/ot_s81_mu72_lnland_nst/6_final.odb`, SHA-256 `394a4bcc32e74b0ed852ef8bfa7f1c74c9f1edbe90b1691e82ad9a7ce7ab55f3`.

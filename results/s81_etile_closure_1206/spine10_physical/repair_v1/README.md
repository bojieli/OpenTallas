# First h10_r2 spine physical repair

The exact repaired ODB is 5d2ab64b3761193c0b4c8e4d80ab97feed0ee8d418b860ebcf7b446630f92aa5.
The native 5_2 router reached zero DRC errors and reports zero antenna nets.
It preserved all 954 fixed wires. The fresh check reported 249 advisory
markers. The independent all-layer short scan found zero short net pairs
over 49,178,352 shapes.

The seven populated logic layouts passed the pin-ownership census with
163 verified same-pin landings. Full merged DRC still fails on two new
M5 line-end markers and reports zero parent or unchecked markers.
All 42 original signatures cleared. The residual census binds both new
locations to one 1 nm trim of M5 RECT 1 on net65066. The follow-up is
prepared in epyc13 CODEX3-COLREP/spine10_fixed_tip. The repaired ODB has
ten freshly bound physical tap identities. EXTRACTED timing at 833 ps is +13.65 ps TT setup and +11.004489 ps
worst internal FF hold, with zero negative internal endpoints. Both corners
have ten measured arrival rows. The timing and path units ran on epyc9
as oth-ubuntu-2081879-1796568016 and oth-ubuntu-2240323-1796568474.

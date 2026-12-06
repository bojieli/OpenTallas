# Routed spine seed at 833 ps

EXTRACTED TT setup is +13.67 ps. The explicit worst internal FF path is
+11.004489 ps with zero negative internal endpoints. Both corners have ten
measured pin-arrival rows rooted at the physical tap keys in this ODB.
The exact path unit was epyc13 oth-ubuntu-2845237-1796563130.

The official router and antenna counts are zero. Fresh DRC reports 230
advisory markers. The independent scan found zero shorts in 49,178,303 shapes.

The stock check merged all seven required logic GDS layouts and left zero
macros empty. It found 42 new hard-core markers, comprising 40 M5.S.5 and two
V4.M5.AUX.2. There are zero parent or unchecked markers and 163 witnessed
same-pin landings. This seed remains unsigned. Its physical repair uses 19
measured local patch trims on 17 nets, one local M5 reroute and two revised
station-clock landings.

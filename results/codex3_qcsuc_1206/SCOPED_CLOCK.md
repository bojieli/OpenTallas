The private sl_E0_su_l1 clock region detail-routed with zero router DRC. The physical terminals are the 77 exact M7 rectangles of the station's final DEF. Both corner reports read the regional OpenRCX SPEF and include rising and falling arrivals on all 77 terminals, with zero unannotated or partly annotated drivers. The files in this directory preserve the extracted edge rows used for the station re-sign.

The scoped run reported a max-slew violation at b120/A. TT slew was 411.66 ps and FF slew was 425.78 ps against a 320 ps limit. It is a clock-region diagnostic until the station timing re-sign and the filled merged deck verdict complete. The upstream die integration remains separate.

Clock route, SPEF, binding and corner logs are under epyc13 `/srv/opentallas-scratch2/claude/CODEX3-QCSUC/clock_scope/station_clock`.

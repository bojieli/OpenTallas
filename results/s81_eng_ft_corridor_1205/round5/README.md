# ENG west-side FT1 placement at 833 ps

Use the round-four legalized gp.odb as starting.odb. Repeat the round-three placement and path measurement procedure with this directory's reposition.py and seed.py. The first moves FT1 pipeline stations up the west side of E before turning east above it. The second moves unary cells between each pair of stations. The matched pre-CTS global-route procedure and Tcl are in round4.

On the same one-extra-iteration global-route test the total overflow fell from 838 to 1. All 715 overflow units around the northwest corner of E and all 123 units in the central region cleared. The remaining horizontal M2 edge has capacity 18 and usage 19. Its lower-left coordinate is (1264.26, 1105.23) µm. The router measured 6,564,280 µm of wire over 165,992 nets. Legalized HPWL was 6,188,381.4 µm. FT0's worst adjacent pin-box path measured 363.295 µm and FT1's measured 337.417 µm. All 20,152 paths measured below 405 µm. Timing and detailed-route sign-off require the clocked, routed design.

With a ten-extra-iteration limit, OpenROAD stopped after the second extra iteration. It routed 165,992 nets with 0 horizontal and 0 vertical overflow and 6,566,126 µm of global wire. The placement, blockages, 833 ps SDC, libraries, routing layers and 0.25 track adjustment match the one-extra-iteration run. Both results precede CTS and detailed routing.

# Slice station t36 reserved-pad repair

I viewed the native two-hit preparation from the routed ODB at `3059e33daf022706b581a36d69cdf62f38a02f3a8baae9bfd0c4c5c810ec7bac`. The pad overlay shows the original M8 signal at y175.000 µm and clock trunk at y1194.440 µm crossing two reserved PG sites. The prepared checkpoint has M8/M9 blockages only at the 93,342 actual reservation rectangles. The prep removed exactly the two identified wires.

PASS-COND for the existing localized route on the private saved checkpoint. Freeze unrelated clock nets and compare all their pin connectivity and wire shapes. Require routed DRC zero, continued routes on both selected nets, no lost or changed preserved wire lengths, no remaining PG-pad hits or all-layer shorts, and a physical PG connectivity PASS.

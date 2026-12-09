# SerDes t1 PW16 eight-bank native floorplan

PASS-COND for placement only. I viewed the saved native floorplan at ODB SHA
aeaeec040be28a884c8297948f1d415672d537b175e40d4d7ff4c77f72066f22. The plot
shows all five locked macros and 5,990 terminal rectangles. In the zoom the
encoder guide clears both the decoder-channel and output SRAM macro tops.
The read-mux guide is next to the SRAM with a 4.320 µm gap. The native floorplan
accepted 128 VSS bridge segments, recorded 2,130 checked supply pins with
zero failures and passed the 6,692-row PG continuity check.

The placed load and bank locations still need a native review. Keep the
signed baseline immutable and keep CTS and routing outside this leg.

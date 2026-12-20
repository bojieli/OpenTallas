# Die abstract comparison against a routed block

Use the real block ODB selected by its full counted SHA-256 and the actual parent LEF for one type.
Run in the pinned OpenROAD image under fleet admission. Supply the design name used by the block
and optionally a different parent macro name for a die alias.

    python3 -I abstract_db_diff.py --odb 6_final.odb --sha256 "$SHA" \
        --lef abstracts/part.lef --design dp_part --macro part > result.json

The tool creates a fresh zero-bloat OpenROAD export in temporary storage. It checks for a routed
signal wire, a zero die origin, a matching outline, and exact named pin rectangles in both directions.
All routing metal rectangles in the export must lie in the union of parent PIN and OBS shapes on the
same layer. Extra OBS is allowed. Pin windows get no exemption. Missing fragments and pin examples
are in block-local nm. Fragment counts may include overlapping source shapes.

Exit 0 means these comparisons agree, 1 means geometry differs, and 2 means unverified input or
tool failure. Unsupported geometry and missing ODBs, including stand-ins, must never pass.
This diagnostic uses rectangular one-macro LEFs on the ASAP7 nm grid. It measures what the
OpenROAD export contains. It cannot establish via cut fidelity, merged-die short clearance,
connectivity, timing, or the completeness of routing. Keep the separate cut and merged-layout checks.

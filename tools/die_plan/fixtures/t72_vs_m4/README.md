# VS output spacing replay

This fixture isolates the M4 marker on S81 leaf T72 at the east face of the rotated VS instance. The signed VS child has a 24 nm wide M4 jog at y = 161.868 µm between two VIA45s on u[252]. The nearest u[234] M4 metal starts at y = 161.952 µm. Their edge spacing is 72 nm.

The default abstract expands that jog to a 72 nm wide obstruction with a 48 nm pin gap. The stack13 M4 spacing table requires 72 nm for shapes wider than 25 nm. Expanding into the pin access area therefore creates a spacing violation. The optional wider clearance changes only the generated margin. The existing exact 24 nm wide obstruction stays covered.

## Scope

The fixture retains the R180 location, three consecutive VS output pin shapes, the obstructing jog, and the parent route. A top-level terminal replaces the remote VQ endpoint. The die area and global routing grid are local to this check. This replay checks the single marker and pin access. It cannot qualify the full parent, child or merged layout.

Run `python3 -m pytest tools/die_plan/test_abstract_exact.py -k vs_spacing_replay` with OpenROAD on PATH. The control reproduces one Metal Spacing marker at (596.065, 494.724) to (596.292, 494.772) µm. The opted-in replay has no markers on OpenROAD v2.0-17598-ga008522d8.

## Input SHA-256 digests

- VS signed ODB `812b98c5fe770eb5d3af4df1775068771b4f253d83d5a9c8f5010ffda3b15a8e`
- VS decompressed DEF `88a8aa421b23de729cf3bbb7f53c9d147908063388927cbe1ca184ffd9282aa9`
- T72 VS macro LEF `1f4e20cb383c30a1b323232ff57656a9900358cdc356b59b5f6324f1fa7afbfc`
- T72 extracted instance and net DEF lines `4d01c6d364b580a2be4067ad58233d75efc3be5e193ebdb4b0e4c0330e7c5f1e`
- Stack13 LEF `e96e8a98aa6980911fc4be5ef9bab39ff2c9ee781cfc9433e1f4635c440d9b84`

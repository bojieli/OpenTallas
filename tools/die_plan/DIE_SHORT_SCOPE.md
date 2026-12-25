# Scope of a die short scan

Use the exact top name and SHA-256 from the merged die route export. Mount the
input read-only and write a fresh output file for each attempt.

    OT_SHORT_SCAN_ARGS="die.odb --die-top TOP --die-sha256 HASH --out result.json" openroad -python -exit odb_short_scan.py

The opt-in check runs a full ODB scan. It rejects input substitutions and
coverage reductions. Each SIGNAL or CLOCK net with two or more terminals
must carry at least one positive-area routing-layer wire segment. This
excludes empty dbWires, via-only stubs and special-wire-only power trials.
The diagnostic reports missing net names (first 20) and separate counts by
class. Zero such nets is inconclusive. A BLOCK master contributes pin and
obstruction views only. Any such instance leaves its internals unexamined,
even if its abstract comes from a signed block. Check those against the
real layouts separately.

In this mode the scanner writes a distinct diagnostic schema. Incomplete
scope returns 3 even with zero shorts. Input errors return 2. Detected
shorts, crossings or failed optional checks return 1 on complete scope.
Zero means no detected defect in the scanned geometry. The caller still
needs independent evidence of tile merge, roster identity, connectivity
and route completion. A single segment does not prove end-to-end routing.
Never use this diagnostic as a sign-off receipt. Ordinary unit scans retain
their original interface, exit policy and scanner version.

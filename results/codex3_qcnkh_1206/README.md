# QC nk hold ECO candidate

The replacement node FF model uses 0 °C and 0.77 V. Its parent nk baseline
has extracted +8.05 ps TT setup and −26.49 ps internal FF hold across
308 violating endpoints. The original bound node FF model used 25 °C
and 0.70 V. See claude/codex3-qcnode-1206 at 941d9131c131 for the
source-pinned rebind.

Candidate 5a5bf603105a is the completed CODEX3-QCNODE +8 ps target hold
ECO from epyc8 unit oth-ubuntu-1432491-1796549938. It inserts 493 buffers
and preserves the fixed clock network. Its native 5_2_route.json reports
zero router errors. The ECO structural topology audit passed in epyc8
unit oth-ubuntu-1767168-1796557290. The before/after interface audit passed
in epyc8 unit oth-ubuntu-1899584-1796557487 for all 2,586 block ports,
3,886 pin rectangles, and 19 child macro placements.

Independent verification is under
epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCNKH. The signed timing scope
requires measured routed clock rows and the physical closure claim also
requires the all-layer short scan and strict filled merged DRC.

## Independently qualified routed export

The routed bundle is at
epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCNKH/routed-export/5a5bf603105a.
The final RCX SPEF and propagated clocks give +8.05 ps TT setup,
+18.063495 ps TT internal hold and +7.994383 ps FF internal hold at 833 ps.
Both corners have zero negative internal endpoints. Each corner has 27
physical tap keys measured in the candidate itself. The same inputs,
fixed wire clock checks, golden 833 ps SDC and input-start hold scope
were used across the proof. The 1,093 TT and 1,069 FF input-port-start
violations belong to parent integration. The inherited maximum
related-pair skew is 466.20 ps TT and 373.31 ps FF, above the methodology
80 ps gate.

Native router DRC is 0. Fresh advisory DRT is 456 markers with no Short
category. The independent all-layer scan is 0 shorts across 21,282,977
shapes. Both generated ETMs have all 2,586 bound pins and 4,138 timing
groups. TT is 25 °C at 0.70 V and FF is 0 °C at 0.77 V.

Independent timing, short scan and fresh DRC ran in
oth-ubuntu-1694093-1796557185. The standardized clock and internal slack
readout ran in oth-ubuntu-2073496-1796557727. The routed bundle was sealed
in oth-ubuntu-2216621-1796557944. The strict filled merged DRC verdict on
this candidate remains pending. Its source layout uses the exact three
filled children of the independently checked original nk.

The filled stream at
epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCNKH/m4-fallback/stream/5a5bf603105a/merged.gds
has SHA-256 2ed8f4e9a4423bccc76e649208b2ab8f12527d543305dbd894c4642818f34db9.
It contains one node, ten romleaf and eight rawfault logic instances.
Only the nested generated ROM is empty. Geometry export ran in
oth-ubuntu-2448008-1796558301. The same pinned merged BEOL deck and
window comparison run against this stream in oth-ubuntu-2578918-1796558514.
The stock deck job was memory-queued. The active job reuses the merged,
parent-only and macro-only streams and runs three window-deck workers.

## Scoped race closure

Strict merged DRC passed in oth-ubuntu-2578918-1796558514 with zero new
hard-core, parent or unchecked markers. The only empty cell is the
generated ROM inside the filled romleaf. The checksum-verified final
bundle is epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCNKH/export/5a5bf603105a.
The scope is the 833 ps physical race criteria. The parent hold and
related-pair skew observations above remain part of the handoff.

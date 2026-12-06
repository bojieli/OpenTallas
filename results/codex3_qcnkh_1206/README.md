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

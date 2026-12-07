# QC r002p static seam replay, 2026-12-06

The fresh 833 ps replay passes all 125 checked groups and 50,491 seam
bits at 0 ps TT setup uncertainty and 25 ps FF hold uncertainty.
The model combines routed child ILMs, a propagated inverter clock
network with modeled die RC, and unrouted seam edits. Its parent
timing is **ESTIMATE** under the race evidence rule.

| Historical capture class | Groups | Bits | TT setup worst (ps) | FF hold worst (ps) |
| --- | ---: | ---: | ---: | ---: |
| Registered input bank | 48 | 38,511 | +202.901 | +42.782 |
| Feedthrough | 12 | 5,524 | +413.124 | +118.200 |
| Landed data and control | 5 | 978 | +14.286 | +3.775 |
| Landing monitor | 13 | 13 | +125.321 | +21.349 |
| Reset, including W3 and W4 | 20 | 20 | -19.309 | +42.779 |
| Start | 17 | 17 | -15.219 | +72.883 |
| SC to STM setup | 10 | 5,428 | +193.721 | +88.492 |

The static candidate inherits the 202,550 HB4 cells and STM writer-edge
changes from the predecessor model. Its inverter clock netlist and
modeled SPEF are pinned by SHA-256 in `cppr_receipt.json`. The inherited
57,162-output clock measurements give TT minimum high/low pulse widths
of 404.422/385.403 ps and FF 390.548/385.233 ps. These are estimates from
the modeled network. At each corner, all 125 selected worst paths match
the per-bit slack to the recorded precision. Nominal OpenSTA CPPR credit
is 0 ps on the selected paths. The witness tables identify both endpoint
registers.

The first replay identified 11 forwarded-clock aliases in two compact
views. The corrected views restore all 11 chains and retain their
routed parasitics. The same 125 groups and 50,491 bits replayed with
zero STA-1648 warnings and identical timing. Expanded child ETM
coverage remains incomplete. See [the alias evidence](clock_alias/README.md)
and the [corrected timing receipt](clock_alias/alias11_receipt.json).

## Detailed-routed receiver ECOs

The W3 two-net splice exported a full receiver ODB, DEF and Verilog.
The router and fresh DRC each report zero in the 17.1 µm ECO window.
The full-receiver wire comparison and all-layer scan verified 35,579,825
unchanged wire operations and zero shorts. With the archived kit's
physical clock source offsets and newly measured receiver clock
references, extracted TT setup is +21.838198 ps and extracted internal
FF hold is +10.094315 ps at 833 ps. The scalar reset input-port hold is
−53.496208 ps under the same boundary condition and remains a parent
repair. Binding the archive offsets to the current die clock remains
unverified. A receiver-local replay with a common physical clock source
is queued. Both raw full-receiver advisory fresh DRC attempts exited
137. A replay with guide metadata removed requires byte-identical
routed DEF. The macro-merge DRC record is NA because the exact routed
ODB contains zero macro instances.
See [W3 evidence](w3_receiver_evidence.json).

The W4 reset ECO exported a detailed route with router DRC zero and
all-layer shorts zero. The advisory fresh check found 1,613 markers.
At 833 ps the extracted local TT setup is −48.980042 ps, below the
−42 ps threshold, and internal FF hold is +42.749748 ps. The separate
banked-read pipeline adds a response edge and has passed the RTL
bench. Its production routing is in progress. See
[W4 evidence](w4_receiver_evidence.json).

The initial and corrected parent replay ran in the epyc8
`CODEX3-QCSEAM/replay` and `CODEX3-QCSEAM/corrected` scratch directories.
Fleet cleanup has since retired those directories and the original
epyc9 W4 reset directory. The static witnesses and corrected clock
binding receipts are retained in this branch. The W3 and W4 sealed
manifests and analysis receipts are under
`~/coord/handoff/CODEX3-QCSEAM` on the coordination hub.

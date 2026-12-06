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

The replay flags 11 missing forwarded-clock drivers across two compact
views. None has a direct forwarded-clock receiver match in the checked
set. Expanded child ETM coverage is still incomplete. In the exact
routed DEF for the east feedforward instance, the output pin
`fclk_out_art_eo[0]` attaches to `ot_fwb_n_fclk_out_art_eo_0__4`, while
the separate pre-buffer net `fclk_out_art_eo[0]` connects `wire339300/Y`
to `ot_fwb_fclk_out_art_eo_0__0/A`. The exported Verilog uses the same
identifier for the pre-buffer net and the output pin. The compact
view retains the resulting feedback around the public port and drops
the incoming driver. `missing_drivers.json` records the affected
ports and visible sinks.

Durable replay and input hardlinks are on
`epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCSEAM/replay`.
TT unit `oth-ubuntu-3390715-1796546993` and FF unit
`oth-ubuntu-3390713-1796546993` completed with exit 0.

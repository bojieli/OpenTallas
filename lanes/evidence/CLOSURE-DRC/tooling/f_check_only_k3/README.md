# Tooling item (f): route_bind `check` (check_only) applies exempt() like iter0() and the bind re-check

COUNT-INTEGRITY-ADJACENT (COORD 12-19: strictest review). No exempt marker may hide a real violation: the measured-gap check is the control.

## Finding (EXTRACTED, rt 862f063576c5 tools/die_plan/route_bind.py)
- exempt() (lines 678-697) sets aside ONLY: Metal Spacing on M1 or M2; at least one source net in `special` (the database's own attributes:
  sigType CLOCK or a non-default rule, list written by ITER0_TCL to ndr.txt); an instance source only when the measurement says it is on that net;
  AND measured geometry (route_geom.measure via Session.digest(markers=...)): two sources -> gap > 0 and gap >= the layer default spacing;
  one source -> notch_clear is True. No measurement -> NOT exempt.
- It is applied in iter0() (lines 714-724) and on ADDED markers of the bind re-check (lines 1034-1057). check_only (line ~870) does not apply it:
  "count = its DRC report".
- signoff.py takes the blocking `drc` count from the verified binding (bind_route 3463-3487, drc_check 3497-3519), so a check-only receipt that
  counts this class blocks the sign-off.

## Behaviour to implement (do NOT touch exempt(); do NOT add conditions or relax any)
In check_only, after the geometry digest of the copy is accepted (equal, no hidden metal, opens complete and 0), and before the receipt is written:
1. `special` = nets of the checked database with sigType CLOCK or an NDR. CHECK_TCL is derived from ITER0_TCL, so /w/ndr.txt is already written:
   read it exactly as iter0() does (`{G.plain(x) for x in ndr.txt}`).
2. `found` = PED.drc_markers(check.drc.rpt) elements; `ask` = the markers exempt() would pass with the optimistic info
   (inst_on_net True, notch_clear True, gap 10**9, spacing 0), exactly the iter0() expression.
3. `gaps` = s.digest(odb, odb, sha, tag="check_gaps", metal=True, markers=ask).get("gaps") or {} (the bind re-check form, line 1042). A digest
   failure leaves gaps empty: then NOTHING is exempt (count = total).
4. free = [m for m in found if exempt(m, gaps.get(m), special)]; left = the rest.
5. Receipt entry (router_receipt): `drc` = len(left) (what signoff.py counts); new fields `markers_total` = len(found), `markers_exempt` = len(free),
   `exempt_nets` (sorted), `exempt_first` (first 20 marker texts), `measured` (first 20 of gaps, as iter0), `exempt_rule` = "route_bind.exempt M1/M2 Metal
   Spacing clock/NDR, measured gap >= default spacing". `violations` keeps the raw report count so the two numbers can never be confused; the report
   sha stays the sha of the unfiltered report.
6. `how` text gains "; %d of %d markers clock/NDR M1/M2 exempt (measured)".
7. find_receipt_entry / the guards: an entry with markers_exempt > 0 must carry markers_total == drc + markers_exempt and a `measured` list, else it is
   refused as a receipt (hand-written entries cannot claim an exemption).
8. signoff.py: drc_check already copies the binding; add `check_total` / `check_exempt` to checks.drc (kw) when the receipt has them, and the summary
   line prints "DRC n (m clock/NDR exempt of t)". No verdict logic changes: count is the receipt's drc.
9. The ROUTE_BIND OK line prints total and exempt.

## Measured reference (EXTRACTED 12-19, epyc9 CLOSURE-DRC/c1/sta_region_nb0_h17_n7_s8_bt3/k3/k3_exempt.json; script k3_exempt.py in this dir)
sta_region_nb0_h17_n7_s8_bt3 1d8230501dac: report 26 markers; unmodified exempt() with measured gaps: 26 exempt, 0 left.
Every non-PG source net is sigType CLOCK with NDR CTS_NDR_0 (delaynet_0..5_clk, clknet_*_ck_regs, clknet_0_ck, ck_regs).
Measured: M1 two-source gap 18.0 (spacing 18), M2 two-source gap 27.0 (spacing 18), one M2 clock-vs-data gap 18.0, the single-source M1 marker
notch_clear True, the clock-vs-instance marker inst_on_net True gap 18.0.

## Before/after replay the PR must include (read-only, on the four known receipts)
| unit | db | check-only count today | expected after (f) |
| sta_region_nb0_h17_n7_s8_bt3 | 1d8230501dac | 26 | 0 left / 26 exempt (measured above) |
| sle_cland_w457_e_s9 | dbc8f86a87b7 | 13 | NOT MEASURED: replay with k3_exempt.py |
| sle_cland_w517_n_s10_2 | fc082a9674e9 | 12 | NOT MEASURED |
| qfd_dv_s5_ctl_repair4_leaf | 4a7cfd4f3e83 | 25 | NOT MEASURED |
plus sle_cland_w2104_s_s34 346edbc718db (0 today): must stay 0 with markers_total 0.
The replay prints per marker Y/N + the failing condition; any N is reported, never forced.

## Tests and the mutation each must kill (fixtures: marker texts + gaps dicts; one model test in the image on a small real odb)
1. Clock/NDR net vs VDD on M1 with gap 18 / spacing 18 -> exempt; receipt drc 0, markers_total 1, markers_exempt 1.
2. Same marker, source net NOT in special (sigType SIGNAL, no NDR) -> counted. MUTATION: drop the `special` test (or build special from a name regex
   such as clk|clknet|delaynet) -> red.
3. Same class on M3 -> counted. MUTATION: add M3 to the layer tuple -> red.
4. Rule Lef58EolKeepOut / Short on M2 at a clock net -> counted. MUTATION: drop the rule-name test -> red.
5. No measurement (gaps lacks the marker; digest raised) -> counted. MUTATION: pass the optimistic `ask` info to the final exempt() call -> red.
6. gap 17 < spacing 18 -> counted; gap 0 (touching) -> counted. MUTATION: `>=` to `>`-less variants or drop `gap > 0` -> red.
7. Instance source with inst_on_net False -> counted. MUTATION: ignore inst_on_net -> red.
8. Single source with notch_clear False or missing -> counted. MUTATION: treat missing as True -> red.
9. Totals: 3 markers (1 exempt, 2 real) -> drc 2, markers_total 3, markers_exempt 1, violations 3. MUTATION: write drc = total - exempt computed from
   counts that drop unreadable markers, or report markers_total as len(left) -> red (the test asserts all four numbers: the denominator is checked).
10. An unreadable marker (parse_marker None) is counted, never exempt. MUTATION: skip unreadable markers -> red.
11. A receipt entry claiming markers_exempt 5 with no `measured` list, or with markers_total != drc + markers_exempt, is not accepted by
    find_receipt_entry. MUTATION: accept it -> red.
12. Open nets > 0 or a changed geometry digest still raises BEFORE any exemption (order test). MUTATION: move the exemption before the digest checks -> red.
13. signoff.py: a record whose binding has drc 0 / check_total 26 / check_exempt 26 shows all three in checks.drc and in the summary line;
    a binding with drc 2 / exempt 24 stays blocking. MUTATION: use check_total - check_exempt recomputed in signoff instead of the receipt's drc -> red
    when the two differ.
Each mutation is applied in the SOURCE and the named test is watched going red (fleet rule 12-16).

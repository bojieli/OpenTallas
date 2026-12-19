# PR (c): clock-leaf rip recipe (COORD ruling 12-19: YES under guards)

70 of the 134 HEAD+QC DRC-FAIL units carry at least one EOL marker with a clock net; eol_ripset skips them (clock frozen) unless ECO_ALLOW_CLOCK=1,
and that flag allows ANY clock net. With lane scripts: hd_st_turn, ot_s81hd_he_epc, slw_hc1__cl3449ea95, slw_hc1__cl68f9248e__cle683a076
reached real 0; slw_hc2__cl6bcaba89 5 -> 1 (EXTRACTED posts HEAD-DRC-A/B, epyc13 QC-DRC-REPAIR2 verify.log).

## Guards to implement (all of them; COORD's words)
- leaf-level (sink-side) nets only, never trunk or root: a net qualifies only if NO load is a clock buffer/inverter (no load instance drives another
  clock-pattern or CLOCK-sigtype net). Name alone is NOT enough: QC-DRC-REPAIR2 ripped `clknet_3_2_0_clk_t110` (a mid-tree name) on
  slw_hc1__cl68f9248e__cle683a076: this tool must refuse such a net.
- only nets that carry a marker.
- new flag `--allow-clock-leaf`; ECO_ALLOW_CLOCK=1 keeps its meaning, the wave uses only the new flag.
- netinfo (openroad -python) records per clock net: loads, n_buffer_loads, is_leaf.
- GATE-5 after the route; every other net unchanged (netdiff n_changed == ripped nets).
- credit only if the re-sign is not worse than the counted record: TT not worse by more than 1 ps, hold not worse, DRC 0, internal FF >= 0.
  Add `signoff_compare.py COUNTED_signoff.json NEW_signoff.json` -> verdict + the four numbers (the credit step calls it).

## Tests and mutations
1. Planner fixture: marker on a leaf clock net -> rip with clock=[net], fz_skip holds it; marker on a net with one buffer load -> skipped
   "not a leaf (1 buffer load)". MUTATION: decide leaf-ness by name regex -> red (the fixture names the trunk net clknet_leaf_x on purpose).
2. Without the flag both are skipped (today's behaviour unchanged).
3. signoff_compare: TT -1.0 ps passes, -1.1 fails; hold worse by 0.01 fails; DRC 1 fails; internal FF -0.01 fails. MUTATION: each comparison
   inverted or removed -> its own test red.
4. netinfo on a real small odb in the image: a known leaf and a known trunk classified right.

# QC-PUB 2026-12-05: 24 missing counted child views restored

`counted_view_canary` before: 24 of 98 counted child views with no live copy (12:09 PST).  After: 0 of 98 (12:51 PST).
Every registered directory (restored_dirs.json, 30 paths) holds the same bytes on intel2, epyc8, epyc9 and epyc10, read-only.

Sources per module and the sha256 of every file: RECOVERY.json (also written beside each view as RECOVERY_QC_PUB_1205.json).
- Existing exports were reused where a byte-identical copy of the registered export survived (die tree, KV-HR-PROVENANCE,
  S81 tree, HOST-ARCHIVE-1205) and re-exported with stock export_view.py from sha-verified signed record files elsewhere.
- Detailed abstracts re-exported from the signed ODBs reproduce the registered / bound bytes: nk 53a7be5c8092, nl f1befcbbb969,
  phy_adp 2eb451ac68c0, prompt 2028c943eddb, ingest f3b30b4c6e3c.  vmr 7c36c9cdee22.
- FF libs: the 25 C / 0.70 V FF form (class C-STALE-CHILD-FF-LIB) is not restored anywhere.  tail1 h15/h16/h17 and bksel_q
  were regenerated with results/ff_lib_regen_1124/regen.tcl; TT clk->out arcs reproduce the view TT to 0.0000 ps and the
  h17 FF is byte-identical to the 11-24 published regen (a129f681954e).  Setup/hold constraint arcs of a regen without SDC
  differ by up to 7.2 ps from the view TT; only the FF file was replaced.
- Plan check (chk_pins.py, prov_view.check_routed + signed_view_ok) on QC r002q, KV plan_row_REFLOOR-KV and S81 formG2g:
  21 of 24 modules are used by a plan type, all ok.  tail1 h15/h16/h17 are used by no current plan type (not checked).
No sign-off record, count or kit_wave.json entry was changed.

# PR #367 review, head 35ab2dbce8586c23fd6c37e76a1a16f740f8a097 -- APPROVE (one expectation corrected)

Files: pin_track.py (named_after, _NAME_BOUNDARY = "_."), test_pin_track.py. 64 tests pass (path-limited archive).

Probes (master_of, only-MACRO fallback):
- UNJUDGED as wanted: ot_s81sl_xrt1 vs MACRO ot_s81sl_xrt10 (file ot_s81sl_xrt10.lef); ot_hdc_v41x_attn_tr_x vs MACRO ..._xy; ot_s81sl_xrt1 vs MACRO views_a in ot_s81sl_xrt10.lef; also ot_a vs ot_a2 and ot_a-1.
- STILL JUDGED: xoff0 / xoff8 / xoff16 / xoff24, ..._xoff0__h8_1119, ot_attn_x with file ot_attn_x.lef, ot_a.v2.lef.
- CORRECTION: ot_hdc_v41x_attn_tr_x vs MACRO ot_hdc_v41x_attn_tr_x_x16_bb is still JUDGED. It is "module + _ + suffix", the same shape as _xoff8, so no boundary rule can separate them; only a different module with that exact name in the same plan pointing at this LEF would be mis-judged (needs a plan error). My #366 probe list over-claimed on x16_bb. Not a defect of the PR.
- Digits or '-' after the module: refused (ot_a2, ot_a-1). The repo's 6 module/lef pairs (ot_s81dv_eng_finish, ot_s81dv_norm_finish, ot_s81sl_capc5r, egg, egn, xrt1) all keep named_after True on their file name (plain <module>.lef), so none turns unjudged; hub plan module names and view names beyond the repo fixtures were not enumerated by me. A view named <module>-<n> or <module><digit> would now be unjudged (WARN only, kit preflight is the blocking gate).
- Mutants: no boundary check, startswith dropped, boundary True: RED; boundary narrowed to "_" only: RED (the .lef case). SURVIVOR: dropping `len(name) == len(mod)` stays green: unreachable for MACRO names (master_of takes `mod in masters` first) and file names carry an extension; equivalent.

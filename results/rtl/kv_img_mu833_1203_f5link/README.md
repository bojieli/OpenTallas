# KV die boot image of record: MU frame F=5 on the link calendar (KV-CAL2-I, 2026-12-03)

Successor of `results/rtl/kv_img_mu833_1203_vreq` (see its SUPERSEDED.md). Same bind, VREQ atomicity, PV issue phase,
F=5, H 1,467,195, rates (latency user 4,089.4, aggregate 6,543.1 tok/s).

Why: the old frame was compiled with priced model op windows. Against the pair link calendar of the same build the
compute die issued o_proj at layer edge 2199 before the KV RESULT was visible (2738), and the stream unit was double
booked. This frame is compiled with `OT_KV_MU_LINK_WINDOWS=1` (the link calendar's op windows and L0 front).

Delta (`diff_vs_vreq.json`): 8 target1 GAP words, target3 leave 288090 -> 291538 and deadline 293441 -> 296889, and the
boot bundle frames / digests of those two targets. Everything else is byte-identical. The same flow with the flag off
reproduces the old record's targets exactly.

Host schedule: the filler token starts change to 2041 / 311504 / 620967 (were 286734 / 873612 / 1460490). They are not
image words; whoever starts tokens must play these.

Compute die: needs the calendar in `link/dv`. It is the KV-CAL-B `candidate_link` frame with the leaf ROM timed from
the leaf anchor (user 0 L0 face start, edge 1627; KV-CAL2-H, main 41d42dad56a). program.memh, receipt.json and user0_face_starts.json are byte-identical to
`results/rtl/qc_cal_mu833_1203_f5/candidate_link`; leaf_rom.memh and its viamap differ. Do not use that committed leaf ROM.

Verdicts: token gate PASS (static recheck, MU471 boot ABI, DIECFG AGES96, AGES0 lockstep, cross-die link check);
tb_mu_kv_boot PASS (4,064 event edges, 16 tokens); mutants kb_sealwrong / kb_u0gap / kb_collide / kb_gapnot FAIL for
their own faults; old GAP words against the new event list FAIL; equality 144/144 GAP words, 288 stage begins, 4,032
layer commands; link and unit checks PASS (`link_check.json`); the old record FAILS the same check
(`link_check_image_of_record_before.json`).

Rebuild: `build.sh` then `gate.sh` (epyc10 paths; compiler overlay on the sealed C3 source tree).

Not verified: compute-die RTL playback of the link calendar (harness under repair, KV-CAL2-H); a compute-die starter for
filler token-run link slots and filler embedding fill (open, KV-CAL-C); the private CALR calendar of the bound compute
die (QC / TOKEN lane); no die-level or pair co-simulation; no physical build.

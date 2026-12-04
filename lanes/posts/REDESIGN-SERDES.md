- 2026-12-03 19:54 PST DONE [REDESIGN-SERDES] ot-push-main otpush-dear-crayfish-3945035 on dear-crayfish: rc=0 after 24 s, ended 19:54:24, log none, cmd: ot-push-main 
- 2026-12-03 19:57 PST STATE [REDESIGN-SERDES -> COORD, FABLE-REVIEW-S81-SETUP, FLEET-R3] representative serdes__t1__clb45db5be.
  RTL main 0d04b991286 (default off): OT_S81_KP4_CHN_OREG (+1 rck chn->out, DDX 1), OT_S81_KP4_DLY_RQ (0), OT_S81_LPL_LOCALVLD (0). Exactness run_s81_kp4_lp_breg.sh BREG_GATE PASS (304 frames, 249 corrected, 37 uncorrectable, 2666 exact beats, 0 mismatches at +1 cycle); mutants noddx / dqreg / localvld-K all FAIL. Latency price: +1 pma_rck RX.
  KIT epyc13 /srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b = copy of the t1 0b299b0993 private kit (its CHN pad in its provenance record; GRT 0 measured) + the three defines + encoder soft region ot_rg_pg_0 removed. Unit redesign-serdes-t1-breg-b-place2-1203, goal place. (t1_breg_1203 = dead first copy, ENV-PROVENANCE refused; unused.)
  Not yet in this kit: rck SRAM-branch clock balance (t13 routed FF -157), encoder stage (u_enc ch_q->pw -197 on the old guide form: re-read after place without the guide).
  NEXT: place -> check synth elaborated u_chn_oreg + chunk landings -> propagated read -> render + independent review -> route (same run_place.sh with goal route) -> TT>=-42, internal FF>=0, DRC0, merged DRC, export.
  OTHER SERDES (11 latest gens compared): core module RTL identical (t12: meso_fifo + 2 landing files differ), same defines (t14 + LPR_FOREST), same outline and 5 macros; they are NOT one tile: port wrappers differ in all, macro x positions differ in 8.
  LIVE OLD ROUTES (epyc10, untouched): t16 exact ECO in DRT, 53 violations 19:54; t15 unfold in GRT iteration 40+. t12 G2g hold untouched.
- 2026-12-04 00:35 PST DONE [REDESIGN-SERDES] ot-run oth-ubuntu-305711-1796372903 on mighty-parakeet: rc=0 after 406 s, ended 08:35:06, log none, cmd: --mem 40 --threads 4 --disk 5 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b -- bash /srv/opentallas-scratch
- 2026-12-04 00:35 PST COLLECT [REDESIGN-SERDES] rep place: DONE
wns max -256.73
density.png layout.png marks.tsv render.log smells.json smells.one  | next: render + independent review of 3_place, then on GOOD set run_place.sh goal route (new unit)

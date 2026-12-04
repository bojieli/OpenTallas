# Filler-user path on the Qwen ROM compute die: RTL design (KV-COSIM, 2026-12-03; design only, nothing built)

Finding it answers (verdict.json, this directory): on the bound RTL a filler user (1..3) gets native COMMANDS only.
Per filler token 0 of 36 attention ops have a face L run or a D2D start; the face has one T, one L, one E playhead, one
token/position register and one D2D sequencer with users tied to 0. Separately the dies are compiled to different token
periods (compute face T calendar and both D2D sequencers 293,376; KV layer programme of the image of record 293,439) and
the bound face core sets cal_exp but never compares it, so the 63-edge-per-token drift raises no face fault.

## Honest rates
| state | system tok/s | status |
|---|---|---|
| now, multi-user | latency user only; fillers 0 | 6,543.1 (F=5) and 10,223.6 (F=2) are compiled only |
| now, single user | 4,089.4 at T 293,439, or 4,090.3 at T 293,376 | needs ONE period on both dies (item P); the two committed images disagree |
| after items P, A-E, F=5 frame | up to 4,089.4 + 3 x 817.9 = 6,543.1 | ceiling: the frame must be recompiled with the new bookings (L/E playheads, per-user sequencer runs, row occupancy, token return); if it does not fit, F=6 = 6,134.1 |
| after, F=2 | up to 10,223.6 | additionally needs the emb_wait lever proven on the real matrix unit; not claimed |

## Items (A-E behind one opt-in parameter MU_FSLOT, default 0)
P. One period authority. Compile the compute T calendar, the pair D2D image (PERIOD, FIRST_TOKEN, ADM) and the KV
   programme from one T; the image build refuses H != F x T or T != D2D_TOKEN_PERIOD; restore the cal_exp/seg_exp
   comparison against the sequencer start in qfd_sys_face_lctx3_core (legacy qfd_sys_face.sv:559 has it) as a sticky
   cal_fault. This is a single-user correctness item and does not depend on MU_FSLOT.
A. Filler start leaf (glue partition, beside the face, closed face core untouched): the OPSEG leaf form, same anchor
   and frame counter, a frame-periodic list of {t, user, kind, stage}: per filler token 1 token-run start (E + link
   run) and 36 layer starts (L + link start) = 37 x 3 = 111 entries per frame.
B. Face playheads: NU-1 more read playheads on the existing L image and one more on the E image (the images are
   register tables; a playhead is an index + countdown), started by A. Their events OR into the registered q_slot /
   kv_word_slot / visibility / complete / emb_* outputs with a registered slot_user[1:0]. Sticky fault when two
   playheads raise the same output on one edge.
C. D2D: per-user sequencer playheads over the same TX/RX images in qfd_sysface_cseq_single, started by A, driving
   cal_user_tx/rx, which the bound master qfd_d2d_static_ovl_sf7_obs1 still has (today constant 0). The KV-end
   sequencer gets the same list.
D. Filler token identity and return: per-user token/pos/epoch at the face (ctlm already banks tok_b/pos_b; about
   110-200 flops), a per-user RESULT record, and a filler context start on the KV die (qkd_embedding_ctx_start accepts
   a nonzero user; qkd_kvs_emb_rope user ports driven instead of constant 0).
E. Embedding row: keep the one row (at most one live row in the frame) and fill it per token from the token-run
   start of A. Compiler fix: a filler LOCAL EMB start is today compiled 1,164,738 edges before its own token; it must
   sit after that token's row lands. qkd_embedding_static_core_store.sv:35 (token/epoch/complete check) stays the guard.
Physical: changes QC glue, tt_ctlm, native59 wiring and the KV embedding/sequencer types; those re-sign. Lists are ROM
or boot data.

## Exactness argument (to be discharged by the gates below, not yet run)
1. Off: every addition sits in `if (MU_FSLOT != 0)` generate blocks; at 0 the elaborated netlist is the as-built one
   (formal equivalence of each touched module at MU_FSLOT 0; pinned records byte-identical).
2. User 0 with the feature on: user 0 events still come from the unchanged T/L/E playheads and sequencer. Added
   playheads only OR onto outputs; the compiler proves (and B/C fault on) that no added event shares an edge with a
   user-0 event of the same output, so the user-0 every-edge trace equals the NU 1 reference (lockstep, control C2).
3. Fillers: a filler token plays the same L/E image and the same native command programme, relative to its own layer
   starts, as user 0; no arithmetic unit, rounding point or reduction order changes (class A). State is per user (KV
   row 64 + l + 256u, epoch {seq14,u}, tok/pos bank). Every shared unit (matrix, stream unit, q bank, link lanes,
   embedding row) is held by one user for a compiled window (nested-interval exclusivity checks, main 2ce699bd4f5), so
   each unit sees for a filler token the operand sequence of a single-user run of that token with that KV history.
   Hence each user is bit-identical to the single-user golden.
Gates before any default: MU_FSLOT 0 equivalence; this pair bench with fillers 3 x 36 served and C1-C4 passing;
one filler token bit-exact against golden on a production-shape element with the real provider and ROM tile field;
collision / late / wrong-user mutants fail on their own sticky fault; token gate and tb_mu_kv_boot on the regenerated
image; RTL-measured rate within 10% of the compiled frame; TT 833 ps setup / FF hold in context.

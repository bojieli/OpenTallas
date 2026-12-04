# KV die boot image + pair image at ONE token period (KV-PERIOD, 2026-12-03)

Successor of `results/rtl/kv_img_mu833_1203_f5link` (see its SUPERSEDED.md). Same source tree, bind and frame compiler.

Why: the pair ran on three D2D images. The compute face sequencer was built on `d2d_cal_image_qc_pair.svh` (period
293,376, first token 1357, pad 150), the superseded record's KV programme on its own `d2d_cal_image.svh` (293,376,
first token 1334, compute seam 2,2,2,3,2,2, pad 133), and the frame (KV programme starts, compute command calendar) on
T 293,439. As bound, user 0 was served 36/360 with no face fault (`results/rtl/kv_cosim_mu_1203`).

This record: one profile and one period for every consumer.
- Profile = the pair image the dies bind (`tools/qwen_split/qc_pair_image_gen.sh`): compute seam 7,7,7,8,8,8, KV seam
  95,95,93,93,93,77,77, HEAD_PREP 21, CAL_OFS -8, COMPUTE_RECORD_TXD 18, host 158, emb 152.
- Attention service pad 152 = the need of this bind on that profile (`service_pad.json`). The bound image had 150:
  two edges short for this bind, so the C RX and K TX calendar images change too, not only the period.
- T = 293,439 = the frame compiler's T, H = 1,467,195 = 5 x T. The link calendar's own token path is
  293,256 edges and idles up to T. The old 768-edge padding (two-clock HBM beat) does not apply: this die
  compiles on the common 833 ps clock (`static.json` ticks 625/625, beat_cycle 1, all launches legal).
- `run_mu833.sh` now learns the frame T, regenerates the pair image at it and refuses the build (exit 4) when the
  image period, the KV programme's link period and the frame T differ or H != F x T (`period_first_pass.txt` is the
  first-pass mismatch it corrected).

Consumers: `d2d_cal_image.svh` is byte-identical to `rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh`
(compute `u_cseq` netlist constants); `kv_dcal.profile.json` = its K half =
`physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_onet_1203` (KV calendar ROM content); `link/dv` = compute command
calendar at the same T. `check.json`: `tools/qwen_static_schedule/xdie_period_check.py` PASS (it FAILS on the superseded
state: `results/rtl/kv_period_1203/check_before.json`). `diff_vs_f5link.json` lists every changed constant and target.

Rates: single user 4,089.4 tok/s (1.2e9 / T; unchanged). The 4-user numbers in `price.json` are COMPILED ONLY: the
bound compute die serves no filler attention op; multi-user is deferred (owner 12-03).

Verdicts (`bench/gates_verdicts.txt`, run for real on this image): token gate PASS (static recheck, MU471 boot ABI,
DIECFG AGES96, AGES0 lockstep, cross-die link check); tb_mu_kv_boot PASS; mutants kb_sealwrong / kb_u0gap / kb_collide /
kb_gapnot FAIL on their own faults; the superseded record's GAP words against this event list FAIL; frame equality,
link calendar and unit windows PASS.

Rebuild: `build_root.sh` (source overlay; it also reproduces the superseded record byte for byte), `build.sh`, `gate.sh`
(epyc10 paths).

Not verified here: the pair co-simulation (see `results/rtl/kv_period_1203`); the compute face L / E calendars and
QSLOT bookings (no production face image of this frame is committed; the co-sim bench books them); which calendar
profile the live KV plan binds; no die-level simulation; no physical build or re-sign of any type.

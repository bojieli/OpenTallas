#!/bin/bash
# hold_after_tt.sh (HOLD-AFTER-TT 11-17, COORD from FABLE-FIX-QC-N): the GRT-stage order setup repair FIRST, hold repair AFTER it.
# Measured on 20 routed QC L2 kits: the FF GRT hold repair ends at ~0 and the post-GRT gate a few lines later reads -23..-31 ps, because the
# TT setup repair (tt_setup_repair.tcl, grt mode) runs after the hold repair and spends its margin.  This step (default ON since
# HEAD-HOLDFLIP-R1 11-29: config.mk OT_HOLD_AFTER_TT = 1 unless the gen env sets OT_HOLD_AFTER_TT=0; kits with an FF hold margin and
# tt_setup_repair.on grt|both) runs after that TT repair: the TT-repaired DB goes through the kit's own FF GRT
# hold step once more ($MF grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=$HM, every kit hook and the OT_HOLD_SETUP_GUARD_PS guard in it), then
# keep-or-restore on the gate's own numbers (postcts_gate.tcl, GRT RC): keep only when FF INTERNAL (reg -> reg) hold wns improved and TT setup wns did not fall
# below its value before the step by more than OT_HOLD_AFTER_TT_SETUP_TOL_PS (0.5).
# Restore (RESTORE verdict, failed step, failed measure, TERM/INT/HUP) puts back 4_cts.odb, 5_1_grt.odb AND every GRT sidecar the re-run
# rewrites (route.guide*, 5_1_grt.* segs / sdc / resid_allow / ndr tables; files the re-run added are removed), so DRT never pairs the
# pre-step DB with the discarded DB's guides (HEAD-HOLDFLIP-R1 Fable review B1/B2/N1/N2).  A backup that fails to copy skips the step.
# The keep decision is the keep script's own exit status (B1: `| tee; k=$?` read tee's status, so a RESTORE verdict was kept).
# env: M, MF (make commands of run_kit.sh), HM (hold margin); OT_HAT_WORK (default /work, tests only).  Always exits 0; every decision is
# one OT_HOLD_AFTER_TT line.
W=${OT_HAT_WORK:-/work}
R=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1)
G=$R/5_1_grt.odb; C=$R/4_cts.odb; S=$W/hat_snap
MF=${MF:-$M}
if [ -z "$R" ] || [ ! -s "$G" ] || [ ! -s "$C" ]; then echo "OT_HOLD_AFTER_TT SKIP no 5_1_grt.odb / 4_cts.odb"; exit 0; fi
measure() {   # $1 odb, $2 tag -> writes $W/hat_$2.txt "hold setup"
  for c in TT FF; do
    OT_POSTCTS_BAND_GATE=0 OT_POSTCTS_GRT=1 OT_CORNER=$c ODB="$1" openroad -exit "$W/postcts_gate.tcl" > "$W/hat_gate_${2}_$c.log" 2>&1 || return 1
  done
  W="$W" python3 -I -c 'import json,os; w=os.environ["W"]; t=json.load(open(w+"/postcts_gate_tt.json")); f=json.load(open(w+"/postcts_gate_ff.json")); print(f.get("hold_wns_internal_est_ps", f["hold_wns_est_ps"]), t["setup_wns_est_ps"])' > "$W/hat_$2.txt"
}
sidecars() {  # GRT outputs beside 5_1_grt.odb that the re-run rewrites (5_1_grt-failed.odb is history, not an input of DRT)
  for f in "$R"/5_1_grt* "$R"/route.guide*; do
    [ -f "$f" ] || continue
    case "${f##*/}" in 5_1_grt.odb|5_1_grt-failed.odb) ;; *) echo "$f" ;; esac
  done
}
if ! measure "$G" before; then echo "OT_HOLD_AFTER_TT SKIP measure failed (hat_gate_before_*.log)"; exit 0; fi
mkdir -p "$S" && rm -f "$S"/* "$S"/.list
ok=1
cp -p "$G" "$W/5_1_grt_pre_hat.odb" && cmp -s "$G" "$W/5_1_grt_pre_hat.odb" || ok=0
cp -p "$C" "$W/4_cts_pre_hat.odb" && cmp -s "$C" "$W/4_cts_pre_hat.odb" || ok=0
for f in $(sidecars); do { cp -p "$f" "$S/" && cmp -s "$f" "$S/${f##*/}"; } || ok=0; echo "${f##*/}" >> "$S/.list"; done
if [ $ok != 1 ]; then echo "OT_HOLD_AFTER_TT SKIP backup copy failed (disk?): 5_1_grt.odb unchanged"; exit 0; fi
restore() {   # $1 keep | restore; nonzero when a copy back fails
  local r=0 f
  cp -p "$W/4_cts_pre_hat.odb" "$C" || r=1
  [ "$1" = keep ] && return $r
  for f in $(sidecars); do grep -qxF "${f##*/}" "$S/.list" 2>/dev/null || rm -f "$f"; done
  while read -r f; do [ -n "$f" ] && { cp -p "$S/$f" "$R/$f" || r=1; }; done < <(cat "$S/.list" 2>/dev/null)
  cp -p "$W/5_1_grt_pre_hat.odb" "$G" || r=1
  return $r
}
say() { echo "$1" | tee -a "$W/hold_after_tt.log"; }
done_restore() { if restore restore; then say "OT_HOLD_AFTER_TT RESTORE $1: 5_1_grt.odb + GRT sidecars unchanged"; else say "OT_HOLD_AFTER_TT RESTORE-FAILED $1: copy back failed, pre-step DB in $W/*_pre_hat.odb + $S"; fi; }
trap 'trap "" TERM INT HUP; done_restore "interrupted"; exit 0' TERM INT HUP
TS=${OT_HOLD_TWOSCENE:-0}; grep -q '^export OT_HOLD_TWOSCENE = 1' "$W/config.mk" 2>/dev/null && TS=1
if [ "$TS" = 1 ]; then
  # TOOL-HOLD2 (knob OT_HOLD_TWOSCENE=1 in the env or config.mk, default off): ONE session with TT setup + FF hold scenes on the GRT parasitics (tt_setup_repair.tcl,
  # hold-only repair, -setup_margin = the TT setup slack a hold buffer must leave: negative-setup paths get no buffer); the tcl rejects (exit 6,
  # no DB) when TT setup wns / tns fall.  The old FF-only re-run below cannot see TT setup (t74 -182.60 -> -280.53).
  rm -f "$R/route.guide.h2" "$G.h2"
  OT_HOLD_TWOSCENE=1 OT_TT_SETUP_RC=grt OT_TT_SETUP_GUIDE="$R/route.guide.h2" OT_CTS_MULTISCENE_HOLD_MARGIN=$HM ODB="$G" OUT="$G.h2" \
    openroad -exit "$W/tt_setup_repair.tcl" > "$W/hold_twoscene.log" 2>&1; rc=$?
  grep -h 'OT_HOLD2' "$W/hold_twoscene.log" | tail -3 | tee -a "$W/hold_after_tt.log"
  if [ $rc != 0 ] || [ ! -s "$G.h2" ]; then rm -f "$G.h2" "$R/route.guide.h2"; trap '' TERM INT HUP; done_restore "two-scene step rc $rc (hold_twoscene.log)"; exit 0; fi
  mv -f "$G.h2" "$G"; [ ! -s "$R/route.guide.h2" ] || mv -f "$R/route.guide.h2" "$R/route.guide"
else
cp "$G" "$C"; rm -f "$G"
OT_VCLK_CORNER=ff $MF grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=$HM > "$W/hold_after_tt_grt.log" 2>&1; rc=$?
if [ $rc != 0 ] || [ ! -s "$G" ]; then trap '' TERM INT HUP; done_restore "grt step rc $rc (hold_after_tt_grt.log)"; exit 0; fi
fi
if ! measure "$G" after; then trap '' TERM INT HUP; done_restore "measure failed after the step"; exit 0; fi
TOL=${OT_HOLD_AFTER_TT_SETUP_TOL_PS:-$(sed -nE 's/^export OT_HOLD_AFTER_TT_SETUP_TOL_PS[[:space:]]*=[[:space:]]*([-0-9.eE+]+).*/\1/p' "$W/config.mk" 2>/dev/null | tail -1)}
KL=$(python3 -I "$W/hold_after_tt_keep.py" "$W/hat_before.txt" "$W/hat_after.txt" "${TOL:-0.5}"); k=$?
trap '' TERM INT HUP
say "$KL"
if [ $k = 0 ]; then
  restore keep || say "OT_HOLD_AFTER_TT KEEP: 4_cts.odb copy back failed (4_cts_pre_hat.odb holds it)"
else
  done_restore "keep script rc $k"
fi
exit 0

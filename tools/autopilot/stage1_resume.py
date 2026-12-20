#!/usr/bin/env python3
"""stage1_resume.py -- ONE line: restart an existing kit with the stage-1 knobs from its last good stage (STAGE1-PROFILE 12-06; COORD /
LEAF-REG / KV-RESET: kits sat 1071 iterations in the CTS repair loop and 14 h in GRT hold repair; a hand edit of config.mk is refused by
ENV-PROVENANCE and private-spec --resume-from re-binds for many minutes).

    python3 -I stage1_resume.py KIT [--unit OTH_UNIT] [--from cts|grt|route] [--mem GB] [--threads N] [--launch]

What it does (config.mk and every other kit input stay byte-identical, so no provenance record changes and no bind / gen is redone):
  1. writes <KIT>/../run_kit_stage1.sh = the kit's own runner (<KIT>/../run_kit.sh) with the stage-1 switch applied
     (stage1_runner below: the same edits gen_phys.RUN_KIT carries since 12-06): no OT_TOOLPLACE_CTS_REPAIR loop (SKIP_CTS_REPAIR_TIMING=1),
     no tt_setup_repair (cts / grt), no FF hold gate, no OT_PREGRT_FF_HOLD, no FF GRT hold margin / hold_after_tt, GRT with
     SKIP_INCREMENTAL_REPAIR=1, no GRT timing policy stop, no LEC, no merged DRC, no timing sign-off, no per-stage layout render
     (OT_LAYOUT_RENDER=0 unless set: KV-RESET measured 420 s of a 3,600 s budget after GRT on a 498,577-cell kit, blocking the next stage);
     a core-kit runner (gen_core_kit_kv.py: KV ECTLK ...) gets the matching edits (CORE_EDITS);
  1b. --set KEY=VAL (repeatable, needs --from): the ONE sanctioned config change of a resumed kit.  Accepted when the variable is first read at
     or after the restart stage (kit_resume.RUNNER_VARS / VAR_STAGE, then SET_STAGE here; unknown = synthesis input = refused), written into
     config.mk with the file mtime kept (no rebuild of earlier stages, RESYNTH-GUARD silent), old file kept beside the kit, and recorded as
     "config changed after stage X: KEY=VAL" in KIT/stage1_config_changes.jsonl + STAGE1_ADVISORY.log.  Example (GRT-0116 residual):
       stage1_resume.py KIT --from grt --set OT_GRT_ALLOW_CONGESTION=1 --launch
     Stage 1 also raises the runner's own one-time GRT-0116 retry (grt183_make.sh, -allow_congestion) to residuals <= 999 (OT_GRT_RESID_MAX; overflow >= 1,000 never routes, OVERFLOW-STOP).
  2. --from STAGE writes KIT/.resume_from (the runner's own in-place resume then starts no later than STAGE; without it the newest valid
     stage result is reused: kit_resume.py auto);
  3. prints (default) or with --launch runs through ot-run on THIS host, --dir KIT (the queued client protects the kit dir):
       bash run_kit_stage1.sh KIT route MEM THREADS;  stage1_backfill.py run KIT --local
     With --unit the old unit is stopped (ot-heavy-stop) right AFTER the new client is queued and BEFORE its admission: the kit dir is
     never unattended (the queued client names it), never run twice, and the old unit's memory does not block the new job.
     The last step writes the stage-1 record (short scan + PG connectivity) with the current signoff.py and spools the tier ROUTED export.
A kit generated since 12-06 already runs this way: it needs no resume tool, only a plain restart of its run_kit.sh.

STAGE 2 (timing, after the stage-1 export; OWNER rule 1: never before it; refused until KIT/stage1*/signoff.json says tier ROUTED, --force skips):
    python3 -I stage1_resume.py KIT --stage 2 [--mem GB] [--launch]                (--mode eco, the default)
  a resume FROM THE ROUTED DATABASE: the timing sign-off of the existing 6_final.odb (new record KIT/signoff_stage2_<ts>/), and when it is not
  SIGNED the late-stage ECO loop on that database (tools/die_plan/eco_loop.py --owner-override: post-route repair_design / repair_timing
  -setup / -hold on extracted parasitics, incremental route of the touched nets, sign-off of the pass dir KIT/eco_<ts>).  KIT/run (the
  exported stage-1 database) is not rewritten.
    python3 -I stage1_resume.py KIT --stage 2 --mode cts [--from cts] [--launch]
  the old full flow (hold / setup repair in CTS / GRT, new detail route) from the kit's CTS database; it REPLACES the routed database.
"""
import argparse
import re
import os
import shlex
import socket
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
G = r'[ -z \"\$OT_S1\" ] && '
SWITCH = ('# STAGE1-PROFILE (stage1_resume.py): stage 1 = route + short scan + PG + export only; OT_STAGE=2|3 restores the full flow\n'
          'S1=1; ST=$(head -1 "$K/stage" 2>/dev/null); ST=${OT_STAGE:-${ST:-1}}; case "$ST" in 2|3) S1=;; esac; [ "${GOAL:-}" != post ] || S1=\n'
          'if [ -n "$S1" ]; then echo "STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run" | tee -a "$K/STAGE1_ADVISORY.log"; echo "STAGE1-PROFILE: LEC is stage 3" > "$K/lec_preplace.off"; fi\n')
# (required, old, new): text edits of a generated run_kit.sh
EDITS = (
    (True, 'LECA=\nif { [ "${OT_LEC_ASYNC:-1}" != 0 ]', 'LECA=\n' + SWITCH + 'if [ -z "$S1" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ]'),
    (True, '-e HUID=$(id -u) -e HGID=$(id -g) "${LEC_MATCH_DOCKER[@]}"', '-e HUID=$(id -u) -e HGID=$(id -g) -e OT_S1="$S1" -e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}" -e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}" "${LEC_MATCH_DOCKER[@]}"'),
    (False, 'if [ -z "$LECA" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ]', 'if [ -z "$S1" ] && [ -z "$LECA" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ]'),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/lec_async.sh ] && {''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/lec_async.sh ] && {'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/lec.py ] && { [ -f /work/lec_async.on ]''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/lec.py ] && { [ -f /work/lec_async.on ]'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/lec.py ] && [ ! -f /work/lec_preplace.off ] && [ ! -f /work/lec_async.on ]''',
     r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/lec.py ] && [ ! -f /work/lec_preplace.off ] && [ ! -f /work/lec_async.on ]'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/hop_census.on ] && {''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/hop_census.on ] && {'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/postplace_setup_stop.on ] &&''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/postplace_setup_stop.on ] &&'''),
    (True, r'''SKIP_CTS_REPAIR_TIMING=\$(grep -q '^export OT_TOOLPLACE_CTS_REPAIR = 1' ''', r'''SKIP_CTS_REPAIR_TIMING=\$(''' + G + r'''grep -q '^export OT_TOOLPLACE_CTS_REPAIR = 1' '''),
    (False, r'''    if [ \$rc = 0 ] && [ -z \"\$G5X\" ] && [ -f /work/tt_setup_repair.tcl ] && grep -Eq '^(cts|both)' ''',
     r'''    if [ \$rc = 0 ] && ''' + G + r'''[ -z \"\$G5X\" ] && [ -f /work/tt_setup_repair.tcl ] && grep -Eq '^(cts|both)' '''),
    (False, r'''    if [ \$rc = 0 ]; then C=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); S=\$(ls''',
     r'''    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ]; then C=\$(ls /work/run/results/asap7/*/base/4_cts.odb 2>/dev/null | head -1); S=\$(ls'''),
    (False, r'''&& grep -q '^export OT_PREGRT_FF_HOLD = 1' /work/config.mk; then''', r'''&& ''' + G + r'''grep -q '^export OT_PREGRT_FF_HOLD = 1' /work/config.mk; then'''),
    (True, r'''  HM=; if [ \$rc = 0 ] && [ ! -f /work/HOLD_SKIPPED_SETUP ]; then''', r'''  HM=; if [ \$rc = 0 ] && ''' + G + r'''[ ! -f /work/HOLD_SKIPPED_SETUP ]; then'''),
    (True, r'''      if grep -q '^export OT_GRT_NONPORT_HOLD = 1' /work/config.mk; then \
''', r'''      if [ -n \"\$OT_S1\" ]; then echo 'STAGE1-PROFILE GRT without hold / setup repair (SKIP_INCREMENTAL_REPAIR=1; timing is stage 2)' | tee -a /work/STAGE1_ADVISORY.log; \$M grt SKIP_INCREMENTAL_REPAIR=1 OT_GRT_NONPORT_HOLD=0; rc=\$?; \
      elif grep -q '^export OT_GRT_NONPORT_HOLD = 1' /work/config.mk; then \
'''),
    (False, r'''    if [ \$rc = 0 ]; then python3 -I /work/legacy_gate.py /work grt; rc=\$?; \
''', r'''    if [ \$rc = 0 ] && [ -z \"\$OT_S1\" ]; then python3 -I /work/legacy_gate.py /work grt; rc=\$?; \
'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/core_infra_post.v ] && [ -f /work/lec.py ]; then''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/core_infra_post.v ] && [ -f /work/lec.py ]; then'''),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/merged_gds_drc.py ] && {''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/merged_gds_drc.py ] && {'''),
    (False, r'''  if [ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh wait''',
     r'''  if ''' + G + r'''[ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh wait'''),
    (True, '''if [ $rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then
  SO="$K/signoff";''', '''if [ $rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then
  if [ -n "$S1" ]; then echo "STAGE1-PROFILE: timing sign-off not run (stage 2); the stage-1 record follows (stage1_backfill.py)"
  else
  SO="$K/signoff";'''),
    (True, '''  grep -E '^SIGNOFF|^  - ' "$SO.log" | head -12
fi
''', '''  grep -E '^SIGNOFF|^  - ' "$SO.log" | head -12
  fi
fi
'''),
)


# the CORE-kit runner (gen_core_kit_kv.py / core_flow.py run_kit.sh, e.g. KV ECTLK q0..q3): a different, shorter template
CORE_EDITS = (
    EDITS[0],
    (True, '-e HUID=$(id -u) -e HGID=$(id -g) -w /OpenROAD-flow-scripts/flow "$IMAGE"', '-e HUID=$(id -u) -e HGID=$(id -g) -e OT_S1="$S1" -e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}" -e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}" -w /OpenROAD-flow-scripts/flow "$IMAGE"'),
    (False, r'''  if [ \$rc = 0 ] && [ -f /work/lec_async.sh ] && {''', r'''  if [ \$rc = 0 ] && ''' + G + r'''[ -f /work/lec_async.sh ] && {'''),
    (False, r'''  if [ \$rc = 0 ] && [ $GOAL != post ] && [ -f /work/lec.py ] && [ -n \"\$N\" ] && { [ -f /work/lec_async.on ]''',
     r'''  if [ \$rc = 0 ] && ''' + G + r'''[ $GOAL != post ] && [ -f /work/lec.py ] && [ -n \"\$N\" ] && { [ -f /work/lec_async.on ]'''),
    (False, r'''  if [ \$rc = 0 ] && [ $GOAL != post ] && [ -f /work/lec.py ] && [ -n \"\$N\" ] && [ ! -f /work/lec_async.on ]''',
     r'''  if [ \$rc = 0 ] && ''' + G + r'''[ $GOAL != post ] && [ -f /work/lec.py ] && [ -n \"\$N\" ] && [ ! -f /work/lec_async.on ]'''),
    # the FF hold-repair GRT (two-mode or BC) becomes: CTS without repair, GRT without incremental repair
    (True, r'''if [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -n \"\$VF\" ] && { [ $GOAL = finish ] || [ $GOAL = route ]; }; then \$M cts; rc=\$?;''',
     r'''if [ \$rc = 0 ] && [ -n \"\$OT_S1\" ] && { [ $GOAL = finish ] || [ $GOAL = route ]; }; then echo 'STAGE1-PROFILE CTS without repair, GRT without hold / setup repair (SKIP_INCREMENTAL_REPAIR=1; timing is stage 2)' | tee -a /work/STAGE1_ADVISORY.log; \$M cts SKIP_CTS_REPAIR_TIMING=1; rc=\$?; if [ \$rc = 0 ]; then \$M grt SKIP_INCREMENTAL_REPAIR=1 OT_CORE_DRV_REPAIR=0 OT_GRT_NONPORT_HOLD=0; rc=\$?; fi; elif [ \$rc = 0 ] && [ -n \"\$HM\" ] && [ -n \"\$VF\" ] && { [ $GOAL = finish ] || [ $GOAL = route ]; }; then \$M cts; rc=\$?;'''),
    (False, r'''  if [ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh wait''',
     r'''  if ''' + G + r'''[ -f /work/lec_async.sh ] && { [ -f /work/lec_async.on ] || [ -f /work/lec_async.identity ]; }; then bash /work/lec_async.sh wait'''),
    (True, '''if [ $rc = 0 ] && { [ $GOAL = finish ] || [ $GOAL = route ] || [ $GOAL = post ]; } && [ -f "$K/signoff.py" ]; then''',
     '''if [ $rc = 0 ] && [ -z "$S1" ] && { [ $GOAL = finish ] || [ $GOAL = route ] || [ $GOAL = post ]; } && [ -f "$K/signoff.py" ]; then'''),
)


STEPS = ("synth", "floorplan", "place", "cts", "grt", "route")
# first stage that reads a variable, for --set (kit_resume.RUNNER_VARS / VAR_STAGE are consulted first; a variable in none of them is a
# synthesis input = refused)
SET_STAGE = {"OT_GRT_ALLOW_CONGESTION": "grt", "OT_GRT_CONG_ITERS": "grt", "OT_GRT_RESID_MAX": "grt", "OT_GRT_RESID_SINGLE": "grt",
             "OT_GRT_NONPORT_HOLD": "grt", "SKIP_INCREMENTAL_REPAIR": "grt", "OT_HOLD_AFTER_TT": "grt", "OT_PREGRT_FF_HOLD": "grt",
             "OT_LEAF_AFFINITY": "cts", "OT_LEAF_AFF_MAX_S": "cts",        # read only by the POST_CTS hook
             "GPL_TIMING_DRIVEN": "place", "OT_TT_SETUP_REPAIR": "cts", "OT_TOOLPLACE_CTS_REPAIR": "cts", "OT_POSTCTS_SETUP_STOP_PS": "grt",
             # post = changes no stage database: accepted at any restart
             "OT_LAYOUT_RENDER": "post", "OT_LAYOUT_RENDER_TIMEOUT": "post",
             "DETAILED_ROUTE_ARGS": "route", "DETAILED_ROUTE_END_ITERATION": "route",
             # KV-PV2NE 12-16: the plan's clock.tap_group exports (gen_phys.tap_group_exports) are read only at CTS, by
             # clock_taps.tcl / tap_assign_apply.tcl from PRE_CTS_TCL (serdes_cohorts.tcl / s81_vpw_bank.tcl, also CTS, set them
             # themselves).  A stale group (C5 kv3_pv_v6: regex names pd2 / pvg2_p3_49 / register q; the bound RTL has pd3 /
             # pvg2_p3_67 / register r) fails clock_taps.tcl "group has no sinks" after the whole place stage; resume --from cts
             # --set OT_TAP_GROUP_RE= --set OT_TAP_GROUP_FIXED= (empty = no group) keeps the placement.
             "OT_TAP_GROUP_RE": "cts", "OT_TAP_GROUP_FIXED": "cts", "OT_TAP_FIXED_BEFORE_RESET_SPLIT": "cts", "OT_TAP_FOLLOW_RE": "cts"}
ENV_PROV_OLD = '''  if [ $EPR = 14 ]; then echo "FAIL_PREFLOOR $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-500)" | tee -a "$K/FAIL_PREFLOOR"; exit 14; fi
'''
ENV_PROV_NEW = '''  if [ $EPR = 14 ]; then case "${OT_STAGE:-$(head -1 "$K/stage" 2>/dev/null)}" in 2|3) echo "FAIL_PREFLOOR $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-500)" | tee -a "$K/FAIL_PREFLOOR"; exit 14;; *) echo "STAGE1-ADVISORY ENV-PROVENANCE: $(echo "$EPV" | grep -m1 'ENV-PROVENANCE FAIL' | cut -c1-300) (provenance record is paperwork: not a stop in stage 1; OT_STAGE=2 restores it)" | tee -a "$K/STAGE1_ADVISORY.log" >&2;; esac; fi
'''


class KitResumeUnavailable(RuntimeError):
    """kit_resume.py (the single source of the variable -> first-stage table) cannot be imported: never a silent fall back to 'synth'"""


def _kit_resume():
    """kit_resume.py beside this file; python3 -I puts no script directory on sys.path (Python 3.14: the script's own folder is left off), so it is inserted explicitly"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    try:
        import kit_resume
    except ImportError as exc:
        raise KitResumeUnavailable("cannot import kit_resume.py from %s (%s): the variable -> first-stage table is not available, so no --set can be judged" % (HERE, exc))
    return kit_resume


def var_stage(key):
    '''the first stage that reads a config.mk variable; "synth" when unknown.  Raises KitResumeUnavailable when kit_resume cannot be imported'''
    KR = _kit_resume()
    for t in (getattr(KR, "RUNNER_VARS", {}), getattr(KR, "VAR_STAGE", {})):
        if t.get(key) in STEPS:
            return t[key]
    return SET_STAGE.get(key, "synth")


def _idx(stage):
    return len(STEPS) if stage == "post" else STEPS.index(stage)


STACK_KIT_FILES = ("stack13_kit.json", "stack14_kit.json")        # the files kit_preflight.layer_reservation / signoff.stack13_keepout_check key on


def _layer_number(text):
    m = re.fullmatch(r"M(\d+)", str(text or "").strip().strip("\"'"))
    return int(m.group(1)) if m else 0


def _config_value(text, key):
    """the last config.mk value of KEY without a trailing `# comment` and quotes, '' when unset"""
    found = re.findall(r"^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?%s[ \t]*[:?]?=[ \t]*(.*?)[ \t]*$" % key, text, re.M)
    return re.sub(r"[ \t]+#.*$", "", found[-1]).strip().strip("\"'") if found else ""


def stack13_layer_refusal(kit, key, value):
    """-> refusal text for `key=value` on a stack13 / stack14 kit (it has stack13_kit.json / stack14_kit.json, as the preflight decides), else ''.
    * MAX_ROUTING_LAYER raised above the kit's current cap: the PG-stack and tap-pad keepouts of the kit were generated for that cap (pdn.tcl, layers M8..MAX) and preflight
      layer_reservation refuses a kit routing above them; a resume does not regenerate them: regenerate with OT_GEN_STACK13_MAX.
    * MAX_ROUTING_LAYER lowered below M9: fewer layers pass the keepout check, but LAYER-DEFAULT admission refuses a routing build below M9 (default routing stack M1-M9), so it is
      refused here, with that reason.
    * the same value, a lowering to M9 or above, MIN_ROUTING_LAYER and every other variable: not judged here"""
    if kit is None or key != "MAX_ROUTING_LAYER" or not any((Path(kit) / f).is_file() for f in STACK_KIT_FILES):
        return ""
    new = _layer_number(re.sub(r"[ \t]+#.*$", "", str(value)))
    if not new:
        return ("%s=%s is not a literal M<n> on a stack13 / stack14 kit: its layer cannot be judged against the generated keepouts (a `# comment`, `$(VAR)` or any other text is refused); "
                "give the layer as M<n>" % (key, str(value).strip()))
    try:
        cur = _layer_number(_config_value((Path(kit) / "config.mk").read_text(errors="replace"), key))
    except OSError:
        cur = 0
    if new == cur:
        return ""
    if cur and new < cur:
        if new >= 9:
            return ""
        return ("%s=%s: M%d is refused by LAYER-DEFAULT admission (the default routing stack is M1-M9; a routing build below M9 needs a recorded low-stack reason), "
                "so a resume at that layer could not be launched" % (key, value.strip(), new))
    return ("%s=%s raises the routing cap of a stack13 kit above M%s: a resume cannot change the stack13 keepout set (the PG-stack and tap-pad keepouts were generated for the cap "
            "the kit was generated with, and preflight layer_reservation then refuses it); regenerate the kit with OT_GEN_STACK13_MAX=%s" % (key, value.strip(), cur or "?", value.strip()))


def check_sets(sets, start, kit=None):
    '''-> ([(key, value, stage)], [refusal text]): KEY=VAL is accepted when its first-affected stage is at or after the restart stage'''
    ok, bad = [], []
    for item in sets or ():
        k, sep, v = item.partition("=")
        k = k.strip()
        if not sep or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", k) or "\n" in v:
            bad.append("%r is not KEY=VAL" % item)
            continue
        try:
            st = var_stage(k)
        except KitResumeUnavailable as exc:
            bad.append("%s: %s" % (k, exc))
            continue
        why13 = stack13_layer_refusal(kit, k, v)
        if why13:
            bad.append(why13)
            continue
        if start is None:
            bad.append("%s: --set needs --from STAGE (the restart stage)" % k)
        elif _idx(st) < _idx(start):
            bad.append("%s first affects %s, before the restart stage %s: the saved %s result would not match it (restart with --from %s, or regenerate the kit)" % (k, st, start, st, st))
        else:
            ok.append((k, v.strip(), st))
    return ok, bad


def write_sets(kit, ok, start):
    '''write accepted KEY=VAL lines into KIT/config.mk keeping its mtime (make and RESYNTH-GUARD then rebuild nothing earlier), keep the old
    file beside the kit, and record "config changed after stage X: KEY=VAL" in the kit notes (a provenance label, not a failure)'''
    import json
    import time
    cfg = Path(kit) / "config.mk"
    st = cfg.stat()
    text = cfg.read_text()
    bak = Path(str(kit) + ".config.mk.pre_stage1_set")
    if not bak.exists():
        bak.write_text(text)
        os.utime(bak, ns=(st.st_atime_ns, st.st_mtime_ns))
    prev = STEPS[STEPS.index(start) - 1]
    notes = []
    for k, v, vs in ok:
        pat = re.compile(r"^(override\s+)?export\s+%s\s*[:?]?=.*$" % re.escape(k), re.M)
        old = pat.search(text)
        line = "export %s = %s" % (k, v)
        text = pat.sub(line, text, count=1) if old else text.rstrip("\n") + "\n" + line + "\n"
        notes.append(dict(key=k, value=v, first_stage=vs, restart=start, was=old.group(0) if old else None,
                          label="config changed after stage %s: %s=%s" % (prev, k, v), at=time.strftime("%Y-%m-%dT%H:%M:%S%z")))
    cfg.write_text(text)
    os.utime(cfg, ns=(st.st_atime_ns, st.st_mtime_ns))
    with open(Path(kit) / "stage1_config_changes.jsonl", "a") as fh, open(Path(kit) / "STAGE1_ADVISORY.log", "a") as lg:
        for n in notes:
            fh.write(json.dumps(n) + "\n")
            lg.write("STAGE1-RESUME %s (first read at %s; config.mk mtime kept, old file %s)\n" % (n["label"], n["first_stage"], bak))
    return notes


def _apply(text, edits):
    missed, fatal = [], []
    for required, old, new in edits:
        if text.count(old) != 1:
            (fatal if required else missed).append(old.strip().splitlines()[0][:70])
            continue
        text = text.replace(old, new)
    return text, missed, fatal


# S1-RESID-CEILING 12-16: the stage-1 knob VALUES this tool guarantees in a runner it writes.  A runner that already carries OT_S1 takes the
# early-out below. Until 12-16 it kept whatever values its inline form happened to carry -- and 266 drivers on the
# fleet (225 of them in kits whose own failfast_rules.py has no OVERFLOW-STOP clamp) carried OT_GRT_RESID_MAX=5000, the value the owner's
# OVERFLOW-STOP decision replaced with 999 on 12-06 ten hours after it was introduced (a9d80fadf02; overflow >= 1,000 never routes).  Three
# CODEX3-SPINE recut arms did continue a global route at 1125 / 1190 / 1580 overflow into a detailed route on such a kit.  The early-out now
# REPAIRS a stale value and says so, instead of accepting it silently.
S1_ENV_DEFAULTS = {"OT_GRT_RESID_MAX": "999", "OT_LAYOUT_RENDER": "0"}
S1_ENV_RE = re.compile(r'-e (OT_[A-Z0-9_]+)="\$\{\1:-\$\{S1:\+([^}]*)\}\}"')


def s1_env_repair(text, notes=None):
    """Rewrite any `-e KEY="${KEY:-${S1:+V}}"` whose V is not the value this tool writes, appending a note per repair.  -> text"""
    def one(m):
        key, got = m.group(1), m.group(2)
        want = S1_ENV_DEFAULTS.get(key)
        if want is None or got == want:
            return m.group(0)
        if notes is not None:
            notes.append("stage-1 knob %s was %s in the runner, rewritten to %s (the value this tool writes)" % (key, got, want))
        return m.group(0).replace("${S1:+%s}" % got, "${S1:+%s}" % want)
    return S1_ENV_RE.sub(one, text)


def stage1_runner(text, notes=None):
    """Return the stage-1 runner text and the optional/required edits that could not be applied.

    `notes` (a list, optional) receives one line per stage-1 knob value repaired in an already-retrofitted runner."""
    if "OT_S1" in text:
        # Existing stage-1 runners still source the hold adapter through PRE_GLOBAL_ROUTE_TCL.
        # Turn off that adapter for the TT GRT invocation without touching the kit or stage 2.
        skip_grt_repair = r"\$M grt SKIP_INCREMENTAL_REPAIR=1"
        for command in (skip_grt_repair, skip_grt_repair + " OT_CORE_DRV_REPAIR=0"):
            text = text.replace(command + ";", command + " OT_GRT_NONPORT_HOLD=0;")
        return s1_env_repair(text, notes), [], []
    out = _apply(text, EDITS)
    if not out[2]:                                    # old type-kit runner: its ENV-PROVENANCE exit 14 is a line in stage 1 (a --set changes an OT_* export)
        out = (out[0].replace(ENV_PROV_OLD, ENV_PROV_NEW), out[1], out[2])
    if out[2]:                                        # not the type-kit runner: the core-kit runner template
        core = _apply(text, CORE_EDITS)
        if not core[2]:
            return core
    return out


HOOK_GATE = ('# STAGE1-PROFILE (stage1_resume.py): stage 1 = exported detailed routing only; this repair is stage 2\n'
             'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n  puts "%s NOT RUN: stage 1 (stage1_resume.py; OT_STAGE=2 restores it)"\n  return\n}\n')
# post-GRT kit hooks of a core kit that repair timing OUTSIDE the ORFS incremental-repair block (ECTLK q1 end-to-end run 12-06:
# core_drv_repair.tcl ran BECAUSE of SKIP_INCREMENTAL_REPAIR=1 and died EST-0104; core_final_repair.tcl is the two-mode final timing repair)
CORE_HOOKS = ("core_final_repair.tcl", "core_drv_repair.tcl")


def gate_core_hooks(kit, dry=False):
    '''give an old core kit's own post-GRT repair hooks the stage-1 gate new kits have (mtime kept, old file kept beside the kit, recorded).  dry: only name the hooks, write nothing'''
    import json
    import time
    done = []
    for name in CORE_HOOKS:
        f = Path(kit) / name
        if not f.is_file():
            continue
        text = f.read_text()
        if "::env(OT_S1)" in text:
            continue
        if dry:
            done.append(name)
            continue
        st = f.stat()
        bak = Path(str(kit) + "." + name + ".pre_stage1")
        if not bak.exists():
            bak.write_text(text)
            os.utime(bak, ns=(st.st_atime_ns, st.st_mtime_ns))
        f.write_text(HOOK_GATE % name.split(".")[0].upper().replace("CORE_", "OT_CORE_") + text)
        os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns))
        done.append(name)
    if done and not dry:
        with open(Path(kit) / "stage1_config_changes.jsonl", "a") as fh, open(Path(kit) / "STAGE1_ADVISORY.log", "a") as lg:
            fh.write(json.dumps(dict(hooks=done, label="kit hook gated for stage 1 (post-GRT repair): " + ", ".join(done), at=time.strftime("%Y-%m-%dT%H:%M:%S%z"))) + "\n")
            lg.write("STAGE1-RESUME kit hook gated for stage 1 (mtime kept, old file beside the kit as <KIT>.<hook>.pre_stage1): %s\n" % ", ".join(done))
    return done


def find_kit(path):
    '''-> (kit dir, runner) for a kit dir, or for the gen dir above it (one sub-directory with config.mk); runner = run_kit.sh | run_kit_kv.sh beside the kit'''
    kit = Path(path).resolve()
    if not (kit / "config.mk").is_file():
        subs = [d for d in kit.iterdir() if d.is_dir() and (d / "config.mk").is_file()] if kit.is_dir() else []
        if len(subs) != 1:
            return None, None
        kit = subs[0]
    for c in (kit.parent / "run_kit.sh", kit.parent / "run_kit_kv.sh", kit / "run_kit_kv.sh", kit / "run_kit.sh", kit / "run_kit_hbm.sh"):
        if c.is_file():                               # a core kit carries its runner inside the kit (gen_core_kit_kv.py copies run_kit_kv.sh)
            return kit, c
    return kit, None


def fleet_name(node=None, ot_run=None):
    '''the fleet name ot-run knows this host by (its NODE_HOST table: civil-redfish -> epyc10 ...); the hub is "localhost"; else the node name'''
    import ast
    node = node or socket.gethostname().split(".")[0]
    try:
        m = re.search(r"^NODE_HOST = (\{.*?\})", Path(ot_run or HERE.parent / "fleet" / "ot-run").read_text(), re.M | re.S)
        name = ast.literal_eval(m.group(1)).get(node, node) if m else node
    except (OSError, ValueError, SyntaxError):
        name = node
    return "localhost" if name == "intel2" else name


def ssh_ok(name):
    """can this host reach `name` over ssh as ot-run would? (epyc14 cannot ssh at all, not even to itself)"""
    if name == "localhost":
        return True
    try:
        return subprocess.call(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", name, "true"],
                               stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40) == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def local_cmd(cmd, mem):
    """pure: the ot-run command as a job of THIS host under ot-heavy (same payload after --)"""
    return ["ot-heavy", "--mem", str(mem), "--"] + cmd[cmd.index("--") + 1:]


def stage1_recorded(kit):
    '''a stage-1 record with tier ROUTED exists in the kit (written and spooled before stage 2 may replace the routed database)'''
    import glob
    import json
    for p in glob.glob(os.path.join(glob.escape(str(kit)), "stage1*", "signoff.json")):
        try:
            if json.load(open(p)).get("tier") == "ROUTED":
                return p
        except (OSError, ValueError):
            pass
    return None


def stage2_eco_inner(kit, runner, mem, threads, rt):
    '''stage 2 FROM THE ROUTED DATABASE (no re-route of the kit): the timing sign-off of the existing 6_final.odb (the runner's own sign-off
    call), and when it is not SIGNED the late-stage ECO loop on that routed database (eco_loop.py: post-route repair_design / repair_timing
    -setup / -hold on the extracted parasitics, incremental route of the touched nets, sign-off of the pass dir).  KIT/run is not written.'''
    import time
    sys.path.insert(0, str(Path(rt) / "autopilot"))
    import signoff_chain as SC
    so = os.path.join(kit, "signoff_stage2_%s" % time.strftime("%Y%m%d_%H%M%S"))
    sign = " ".join(shlex.quote(c) for c in SC.signoff_only_command(kit, so))
    eco = ("python3 -I %s run --kit %s --signoff %s --runner %s --mem %d --cpus %d --owner-override"
           % (shlex.quote(str(Path(rt) / "die_plan" / "eco_loop.py")), shlex.quote(kit), shlex.quote(so + "/signoff.json"), shlex.quote(runner), mem, threads))
    return ["export OT_STAGE=2 SIGNOFF_DOCKER=${SIGNOFF_DOCKER:-docker}",
            "%s > %s.log 2>&1; grep -E '^SIGNOFF|^  - ' %s.log | head -12" % (sign, shlex.quote(so), shlex.quote(so)),
            "if python3 -I -c 'import json,sys; sys.exit(0 if json.load(open(sys.argv[1])).get(\"verdict\") == \"SIGNED\" else 1)' %s/signoff.json; "
            "then echo 'STAGE2 SIGNED on the stage-1 routed database (no ECO needed)'; rc=0; "
            "else echo 'STAGE2 timing open on the routed database: post-route ECO loop'; %s; rc=$?; fi" % (shlex.quote(so), eco)]


def bound_leaf_affinity(kit, rt=None):
    """LEAF-AFF-LIMIT 12-08, stage 2 with a CTS rebuild: a kit generated earlier carries a leaf_affinity.tcl without the wall
    limit; install the runtime's copy (old file kept, recorded).  -> True when replaced"""
    f = Path(kit) / "leaf_affinity.tcl"
    src = (Path(rt) if rt else HERE.parent) / "die_plan" / "leaf_affinity.tcl"
    if not f.is_file() or not src.is_file():
        return False
    old = f.read_text()
    if "OT_LEAF_AFF_MAX_S" in old or not old.startswith("# GENERATED-COPY"):
        return False
    Path(str(f) + ".pre_limit").write_text(old)
    tmp = Path(str(f) + ".new%d" % os.getpid())     # new inode: a hardlinked checkpoint source is never written through
    tmp.write_text(src.read_text())
    os.replace(tmp, f)
    with open(Path(kit) / "STAGE1_ADVISORY.log", "a") as lg:
        lg.write("STAGE2-RESUME leaf_affinity.tcl replaced by the time-limited copy (old file leaf_affinity.tcl.pre_limit)\n")
    return True


def _stage1_fast():
    """stage1_fast.py beside this file (python3 -I puts no script directory on sys.path)"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import stage1_fast
    return stage1_fast


def plan(kit, unit=None, mem=64, threads=16, goal="route", rt=None, stage=1, mode="eco", priority="die"):
    kit = str(Path(kit).resolve())
    runner = os.path.join(os.path.dirname(kit), "run_kit_stage1.sh")
    rt = Path(rt) if rt else HERE.parent
    inner = []      # the old unit is stopped by main() right after this client is queued (not inside the job: its memory would block the admission)
    if stage == 2 and mode == "eco":
        inner += stage2_eco_inner(kit, runner, mem, threads, rt)
    else:
        if stage == 1:
            s1f = shlex.quote(str(rt / "autopilot" / "stage1_fast.py"))
            # RESEAT-GUARD-BUG 12-15: a kit whose own code can skip a step under OT_S1 is refused, not launched
            inner.append(_stage1_fast().LAUNCH_CHECK.format(s1f=s1f, kit=shlex.quote(kit)))
            inner.append("python3 -I %s apply %s || true" % (s1f, shlex.quote(kit)))
        inner.append("OT_STAGE=%d bash %s %s %s %d %d; rc=$?" % (stage, shlex.quote(runner), shlex.quote(kit), goal, mem, threads))
    if stage == 1:
        inner.append("[ $rc != 0 ] || SIGNOFF_DOCKER=docker python3 -I %s run %s --local" % (shlex.quote(str(rt / "autopilot" / "stage1_backfill.py")), shlex.quote(kit)))
    inner.append("exit $rc")
    # owner rule: die-level jobs run --priority die (admitted ahead of tile gates); ot-run accepts only 'die'; "none" omits it
    prio = ["--priority", priority] if priority and priority != "none" else []
    cmd = ["python3", "-I", str(rt / "fleet" / "ot-run"), "--mem", str(mem), "--threads", str(threads)] + prio + [
           "--hosts", fleet_name(ot_run=rt / "fleet" / "ot-run"), "--dir", kit, "--", "bash", "-c", "; ".join(inner)]
    return runner, cmd


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("kit")
    ap.add_argument("--unit", help="the running oth-* unit of this kit: stopped inside the new job, after admission")
    ap.add_argument("--from", dest="start", choices=("floorplan", "place", "cts", "grt", "route"))
    ap.add_argument("--mem", type=int, default=64)
    ap.add_argument("--threads", type=int, default=16)
    ap.add_argument("--goal", default="route")
    ap.add_argument("--priority", choices=("die", "none"), default="die",
                    help="ot-run --priority (default die, the owner rule for die-level jobs; 'none' omits it). On the local ot-heavy "
                         "fallback (ot-heavy has no flag) it is passed as OT_HEAVY_PRIO=die in the environment")
    ap.add_argument("--launch", action="store_true")
    ap.add_argument("--set", dest="sets", action="append", default=[], metavar="KEY=VAL",
                    help="write KEY=VAL into config.mk (repeatable); accepted only when the variable is first read at or after the --from stage")
    ap.add_argument("--runner", help="the kit's runner when it is not <kit parent>/run_kit.sh or run_kit_kv.sh")
    ap.add_argument("--stage", type=int, choices=(1, 2), default=1, help="2 = the timing pass (hold / setup repair + timing sign-off), after the stage-1 export")
    ap.add_argument("--mode", choices=("eco", "cts"), default="eco",
                    help="--stage 2: eco (default) = timing sign-off of the routed database, then the post-route ECO loop on it when timing is open; "
                         "cts = re-run the full flow from the CTS database (replaces the routed database)")
    ap.add_argument("--force", action="store_true", help="--stage 2 without a stage-1 ROUTED record in the kit")
    a = ap.parse_args(argv)
    kit, src = find_kit(a.kit)
    if a.runner:
        src = Path(a.runner).resolve()
    if kit is None or src is None or not src.is_file():
        print("STAGE1-RESUME REFUSED: %s is not a kit (config.mk, or the gen dir above exactly one) with a runner beside it (run_kit.sh | run_kit_kv.sh); name it with --runner" % a.kit)
        return 2
    repairs = []
    text, missed, fatal = stage1_runner(src.read_text(), repairs)
    if fatal:
        print("STAGE1-RESUME REFUSED: %s is neither a type-kit nor a core-kit runner this tool knows (anchors missing: %s)" % (src, "; ".join(fatal)))
        return 3
    if a.stage == 2:
        if not a.force and not stage1_recorded(kit):
            print("STAGE1-RESUME REFUSED: --stage 2 replaces the routed database and %s has no stage-1 ROUTED record (stage1*/signoff.json); "
                  "run stage 1 / stage1_backfill.py first, or --force" % kit)
            return 4
        if a.mode == "cts":
            a.start = a.start or "cts"
    sets, bad = check_sets(a.sets, a.start, kit)
    if bad:
        print("STAGE1-RESUME REFUSED --set: " + "; ".join(bad))
        return 5
    runner, cmd = plan(kit, a.unit, a.mem, a.threads, a.goal, stage=a.stage, mode=a.mode, priority=a.priority)
    if not a.launch:
        # a dry run is read-only: it reports what --launch would write and writes nothing (config.mk, runner, hooks, advisory log, .resume_from)
        for k, v, vs in sets:
            print("STAGE1-RESUME DRY would set %s=%s in %s (first read at %s)" % (k, v, kit / "config.mk", vs))
        print("STAGE1-RESUME DRY would write the runner %s from %s" % (runner, src))
        for h in gate_core_hooks(kit, dry=True):
            print("STAGE1-RESUME DRY would gate kit hook for stage 1: " + h)
        if a.start:
            print("STAGE1-RESUME DRY would write %s = %s" % (kit / ".resume_from", a.start))
    else:
        for n in write_sets(kit, sets, a.start) if sets else ():
            print("STAGE1-RESUME " + n["label"] + " (first read at %s)" % n["first_stage"])
        Path(runner).write_text(text)                    # the original runner is not touched: it is the pre-stage-1 copy
        for h in gate_core_hooks(kit):
            print("STAGE1-RESUME kit hook gated for stage 1: " + h)
        # Replacing a CTS hook would invalidate the checkpoint needed by a later-stage replay.
        if a.stage == 2 and a.mode == "cts" and a.start in ("floorplan", "place", "cts") and bound_leaf_affinity(kit):
            print("STAGE2-RESUME leaf_affinity.tcl: time-limited copy installed (OT_LEAF_AFF_MAX_S, default 3600 s)")
        try:
            with open(kit / "STAGE1_ADVISORY.log", "a") as fh:
                fh.write("STAGE1-RESUME runner retrofitted: %s = %s + stage-1 switch (%d optional steps absent); stage %d, resume-from %s\n"
                         % (runner, src, len(missed), a.stage, a.start or "newest valid stage"))
                for r in repairs:
                    fh.write("STAGE1-RESUME stale stage-1 knob repaired: %s\n" % r)
        except OSError:
            pass
        for m in missed:
            print("STAGE1-RESUME note: step not in this runner (nothing to switch off): " + m)
        if a.start:
            (kit / ".resume_from").write_text(a.start + "\n")
    for r in repairs:
        print("STAGE1-RESUME %sstale stage-1 knob repaired: %s" % ("" if a.launch else "DRY would have ", r))
    env = None
    if a.launch and not ssh_ok(cmd[cmd.index("--hosts") + 1]):
        print("STAGE1-RESUME this host cannot ssh to itself: running locally under ot-heavy", flush=True)
        env = {k: v for k, v in os.environ.items() if k not in ("OT_HEAVY_STAGE", "OT_HEAVY_UNIT")}
        env["OT_HEAVY_THREADS"] = str(a.threads)
        if a.priority == "die":
            env["OT_HEAVY_PRIO"] = "die"       # ot-heavy has no --priority flag; it reads this variable (its own classifier sets the same)
        cmd = local_cmd(cmd, a.mem)
    line = " ".join(shlex.quote(c) for c in cmd)
    print("STAGE1-RESUME runner %s%s" % (runner, " resume-from " + a.start if a.start else ""))
    print("STAGE1-RESUME %s %s" % ("LAUNCH" if a.launch else "DRY (add --launch)", line), flush=True)
    if not a.launch:
        return 0
    log = open(str(kit) + ".stage1_resume.log", "a")
    p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, start_new_session=True, env=env)
    if a.unit:
        # KV-RESET 12-06 (first real use, hg-rs): the old unit held ~29 GB and the new job waited for memory behind it.  Order now: the new
        # client is queued first (its command line names the kit dir, so the kit is never unattended), then the old unit is stopped here.
        import time
        time.sleep(8)
        if p.poll() is None:
            rc = subprocess.call(["python3", "-I", str(HERE.parent / "fleet" / "ot-heavy-stop"), "--unit", a.unit],
                                 env=dict(os.environ, OT_STOP_WHO=os.environ.get("OT_LANE") or "stage1_resume"))
            print("STAGE1-RESUME old unit %s stopped after the new client was queued (ot-heavy-stop rc %d)" % (a.unit, rc))
        else:
            print("STAGE1-RESUME the new ot-run client ended at once (rc %s, see the log): old unit %s NOT stopped" % (p.returncode, a.unit))
    print("STAGE1-RESUME queued ot-run client pid %d (log %s.stage1_resume.log)" % (p.pid, kit))
    return 0


if __name__ == "__main__":
    sys.exit(main())

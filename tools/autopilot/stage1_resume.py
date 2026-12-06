#!/usr/bin/env python3
"""stage1_resume.py -- ONE line: restart an existing kit with the stage-1 knobs from its last good stage (STAGE1-PROFILE 12-06; COORD /
LEAF-REG / KV-RESET: kits sat 1071 iterations in the CTS repair loop and 14 h in GRT hold repair; a hand edit of config.mk is refused by
ENV-PROVENANCE and private-spec --resume-from re-binds for many minutes).

    python3 -I stage1_resume.py KIT [--unit OTH_UNIT] [--from cts|grt|route] [--mem GB] [--threads N] [--launch]

What it does (config.mk and every other kit input stay byte-identical, so no provenance record changes and no bind / gen is redone):
  1. writes <KIT>/../run_kit_stage1.sh = the kit's own runner (<KIT>/../run_kit.sh) with the stage-1 switch applied
     (stage1_runner below: the same edits gen_phys.RUN_KIT carries since 12-06): no OT_TOOLPLACE_CTS_REPAIR loop (SKIP_CTS_REPAIR_TIMING=1),
     no tt_setup_repair (cts / grt), no FF hold gate, no OT_PREGRT_FF_HOLD, no FF GRT hold margin / hold_after_tt, GRT with
     SKIP_INCREMENTAL_REPAIR=1, no GRT timing policy stop, no LEC, no merged DRC, no timing sign-off;
  2. --from STAGE writes KIT/.resume_from (the runner's own in-place resume then starts no later than STAGE; without it the newest valid
     stage result is reused: kit_resume.py auto);
  3. prints (default) or with --launch runs through ot-run on THIS host, --dir KIT (the queued client protects the kit dir):
       [ot-heavy-stop --unit UNIT;]  bash run_kit_stage1.sh KIT route MEM THREADS;  stage1_backfill.py run KIT --local
     The old unit is stopped INSIDE the new job, after admission, so the kit dir is never unattended and never run twice at once.
     The last step writes the stage-1 record (short scan + PG connectivity) with the current signoff.py and spools the tier ROUTED export.
A kit generated since 12-06 already runs this way: it needs no resume tool, only a plain restart of its run_kit.sh.

STAGE 2 (timing, after the stage-1 export; OWNER rule 1: never before it):
    python3 -I stage1_resume.py KIT --stage 2 [--from cts] [--mem GB] [--launch]
  runs the SAME runner with OT_STAGE=2: hold / setup repair, timing gates and the timing sign-off are back on, resumed in place from the
  kit's CTS database (default --from cts: the repairs act on 4_cts / 5_1_grt, so GRT and the detail route are redone; the stage-1 routed
  database in KIT/run is REPLACED, which is why the tool refuses until a stage-1 record with tier ROUTED exists in KIT/stage1*/, i.e.
  the stage-1 result was recorded and spooled for export first; --force skips that check).  It is not a post-route ECO on the exported
  database: that ECO pass does not exist in this tool.
"""
import argparse
import os
import shlex
import socket
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
G = r'[ -z \"\$OT_S1\" ] && '
SWITCH = ('# STAGE1-PROFILE (stage1_resume.py): stage 1 = route + short scan + PG + export only; OT_STAGE=2|3 restores the full flow\n'
          'S1=1; ST=$(head -1 "$K/stage" 2>/dev/null); ST=${OT_STAGE:-${ST:-1}}; case "$ST" in 2|3) S1=;; esac\n'
          'if [ -n "$S1" ]; then echo "STAGE1-PROFILE stage 1: route + short scan + PG + export only; hold / setup repair, timing gates, LEC and merged DRC are not run" | tee -a "$K/STAGE1_ADVISORY.log"; echo "STAGE1-PROFILE: LEC is stage 3" > "$K/lec_preplace.off"; fi\n')
# (required, old, new): text edits of a generated run_kit.sh
EDITS = (
    (True, 'LECA=\nif { [ "${OT_LEC_ASYNC:-1}" != 0 ]', 'LECA=\n' + SWITCH + 'if [ -z "$S1" ] && { [ "${OT_LEC_ASYNC:-1}" != 0 ]'),
    (True, '-e HUID=$(id -u) -e HGID=$(id -g) "${LEC_MATCH_DOCKER[@]}"', '-e HUID=$(id -u) -e HGID=$(id -g) -e OT_S1="$S1" "${LEC_MATCH_DOCKER[@]}"'),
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
''', r'''      if [ -n \"\$OT_S1\" ]; then echo 'STAGE1-PROFILE GRT without hold / setup repair (SKIP_INCREMENTAL_REPAIR=1; timing is stage 2)' | tee -a /work/STAGE1_ADVISORY.log; \$M grt SKIP_INCREMENTAL_REPAIR=1; rc=\$?; \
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


def stage1_runner(text):
    """-> (stage-1 runner text, [missed optional edits], [missed REQUIRED edits]).  A runner that already has the switch is returned unchanged."""
    if "OT_S1" in text:
        return text, [], []
    missed, fatal = [], []
    for required, old, new in EDITS:
        if text.count(old) != 1:
            (fatal if required else missed).append(old.strip().splitlines()[0][:70])
            continue
        text = text.replace(old, new)
    return text, missed, fatal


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


def plan(kit, unit=None, mem=64, threads=16, goal="route", rt=None, stage=1):
    kit = str(Path(kit).resolve())
    runner = os.path.join(os.path.dirname(kit), "run_kit_stage1.sh")
    rt = Path(rt) if rt else HERE.parent
    inner = []
    if unit:
        inner.append("python3 -I %s --unit %s || true" % (shlex.quote(str(rt / "fleet" / "ot-heavy-stop")), shlex.quote(unit)))
    inner.append("OT_STAGE=%d bash %s %s %s %d %d; rc=$?" % (stage, shlex.quote(runner), shlex.quote(kit), goal, mem, threads))
    if stage == 1:
        inner.append("[ $rc != 0 ] || SIGNOFF_DOCKER=docker python3 -I %s run %s --local" % (shlex.quote(str(rt / "autopilot" / "stage1_backfill.py")), shlex.quote(kit)))
    inner.append("exit $rc")
    cmd = ["python3", "-I", str(rt / "fleet" / "ot-run"), "--mem", str(mem), "--threads", str(threads), "--hosts", socket.gethostname().split(".")[0],
           "--dir", kit, "--", "bash", "-c", "; ".join(inner)]
    return runner, cmd


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("kit")
    ap.add_argument("--unit", help="the running oth-* unit of this kit: stopped inside the new job, after admission")
    ap.add_argument("--from", dest="start", choices=("floorplan", "place", "cts", "grt", "route"))
    ap.add_argument("--mem", type=int, default=64)
    ap.add_argument("--threads", type=int, default=16)
    ap.add_argument("--goal", default="route")
    ap.add_argument("--launch", action="store_true")
    ap.add_argument("--stage", type=int, choices=(1, 2), default=1, help="2 = the timing pass (hold / setup repair + timing sign-off), after the stage-1 export")
    ap.add_argument("--force", action="store_true", help="--stage 2 without a stage-1 ROUTED record in the kit")
    a = ap.parse_args(argv)
    kit = Path(a.kit).resolve()
    src = kit.parent / "run_kit.sh"
    if not (kit / "config.mk").is_file() or not src.is_file():
        print("STAGE1-RESUME REFUSED: %s is not a kit (config.mk) with its runner %s" % (kit, src))
        return 2
    text, missed, fatal = stage1_runner(src.read_text())
    if fatal:
        print("STAGE1-RESUME REFUSED: this runner is too old for the stage-1 switch (missing: %s); regenerate the kit" % "; ".join(fatal))
        return 3
    if a.stage == 2:
        if not a.force and not stage1_recorded(kit):
            print("STAGE1-RESUME REFUSED: --stage 2 replaces the routed database and %s has no stage-1 ROUTED record (stage1*/signoff.json); "
                  "run stage 1 / stage1_backfill.py first, or --force" % kit)
            return 4
        a.start = a.start or "cts"
    runner, cmd = plan(kit, a.unit, a.mem, a.threads, a.goal, stage=a.stage)
    Path(runner).write_text(text)
    for m in missed:
        print("STAGE1-RESUME note: step not in this runner (nothing to switch off): " + m)
    if a.start:
        (kit / ".resume_from").write_text(a.start + "\n")
    line = " ".join(shlex.quote(c) for c in cmd)
    print("STAGE1-RESUME runner %s%s" % (runner, " resume-from " + a.start if a.start else ""))
    print("STAGE1-RESUME %s %s" % ("LAUNCH" if a.launch else "DRY (add --launch)", line), flush=True)
    if not a.launch:
        return 0
    log = open(str(kit) + ".stage1_resume.log", "a")
    p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    print("STAGE1-RESUME queued ot-run client pid %d (log %s.stage1_resume.log)" % (p.pid, kit))
    return 0


if __name__ == "__main__":
    sys.exit(main())

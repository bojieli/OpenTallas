#!/bin/bash
# flow-canary tick (hub, flow-canary.service every 15 min). Lives in the repo and runs from rt/current: the old copy in a lane
# scratch dir was removed by cleanup (11-28) and the service failed every run. Re-creates its source worktree if absent, runs
# trigger.py (submits canaries when main changed a watched flow tool), then posts each new finished verdict once.
set -u
T=/srv/opentallas-scratch2/claude/rt/current/tools/flow_canary
BASE=${OT_CANARY_BASE:-/srv/opentallas-scratch2/claude/FLOW-CANARY-R2}
REPO=${OT_CANARY_REPO:-$HOME/OpenTallas}
S=$BASE/src
STATE=$HOME/.local/state/flow_canary
mkdir -p "$BASE" "$STATE"
if ! git -C "$S" rev-parse HEAD >/dev/null 2>&1; then
  git -C "$REPO" worktree prune
  git -C "$REPO" fetch -q origin main && git -C "$REPO" worktree add -q --no-checkout --detach "$S" origin/main &&
    git -C "$S" sparse-checkout set tools/flow_canary tools/die_plan >/dev/null && git -C "$S" checkout -q || { echo "flow-canary tick: cannot create $S" >&2; exit 2; }
fi
timeout 800 python3 -I "$T/trigger.py" --src "$S" --state "$STATE/state-1121.json"; rc=$?
timeout 90 python3 -I - "$STATE/posted-1121.json" <<'PY'
import glob, json, os, subprocess, sys, time
p = sys.argv[1]
try:
    posted = json.load(open(p))
except (OSError, ValueError):
    posted = []
new = []
for f in glob.glob("/srv/opentallas-scratch2/claude/flow-canary/runs/*/canary.json"):
    run = os.path.dirname(f)
    if run in posted or time.time() - os.path.getmtime(f) > 86400:
        continue
    try:
        c = json.load(open(f))
    except (OSError, ValueError):
        continue
    new.append((run, "CANARY %s @ %s: %s %s (%s)" % (c.get("die"), str(c.get("src"))[:10], c.get("verdict"), ",".join(map(str, c.get("failing") or []))[:200], run)))
if new:
    text = "VERDICT [FLOW-CANARY-R2 -> COORD] " + "; ".join(t for _, t in new)
    if subprocess.run(["bash", os.path.expanduser("~/coord/bin/post.sh"), "FLOW-CANARY-R2", text[:3000]]).returncode == 0:
        posted += [r for r, _ in new]
        json.dump(posted, open(p, "w"))
PY
exit $rc

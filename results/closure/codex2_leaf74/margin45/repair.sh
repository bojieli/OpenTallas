#!/bin/bash
set -eu
d=/srv/opentallas-scratch2/claude/CODEX2-LEAF74/margin45
k=${d%/*}/pre_hat/gen/ot_s81sl_leaf__t74
docker run --rm --user "$(id -u):$(id -g)" --cpus=8 -v "$k:/work:ro" -v "$d:/candidate" -w /candidate -e ODB=/candidate/input/after_hold.odb -e OUT=/candidate/margin45.odb -e OT_TT_SETUP_GUIDE=/candidate/route.guide -e OT_TT_SETUP_RC=grt -e OT_TT_SETUP_MARGIN=45 openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 8 -exit /work/tt_setup_repair.tcl'

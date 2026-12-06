#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
test "$(id -u)" != 0
d=/srv/opentallas-scratch2/claude/CODEX2-KVPV
p=kv3_pv_pair__6216df818b34.gds
mkdir -p inputs/merge-inputs/pack/"$p.work"
rsync -a --relative --files-from=- "epyc13:$d/merge-inputs/" inputs/merge-inputs/ <<FILES
pack/$p.work/k.lyt
pack/$p.work/core.gds.json
pack/$p.work/run.log
inner/ot_sram_1r1w_32x128_m1.lef
tools/merged_gds_drc.py
tools/merged_gds_drc_pya.py
tools/view_sources.py
FILES
grep -Fxq OT_CORE_GDS_DONE "inputs/merge-inputs/pack/$p.work/run.log"
rsync -a "epyc13:$d/merge-inputs/pack/$p.work/core.gds" "inputs/merge-inputs/pack/$p"
sha256sum "inputs/merge-inputs/pack/$p" > child_gds.sha256
for attempt in {1..200}; do
    if tail -c 40 routed.def 2>/dev/null | grep -q "END DESIGN"; then break; fi
    if grep -q 'ot-run: RAN' launch-fallback.log && ! test -s routed.def; then exit 3; fi
    sleep 5
done
test -s routed.def
sed -e 's@/../v2/kit:@/inputs/v2/kit:@g' -e 's@/../merge-inputs:@/inputs/merge-inputs:@g' deck.sh > run_deck_local.sh
bash run_deck_local.sh

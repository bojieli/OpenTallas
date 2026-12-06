#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
kit="$PWD/kit"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
status() { grep -Eq '^ot-run: (RAN on|NOT RUN)' "$1.otrun.log" 2>/dev/null; }
passed() { grep -Eq '^ot-run: RAN on .*exit 0$' "$1.otrun.log" 2>/dev/null; }
await_stage() {
    until status "$1"; do sleep 30; done
}
await_stage reroute
passed reroute
await_stage finish
passed finish
await_stage clock_def
passed clock_def
for stage in timing fresh short abstract merged; do await_stage "$stage"; done
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- python3 "$lane/qualify_export.py" "$PWD" > qualification.otrun.log 2>&1
where() { sed -n 's/^EVIDENCE_OUTPUT=//p' "$1.otrun.log"; }
mkdir "$kit/merged_gds_drc"
ln "$(where merged)/merged/verdict.json" "$kit/merged_gds_drc/verdict.json"
cp "$(where timing)/signoff.json" rejudged_signoff.json
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- env OT_CORE_GDS_PACK="$lane/core-pack/verified" OT_SIGNOFF_PROFILE=minimal python3 -I "$kit/signoff.py" verdict "$PWD/rejudged_signoff.json" --rejudge --write --rejudge-note "Full BEOL deck and filled macro inventory for the identical routed parent DEF" > rejudge.otrun.log 2>&1
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- env KIT="$kit" THREADS=1 EXPORT_MERGED_DIR="$(where merged)" EXPORT_CLOCK_AUDIT="$PWD/clock_def.otrun.log" EXPORT_QUALIFICATION="$PWD/qualification.otrun.log" EXPORT_SIGNOFF="$PWD/rejudged_signoff.json" TIMING_DIR="$(where timing)" ABSTRACT_DIR="$(where abstract)" FRESH_DIR="$(where fresh)" SHORT_DIR="$(where short)" bash "$lane/evidence/job.sh" export > export.otrun.log 2>&1
dest=$(where export)
echo "SIGNED_EXPORT_MANIFEST=$dest/manifest.json"

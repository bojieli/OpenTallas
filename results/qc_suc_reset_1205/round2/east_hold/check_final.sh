set -eu
cd /dev/shm/CODEX-L/east_hold
b=$(ls -d "$PWD"/finish/run/results/asap7/*/base)
m=/srv/opentallas-scratch2/claude/MERGED-DRC
type=sle_st_a_v2__pv4242de79
ref=$m/rec/qwen_compute__${type}__d1fd73ca/view_sources.json
mkdir final_drc
cp ../west_fresh/drc.tcl final_drc/
docker run --rm --cpus 16 --user "$(id -u):$(id -g)" -v "$b:/base:ro" -v "$PWD/final_drc:/out" -w /out openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 16 -exit /out/drc.tcl' > final_drc/fresh.log 2>&1
grep -q CHECK_COMPLETE final_drc/fresh.log
python3 -c 'from pathlib import Path; print(Path("final_drc/drc.rpt").read_text().count("violation type: "))' > final_drc/count.txt
python3 /srv/opentallas-scratch2/claude/rt/5d91c6065e81/tools/die_plan/merged_drc_record.py --odb "$b/6_final.odb" --def "$b/6_final.def" --cores "$m/core" --exact-cores "$m/core-exact" --view-sources "$ref" --signoff "$PWD/finish/signoff_codex/signoff.json" --out "$PWD/merged" --mem-gb 64

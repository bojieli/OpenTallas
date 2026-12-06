set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
arm=${1:?arm}; step=${2:?step}; case "$arm" in *[!a-zA-Z0-9_-]*|'') exit 2;; esac
o="$d/$arm"
kit=$d/kit
if [[ -d "$d/${arm}_kit" ]]; then kit="$d/${arm}_kit"; fi
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
image=openroad/orfs:asap7lock
r=(docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -w /OpenROAD-flow-scripts/flow -v "$o:/out" -v "$kit:/work:ro" -v "$d/seed:/seed:ro" -v "$d/scripts:/lane:ro" -v "$d/src/tools:/tools:ro")
case "$step" in
  export) test -e "$o/unrouted.txt" && test ! -s "$o/unrouted.txt"
    "${r[@]}" "$image" "$ord" -no_init -threads 8 -exit /lane/export.tcl ;;
  TT|FF) mode=max; vclk=250; if [[ $step == FF ]]; then mode=min; vclk=202.5; fi
    test -s "$o/6_final.spef"
    "${r[@]}" -e CR_REPO=/tools/die_plan -e CR_CORNER="$step" -e CR_MODE="$mode" -e CR_OUT=/out -e CR_DB=/out/6_final.odb -e CR_SDC=/seed/6_final.sdc -e CR_SPEF=/out/6_final.spef -e CR_SMAX=300 -e CR_K=8 -e CR_VCLK="$vclk" "$image" "$ord" -no_init -threads 4 -exit /tools/die_plan/clk_rebal_dump.tcl ;;
  drc) "${r[@]}" "$image" "$ord" -no_init -threads 8 -exit /lane/check.tcl ;;
  scan) "${r[@]}" -e SS_DB=/out/6_final.odb -e SS_OUT=/out/short_scan.json "$image" "$ord" -python -exit /tools/physloop/actions/short_scan.py ;;
  native) exec bash "$d/scripts/native.sh" "$arm" ;;
  merged) exec bash "$d/merged/candidate.sh" "$o/6_final.def" "$o/merged" ;;
  *) exit 2 ;;
esac

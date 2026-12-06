set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
a=${1:?candidate}
export OT_CORE_GDS_PACK=/srv/opentallas-scratch2/claude/CODEX2-SERDES/merged/pack
export OT_AUTO_EXPORT=0
[[ "$a" =~ ^[a-zA-Z0-9_-]+$ ]]
o=$d/$a
root=$o/orfs
b=$root/results/asap7/dp_serdes__t13/base
l=$root/logs/asap7/dp_serdes__t13/base
r=$root/reports/asap7/dp_serdes__t13/base
mkdir -p "$b" "$l" "$r"
for f in 5_2_route.odb 6_final.odb 6_final.v 6_final.spef 6_final.def; do
  test -s "$o/$f"
  [[ -e "$b/$f" ]] || ln "$o/$f" "$b/$f"
done
[[ -e "$b/6_final.sdc" ]] || ln "$d/seed/6_final.sdc" "$b/6_final.sdc"
[[ -e "$l/5_2_route.json" ]] || ln "$o/5_2_route.json" "$l/5_2_route.json"
[[ -e "$r/5_route_drc.rpt" ]] || ln "$o/5_route_drc.rpt" "$r/5_route_drc.rpt"
contract=$d/${a}_kit/sdc_lint.json
bound=$(python3 -c 'import json,sys; c=json.load(open(sys.argv[1])); print(c["insertion_ff_ps"]/c.get("time_unit_ps",1.0))' "$contract")
exec python3 "$d/src/tools/die_plan/signoff.py" run --kit "$d/${a}_kit" --base "$b" --out "$o/signoff" --name serdes__t13 --corners tt,ff --docker "$d/scripts/docker-user" --ff-vclk bound-ff --ff-bound-ps "$bound" --ff-vclk-contract "$contract SHA256=$(sha256sum "$contract" | cut -d' ' -f1)"

set -eu
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/combined
exec docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$o:/out" -v "$d/src/tools/die_plan/post_route_drv:/tools:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /tools/capskew_eco_guides.py /out/placed.odb /out/guided.odb /out/moved.txt /out/ripped.txt > "$o/guides.log" 2>&1

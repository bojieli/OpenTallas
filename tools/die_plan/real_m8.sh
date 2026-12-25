# real_m8.sh type1,type2 : extract real M8 metal per type (run under ot-run on the host holding DIE-QC/counted)
C=/srv/opentallas-scratch2/claude/DIE-QC
W=/srv/opentallas-scratch2/claude/LAYERS2/m8open
mkdir -p $W/real
docker run --rm --network none --memory 36g -u $(id -u):$(id -g) -e TYPES=$1 -v $C/counted:/db:ro -v $C/m8w:/w:ro -v $W:/tool:ro -v $W/real:/o openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /tool/real_m8.py 2>&1 | grep -a "REALM8\|rror\|Trace\|File"

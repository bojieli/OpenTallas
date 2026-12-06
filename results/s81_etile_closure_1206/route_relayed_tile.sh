#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../$1"
kit=$PWD/$2
sha256sum -c placed_inputs.sha256
python3 -I "$PWD/../jobs/restore_place_receipt.py" "$kit" "$3"
mkdir -p "$PWD/flow_scripts" "$PWD/place_lec"
image=openroad/orfs:asap7lock
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD/flow_scripts:/work_scripts" "$image" \
  bash -c 'cp -R /OpenROAD-flow-scripts/flow/scripts/. /work_scripts/ && chmod -R u+w /work_scripts'
for f in lec_async.on lec_async.identity; do
  if [[ -e "$kit/$f" ]]; then mv "$kit/$f" "$PWD/place_lec/$f"; fi
done
python3 - <<'PY'
from pathlib import Path
src=Path("run_kit.sh").read_text().splitlines()
count=0
result=[]
for line in src:
    if line.startswith('docker run --rm -v "$K":/work "$IMAGE" chown '):
        continue
    if line.startswith("docker run --rm --name "):
        count+=1
        line=line.replace("docker run --rm", 'docker run --rm --network none --user "$(id -u):$(id -g)" -v "$K/../flow_scripts:/OpenROAD-flow-scripts/flow/scripts"')
    line=line.replace(r'; chown -R \$HUID:\$HGID /work; exit', '; exit')
    result.append(line)
assert count==1
assert not any("chown -R" in line and not line.lstrip().startswith("#") for line in result)
Path("run_kit_nonroot.sh").write_text(chr(10).join(result)+chr(10))
PY
export OT_LEC_ASYNC=0 OT_AUTO_EXPORT=0
export SIGNOFF_DOCKER="$PWD/../jobs/docker_as_user.sh"
bash run_kit_nonroot.sh "$2" route 40 12

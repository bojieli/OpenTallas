# Source inside an admitted unit with route, out, kit defined.
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
mkdir "$SVC_ROUTE_SCRIPTS"
img=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
grtm=${OT_GRT_TRANSITION_MODE:-}
if [[ -z "$grtm" && -s "$kit/grt_transition_mode" ]]; then grtm=$(head -1 "$kit/grt_transition_mode"); fi
if [[ -n "$grtm" ]]; then img=${OT_GRT_IMAGE:-opentallas/orfs:asap7lock-grtoff}; fi
if [ -s "$kit/orfs_image" ]; then img=$(head -1 "$kit/orfs_image"); fi
if [ -n "${OT_KIT_ORFS_IMAGE:-}" ]; then img="$OT_KIT_ORFS_IMAGE"; fi
# This initial copy runs directly through the original fleet shim.
docker run --rm --user "$(id -u):$(id -g)" -v "$SVC_ROUTE_SCRIPTS:/dest" "$img" bash -ceu 'test "$(id -u)" = 1000; cp -r /OpenROAD-flow-scripts/flow/scripts/. /dest/'
export PATH="$route/bin:$PATH" SIGNOFF_DOCKER="$route/bin/docker"
export OT_LECUNIT=0 OT_KEEP_STAGE_ODBS=1 OT_AUTO_EXPORT=0

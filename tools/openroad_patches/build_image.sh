#!/bin/bash
# tools/openroad_patches/build_image.sh WORK SERIES TAG [JOBS]   (TOOL-ORPATCH 11-28; heavy: run it through ot-run on a build host)
# Rebuilds the OpenROAD binary of openroad/orfs:asap7lock (26Q3-1510-g6cb3f2b704; sources pinned in SOURCES.tsv by commit sha
# and tarball sha256) with the patches listed in SERIES (one file name per line, '#' comments; an empty series = the
# unpatched rebuild), inside the asap7lock image itself (the gcc 11.4 / cmake 3.31 / boost / or-tools / Qt toolchain the
# stock binary was built with), and writes image TAG = asap7lock with bin/openroad replaced (nothing else changes) plus
# /OpenROAD-flow-scripts/tools/install/OpenROAD/ot_patches (the series, the patches, SOURCES.tsv).
# Source tree and build tree live in a tmpfs inside the build container (host disks under I/O pressure made a 3 GB
# extraction take > 5 min, and nothing is left behind); WORK keeps the tarball cache and out_<stamp>/ (binary, logs).
# Never retags openroad/orfs:asap7lock: TAG must differ from it.  Kits select TAG explicitly (gen env OT_KIT_ORFS_IMAGE).
# Every patch is opt-in at run time (env var or new Tcl command; unset = the stock code path).
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
WORK=${1:?WORK dir}; SERIES=${2:?series file}; TAG=${3:?image tag}; JOBS=${4:-32}
BASE=${OT_ORP_BASE:-openroad/orfs:asap7lock}
VERSION=26Q3-1510-g6cb3f2b704
DK=${OT_DOCKER:-docker}
case "$TAG" in "$BASE"|openroad/orfs:asap7lock|openroad/orfs:latest|opentallas/orfs:asap7lock-grt*) echo "refused: TAG $TAG would overwrite an existing base tag" >&2; exit 2;; esac
[ -f "$SERIES" ] || { echo "no series file $SERIES" >&2; exit 2; }
mkdir -p "$WORK/tar"
# 1. fetch + verify the pinned tarballs (cached in WORK/tar)
srcs=()
while IFS=$'\t' read -r path repo sha tsha; do
  case "$path" in ''|'#'*) continue;; esac
  t="$WORK/tar/${repo//\//_}-$sha.tar.gz"
  if [ ! -s "$t" ]; then curl -sSfL -o "$t.part" "https://codeload.github.com/$repo/tar.gz/$sha"; mv "$t.part" "$t"; fi
  actual_digest=$(sha256sum < "$t")
  actual_digest=${actual_digest%% *}
  case ",$tsha," in
    *",$actual_digest,"*) ;;
    *) echo "sha256 mismatch $t" >&2; exit 3 ;;
  esac
  srcs+=("$path:$(basename "$t")")
done < "$here/SOURCES.tsv"
# 2. the patch context: series + patch files + SOURCES.tsv (also baked into the image)
stamp=$(date +%Y%m%d_%H%M%S)_$$
OUT="$WORK/out_$stamp"; CTX="$OUT/ctx"; mkdir -p "$CTX/patches"
cp "$SERIES" "$CTX/patches/series"; cp "$here/SOURCES.tsv" "$CTX/patches/"
applied=()
while read -r p; do
  case "$p" in ''|'#'*) continue;; esac
  cp "$here/$p" "$CTX/patches/"; applied+=("$p:$(sha256sum < "$here/$p" | cut -c1-12)")
done < "$CTX/patches/series"
echo "BUILD out=$OUT patches=${applied[*]:-none}"
# 3. extract, patch and compile in a tmpfs inside the base image
$DK run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp --tmpfs /w:exec,size=64g \
  -v "$WORK/tar":/tar:ro -v "$CTX/patches":/p:ro -v "$OUT":/out "$BASE" bash -c "
  set -e; export PATH=/usr/local/bin/wrapped-cc:\$PATH
  for s in ${srcs[*]}; do d=/w/src/\${s%%:*}; mkdir -p \$d; tar xzf /tar/\${s#*:} -C \$d --strip-components=1; done
  while read -r p; do case \"\$p\" in ''|'#'*) continue;; esac
    patch -d /w/src -p1 --forward --batch < /p/\$p > /out/patch_\$p.log 2>&1 || { cat /out/patch_\$p.log; echo PATCH_FAIL \$p; exit 4; }
  done < /p/series
  cmake -S /w/src -B /w/build -DOPENROAD_VERSION=$VERSION -DCMAKE_BUILD_TYPE=RELEASE -DCMAKE_INSTALL_PREFIX=/w/install > /out/cmake_configure.log 2>&1 || { tail -40 /out/cmake_configure.log; exit 1; }
  cmake --build /w/build --target openroad -j $JOBS > /out/cmake_build.log 2>&1 || { grep -m30 -E 'error|Error' /out/cmake_build.log; tail -20 /out/cmake_build.log; exit 1; }
  b=\$(find /w/build -maxdepth 3 -type f -name openroad -perm -u+x | head -1); [ -n \"\$b\" ] || { echo NO_BINARY; exit 5; }
  cp \$b /out/ctx/openroad; /out/ctx/openroad -version > /out/version.txt"
echo "VERSION $(cat "$OUT/version.txt")"
# 4. overlay image
BID=$($DK image inspect --format '{{.Id}}' "$BASE")
cat > "$CTX/Dockerfile" <<DF
FROM $BASE
COPY openroad /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
COPY patches /OpenROAD-flow-scripts/tools/install/OpenROAD/ot_patches
LABEL org.opentallas.lane=TOOL-ORPATCH org.opentallas.base=$BID org.opentallas.openroad="6cb3f2b704604a8961573218e1c8adaae9fe9937+${applied[*]:-unpatched}" org.opentallas.build=$stamp
DF
$DK build -q -t "$TAG" "$CTX"
echo "IMAGE $TAG $($DK image inspect --format '{{.Id}}' "$TAG") binary_sha256 $(sha256sum < "$CTX/openroad" | cut -c1-64)"

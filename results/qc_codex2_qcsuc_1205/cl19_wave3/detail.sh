#!/bin/bash
set -eu
exec docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/work" -w /work -e HOME=/tmp openroad/orfs:asap7lock-ot6 bash /work/detail_inner.sh

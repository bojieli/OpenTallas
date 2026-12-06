#!/usr/bin/env bash
set -euo pipefail
[[ "$1" == run ]]
shift
exec docker run --user "$(id -u):$(id -g)" --network none "$@"

#!/bin/bash
set -eu
if [ "$1" = run ]; then
  shift
  exec docker run --user "$(id -u):$(id -g)" "$@"
fi
exec docker "$@"

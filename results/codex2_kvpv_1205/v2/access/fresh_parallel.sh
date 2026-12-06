#!/bin/bash
set -eu
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
test "$(id -u)" != 0
exec docker run --rm --user 1000:1000 --cpus=8 --memory=48g --memory-swap=48g -v "$PWD:/w" -e HOME=/tmp openroad/orfs:asap7lock-ot6 bash /w/run_fresh_once.sh

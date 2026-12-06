#!/bin/bash
set -eu
d=/srv/opentallas-scratch2/claude/CODEX2-DSDV/nh
exec docker run --rm --user "$(id -u):$(id -g)" -v "$d/base:/base:ro" -v "$d/scan:/out" -e SS_DB=/base/6_final.odb -e SS_OUT=/out/result.json sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /out/short_scan.py

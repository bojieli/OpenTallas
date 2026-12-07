#!/bin/bash
set -euo pipefail
python3 upper-obstructions.py >input/hg.upper.tsv
sha256sum input/hg.upper.tsv
wc -l input/hg.upper.tsv

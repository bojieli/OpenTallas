#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
input=$1
cc -O2 -Wall -Wextra -Werror normalize_gds.c -o normalize_gds
./normalize_gds "$input/macros_only.gds" | sha256sum > macros.normalized.sha256
sha256sum "$input/parent_cells.json" "$input/beol.lydrc" > placement_deck.sha256
cat macros.normalized.sha256 placement_deck.sha256

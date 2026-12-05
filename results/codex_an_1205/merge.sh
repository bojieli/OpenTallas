#!/bin/bash
set -eu
base="$PWD"
raw=ot_qwen_tile_lsl_rawfault_m3
rom=ot_qwen_tile_romleaf
exec bwrap --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 --ro-bind /etc /etc --proc /proc --dev /dev --tmpfs /tmp --bind "$base" "$base" --ro-bind "$base/runtime/orfs" /OpenROAD-flow-scripts --setenv HOME /tmp --setenv PATH "$base/scripts:/usr/local/bin:/usr/bin:/bin" --chdir "$base" python3 -I "$base/wt/tools/die_plan/merged_gds_drc.py" run --local --design qfd_tile_nl_a0c --parent-def "$base/encoded/6_final.def" --core "$raw=$base/inputs/${raw}__eab70b0b/6_final.odb" --core "$rom=$base/inputs/${rom}__2c0516b0/6_final.odb" --lef "$base/results/codex_qc_a0_2340/views/$raw/$raw.lef" --lef "$base/results/codex_qc_a0_2340/views/$rom/$rom.lef" --allow-empty ^ot_rom_4096x266_m8$ --out "$base/strict_rom_allowed" --mem-gb 64

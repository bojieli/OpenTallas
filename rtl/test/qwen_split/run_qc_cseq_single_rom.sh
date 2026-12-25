#!/bin/bash
# qfd_sysface_cseq_single_rom against qfd_sysface_cseq_single: same image = equal on every edge; content of another image must differ.
# run_qc_cseq_single_rom.sh [EDGES] [IMAGE.svh]      (at least 700000 edges, two whole tokens; about 5 minutes a run with the default)
set -euo pipefail
cd "$(dirname "$0")/../../.."; N=${1:-1500000}; I=${2:-rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh}
D=$(mktemp -d); trap 'rm -r "$D"' EXIT; M=physical/asap7_memory_macros_v2/ot_rom_64x64_m2/ot_rom_64x64_m2.v; d=rtl/qwen_sys/d2d_static_20261015
mkdir -p "$D/w/x" "$D/w/qwen_sys/d2d_static_20261015"; cp "$I" "$D/d2d_cal_image_qc_pair.svh"; cp "$I" "$D/w/qwen_sys/d2d_static_20261015/"
python3 -I - "$D" <<'P'
import re, sys
from pathlib import Path
d = Path(sys.argv[1]); t = (d / 'd2d_cal_image_qc_pair.svh').read_text()
m = re.search(r"(\bD2D_FIRST_TOKEN\s*=\s*)(\d+)(\s*;)", t); assert m
(d / 'other.svh').write_text(t[:m.start()] + m[1] + str(int(m[2]) + 1) + m[3] + t[m.end():])
P
python3 - "$D/d2d_cal_image_qc_pair.svh" "$D/other.svh" <<'P'     # a face token calendar for each image
import sys
from pathlib import Path
sys.path.insert(0, 'tools/mem_compiler')
from test_qc_dcal_single_profile import S, face
for f in map(Path, sys.argv[1:]):
    f.with_suffix('.face.hex').write_text(face(S.extract(f.read_text())))
P
python3 tools/mem_compiler/qc_dcal_single_profile.py "$D/d2d_cal_image_qc_pair.svh" --face-rom "$D/d2d_cal_image_qc_pair.face.hex" --out "$D/same" > /dev/null
python3 tools/mem_compiler/qc_dcal_single_profile.py "$D/other.svh" --face-rom "$D/other.face.hex" --out "$D/other" > /dev/null
sed 's/parameter string/parameter/g' $M > "$D/rom.v"     # iverilog takes no string parameters
iverilog -g2012 -I "$D/w/x" -s tb_qc_cseq_single_rom -o "$D/v" rtl/test/qwen_split/tb_qc_cseq_single_rom.sv rtl/qwen_split/qfd_sysface_cseq_single_rom.sv \
  rtl/qwen_split/qfd_sysface_cseq_single.sv $d/ot_qwen_d2d_cal_seq_rom64_core.sv $d/ot_qwen_d2d_cal_seq.sv "$D/rom.v"
vvp "$D/v" +OT_ROM_DIR="$D/same" +CYC="$N" | tail -n 2
vvp "$D/v" +OT_ROM_DIR="$D/other" +CYC="$N" +EXPECT_BAD | tail -n 2
echo "RESULT PASS (the first-token offset changed by 1 is noticed)"

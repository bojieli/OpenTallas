#!/usr/bin/env bash
# Stage the physical representative's source and the prior lane's bench fixtures.
set -euo pipefail
root=$(realpath "${1:?pass your lane scratch directory}")
host=epyc8
fleet=/srv/opentallas-scratch2/claude
form=$fleet/S81-INT-R3/formG
tree=$form/source_s81_formG2g_nonsvc_1203_colonebuild2_1204
base=$form/source_s81_formG2g_nonsvc_1203
bench=$fleet/LOCKSTEP678B
plan=rtl/dsrom_sys/s81_dv/frame_lp/plan/col_h9_l4_lp_plan
cd "$root"
mkdir -p input harness design
rsync -aL "$host:$bench/kit/"{tb_stg.sv,base_renamed.sv,map.json,vec} input/
rsync -aL "$host:$bench/wt/tools/s81_dv/"{frame_bench.f,frame_station_stage_bench.sh} harness/
rsync -aL "$host:$tree/${plan}_kit.sv" input/fixed.sv
rsync -aL "$host:$tree/${plan}_btop.sv" input/btop.sv
rsync -aL "$host:$base/${plan}_kit.sv" input/base_plan.sv
rsync -aL "$host:$fleet/S81-COL-ONEBUILD/pack/files/${plan}_kit.sv" input/old.sv
{
    awk '!/^\+/ && NF' harness/frame_bench.f
    echo rtl/dsrom_sys/s81_dv/frame/dsfd_rly_frame_exact.sv
    for dir in rtl/{common,v41rom,hdc,lib,dsrom_sys/{s81_dv/land,s81_die_bind/glue,s81_glue,s81_static_net/gen}}; do
        echo "$dir/"
    done
} > files.txt
rsync -arL --files-from=files.txt "$host:$tree/" design/
python3 - <<'PY'
import hashlib
import re
from pathlib import Path
pins = {
    "base_plan": "79bc4993f61951d8b381baba0a18e8913b69fca5cfbf980cdc971859040f462b",
    "old": "ea59857d89f9e0fb9fc9f4d8278dcaed3e11376c6d3b84076511e75dbb0939e4",
    "fixed": "0ccd3594511dcdc718bdc03d457c89640bb222c30b56fbb1cff5cda10636c6c2",
    "tb_stg": "a6b2f8e6974627c05eb5f203ef108b1302b92241b8ee38a6dbfd8fb788795d05",
}
for name, expected in pins.items():
    assert hashlib.sha256(Path(f"input/{name}.sv").read_bytes()).hexdigest() == expected, name
reference = Path("input/base_plan.sv").read_text() + Path("input/btop.sv").read_text()
for module in sorted(re.findall(r"^module\s+(\w+)", reference, re.M), key=len, reverse=True):
    reference = re.sub(rf"\b{module}\b", module + "_base", reference)
assert reference == Path("input/base_renamed.sv").read_text(), "reference is not the unstaged source"
PY
# Confirm that this source cut is actually present in the generated representative.
item=col_h9_r2__t1__clce45cab5__pvdc7d4221
work=$fleet/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-COL-REP/${item}_1205101036
rsync -aL "$host:$work/gen/$item/rtl/${item}_bound.sv" input/bound.sv
python3 - <<'PY'
import hashlib
import re
from pathlib import Path
raw = Path("input/bound.sv").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "0cbd1f4f73fbe98f6d3e3798866e1343074ded424b31416a2e1e09a8c668a517"
text = raw.decode()
e13 = re.search(r" u_u_e13 \(\n(.*?)\n    \);", text, re.S)[1]
for pin, bits in (("cfg", "53:0"), ("go", "0"), ("f_prog", "37:0")):
    wire = f"w_u_y_stg_e13_{pin}_c0_o"
    assert f".{pin}({wire}[{bits}])" in e13
    relay = re.search(rf" u_u_y_stg_e13_{pin}_c0 \(\n(.*?)\n    \);", text, re.S)[1]
    assert f".o({wire})" in relay
assert len(re.findall(r"^ +\w+[^/\n]* u_u_y_stg_t[678]_[a-z_]+ \(", text, re.M)) == 11
PY
# Include vector contents and behavioral dependencies in the replay identity.
for path in design input/vec; do
    digest=$(find "$path" -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum | sha256sum)
    case "$path" in
        design) expected=b99f41b73eccae3ddaf643f1f2235f74a8d2581e11c8da33afbd9126fcca1b1a ;;
        input/vec) expected=dd91abd93b5c2fa5168b09895b513bcac2744c3552d148eaafc282975aab86b0 ;;
    esac
    [[ "${digest%% *}" == "$expected" ]]
done

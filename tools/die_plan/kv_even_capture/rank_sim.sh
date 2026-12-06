#!/usr/bin/env bash
# Zero-delay comparison of two physical netlists, with the original tile driven
# by the one-cycle input contract. The tile's existing head-eighth stubs are
# shared behavioural models. This is a simulation, separate from formal LEC.
set -euo pipefail
if [[ ${1:-} != simulate ]]; then
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=4 -e HOME=/tmp \
  -v "$PWD:/work" -w /work openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
libdir=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
for family in AO INVBUF OA SIMPLE SEQ; do
    files=("$libdir/asap7sc7p5t_${family}_RVT_TT_nldm_"*.lib*)
    if [[ ${files[0]} == *.gz ]]; then gzip -dc "${files[0]}" > "/tmp/$family.lib"; else cp "${files[0]}" "/tmp/$family.lib"; fi
    echo "read_liberty -ignore_miss_func /tmp/$family.lib" >> /tmp/models.ys
done
echo 'write_verilog -noattr /work/models.v' >> /tmp/models.ys
yosys -Q -s /tmp/models.ys > models.log
for version in before after; do
    cat > "/tmp/$version.tcl" <<TCL
foreach lib [glob /tmp/*.lib /work/macros/*_tt.lib] {read_liberty \$lib}
read_db /work/$version.odb
write_verilog /work/$version.v
TCL
    openroad -threads 2 -exit "/tmp/$version.tcl" > "$version.log" 2>&1
done
CONTAINER
fi
# The ORFS image has the PDK and Yosys. Use the fleet Icarus package in a
# nonroot container with a compatible C library for four-state simulation.
ivl=/usr/lib/x86_64-linux-gnu/ivl
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=4 -e HOME=/tmp \
  -v "$PWD:/work" -w /work -v /usr/bin/iverilog:/usr/bin/iverilog:ro \
  -v /usr/bin/vvp:/usr/bin/vvp:ro -v "$ivl:$ivl:ro" python:3.14-slim bash -s <<'CONTAINER'
set -euo pipefail
python3 make_sim.py
iverilog -g2012 -s ranked_tb -o /work/test.vvp models.v stubs.sim.sv before.sim.v after.sim.v compare.sv > compile.log 2>&1
vvp test.vvp | tee checked.log
vvp test.vvp +bypass | tee bypass.log
grep -q '^RANK_SIM PASS$' checked.log
grep -q '^RANK_SIM DETECTED$' bypass.log
CONTAINER

set -eu
analysis=$(cd "$(dirname "$0")" && pwd)
python3 "$analysis/trace.py" final.v
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/w" -w /w openroad/orfs:asap7lock-ot6 bash -ec '
libs=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
zcat "$libs"/asap7sc7p5t_INVBUF_RVT_TT*.gz > invbuf.lib
yosys -Q -p "read_liberty -ignore_miss_func invbuf.lib $libs/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib; write_verilog -noattr models.v" > models.log
'
iverilog -g2012 -s tb -o sim models.v slice.v "$analysis/tb.v"
vvp sim
sed 's/DFFHQNx1_ASAP7_75t_R ot_fcap_/DFFLQNx1_ASAP7_75t_R ot_fcap_/' slice.v > mutant.v
iverilog -g2012 -s tb -o neg models.v mutant.v "$analysis/tb.v"
if vvp neg > negative.log; then exit 1; fi
grep 'edge mismatch' negative.log
cat negative.log

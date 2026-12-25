# landing_depth bench (DIE-KV 12-23)

Real RTL (rtl/common ot_dp_clk_landing_ca.sv, ot_dp_clk_landing.sv, ot_meso_fifo.sv) simulated in verilator 5.032
(docker `verilator/verilator:v5.032`, run with `--entrypoint bash -e HOME=/tmp -e CCACHE_DISABLE=1`, repo mounted so that
`rtl/common` is found, or set `RTL=`).

* `run_depth.sh` / `tb_chain_depth.sv`: data side.  Reader start depth R and writer start depth W change the count origin;
  strap_k = K - R + W keeps the receiver stream equal to the unchanged partner (constant offset); 10 wrong straps must differ.
* `run_reset.sh` / `tb_chain_reset.sv`: reset side.  Extra start stages E = 0, 1, 2, each cleared by its own raw-reset tap:
  release order = partner + E, no early/late/X start, rings agree.  Mutants: stage without tap, late tap, strap not adjusted.

Both end with `RUN_*_RC 0` when every config passes and every mutant is red.  They cover the chain logic and ordering, not die STA.

# KV boot image of the live R5f plan (11ede0580d2c), one token period 293,439 (KV-BOOT-R5F, 2026-12-03)

Bind: epyc8/epyc10 KV-PUB-R5/combF/gateF/bind. Plan: plan_row_KV-PUB-R5-F.json. Profile and compiler base as
results/rtl/kv_img_mu833_1203_onet, plus per-group PC group-bus depth (`patch.py` applies it to that overlay; main has
the same code in tools/qwen_kv_die/kv_static_programme.py). Pad 152, F=5, H=1,467,195, T=293,439. The pair image
`d2d_cal_image.svh` is byte-identical to the one on main (compute `u_cseq`).

Mixed depth: pc_{WS,WN,ES,EN}_1 carry +1 stage on the slg o_pc group buses (calendar groups 1/9/17/25), the other 28
carry none. The shared global go and H0 compile at the deepest depth; each of the 28 shallower groups starts its four
controller ROM programmes one edge later. By construction every group then sees, on its own PC pins and ring puts, the
absolute edges of a compile in which all groups have its depth.

Golden (`golden.json`): PASS, 14,112 checks against the two uniform compiles. Mutation `--mutate no-pad`
(`mutation.json`): FAIL, 8,064 failures (each shallow PC issues 1 edge early). Image gates (`gates_verdicts.txt`):
token gate, tb_mu_kv_boot, 4 mutants + old-image control, link and equality checks PASS.

KV calendar ROM content: profile cal_pair_onet_1203, installed at the controller's default VIAMAP path
`physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19/content/` (byte-identical to the profile files; it was
absent from every tree before). Content only: no netlist, LEF or Liberty change.

Not verified / open: no die-level simulation. The calendar prices the group-bus stage on the controller go and H0 but
leaves the landing LD at 1, as the earlier uniform-depth compiles do; whether the return path of a PC with that stage
needs LD+1 is not established (the landing checker requires put and data on the same edge, and the die-level composition
of the element-internal stages has never been simulated). The live sealed R5f publish tree is not re-pointed.
Multi-user rates are compiled only.

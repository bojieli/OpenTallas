# R5f HGI calendar sensitivity

A four-cycle delay on the remote broadcast misaddresses half of a score write unless its shared ECTL tag and local score words are also retimed. Three extra ft6 stages raise the compiled return-service pad by three and change eight boot ROMs. No D1 variant has a complete latency receipt.

| Case | Modified bus-group sink members | Service pad | V RL / D RL | Compiled F / T / H (cycles) | Boot ROMs changed | Current cross-die pair check |
|---|---:|---:|---:|---|---:|---|
| Baseline R5f | 0 | 152 | 225 / 206 | 5 / 293439 / 1467195 | 0 | PASS |
| Broadcast +4 | 12 | 152 | 225 / 206 | 5 / 293439 / 1467195 | 0 | PASS |
| ft6 +3 | 10 | 155 | 228 / 209 | 5 / 293439 / 1467195 | 8 | FAIL, 2 image fields |
| Both | 22 | 155 | 228 / 209 | 5 / 293439 / 1467195 | 8 | FAIL, 2 image fields |

Each row is a fresh compiler execution on a private R5f bus-group overlay. The baseline matched all 14 archived R5f target HEX hashes. Both ft6 cases compiled an unchanged single-user period with return service need 1,820 cycles versus 1,817 at baseline. The current compute endpoint image disagrees with each new image on D2D_CAL_C_RX_IMG and D2D_CAL_K_TX_IMG. Deployment requires regenerated endpoint calendar content and new checks on the paired implementation. The comparison used the released compute image and KV profile. The R5f static builds have status COMPILED_NOT_QUALIFIED. No new throughput measurement, full-variant co-simulation or D1 sign-off follows from these periods.

## ft6 response, tag and request alignment

The two type instances carry ES and WS responses from slg_*_4 to vport_*_2. L2114 is the ES consumer lane. L2192 passes through the WS HGI and terminates at pv_S_1e. L2463 carries that response onward to its final WS vport. The overlay checks each lane, consumer and source and increments all five bound members (data, epoch, tag, valid and vflag). The incoming depths change from 35 to 38 on ES and from 37 to 40 on WS. ES_2's scheduled RT moves from 89 to 92; WS_2's moves from 82 to 85.

To stay inside the existing V-request DQ depth limit, the resulting programme calls for three additional request pad stages on each of twelve *other* V ports. These are WS0/1/3, WN0/1/2/3, ES1/3 and EN0/1/3. This is a compiler requirement on the affected request paths. The physical ft6 run alone does not supply them. Rebind the V request pads and regenerate both endpoints before claiming the new period on a die. The F-only row also applies as a provisional input price to a zero-added-cycle broadcast implementation that trades existing local gather ranks for crossing ranks and preserves three stages to both heads. Such a design must verify cycle equivalence, including its reset and control paths.

## Broadcast blind spot and tagged-word measurement

R5f has a passing 2,746/2,746 lane-latency receipt. D1 has no completed bind_lane_asbuilt receipt. The +4 overlay moves all twelve e/ti members at the remote head 2/3 gather inputs from nine to thirteen cycles across L408/L411/L472/L475. None of these lanes appears among the compiler's 706 mapped relay buses. The unchanged ROMs and period for the broadcast-only case leave the actual score path unresolved.

The bound hg wrapper feeds its local s0/s1 and remote s2/s3 into one four-score ECTL word. The ECTL K-pass slices its returned data and generates its tag and valid from u_tag/u_scv at depth SCD−1. One address covers the four head words. A narrow simulation extracted the real pin and mid relays and score/address RTL from ot_qkd_ectl_parts.sv and used address-distinct tagged input words with calibrated R5f transport ranks. All four variants made 343 valid writes, 1,372 head words each.

| Injected score delay | HXK | Wrong head words |
|---|---:|---:|
| Baseline | 15 | 0 |
| Remote s2/s3 +4 | 15 | 686 |
| Remote s2/s3 +4 | 19 | 686 |
| Remote s2/s3 +4 and local s0/s1 +4 | 19 | 0 |

The last row aligns four words and their address at this RTL cut only. A +4 production alternative also requires the affected ECTL variant, downstream score-valid timing, schedule and hard-view updates. Probe score inputs model transport and tags instead of computing FP scores. The simpler alternative is preserving the pre-existing timing contract as described above.

## Reproduction

Use an empty, admitted CODEX-C work directory on epyc10. Stage price_inputs.py and run.sh there. The run script takes its R5f overlay and plan from the archived KV-PERIOD and KV-BOOT-R5F sources, patches only its private compiler copy, and executes the four cases through the canonical run_mu833.sh. It applies no plan or boot edits to the archived sources. For the deployed-pair check, stage tools/qwen_static_schedule/xdie_period_check.py, rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh, results/rtl/kv_boot_r5f_1203/targets.sha256 and the price.json, kv_dcal.profile.json, link/dv/{receipt,user0_face_starts}.json and link/pair_calendar.json files under results/rtl/kv_img_mu833_1203_onet in reference/ with their repository paths. Run check_xdie.sh and summarize.py after all four builds complete.

The four-way compile ran as epyc10 oth-ubuntu-2452963-1796489566. Deployed-pair validation ran as oth-ubuntu-2623778-1796489891. The compiler ran in a private source overlay without Git metadata. The upstream recipe's git rev-parse annotation was empty, and the input artifacts matched the archived R5f baseline. Full outputs are on epyc10 under /dev/shm/CODEX-C/calendar1. receipt.json preserves the mappings, result hashes and per-case failures.

For the score probe, run score_tag_probe.py REPO EMPTY_OUT; compile the emitted score.sv and tb_score.sv with iverilog -g2012 -s tb, then run vvp under ot-run. epyc7 unit oth-ubuntu-2385759-1796489815 produced score.log.

## Matched F-only cross-die trial

The older deployed pair failed the FT6+3 trial at two packed constants. The independently regenerated compute include now matches the new R5f KV pair image byte for byte (SHA-256 b85bf16b38f4d55399155736222eb77cec3797af3bdbbbef984f03a993ab3fb2). Words 0 and 8 in each of D2D_CAL_C_RX_IMG and D2D_CAL_K_TX_IMG increase by 3 at bit 18. The 64×32 scalar calibration ROM profile remains byte-identical to the deployed profile. Integration must deliver the changed packed instructions to both endpoint sequencers and install the eight changed boot targets. Release pins were untouched.

The production token gate reproduced all 14 KV targets at pad 155, with 2,880 events, 288 service windows and zero collisions. The fresh compute command ROMs, KV frame and paired link each report T=293,439 cycles and H=1,467,195 cycles. xdie_period_check passed, including a second run with the actual per-user start lists. User 0 starts five times at k×293,439. Users 1–3 start at 2,044, 311,507 and 620,970 respectively, once per H. The production link checker passed 2,304 dependent commands and 21,072 link messages. The latest result is visible at 2,757, giving 42 clock edges before the output projection issues at 2,799. All 144 GAP words matched.

Verilator passed the native MU471 boot contract, AGES96 dispatcher and default AGES0 lockstep. A separate fresh KV dispatcher RTL simulation completed 16 tokens for four users over two frames. It matched 4,064 event edges and 2,530 user-0 lockstep edges. Perturbing the user-0 stage-5 GAP to seven cycles caused the expected mismatch at relative cycle 41,688. These benches exercise the dispatcher and calendar. Whole-pair co-simulation, physical verification of the twelve non-FT V-request delays and a D1 input bundle remain outstanding. This F-only result applies to the proposed zero-added broadcast topology conditional on physical and functional verification of its three gather stages on each head path.

To replay, stage the repository's results/rtl/kv_img_mu833_1025/fsdump.py and recheck.py into reference/ with their repo-relative paths. The older archived frame collector omits LINK and reconstructs a different schedule. Execute coherent.sh under ot-run after the four trial builds, then trial_boot.sh and coherent_receipt.py "$PWD" "$PWD/coherent3" under ot-run. The matched results are in coherent3/check.json, coherent3/coherent_receipt.json and coherent3/gate.log. The associated admission receipts appear alongside this report.

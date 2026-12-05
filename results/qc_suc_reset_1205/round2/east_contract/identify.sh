set -eu
root=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/gen/sle_st_a_v2__pv4242de79
k=$root/eco2_20261205_064741_2212769/x1
a=/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_st_a_v2__pv4242de79__eb1e73448b
b=$(ls -d "$k"/run/results/asap7/*/base)
sha256sum "$b"/6_final.{odb,spef,def} "$a"/base/6_final.{odb,spef,def} > hashes.txt

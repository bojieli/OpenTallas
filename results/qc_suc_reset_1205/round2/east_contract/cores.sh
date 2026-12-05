set -eu
root=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/gen/sle_st_a_v2__pv4242de79
k=$root/eco2_20261205_064741_2212769/x1
m=/srv/opentallas-scratch2/claude/MERGED-DRC
type=qwen_compute__sle_st_a_v2__pv4242de79__d1fd73ca
python3 -I cores.py "$k" "$m/out/drc/$type" "$m/rec/$type/view_sources.json" > cores.txt

# QC HC0 and HEAD SerDes placement probe follow-up

## QC sle_hc0__cl05696ed1, r002t attempt 2

Viewed epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_hc0__cl05696ed1/attempt_2/gen/sle_hc0__cl05696ed1/review/{rudy,density,flight_lines}.png. There are localized demand peaks along the lower cross-band, west spine and lower east edge in a macro-free type. The post-place estimate is -1336.555 ps, with 150 endpoints below -150 ps. The flight-line render mapped zero timing endpoints. The running arm reports zero GRT overflow, so preserve it through detailed route and trace the worst timing group from the native path report separately.

## HEAD hd_serdes, r18w14a attempt 1

Viewed epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/gen/hd_serdes/run/layout_review/place/{layout,density}.png. The active south band clusters cmem, dmem and the decoder, with separate access pockets east and west. The placement report flags 1.03 pin-track use and 786.5 um fanout spread. The retained GRT stage completed at zero overflow. Keep the live route, and use its pin-access and detailed-route markers to locate any next form correction. The two placement images have no PG overlay for a continuity judgment.

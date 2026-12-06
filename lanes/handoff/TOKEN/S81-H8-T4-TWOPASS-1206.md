# S81 t4 H8 two-pass landing and attention

The existing two-pass service programme fixture was rebuilt with the relevant t4 kit defines from plan `1dcaf9661822`. Each seed runs four T52/T32 jobs with two H8 passes, filtered ROWX export, host writes, PC reads and warm reset between jobs. It compares the flops and active SRAM landing against one another on every cycle. Both use the native RT2 load calendar.

Epyc7 unit `oth-ubuntu-481691-1796589596` exited zero. Seed 1 passed all 12,592 comparisons and seed 2 passed all 12,595. Per seed, eight GO frames led to eight engine GO observations. The bench observed 84 score beats, 72 P.V head beats, 360 P.V words and 40 export words, with zero core faults and zero PC model errors. The delayed-SRAM-read and corrupted engine SRAM controls failed on both seeds.

The first attempt `oth-ubuntu-458810-1796589540` stopped ahead of elaboration. The historical script did not name the source files that provide `ot_s81_svc_rt2_load_calendar` and `ot_s81_svc_merge_h8_split`. The corrected script adds the two real files from the same source checkout and preserves the first log.

This evidence covers two-pass landing, attention, and the named controls. The independent arithmetic oracle for fixed T32 is in `S81-H8-T4-1206`. A compiler-emitted full role handoff through SOP/SOT and whole-token retirement still require their own test.

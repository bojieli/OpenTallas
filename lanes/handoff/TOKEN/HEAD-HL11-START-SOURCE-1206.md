# HEAD HL11 START source diagnostic

The exact input is the HEAD-HL8 gate source plan `d563c2212b3c` and sidecar `d8f592e0e9f7`. Its prior 10/10 form verdict covers HL11 before the START provider. The private source diagnostic ran the existing START resolver and shared the abutted host_e/host_w provider. It produced plan `f6c6ae6fbaca`, sidecar `b28aff330161` and stage manifest `fbd99aa51b01`.

The resolver emitted 358 origins at +4 boot cycles, 1,457 stages and 6,233 flops before host sharing, including five reset-relay flops. It checked the original 427 frozen sidecar ring identities and reported zero provider errors with a maximum START hop of 399.33 µm. Root settle is 88 with a modeled raw relative span of 72 and four guard cycles. There are 182 falling-edge START launches.

The timing inputs were the archived W14a +4 stage manifest and the surviving older HEAD measured-arrival proof from CLKBAY headsafe. The resolver used nearest part taps. It had zero measured START stage taps and no count-align crossing recheck. Three elaboration sink inventories were recovered from the retained W14a source with the same manifest used by HL11, `09871a954648`. The archive contains the pre-reseat shared source and reports. It is a source diagnostic.

The exact HL11 pass-3 raw TT/FF arrival files were absent from the accessible fleet copies. The staged HL11 source retains its recorded tap offsets. Physical seating requires current flop-bay maps, correct row orientation and a new START tap measurement. A combined form/bind, one measured count-align solve with this START tree, and a native bench then have distinct receipts to close. The existing W14a +4 and +10 compiler results remain on their original basis.

Run epyc9 `oth-ubuntu-1971467-1796588519` in `HEAD-HL8/east/start_hl11_1206`, with shared source in `source_diagnostic_v4/share`.

The later automatic reseat moved 78 clusters toward open channels because current flop-bay maps were absent. It left 1,372 clusters with 5,868 flops held. Even on the same older-clock model it produced four wrong origin ages at both corners. turnE4a moved to +3, and sst9, sst10 and lk_ES1 moved to +5. The driver exited zero because its exit code does not incorporate these diagnostic timing errors without an explicit expected-file check. Reseat plan `b495f94dea38` fails the +4 age contract and is excluded from this archive.

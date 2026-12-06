# Two combinational distribution branches

The input is the 833 ps t4 hold backup, SHA-256 d0d1f63ae0cc7a3cc645c0a96148c1eb861680870f4f66a6e169ece791830c7e. One new reader-start branch drives an existing repeater input. A second drives an existing SX reset repeater input. The script traces every old upstream stage back to its named source and accepts only positive single-output buffers. Each new branch starts at the same source polarity and ends at the same original input. Cell seating respects occupied sites, fixed macros and row orientation. Eighteen new positive buffers are placed, seven on the reader branch and eleven on the SX branch.

OpenROAD check_placement passed. Native setup WNS on the complete row improved from −40.3692 ps to −26.7192 ps and TNS from −828.9329 ps to −362.2289 ps. The new worst path runs from bin input bit 45 to SX output bit 269. Kit WNS was −16.5737 ps, and calibrated v6 WNS was −6.7172 ps. The different estimates use the same 833 ps clock and source placement.

The durable result is epyc10 /srv/opentallas-scratch2/claude/CODEX2-SVC/guarded_spurs/guarded_spurs.odb, SHA-256 0d9883b58235e786c9bd9a71194df2a2fc5f2646afc582feb3154f0d391b726d. An independently verified identical copy is on epyc8 under CODEX2-SVC/route/guarded/3_place.odb.

A fresh independent FF reopen of this database gave internal hold +0.65575 ps on native RC, +0.01449 ps on kit RC and +1.34015 ps on calibrated RC. The native all-path minimum including ports was −129.35883 ps. These are pre-CTS measurements. The two distribution branches retained the minimum internal values measured on the 33-buffer SRAM hold backup.

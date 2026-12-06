# KV v2 whole-partition timing ECO

The candidate `972111e7d543` measured **−41.711 ps TT setup and +5.651 ps FF internal hold at 833 ps** in independent OpenROAD sessions after reloading the saved ODB. Both use global-route parasitics and the kit clock constraints. Placement passed, and the native supply audit found 0 open terminals out of 1,014,654. The archived parent had 596 open terminals out of 1,014,824.

OpenROAD’s GRT RC estimator emitted EST-0026 for 12 distinct pin attachments in the source and seven in the candidate. Six of those seven candidate nets occur in the TT report’s 13,786-net union. These incomplete guide attachments qualify both timing estimates. The full-route run starts from empty guides.

The first change removed 85 unbranched data buffers and moved 20 on paths from latches to four pair macros. The second change moved seven buffers in three remaining trees and assigned six data nets to M6–M8. A smaller, noninverting hold cell replaced one buffer on the only failing internal FF path, between feedthrough stages 2 and 3. These changes preserve the outline, cycle count and the clock signature across 4,148 nets. The data cells occupy 17.88966 µm² less area.

Use the epyc9 December 5 wave kit recorded in [evidence.json](evidence.json). Its input ODB is `041a7669242c`. The epyc13 December 3 K2 sibling is `b73bc08663cd` and has a different guide digest. The replay script checks its input ODB before writing. Under ordinary fleet admission, pass the source kit and a new durable lane directory to `replay.sh`. It loads the pinned image as the current user and mounts the source kit read-only.

The historical full signal route measured 17,289 overflow. The first and second data ECOs routed 62 and 10 changed nets respectively. The zero in either incremental route applies only to those nets. The exact-view full route starts from the combined ODB, erases all inherited guides and access points and rebuilds them. Its unit, working directory and input digest are recorded in the evidence file.

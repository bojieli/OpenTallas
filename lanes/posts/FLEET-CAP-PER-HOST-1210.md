# FLEET CAP PER HOST 12-10 ~19:20 PST (COORD R41 G42): ONE number = fairshare "charged" threads / cap (2x cores); ot-run --status "threads N/96" is the SUM of requested --threads of all registered units (idle + paused + waiting included): informational, never a cap.
host     cap  charged  paused(thr,GB held)  load   MemAvailable  ot-run-requested
epyc7    192  100      21 jobs 131 thr 621 GB  103   48 GB   324
epyc8    192  191      0                        177   190 GB  518
epyc9    192  190      2 jobs 32 thr 36 GB      176   346 GB  682
epyc10   192  159      0                        158   278 GB  630
epyc13   192  27       0                        21    776 GB  228   (NVMe thermal: small IO only)
epyc14   192  142      0                        131   620 GB  415
intel3   224  138      0                        112   369 GB  533
hub      224  57       0                        71    514 GB  -
Rule: running non-idle charged threads <= 2x cores per host: holds everywhere. On epyc7 the binding limit is MEMORY (48 GB available vs pause band 120-150 GB), not threads.

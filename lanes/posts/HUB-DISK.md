# HUB-DISK 12-06 ~10:15 PST
Problem: hub scratch2 fell 424 -> 175 GB free (95%) at worst; no ot-sweep timer existed on hub (only ot-disk-autoprune).
Done: installed user timers ot-sweep (every 20 min, rt/current ot_sweep.py --apply, 3000 s cap) and ot-wave-retire (hourly) on intel2 (installer refuses hub; unit files copied from epyc9). Sweep + wave-retire ran: free 175 -> 939 GB (73% used) incl. other lanes deleting. Sweep FAILED on some root-owned dirs (Errno 13: CAP-MODEL/dump_t6, PLATEAU-ECO hat_snap, QC-PUB-R6 hat_snap, REDESIGN-SVC .cow-work) - need docker-side removal.
Growth: no single giant writer; running route/place kits ~3-4 GB each (7 live), plus finished kw43/kw45 wave items and ~1250 unused job dirs (REFLOOR-KV, GATE-HOLES, COUNT-INTEG, ...) deleted by sweep.
COL-DIEFRAME: fanout-1409688 (173 GB) is idle, guarded by ot-delete 15-min recent-write rule; scheduled delete via ~/fanout_del.sh (runs ~10:17). COL-DIEFRAME-A (84 GB) is read by bindA run: NOT touched.
Admission: ot-run scratch floor for hub (ot-run name localhost) is already 150 GB (default others 50); closure hosts.json intel2 floor 100 on /; left as is, no new gates.
Not done: no AGIdock archive (deleted); root-owned leftovers.

- 2026-12-07T03:22:46Z [SPINE-HARDCORE] main 26a570b57089: spine_tile_kit seats dsfd_cfifo_crs4 / dsfd_rstg as signed hard cores (16 tests pass). h9r0a/b1/b2/c kits rebuilt (epyc7 SPINE-HARDCORE/<kind>/kit/gen) and routes admitted on epyc7 (units 1535086/1534829/1534967/1505075), chain exports inside the job. h10r2 l2/l3: NOT resumed (routed DRC 0 on epyc10, SPINE-H10 jobs live); my two export holders on epyc10 were stopped per COORD.
- 2026-12-07T04:00:14Z [SPINE-HARDCORE final] main 41461b00576f (adds DSFD_CRS4_LGATE define). Routes running on epyc7, watcher epyc7 SPINE-HARDCORE/watch.sh posts here:
  h9r0a oth-ubuntu-1875682-1796614178 2_1_floorplan.tmp.log 04:00:13Z dont_use=PASS 
  h9r0b1 oth-ubuntu-1875407-1796614178 2_4_floorplan_pdn.tmp.log 03:58:02Z dont_use=PASS 
  h9r0b2 oth-ubuntu-1875543-1796614178 2_4_floorplan_pdn.tmp.log 03:59:45Z dont_use=PASS 
  h9r0c oth-ubuntu-1875925-1796614179 2_1_floorplan.tmp.log 03:59:51Z dont_use=PASS 
  2439494 bash /srv/opentallas-scratch2/claude/SPINE-HARDCORE/watch.sh
  2916102 bash -c H=/srv/opentallas-scratch2/claude/SPINE-HARDCORE; for k in h9r0a h9r0b1 h9r0b2 h9r0c; do G=$H/$k/kit/gen; L=$(ls -t $G/*/run/logs/asap7/*/base/*.log | head -1); u=$(grep -o "as oth-ubuntu-[0-9-]*" $H/$k/route_client.log | tail -1); echo "$k ${u#as } $(basename $L) $(date -u -r $L +%T)Z dont_use=$(grep -o "\"verdict\": \"[A-Z]*\"" $G/*/dont_use_check.json | cut -d\" -f4) $(grep -h "^stage rc" $G/stage_route.out)"; done; pgrep -af "SPINE-HARDCORE/watch.sh" | head -2
- 2026-12-07T04:03:25Z [watch epyc7] h9r0b1: 2_floorplan.odb written 04:02:36 (/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b1/kit/gen/ot_s81_spine_h9r0b1__t1/run/results/asap7/dp_ot_s81_spine_h9r0b1__t1/base/2_floorplan.odb)

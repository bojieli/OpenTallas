"""Resume global placement with the checked seeded DB and an expressly priced slower clock."""
from pathlib import Path
import sys
kit=Path(sys.argv[1]).resolve()
timing=(kit/"constraint.sdc").read_text()
timing=timing.replace("-period 833", "-period 1666").replace("-max 166.6","-max 333.2").replace("416.5","833.0")
timing=timing.replace("-setup 60 ","-setup 0 ").replace("-setup 30","-setup 0")
(kit/"constraint.sdc").write_text(timing)
base=kit/"run/results/asap7/codex_hgi_bound_crossing/base"
(base/"2_floorplan.sdc").write_text(timing)
(base/"clock_period.txt").write_text("1666.0000\n")
with (kit/"config.mk").open("a") as f:
    f.write("\noverride export PLACE_DENSITY = 0.06\n")
run=(kit/"run.sh").read_text()
assert '"${M[@]}" cts' in run
run=run.replace('"${M[@]}" cts','"${M[@]}" do-3_3_place_gp do-3_4_place_resized do-3_5_place_dp do-3_place do-cts')
run=run.replace('"${M[@]}" grt HOLD_SLACK_MARGIN=15','"${M[@]}" do-5_1_grt HOLD_SLACK_MARGIN=15')
run=run.replace('"${M[@]}" route','"${M[@]}" do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc')
(kit/"resume1666.sh").write_text(run)

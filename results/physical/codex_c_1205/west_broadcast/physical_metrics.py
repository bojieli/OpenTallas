"""Collect reported stage slacks and mark their timing context explicitly."""
import json
import sys
from pathlib import Path


def summarize(kit):
    logs = next(kit.glob("run/logs/asap7/*/base"))
    results = []
    for stage, prefix in (("3_3_place_gp","globalplace"),("3_5_place_dp","detailedplace"),
                          ("4_1_cts","cts"),("5_1_grt","globalroute"),("5_2_route","detailedroute"),
                          ("6_report","finish")):
        source = logs / (stage+".json")
        if not source.is_file():
            continue
        info = json.loads(source.read_text())
        metrics = {key: info[prefix+"__"+key] for key in
                   ("timing__setup__ws","timing__hold__ws","route__drc_errors","design__instance__count__macros")
                   if prefix+"__"+key in info}
        results.append(dict(stage=stage, **metrics))
    return {"kit":str(kit), "stages":results}


if __name__ == "__main__":
    print(json.dumps(summarize(Path(sys.argv[1])),indent=2))

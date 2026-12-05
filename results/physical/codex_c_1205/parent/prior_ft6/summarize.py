import json
from pathlib import Path
old=json.loads(Path("diagnose.json").read_text())
new=json.loads(Path("current_worker.json").read_text())
a7=json.loads(Path("a7_path.json").read_text())
a6=json.loads(Path("logic.json").read_text())[old["target"]]
r={"old_worker_dbu":old["worker"],"old_reported_net":old["target"],"old_terminals":a6["terminals"],"old_logic_source":a6["logic_upstream"],"old_logic_sinks":a6["logic_downstream"],"old_net_guides_in_worker":old["guide_hits"][old["target"]],"a7_has_old_name":old["target"] in new["rows"],"a7_guide_hits_on_equivalent_path":a7["guide_hits"],"a7_path_segments":len(a7["path"]),"a7_total_guides_on_path":a7["guides"],"a6_distinct_local_ft6_nets":len(old["ft6_hits"]),"a7_distinct_local_ft6_nets":len(new["ft6_hits"]),"a6_distinct_guide_nets":len(old["guide_hits"]),"a7_distinct_guide_nets":len(new["guide_hits"]),"pg_boxes":len(old["pg"]),"pg_boxes_equal":sorted(old["pg"])==sorted(new["pg"])}
Path("a6_a7.json").write_text(json.dumps(r,indent=1)+"\n")

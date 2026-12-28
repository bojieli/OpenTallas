# verdict.py NAME NEWODB SHA256 ROUTE_DRC COUNT_JSON : "REPEND ..." and exit 0 only if the route check says 0 and the deck counts 0
# own markers; anything else (markers left, router markers, route check refused) is "NOTCLEAN ..." and exit 2.  lane DRC-FIX
import json, sys

name, odb, sha, rd, counts = sys.argv[1:]
clean = rd == "0" and json.loads(counts)["own_total"] == 0
print("REPEND" if clean else "NOTCLEAN", name, odb, sha, "route_drc=" + rd, counts)
sys.exit(0 if clean else 2)

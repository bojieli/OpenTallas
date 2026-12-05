"""Record compiled outputs and run the cross-die checker with exact token starts."""
from pathlib import Path
import hashlib
import json
import sys
from collections import defaultdict

root = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
gate = out / "gate"
link = gate / "link"
ref = root / "reference"
sys.path.insert(0, str(ref / "tools/qwen_static_schedule"))
import xdie_period_check as xdie

def read(p):
    return json.loads(p.read_text())

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

price = read(link / "image/price.json")
frame = price["frame"]
starts = defaultdict(list)
for row in (link / "kv_bench_starts.txt").read_text().splitlines():
    edge, user, index = map(int, row.split())
    if edge < frame["H"]:
        assert len(starts[str(user)]) == index
        starts[str(user)].append(edge)
assert [len(starts[str(i)]) for i in range(4)] == frame["tokens_per_frame"]
frame["token_starts"] = dict(starts)
compute = out / "compute/d2d_cal_image.svh"
data = xdie.load(out / "record", compute, [])
data["price"] = price
bad, facts = xdie.check(**data)
assert not bad, bad
results = {"qualification": "Provisional R5f F-only input trial", "token_starts_check": facts,
           "findings": bad, "frame": frame, "compute_cmd": read(link / "dv/receipt.json"),
           "kv_static": read(gate / "static.json"), "link_check": read(gate / "link_check.json")}
files = [compute, root / "B0F3/image/img_bnd/d2d_cal_image.svh", link / "pair_calendar.json", link / "dv/user0_face_starts.json",
         link / "kv_bench_starts.txt", out / "kvrom/kv_dcal.profile.json", out / "kvrom/kv_dcal.hex"]
results["sha256"] = {str(p.relative_to(root)): digest(p) for p in files}
dep = ref / "results/rtl/kv_img_mu833_1203_onet/kv_dcal.profile.json"
assert digest(files[-2]) == digest(dep)
(out / "coherent_receipt.json").write_text(json.dumps(results, indent=2) + "\n")
print("KV profile byte-identical to deployed ROM profile. F-only token-start and pair checks PASS", facts)

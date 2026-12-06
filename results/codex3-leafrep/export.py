"""Export the actual routed database and timing views privately; physically shared files are hardlinked."""
import hashlib
import json
import os
import sys
from pathlib import Path

kit, timing, abstract, fresh, short, out = map(lambda p: Path(p).resolve(strict=True), sys.argv[1:])
base_path = Path("asap7/dp_ot_s81sl_leaf__t74/base")
r = kit / "run/results" / base_path
logs = kit / "run/logs" / base_path
top = "s81p_ot_s81sl_leaf__t74"
record = Path(os.environ.get("EXPORT_SIGNOFF", str(timing / "signoff.json"))).resolve(strict=True)
s = json.loads(record.read_text())
fresh_counts = json.loads((fresh / "counts.json").read_text())
scan = json.loads((short / "short_scan.json").read_text())
assert Path(s["inputs"]["odb"]).samefile(r / "6_final.odb")
assert Path(s["inputs"]["spef"]).samefile(r / "6_final.spef")
assert Path(s["inputs"]["sdc"]).samefile(kit / "constraint.sdc")
assert Path(fresh_counts["router_metrics"]).samefile(logs / "5_2_route.json")
assert Path(fresh_counts["odb"]).samefile(r / "6_final.odb")
assert s["policy"]["period_ps"] == 833

hashes = {}
def link(src, rel):
    dest = out / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not src.is_file() or src.stat().st_size == 0:
        raise ValueError(f"absent or empty: {src}")
    os.link(src, dest)
    h = hashlib.sha256()
    with src.open("rb") as fh:
        for chunk in iter(lambda: fh.read(4 << 20), b""):
            h.update(chunk)
    hashes[rel] = dict(sha256=h.hexdigest(), bytes=src.stat().st_size, source=str(src))

for ext in ("odb", "def", "sdc", "spef", "v"):
    link(r / f"6_final.{ext}", f"base/6_final.{ext}")
link(r / "5_2_route.odb", "base/5_2_route.odb")
for name in ("constraint.sdc", "config.mk", "flow_tag", "bound_macro_paths.json", "macro_place.tcl", "io.tcl", "istations.tcl", "landing_placement.tcl"):
    link(kit / name, f"kit/{name}")
link(logs / "5_2_route.json", "logs/5_2_route.json")
link(record, "signoff/signoff.json")
for corner in ("tt", "ff"):
    assert s["corners"][corner]["done"] and s["corners"][corner]["rc"] == 0
    link(timing / corner / "corner.json", f"signoff/{corner}/corner.json")
    link(timing / corner / "libraries.json", f"signoff/{corner}/libraries.json")
    link(timing / f"{top}_{corner}.lib", f"view/{top}/{top}_{corner}.lib")
link(abstract / "abstract_exact_receipt.json", "audits/abstract_exact_receipt.json")
link(abstract / "abstract.lef", f"view/{top}/{top}.lef")
link(fresh / "counts.json", "audits/fresh_counts.json")
link(short / "short_scan.json", "audits/short_scan.json")
merged_dir = os.environ.get("EXPORT_MERGED_DIR")
if merged_dir:
    merged = Path(merged_dir).resolve(strict=True)
    owner = json.loads((merged / "owner_status.json").read_text())
    verdict = json.loads((merged / "merged/verdict.json").read_text())
    assert s["verdict"] == "SIGNED" and owner["merged_status"] == verdict["verdict"] == "PASS"
    link(merged / "merged/verdict.json", "audits/merged_verdict.json")
    link(merged / "owner_status.json", "audits/merged_owner_status.json")
    link(Path(os.environ["EXPORT_CLOCK_AUDIT"]), "audits/routed_clock_sites.log")
    link(Path(os.environ["EXPORT_QUALIFICATION"]), "audits/qualification.log")
    assert verdict["parent_def_sha256"] == hashes["base/6_final.def"]["sha256"]
odb_hash = hashes["base/6_final.odb"]["sha256"]
assert odb_hash == fresh_counts["odb_sha256"] == (short / "sha256").read_text().splitlines()[0].split()[0]
assert fresh_counts["router_metrics_sha256"] == hashes["logs/5_2_route.json"]["sha256"]
assert (abstract / "odb.sha256").read_text().split()[0] == odb_hash
assert scan["shapes"] > 0
sys.path.insert(0, str(kit))
import signoff_profile
measurement = signoff_profile.internal_hold_measurement(s)
report = dict(
    schema="opentallas.codex2_leaf74.export.v1", host=os.uname().nodename, kit=str(kit),
    design=top, period_ps=s["policy"]["period_ps"], timing_tool_verdict=s["verdict"],
    setup_tt=s["checks"]["setup_tt"], hold_ff_internal=measurement,
    router_drc=fresh_counts["router_drc_errors"], fresh_drc=fresh_counts["fresh_total"],
    fresh_by_class=fresh_counts["fresh_by_class"], short_scan={k:scan[k] for k in ("shapes", "shorts", "net_pairs")},
    equivalence="PENDING", merged_drc="PASS" if merged_dir else "separate merged record required", contents=hashes,
)
(out / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")
print(str(out / "manifest.json"))

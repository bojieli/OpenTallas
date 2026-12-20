"""Retain and verify an exact placed Flow Canary kit before routing it."""
import argparse
from datetime import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import shlex
import subprocess
import time
from zoneinfo import ZoneInfo

TYPE_ROUTE = "bash {gen}/run_kit.sh {kit} route {mem} {cpus}"
ACCEPT = {"GOOD", "OK", "ISSUES-ACCEPT"}
REJECT = {"BAD", "ISSUES"}
IMAGES = ("floorplan.png", "density.png")
HUB_TZ = ZoneInfo("America/Los_Angeles")
MAX_ROUTE_WAIT_S = 30 * 60
REVIEW_KEEP_S = 12 * 3600
ADMISSION_HOSTS = "intel1,epyc7,epyc8,epyc10,epyc13,epyc14,intel3"
REVIEW_FILES = (
    "autopilot/render_review.sh", "autopilot/render_review.py",
    "ref_tile/layout_dump.tcl", "ref_tile/layout_png.py", "ref_tile/layout_review.tcl",
)
GEOM_FILES = tuple("autopilot/" + n for n in (
    "geom_check.sh", "geom_dump.tcl", "geom_grt.tcl", "geom_rules.py", "geom_png.py", "placed_scan.py", "geom_memory.py",
    "geom_corridor.py"))
GEOM_PUBLISH = ("auto_geom.json", "placed_scan.json", "geom.tsv", "check.json")
HEAD = re.compile(r"GEOM VERDICT \[([^\]]*)\] (\S+)/(\S+) (?:attempt_|a)(\d+)\b")
STAMP = re.compile(r"^-\s+(\d{4}-\d\d-\d\d \d\d:\d\d)")
KIT = re.compile(r"(?:^|\s)kit=([^\s`]+)")
VERDICT = re.compile(r"\s*(ISSUES-ACCEPT|GOOD|OK|BAD|ISSUES)\b")


def supported(spec):
    return spec.get("flow") == "type" and spec.get("run") == TYPE_ROUTE


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write_json(path, data):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2) + "\n")
    temp.replace(path)


def receipt_path(run):
    return Path(run) / "gen" / "placement_review" / "placed.json"


def read_receipt(run):
    return json.loads(receipt_path(run).read_text())


def checkpoint(kit):
    bases = list(kit.glob("run/results/asap7/*/base"))
    if len(bases) != 1:
        raise ValueError("expected one placed results directory")
    odb = bases[0] / "3_place.odb"
    if not odb.is_file() or not odb.stat().st_size:
        raise ValueError("3_place.odb is missing or empty")
    if any(bases[0].glob("[456]_*.odb")):
        raise ValueError("kit already contains post-placement checkpoints")
    return odb


def resume_module(kit):
    kr = importlib.util.spec_from_file_location("kit_resume", kit / "kit_resume.py")
    if not kr or not kr.loader:
        raise ValueError("kit does not support the stock stage resume")
    resume = importlib.util.module_from_spec(kr)
    kr.loader.exec_module(resume)
    return resume


def report_producers(kit):
    return {"kit": str(kit), "runner": digest(kit.parent / "run_kit.sh"),
            "classifier": digest(kit / "kit_resume.py")}


def before_place(a):
    """The harness holds this evidence in memory across the stock place command."""
    kit = Path(a.kit)
    if (kit / "run/results").exists() or resume_module(kit).placement_reports(str(kit)):
        raise ValueError("expected fresh GEN without placement checkpoints or reports")
    print(json.dumps(report_producers(kit)))


def placed_reports(kit, before):
    if report_producers(kit) != before:
        raise ValueError("placement runner or classifier changed")
    reports = resume_module(kit).placement_reports(str(kit))
    for name in reports:
        if name.endswith(".json"):
            obj = json.loads((kit / name).read_text())
            if not isinstance(obj, dict):
                raise ValueError("invalid placement report: " + name)
            if name.startswith(("kit_preflight_", "preflight.")):
                ok = (obj.get("schema") == "opentallas.kit_preflight.v2" and obj.get("kit") == str(kit)
                      and obj.get("verdict") == "PASS")
            elif name == "place_setup_stop.json":
                ok = obj.get("stopped") is False and "wns" in obj
            elif name == "netpipe/last_measure.json":
                ok = obj.get("db") == "3_place.odb" and obj.get("stage") == "place"
            else:
                ok = obj.get("schema") == "opentallas." + Path(name).stem + ".v1"
            if not ok:
                raise ValueError("invalid placement report: " + name)
        elif name.endswith(".tsv"):
            prefix = b"#tt_path_dump v1 endpoints " if "/" in name else b"time\titer\tstage\twns_ps\ttns_ps\tnfail\taction\tdb\n"
            with (kit / name).open("rb") as stream:
                if stream.read(len(prefix)) != prefix:
                    raise ValueError("invalid placement report: " + name)
    if "preflight.json" in reports and not any(
            k.startswith("kit_preflight_") and v == reports["preflight.json"] for k, v in reports.items()):
        raise ValueError("preflight differs from dated placement report")
    return reports


def render(a):
    kit, out = Path(a.kit), Path(a.out)
    odb = checkpoint(kit)
    placed_sha = digest(odb)
    out.mkdir(parents=True, exist_ok=True)
    tools = out / "tools"
    tools.mkdir(exist_ok=True)
    for path in Path(a.tools).iterdir():
        (tools / path.name).write_bytes(path.read_bytes())
    summary = out / "placement_only.json"
    write_json(summary, {"verdict": "PLACEMENT REVIEW", "reasons": []})
    write_json(out / "review.json", {"kit": str(kit), "odb": str(odb), "signoff": str(summary),
                                    "image": a.image, "id": out.parent.parent.name[-55:],
                                    "title": f"Flow Canary {a.die}/{a.item} exact placement"})
    for name in IMAGES:
        (out / name).unlink(missing_ok=True)
    subprocess.run(["bash", str(tools / "render_review.sh"), str(out)], check=True)
    if digest(checkpoint(kit)) != placed_sha:
        raise ValueError("placement checkpoint changed during rendering")
    doc = {"die": a.die, "item": a.item, "attempt": 1, "src_commit": a.src_commit,
           "kit": str(kit), "kit_location": f"{a.host}:{kit}", "odb": str(odb),
           "odb_sha256": placed_sha, "runner_sha256": digest(kit.parent / "run_kit.sh"), "ready_at": time.time(),
           "images": {name: digest(out / name) for name in IMAGES}}
    if getattr(a, "before_place", None):
        before = json.loads(a.before_place)
        doc["placement_producers"] = before
        doc["placement_reports"] = placed_reports(kit, before)
    certificate = getattr(a, "input_certificate", None)
    if certificate:
        path = Path(certificate)
        if path.is_file() and not path.is_symlink():
            doc["placement_inputs_file_sha256"] = digest(path)
    write_json(out / "placed.json", doc)
    print(f"CANARY WAIT-VISUAL {a.die}/{a.item} attempt_1 kit={doc['kit_location']} "
          f"odb_sha256={placed_sha} views={out}/{','.join(IMAGES)}")


def kit_outline(kit):
    """'WxH' (um) from the kit's budget.json / freeze.json outline_um (as kit_wave.outline_cmd), '' when absent."""
    for name in ("budget.json", "freeze.json"):
        try:
            o = json.loads((Path(kit) / name).read_text()).get("outline_um")
        except (OSError, ValueError, AttributeError):
            continue
        if o:
            return f"{o[0]}x{o[1]}"
    return ""


def geom_rules_args(kit, die, item):
    """Same AUTO-GEOM rule arguments production uses at 3_place with the GRT probe deferred (kit_wave.placed_geom_check)."""
    rules = ["--all-kits"]
    outline = kit_outline(kit)
    if re.fullmatch(r"[\d.]+x[\d.]+", outline):
        rules += ["--outline", outline]
    return rules + ["--title", f"{item} CANARY {die} 3_place", "--grt-deferred"]


def geom(a):
    """AUTO-GEOM of the exact placed checkpoint, read-only on the kit: writes auto_geom.json (+ placed_scan.json, geom.tsv) under
    OUT through the production geom_check.sh (no GRT probe: native GRT follows the reviewed placement)."""
    kit, out = Path(a.kit), Path(a.out)
    odb = checkpoint(kit)
    placed_sha = digest(odb)
    out.mkdir(parents=True, exist_ok=True)
    for name in GEOM_FILES:
        src = Path(a.tools) / Path(name).name
        if src.is_file():
            (out / src.name).write_bytes(src.read_bytes())
    if not (out / "geom_check.sh").is_file():
        raise ValueError("geom_check.sh missing from the geom tools")
    for name in GEOM_PUBLISH:
        (out / name).unlink(missing_ok=True)
    write_json(out / "check.json", {"id": ("canary-" + kit.name).replace("_", "-")[:60], "odb": str(odb), "image": a.image,
                                    "mem_gb": int(a.mem), "grt": False, "rules_args": geom_rules_args(kit, a.die, a.item)})
    result = subprocess.run(["bash", str(out / "geom_check.sh"), str(out)], check=False)
    if digest(checkpoint(kit)) != placed_sha:
        raise ValueError("placement checkpoint changed during AUTO-GEOM")
    if not (out / "auto_geom.json").is_file():
        raise ValueError(f"AUTO-GEOM produced no auto_geom.json (rc {result.returncode})")
    print(f"CANARY AUTO-GEOM {a.die}/{a.item} rc={result.returncode} {out}/auto_geom.json")
    return result.returncode


def publish_geom(a):
    """Hub side: copy the returned AUTO-GEOM files to RUN/geom, where auto_visual_review.remote_info reads them (production layout)."""
    run = Path(a.run)
    src = run / "gen" / "placement_review" / "geom"
    names = [n for n in GEOM_PUBLISH if (src / n).is_file()]
    if "auto_geom.json" not in names:
        raise ValueError("no returned auto_geom.json to publish")
    dest = run / "geom"
    dest.mkdir(exist_ok=True)
    for name in names:
        temp = dest / f".{name}.tmp"
        temp.write_bytes((src / name).read_bytes())
        temp.replace(dest / name)
    print(f"CANARY GEOM PUBLISHED {dest}/auto_geom.json")


def line_verdict(tail):
    depth = 0
    for i, char in enumerate(tail):
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(0, depth - 1)
        elif char == ":" and not depth and (m := VERDICT.match(tail, i + 1)):
            return m[1]
    return None


def latest_decision(doc, log):
    """Return the last current human verdict and line identity for this exact kit."""
    row = doc["die"], doc["item"], str(doc["attempt"])
    ready_minute = int(doc["ready_at"]) // 60 * 60
    verdict = None
    for line in log.splitlines():
        h, ts, kit = HEAD.search(line), STAMP.match(line), KIT.search(line)
        if not h or not ts or not kit or h.group(2, 3, 4) != row or kit[1] != doc["kit_location"]:
            continue
        if h[1].startswith("AUTO-VISUAL-REVIEW") or not re.search(r"\bviewed\b", h[1], re.I):
            continue
        try:
            reviewed = datetime.strptime(ts[1], "%Y-%m-%d %H:%M").replace(tzinfo=HUB_TZ).timestamp()
        except ValueError:
            continue
        if ready_minute <= reviewed <= time.time():
            parsed = line_verdict(line[h.end():])
            verdict = (parsed, hashlib.sha256(line.encode()).hexdigest()) if parsed else None
    return verdict


def latest_viewed(doc, log):
    decision = latest_decision(doc, log)
    return decision[0] if decision else None


def canonical_review_log():
    coord = Path.home() / "coord"
    for path in (coord / "lanes/GEOM-REVIEW.md", coord / "GEOM-REVIEW.md"):
        if path.is_file():
            return path.read_text(errors="replace")
    return ""


def worker_review_log(doc):
    """Read the latest exact lines from the canonical hub at worker entry."""
    hub = doc["kit_location"].partition(":")[0]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", hub):
        raise ValueError("invalid review hub")
    cmd = ('f="$HOME/coord/lanes/GEOM-REVIEW.md"; '
           'if [ ! -f "$f" ]; then f="$HOME/coord/GEOM-REVIEW.md"; fi; '
           f'grep -F -- {shlex.quote(doc["kit_location"])} "$f"')
    result = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none",
                             "-o", "ConnectTimeout=10", hub, "bash -c " + shlex.quote(cmd)],
                            capture_output=True, text=True, timeout=15)
    if result.returncode not in (0, 1):
        raise ValueError("cannot refresh canonical viewed approval")
    return result.stdout


def keep_text(run):
    return f"Flow Canary retained placement pending viewed route review: {run.name}\n"


def release_owned_keep(run, evidence, now=None):
    """Retain evidence through the ordinary probe review window."""
    try:
        lease = run / ".keep"
        oldest = (time.time() if now is None else now) - REVIEW_KEEP_S
        if evidence.stat().st_mtime <= oldest and not lease.is_symlink() and lease.read_text() == keep_text(run):
            lease.unlink()
    except OSError:
        return


def definitely_not_started(log):
    """Permit retry only on positive evidence that the route script never started CAD."""
    if any(marker in log for marker in ("CANARY_ROUTE_STARTED", "CANARY_FLOW_RC ", "STILL RUNNING", "NOT COMPLETED")):
        return False
    if "CANARY PREPARE-ROUTE REFUSED" in log:
        return True
    return "ot-run: NOT RUN" in log and not any(
        marker in log for marker in ("ot-heavy: admitted on", "ot-run: RAN on")
    )


def validate_placement(kit, receipt, doc):
    if doc["kit"] != str(kit) or doc["odb"] != str(checkpoint(kit)):
        raise ValueError("placement receipt does not name this kit's checkpoint")
    if doc["odb_sha256"] != digest(doc["odb"]):
        raise ValueError("reviewed placement checkpoint bytes changed")
    if doc["runner_sha256"] != digest(kit.parent / "run_kit.sh"):
        raise ValueError("kit runner changed since placement")
    if set(doc["images"]) != set(IMAGES) or any(
        digest(receipt.parent / name) != doc["images"][name] for name in IMAGES
    ):
        raise ValueError("exact placement review images missing or changed")


def prepare_route(a):
    receipt = Path(a.receipt)
    doc = json.loads(receipt.read_text())
    approval = json.loads(Path(a.approval).read_text())
    if approval["placement_sha256"] != digest(receipt) or approval["verdict"] not in ACCEPT:
        raise ValueError("route request does not approve this exact placement receipt")
    waited = time.time() - approval["requested_at"]
    if not 0 <= waited <= MAX_ROUTE_WAIT_S:
        raise ValueError("viewed route request expired while waiting for admission")
    expected = approval["verdict"], approval["review_line_sha256"]
    if latest_decision(doc, worker_review_log(doc)) != expected:
        raise ValueError("canonical viewed verdict is absent, changed or revoked")
    kit, runner = Path(a.kit), Path(a.runner)
    validate_placement(kit, receipt, doc)
    if runner != kit.parent / "run_kit.sh":
        raise ValueError("route runner does not belong to the reviewed kit")
    if "OT_STAGE_RESUME_V1" not in runner.read_text():
        raise ValueError("kit runner does not support the stock stage resume")
    options = {}
    if "placement_reports" in doc or "placement_producers" in doc:
        if report_producers(kit) != doc["placement_producers"] or not isinstance(doc["placement_reports"], dict):
            raise ValueError("placement runner or classifier changed")
        options["reviewed_reports"] = doc["placement_reports"]
    plan = resume_module(kit).auto_write(str(kit), "route", **options) or {}
    if plan.get("start") != "cts" or "place" not in plan.get("reused_steps", ()):
        raise ValueError("stock runner cannot resume directly from retained placement")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    placement = sub.add_parser("render")
    for name in ("kit", "out", "tools", "die", "item", "src-commit", "host", "image"):
        placement.add_argument(f"--{name}", required=True)
    placement.add_argument("--input-certificate")
    placement.add_argument("--before-place")
    before = sub.add_parser("before-place")
    before.add_argument("--kit", required=True)
    g = sub.add_parser("geom")
    for name in ("kit", "out", "tools", "die", "item", "image", "mem"):
        g.add_argument(f"--{name}", required=True)
    pg = sub.add_parser("publish-geom")
    pg.add_argument("--run", required=True)
    route = sub.add_parser("prepare-route")
    for name in ("kit", "runner", "receipt", "approval"):
        route.add_argument(f"--{name}", required=True)
    a = cli.parse_args()
    try:
        return {"before-place": before_place, "render": render, "geom": geom, "publish-geom": publish_geom, "prepare-route": prepare_route}[a.command](a) or 0
    except (OSError, TypeError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"CANARY {a.command.upper()} REFUSED [{exc}]")
        return 3



if __name__ == "__main__":
    raise SystemExit(main())

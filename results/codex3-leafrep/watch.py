"""Publish lane state and newly measured stage receipts to the coordination hub."""
import json
import re
import shlex
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

LANE = Path("/srv/opentallas-scratch2/claude/CODEX3-LEAFREP")
ARMS = (
    ("epyc10", "frozen-t74"),
    ("epyc10", "merged-cache-proof"),
    ("epyc8", "t74-parent-deck"),
    ("epyc8", "t74-parent-deck-b"),
    ("epyc8", "t74-assembled-deck"),
    ("epyc8", "t74-merged-shorts"),
    ("epyc9", "t74-merged-shorts"),
    ("epyc9", "t74-assembled-deck-tail"),
    ("epyc9", "t74-assembled-deck"),
    ("epyc9", "t74-parent-deck"),
    ("epyc10", "clock-seat-t74"),
    ("epyc13", "clock-seat-t74"),
    ("epyc13", "clock-seat-native-rcx"),
    ("epyc13", "frozen-fresh"),
    ("epyc9", "frozen-fresh"),
    ("epyc10", "early-rcx-t74"),
    ("epyc10", "focused-pa-t74"),
    ("epyc9", "t53-retry"),
    ("epyc10", "t60-native"),
    ("epyc9", "trimmed-prehat"),
)
POST = "lanes/posts/CODEX3-LEAFREP.md"
MILESTONES = "lanes/posts/MILESTONES.md"
STAGE_PREFIXES = ("reroute", "finish", "extract", "clock_def", "stage1", "timing", "stage2", "fresh", "fresh-retry", "fresh-highmem", "short", "short-packed", "vp-hold-paths", "merged", "recovered", "parent-deck", "assembled-deck", "shorts", "inventory", "distributed", "final", "resume_verified", "export")


def digest_state(path):
    logs = {}
    for stage in STAGE_PREFIXES:
        p = path / f"{stage}.otrun.log"
        if p.is_file():
            logs[stage] = p.read_text(errors="replace")
    progress = []
    log = path / "route.log"
    if log.is_file():
        for line in log.open(errors="replace"):
            if re.search(r"optimization iteration|Completing \d+%|Complete \d+ (?:unique inst patterns|groups)|\[ERROR", line):
                progress.append(line.strip())
    manifest_path = path / "stage1/manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() and path.name not in {"early-rcx-t74", "clock-seat-native-rcx"} else None
    timing = None
    if re.search(r"^ot-run: RAN on .*exit 0$", logs.get("stage2", ""), re.M):
        log = logs["stage2"]
        timing, _ = json.JSONDecoder().raw_decode(log[log.index("\n{") + 1:])
    units = {}
    for stage, log in logs.items():
        ids = re.findall(r"oth-ubuntu-\d+-\d+", log)
        terminal = re.findall(r"^ot-run: (?:RAN on .*|NOT RUN.*|OT-RUN-CANCEL.*)$", log, re.M)
        units[stage] = {"unit": ids[-1] if ids else "awaiting unit", "status": terminal[-1] if terminal else "active or queued"}
    route_metrics = list((path / "kit/run/logs").glob("asap7/*/base/5_2_route.json"))
    router = None
    if route_metrics and units.get("reroute", {}).get("status", "").startswith("ot-run: RAN"):
        router = json.loads(route_metrics[0].read_text()).get("detailedroute__route__drc_errors")
    signed = re.findall(r"^SIGNED_EXPORT_MANIFEST=(.+)$", (path / "deliver.log").read_text(), re.M) if (path / "deliver.log").exists() else []
    merged = None
    merged_stage = "resume_verified" if "resume_verified" in logs else "merged"
    merge_log = logs.get(merged_stage, "")
    final = re.search(r"^ot-run: RAN on .*exit [01]$", merge_log, re.M)
    outputs = ([str(path / "retry")] if merged_stage == "resume_verified"
               else re.findall(r"^EVIDENCE_OUTPUT=(.+)$", merge_log, re.M))
    if final and len(outputs) == 1:
        out = Path(outputs[0])
        if (out / "owner_status.json").exists() and (out / "merged/verdict.json").exists():
            owner = json.loads((out / "owner_status.json").read_text())
            verdict = json.loads((out / "merged/verdict.json").read_text())
            merged = {key: verdict.get(key) for key in ("new_hardcore", "new_parent", "new_unchecked", "parent_def_sha256")}
            merged.update(status=owner["merged_status"], receipt=str(out / "merged/verdict.json"), unit=units[merged_stage]["unit"])
    return {"progress": progress[-2:], "units": units, "stage1": manifest, "stage2": timing, "stage3": merged, "router": router, "signed": signed}


def publish(line, milestone=False):
    targets = f"{POST} {MILESTONES}" if milestone else POST
    subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "intel2",
         f"cd ~/coord && tee -a {targets} >/dev/null"],
        input=line + "\n", text=True, check=True, timeout=30,
    )
    print(line, flush=True)


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


if len(sys.argv) > 1 and sys.argv[1] == "read":
    print(json.dumps(digest_state(LANE / sys.argv[2])))
    sys.exit(0)

collector = Path(__file__).read_text()
record = LANE / "watch-receipts.json"
seen = set(json.loads(record.read_text())) if record.exists() else set()
last_report = time.monotonic()
if "--immediate" in sys.argv:
    last_report -= 1200
elif (LANE / "watch.log").is_file():
    for line in reversed((LANE / "watch.log").read_text().splitlines()):
        match = re.match(r"^- (\S+Z) STATE CODEX3-LEAFREP", line)
        if match:
            prior = datetime.fromisoformat(match[1])
            last_report -= max(0, (datetime.now(timezone.utc) - prior).total_seconds())
            break
while True:
    state = []
    for host, arm in ARMS:
        path = LANE / arm
        try:
            if host == "epyc10":
                data = digest_state(path)
            else:
                command = shlex.join(["python3", "-", "read", arm])
                output = subprocess.check_output(
                    ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host, command],
                    input=collector, text=True, timeout=30,
                )
                data = json.loads(output)
            state.append((host, arm, data))
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            print(f"{utc()} {host} {arm}: {error}", flush=True)
    try:
        for host, arm, data in state:
            path = LANE / arm
            for stage in ("stage1", "stage2", "stage3", "signed"):
                value = data[stage]
                key = f"{arm}:{stage}"
                if not value or key in seen:
                    continue
                if stage == "stage1":
                    unit = data["units"]["reroute"]["unit"]
                    detail = f"STAGE 1 {value['tier'].upper()}, official 5_2 router DRC {value['router_drc']}; {host}:{path}/stage1/manifest.json; route unit {unit}."
                elif stage == "stage2":
                    counts = ", ".join(f"{c.upper()} {len(r)}" for c, r in value["corner_taps"].items())
                    detail = f"STAGE 2 EXTRACTED at 833 ps, TT setup {value['tt_setup_ps']:+.2f} ps, FF internal hold {value['ff_internal_hold_ps']:+.2f} ps ({value['ff_internal_hold_violators']} violators), pin-flop tap rows {counts}; timing pass {value['timing_pass']}; {host}:{path}/stage2.otrun.log."
                elif stage == "stage3":
                    unit = value["unit"]
                    detail = f"STAGE 3 filled merged {value['status']}, new hardcore {value['new_hardcore']}, parent {value['new_parent']}, unchecked {value['new_unchecked']}; parent DEF SHA256 {value['parent_def_sha256']}; {host}:{value['receipt']}; merged unit {unit}."
                else:
                    detail = f"SIGNED EXPORT {host}:{value[0]}."
                publish(f"- {utc()} MILESTONE CODEX3-LEAFREP | {arm} {detail}", milestone=True)
                seen.add(key)
                temp = record.with_suffix(".updated")
                temp.write_text(json.dumps(sorted(seen)) + "\n")
                temp.replace(record)
        if time.monotonic() - last_report >= 1200:
            lines = []
            for host, arm, data in state:
                live = [(name, entry["unit"]) for name, entry in data["units"].items()
                        if entry["status"] == "active or queued"]
                if live:
                    summary = ", ".join(f"{name} {unit}" for name, unit in live)
                    lines.append(f"{host} {arm} {summary}")
            timing_rows = []
            for host, arm, data in state:
                result = data["stage2"]
                if result:
                    tt = result["tt_setup_ps"]
                    ff = result["ff_internal_hold_ps"]
                    timing_rows.append(f"{host} {arm} EXTRACTED TT {tt:+.2f} ps, FF internal {ff:+.2f} ps")
            timing = " / ".join(timing_rows) or "Prior ESTIMATE TT b0gap +0.57 ps at GRT and t53 -234.71 ps after GRT repair."
            publish(f"- {utc()} STATE CODEX3-LEAFREP | {' | '.join(lines)} | Original t74 pre_hat stage 1 exported on epyc9, official DRC 0, fresh advisory 1315, all-layer shorts 0; original timing excluded for seven displaced sites. {timing} Next: stage-1 export, clock/RCX timing, then filled merged verification. Durable scratch {LANE}, branch claude/codex3-leafrep-1206.")
            last_report = time.monotonic()
        if any(data["signed"] for _, _, data in state):
            sys.exit(0)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"{utc()} publish retry: {error}", flush=True)
    time.sleep(60)

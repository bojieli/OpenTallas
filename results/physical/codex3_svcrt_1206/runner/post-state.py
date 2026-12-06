"""Post durable status for the admitted corrected t4 job and stop on its verdict."""
import json
import re
import shlex
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KIT = ROOT / "synth/kit"
SYNTH = "oth-ubuntu-2023659-1796547048"
HOST = "epyc13"
HUB = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=90", "intel2"]
LANE = "CODEX3-SVCRT"


def launch(stage):
    path = ROOT / f"launch-{stage}.log"
    log = path.read_text(errors="replace") if path.exists() else ""
    unit = re.findall(r" as (oth-ubuntu-[0-9-]+) after ", log)
    exit_code = re.findall(r"\(unit oth-ubuntu-[0-9-]+\): exit ([0-9]+)", log)
    return (unit[-1] if unit else None, int(exit_code[-1]) if exit_code else None)


def post(state, milestone=None):
    args = ["bash", "bin/post.sh", LANE, f"STATE [{LANE} -> COORD] {state}"]
    command = 'cd "$HOME/coord" && '
    if milestone:
        command += (
            "printf '\\n- %s MILESTONE %s\\n' "
            '"$(date -u +%FT%TZ)" ' + shlex.quote(f"{LANE} {milestone}")
            + " >> lanes/posts/MILESTONES.md && "
        )
        args.append("lanes/posts/MILESTONES.md")
    result = subprocess.run(HUB + [command + "POST_NO_RESOLVE=1 " + shlex.join(args)], check=False)
    return result.returncode == 0


def routed_measurement():
    manifest = ROOT / "synth/export/manifest.json"
    if not manifest.is_file():
        return "EXTRACTED timing and route evidence pending", None
    result = json.loads(manifest.read_text())
    parts = []
    if result.get("timing_basis") == "EXTRACTED":
        parts.append(f"EXTRACTED at 833 ps, TT setup {result.get('tt_setup_ps')} ps and internal FF hold {result.get('ff_internal_hold_ps')} ps")
    if result.get("router_drc_count") is not None:
        parts.append(f"5_2_route.json router DRC {result['router_drc_count']}")
    if result.get("fresh_drt_complete"):
        parts.append(f"fresh drt::check_drc {result['fresh_drt_marker_count']}")
    if result.get("all_layer_short_scan_complete"):
        parts.append(f"all-layer shorts {result['net_pairs']} net pairs")
    parts.append(f"merged DRC {result.get('merged_drc_native_verdict')}, routed export {result.get('routed_export_present')}")
    parts.append(f"physical sign-off {result.get('routed_physical_signoff')}, row adoptable {result.get('row_adoptable')}, equivalence PENDING")
    value = ", ".join(parts)
    return value, value if len(parts) > 2 else None


def row_gate_state():
    gate_host = "epyc8"
    root = "/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4"
    status = subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=90", gate_host,
         f"cd {root} && tail -25 launch-row-gate.log"],
        capture_output=True, text=True, check=False,
    )
    if status.returncode != 0:
        return f"{gate_host} scoped row gate status unavailable in this check", False
    units = re.findall(r" as (oth-ubuntu-[0-9-]+) after ", status.stdout)
    terminal = re.findall(r"\(unit oth-ubuntu-[0-9-]+\): exit ([0-9]+)", status.stdout)
    name = units[-1] if units else "awaiting admission"
    verdict = f"exit {terminal[-1]}" if terminal else "active"
    return f"{gate_host} scoped row gate {name} {verdict}", bool(terminal)


while True:
    time.sleep(25 * 60)
    row_state, row_done = row_gate_state()
    route_unit, route_rc = launch("route")
    _, synth_rc = launch("synth")
    evidence, milestone = routed_measurement()
    logs = [p for p in KIT.glob("run/logs/asap7/*/base/*.log") if p.is_file()]
    newest = max(logs, key=lambda p: p.stat().st_mtime_ns).name if logs else "no stage log"
    if route_rc is not None:
        state = f"{HOST} {route_unit} exited {route_rc}, last stage log {newest}. {evidence}. {row_state}. Artifacts {ROOT}/synth."
        sent = ROOT / ".route-milestone-posted"
        new_milestone = f"{HOST}:{ROOT}/synth {milestone}" if milestone and not sent.exists() else None
        if post(state, new_milestone):
            if new_milestone:
                sent.touch()
            if row_done:
                break
    elif synth_rc is not None and synth_rc != 0:
        if post(f"{HOST} {SYNTH} synthesis exited {synth_rc}, last stage log {newest}. Reuse evidence at {ROOT}/synth. EXTRACTED timing pending."):
            break
    else:
        active = f"{HOST} {route_unit}" if route_unit else f"{HOST} {SYNTH}, with route continuation waiting for synthesis"
        post(f"Corrected t4 {active}, last stage log {newest}. {row_state}. {evidence}. Next native stage continues under ot-run. Durable scratch {ROOT}/synth.")

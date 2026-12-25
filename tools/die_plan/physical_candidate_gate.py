#!/usr/bin/env python3
"""Check an exact zero-cycle relay candidate and submit it to the stock row gate."""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
from rt_current import current_sha


def read_json(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def under(root, path):
    return str(path.resolve(strict=True).relative_to(root.resolve(strict=True)))


def parse_evidence(arguments):
    evidence = {}
    for value in arguments:
        name, path = value.split("=", 1)
        require(name not in evidence, f"duplicate evidence key {name}")
        evidence[name] = Path(path)
    return evidence


def check_inputs(proposal, plan_path, evidence, attempt, runtime):
    paths = {
        "plan": plan_path,
        "geom": attempt / "geom/geom.tsv",
    }
    native_rows = read_json(attempt / "geom/placed_scan_rows.json")
    rows_path = evidence.pop("rows", attempt / "geom/placed_scan_rows.json")
    rows = read_json(rows_path)
    require(all(native_rows[key] == rows[key] for key in ("type", "limit_um", "rows")),
            "regenerated rows differ from the native placement scan")
    paths["rows"] = rows_path
    check = read_json(attempt / "geom/check.json")
    odb = Path(check["odb"])
    under(attempt, odb)
    require(odb.name == "3_place.odb", "expected the native placement checkpoint")
    paths["checkpoint"] = odb
    kit = attempt / "gen" / proposal["type"]
    paths["runtime_pin"] = kit / ".rt_pin_run.json"
    paths["kit_inputs"] = kit / ".kw_inputs.json"
    require(read_json(paths["runtime_pin"])["sha"] == runtime, "placement runs a superseded runtime")
    supplied = proposal["inputs"]
    pin_views = supplied.get("pin_views", {})
    require(isinstance(pin_views, dict), "invalid pin view evidence")
    required = {"plan", "geom", "rows", "wrapper", "checkpoint", "runtime_pin", "kit_inputs"}
    require(required <= supplied.keys(), "candidate lacks plan, geometry, wrapper, ODB or runtime provenance")
    expected = {name: value for name, value in supplied.items() if name != "pin_views"}
    expected.update({f"pin:{name}": value for name, value in pin_views.items()})
    for name, path in evidence.items():
        require(name not in paths, f"{name} comes from the native attempt")
        paths[name] = path
    require(paths.keys() == expected.keys(), "evidence paths must cover every digest in the proposal")
    for name, path in paths.items():
        require(digest(path) == expected[name], f"input drift for {name}")
    return paths


def check_seat_ops(proposal, candidate, plan):
    kind = proposal["type"]
    pointer = kind.replace("~", "~0").replace("/", "~1")
    require(candidate.get("cycles_added") == 0, "candidate changes the cycle count")
    require(candidate.get("kind", "relay-seat") == "relay-seat", "candidate requires a separate equivalence proof")
    require(len(candidate["ops"]) == 1, "a relay candidate must contain one guarded site map replacement")
    move = candidate["ops"][0]
    require(move["op"] == "replace" and move["path"] == f"/partition_types/{pointer}/relay_sites",
            "candidate writes outside its existing relay seat map")
    old, new = move["old"], move["value"]
    require(plan["partition_types"][kind]["relay_sites"] == old, "relay seat guard is stale")
    require(old.keys() == new.keys(), "candidate changes relay identities")
    moved = {name for name in old if old[name] != new[name]}
    require(moved, "candidate has no seat movement")
    for name in moved:
        value = new[name]
        require(isinstance(value, list) and len(value) == 2 and all(
            type(coord) in (int, float) and math.isfinite(coord) for coord in value
        ), f"invalid site coordinates for {name}")
    return candidate["ops"]


def setup(args):
    proposal = read_json(args.proposal)
    require(proposal.get("schema_version") == 1, "unsupported candidate schema")
    kind = proposal["type"]
    require(Path(kind).name == kind and kind not in (".", ".."), "invalid type name")
    require(args.attempt.resolve().parent.name == kind, "candidate type and attempt type differ")
    wave = read_json(args.wave)
    record = wave["dies"][args.die]
    require(args.attempt.resolve().parent.parent.parent.name == record["event"], "placement is from a superseded plan event")
    runtime = current_sha(args.rt_root)
    require(len(runtime) == 40, "the current runtime has no full release identity")
    spec = read_json(args.attempt_spec)
    expected_spec = {
        "die": args.die, "item": kind, "event": record["event"],
        "src": record["src"], "src_sha": record["src_sha"], "plan": record["plan"],
        "tools_sha": runtime,
    }
    require(all(spec[field] == value for field, value in expected_spec.items()),
            "native attempt spec differs from the adopted source, plan or runtime")
    require(Path(spec["work"]).resolve() == args.attempt.resolve(), "attempt spec names another work directory")
    require(proposal["source_commit"] == record["src_sha"], "candidate source no longer matches the adopted source")
    plan_path = Path(record["plan"])
    require(digest(plan_path) == record["plan_sha256"], "adopted plan bytes mismatch")
    check_inputs(proposal, plan_path, parse_evidence(args.evidence), args.attempt, runtime)
    plan = read_json(plan_path)
    require(plan["die"]["name"] == args.die, "plan belongs to another die")
    source = Path(record["src"])
    asbuilt = Path(record["kit_rtl"].get("asbuilt") or args.asbuilt or "")
    require(asbuilt.is_file(), "as-built input is missing")
    candidates = proposal["candidates"]
    ops = check_seat_ops(proposal, candidates[args.index], plan) if candidates else []
    rt = args.rt_root / runtime[:12]
    return record, runtime, ops, [
        sys.executable, "-I", str(rt / "tools/die_plan/row_gate.py"), "gate",
        "--die", args.die, "--src", str(source), "--base", under(source, plan_path),
        "--asbuilt", under(source, asbuilt), "--rt", str(rt), "--types", "auto",
        "--row", f"ops:{args.out / 'ops.json'}", "--out", str(args.out / "row_gate"),
        "--lane", "PHYSICAL-CANDIDATE",
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wave", type=Path, required=True, help="current kit_wave.json copied from the hub")
    parser.add_argument("--hub", default="intel2", help="canonical coordination host")
    parser.add_argument("--rt-root", type=Path, required=True)
    parser.add_argument("--die", required=True)
    parser.add_argument("--attempt", type=Path, required=True)
    parser.add_argument("--attempt-spec", type=Path, required=True, help="canonical kit-wave attempt spec.json")
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--index", type=int, default=0)
    parser.add_argument("--evidence", action="append", default=[], metavar="KEY=FILE")
    parser.add_argument("--asbuilt", type=Path, help="sealed as-built input for die script modes")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--run", action="store_true", help="submit one private stock gate with normal fleet admission")
    args = parser.parse_args()
    args.out = args.out.resolve()
    try:
        proposal_sha = digest(args.proposal)
        require(args.index >= 0, "candidate index must be nonnegative")
        record, runtime, ops, command = setup(args)
        require(proposal_sha == digest(args.proposal), "candidate changed during validation")
        args.out.mkdir(parents=True, exist_ok=False)
        if ops:
            (args.out / "ops.json").write_text(json.dumps({"ops": ops}, indent=2) + "\n")
        receipt = {
            "status": "ELIGIBLE" if ops else "NO_CANDIDATES",
            "die": args.die,
            "event": record["event"],
            "candidate_sha256": proposal_sha,
            "candidate_index": args.index,
            "plan_sha256": record["plan_sha256"],
            "source_commit": record["src_sha"],
            "runtime_commit": runtime,
            "attempt": str(args.attempt.resolve()),
            "attempt_spec_sha256": digest(args.attempt_spec),
            "row_gate": command if ops else None,
        }
        (args.out / "admission.json").write_text(json.dumps(receipt, indent=2) + "\n")
        if args.run and ops:
            latest_wave = subprocess.check_output(
                ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", args.hub, "cat ~/coord/autopilot/kit_wave.json"]
            )
            latest = json.loads(latest_wave)["dies"][args.die]
            require(latest == record and current_sha(args.rt_root) == runtime,
                    "adopted inputs changed before gate submission")
            return subprocess.run(command, check=False).returncode
    except (IndexError, KeyError, OSError, subprocess.CalledProcessError, TypeError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())

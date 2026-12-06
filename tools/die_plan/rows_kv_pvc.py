#!/usr/bin/env python3
"""Apply the measured KV PV receiver rows to a private live-base plan.

The V sidecar carries the required receiver ages. R8 refresh derives its
crossing members from the gate's current census. The join and trunk receipt
carries the exact relay row preimages and their replacements.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r8_regen_pvc import KIND

EVIDENCE = Path(__file__).resolve().parents[2] / "results/rtl/kv_pv_receiver_1206"
BASE = "5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971"
ASBUILT_NETLIST = "die_bound_native_mission_lc_kst2.v"
M5_PILOT = "a0111775870611807bd488931e3d224550c2d423d1d322f06101e1f68fa388ee"
BASE_NETLIST_SHA256 = "f1b720f2e07ea71c8dd9291dad1e7b167deec38384c3204d7396f50ea17852b2"


def read_compressed(path):
    with gzip.open(path, "rt") as stream:
        return json.load(stream)


def write_json(path, value):
    with NamedTemporaryFile(mode="w", dir=path.parent, prefix=path.name + ".", delete=False) as stream:
        json.dump(value, stream, indent=1)
        stream.write("\n")
    Path(stream.name).replace(path)


def relay_key(row):
    return row.get("side"), row["inst"], row.get("port"), tuple(row.get("bits", ()))


def relay_rows(plan, ledger, selected):
    report = {}
    for name, change in ledger["type_rows"].items():
        if name not in selected:
            continue
        rows = plan["partition_types"][name].setdefault("relay_depth", [])
        old = {relay_key(row): row for row in change["replace_exact_rows"]}
        new = {relay_key(row): row for row in change["insert_rows"]}
        if len(old) != len(change["replace_exact_rows"]) or len(new) != len(change["insert_rows"]):
            raise ValueError(f"{name}: repeated relay target")
        current = {relay_key(row): row for row in rows}
        for key in old.keys() | new.keys():
            if current.get(key) not in (old.get(key), new.get(key)):
                raise ValueError(f"{name}: unexpected relay row for {key}")
        rows[:] = [row for row in rows if relay_key(row) not in old.keys() | new.keys()]
        rows.extend(new.values())
        report[name] = dict(replaced=len(old), inserted=len(new),
                            register_bits_estimate=change["added_register_bits_per_instance"])
    return report


def v_recipe(table, parts, paths):
    local, crossing = [], []
    sources = {(r["sink"], r["port"], r["lo"]): r for r in paths if r["intra"]}
    for row in table["members"]:
        if row["sink_part"] not in parts:
            continue
        if row["id"].startswith("INNER:"):
            ((lo, hi),) = row["sink_bits"]
            traced = sources[row["sink"], row["sink_port"], lo]
            if (hi, row["source"] + "." + row["source_port"], row["landed"]) != (
                    traced["hi"], traced["source"], traced["target"] - traced["pipe_v"]):
                raise ValueError(f"Local V target differs from traced bit map: {row['id']}")
            local.append(dict(row, source_lo=traced["source_lo"], share_source_taps=True))
        else:
            crossing.append({key: row[key] for key in
                             ("sink", "sink_part", "src_part", "sink_port", "sink_bits",
                              "source", "asbuilt", "landed")})
    if not local and not crossing:
        raise ValueError("Selected partition types have no measured PV V receiver changes")
    return dict(schema=table["schema"], die=table["die"], kind=KIND,
                inner_targets=local, receiver_targets=crossing, members=[])


def gate_asbuilt(path):
    launch = Path.cwd()
    tree = launch.parent / "tree"
    if not (launch / ".rt_launch_ok").is_file() or not tree.is_dir() or path.is_absolute():
        raise ValueError("Use a tree-relative --asbuilt inside the private row_gate launch")
    target = (launch / path).resolve(strict=True)
    if not target.is_relative_to(tree.resolve()):
        raise ValueError(f"As-built is outside the row gate's private tree: {target}")
    return target


def netlist_digest(tree, asbuilt):
    files = [tree / entry for entry in asbuilt["netlist"]]
    (path,) = [path for path in files if path.name in (ASBUILT_NETLIST, ASBUILT_NETLIST + ".gz")]
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan_in", "plan_out", "report"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--asbuilt", required=True, type=Path)
    parser.add_argument("--types", default=r"kv3_pv_.*|kv3_hub_C")
    parser.add_argument("--evidence", type=Path, default=EVIDENCE)
    args = parser.parse_args()

    plan_bytes = args.plan_in.read_bytes()
    preimage = hashlib.sha256(plan_bytes).hexdigest()
    if preimage not in (BASE, M5_PILOT):
        parser.error("The PV receiver age contract needs a fresh derivation for this base plan")
    plan = json.loads(plan_bytes)
    pattern = re.compile(args.types)
    types = {name for name in plan["partition_types"] if pattern.fullmatch(name)}
    if preimage == M5_PILOT and types != {"kv3_pv_v12"}:
        parser.error("The m5 compatibility receipt covers only kv3_pv_v12 join and trunk timing")
    asbuilt_path = gate_asbuilt(args.asbuilt)
    asbuilt = json.loads(asbuilt_path.read_bytes())
    ledger = read_compressed(args.evidence / "base-join-trunk-rows.json.gz")
    v_table = read_compressed(args.evidence / "base-v-r8-extra.json.gz")
    if ledger["plan_sha256"] != BASE:
        raise ValueError("Join and trunk ledger has a different source plan")
    source_hashes = dict((Path(path).name, sha) for sha, path in
                         (line.split(maxsplit=1) for line in
                          (args.evidence / "base-v-controller-inputs.sha256").read_text().splitlines()))
    if netlist_digest(Path.cwd(), asbuilt) != BASE_NETLIST_SHA256:
        raise ValueError("The as-built netlist changed; retrace the PV receiver ages")
    parts = {part["name"] for part in plan["partitions"] if part["type"] in types}
    report = relay_rows(plan, ledger, types)
    with gzip.open(args.evidence / "base-v-paths.json.gz", "rb") as stream:
        traced = stream.read()
    if hashlib.sha256(traced).hexdigest() != source_hashes["v-paths.json"]:
        raise ValueError("V path trace differs from the measured source")
    paths = json.loads(traced)
    recipe = v_recipe(v_table, parts, paths)
    relative = args.asbuilt.parent / "pvc_v_receiver.json"
    table_path = asbuilt_path.with_name(relative.name)
    sources = asbuilt.setdefault("land_r8_extra", [])
    if str(relative) not in sources:
        sources.append(str(relative))
    write_json(table_path, recipe)
    write_json(asbuilt_path, asbuilt)
    write_json(args.plan_out, plan)
    write_json(args.report, dict(
        base_plan_sha256=preimage, measured_ledger_base_sha256=BASE,
        types=sorted(types), relay=report, v_table=str(relative),
        v_crossing_ranges=len(recipe["receiver_targets"]), v_inner_ranges=len(recipe["inner_targets"]),
    ))


if __name__ == "__main__":
    main()
